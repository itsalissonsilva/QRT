"""Mutual information of BCC bond registers across a collar of fixed proper width."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.stats import qmc


ROOT = Path(__file__).resolve().parent
PORTS = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])


def ball_at_volume(curvature_parameter, width, radius=1.0):
    c = curvature_parameter
    volume = lambda offset: quad(lambda r: r**2 / (offset + c*r*r)**3, 0, radius)[0]
    offset = brentq(lambda x: volume(x) - radius**3 / 3, .7, 1.3, xtol=5e-15)
    assert abs(volume(offset) - radius**3 / 3) < 2e-13
    # The null travel time per radial material length is 1/J on the static patch.
    def at_distance(distance):
        if distance == 0:
            return radius
        path = solve_ivp(lambda s, r: offset + c*r*r, (0, distance), [radius],
                         rtol=2e-13, atol=1e-15)
        assert path.success
        return float(path.y[0, -1])
    return dict(offset=offset, inner=at_distance(-width/2), outer=at_distance(width/2),
                proper_area=4*np.pi*(radius/(offset+c*radius**2))**2)


def mean_spanning_count(inner, outer, spacing):
    d = np.sqrt(3)*spacing
    gap = outer-inner
    if d <= gap:
        return 0.
    vi = (4/3)*np.pi*inner**3
    if d >= inner+outer:
        return 2*vi/spacing**3
    # Spherical caps cut by the intersection plane. Factored expression for
    # V(inner) minus the lens volume retains precision at a nearly closed collar.
    escaped = np.pi*(d-gap)**2*(3*(inner+outer)**2-d*(d+2*gap))/(12*d)
    return 2*escaped/spacing**3


def check_discrete_count(inner, outer, spacing, power=9):
    # A BCC cell of side 2a consists of the even and odd translates of 2a Z^3.
    # Start at every interior endpoint and count its eight neighbours outside.
    half = int(np.ceil(inner/(2*spacing)))+2
    grid = np.arange(-half, half+1)
    ix = np.stack(np.meshgrid(grid, grid, grid, indexing="ij"), axis=-1).reshape(-1, 3)
    base = spacing*np.concatenate((2*ix, 2*ix+1))
    norm = np.linalg.norm(base, axis=1)
    base = base[(norm <= inner+np.sqrt(12)*spacing) &
                (norm >= outer-3*np.sqrt(3)*spacing)]
    directions = spacing*np.concatenate((PORTS, -PORTS))
    counts = []
    for offset in qmc.Sobol(3, scramble=True, seed=27183).random_base2(power):
        sites = base+2*spacing*offset
        sites = sites[np.sum(sites*sites, axis=1)<inner**2]
        counts.append(sum(np.count_nonzero(np.sum((sites+e)**2, axis=1)>outer**2)
                          for e in directions))
    return dict(registrations=len(counts), direct_mean=float(np.mean(counts)),
                direct_min=int(min(counts)), direct_max=int(max(counts)))


def sphere_tests():
    spacing = .08
    rows = []
    for width in (0., .025, .05, .08, .12, .16):
        ref = ball_at_volume(0, width)
        base = mean_spanning_count(ref["inner"], ref["outer"], spacing)
        # Flat area coefficient from two sizes with identical width and spacing.
        # Finite sphere constants cancel, as for the unbuffered native count.
        big = ball_at_volume(0, width, 1.25)
        delta = mean_spanning_count(big["inner"],big["outer"],spacing)-base
        eta = delta/(big["proper_area"]-ref["proper_area"])
        def measure(c):
            ball = ball_at_volume(c, width)
            return mean_spanning_count(ball["inner"],ball["outer"],spacing)
        step = 1e-4
        slope = (measure(step)-measure(-step))/(2*step)
        fine = (measure(step/2)-measure(-step/2))/step
        assert abs(slope-fine) < 1e-5
        predicted = -16*np.pi/5*eta
        curves = []
        for c in (-.08, 0., .08):
            ball = ball_at_volume(c, width)
            actual = measure(c)
            curves.append(dict(c=c, **ball, count=actual, flat_change=actual-base,
                               predicted_change=eta*(ball["proper_area"]-ref["proper_area"])))
        rows.append(dict(width=width, spacing=spacing, flat_count=base, eta=eta,
                         slope=fine, area_prediction=predicted,
                         slope_ratio=fine/predicted if abs(predicted)>1e-9 else None,
                         curves=curves))
    assert abs(rows[0]["slope"]) < 1e-7 and rows[0]["area_prediction"] < 0
    assert rows[-1]["flat_count"] == 0 and rows[-1]["eta"] == 0
    return rows


def plane_tests():
    # Units: multiply each normalized entry by s_e/a^2 to obtain nats/proper area.
    rows = []
    for width_over_a in (0., .25, .5, 2/3, .8, 1.4):
        def density(j):
            return float(j*j*max(1-j*width_over_a,0.))
        values = [dict(gain=j, density=density(j)) for j in (.8,.9,1.,1.1,1.2)]
        rows.append(dict(width_over_a=width_over_a, gain_scan=values))
    return rows


def main():
    rows = sphere_tests()
    checks = []
    for c, width in ((0.,0.),(-.08,.05),(.08,.05),(.08,.16)):
        a = .08
        ball = ball_at_volume(c,width)
        exact = mean_spanning_count(ball["inner"],ball["outer"],a)
        discrete = check_discrete_count(ball["inner"],ball["outer"],a)
        assert abs(discrete["direct_mean"]-exact) < max(.75, .003*exact)
        checks.append(dict(c=c,width=width,spacing=a,exact=exact,**discrete))
    refinements = []
    for a in (.08,.04,.02):
        row = ball_at_volume(.08,.05)
        refinements.append(dict(spacing=a, width=.05, c=.08, count=mean_spanning_count(
            row["inner"],row["outer"],a)))
    assert refinements[-1]["count"] == 0.
    results = dict(units="spanning pairs; multiply by one-end entropy in nats",
                   spheres=rows, planes=plane_tests(), discrete_checks=checks,
                   fixed_width_refinement=refinements)
    (ROOT/"collar.json").write_text(json.dumps(results,indent=2,allow_nan=False)+"\n", encoding="utf-8")
    for row in rows:
        print(row["width"], row["slope"], row["area_prediction"], row["slope_ratio"])
    print(checks)


if __name__ == "__main__":
    main()
