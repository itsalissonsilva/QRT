"""Translation-averaged BCC cut entropy and the independent fixed-volume lapse integral."""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.stats import qmc

ROOT = Path(__file__).resolve().parents[1]
PORTS = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])


def s_b(b, r):
    return np.sinh(b*r)/b if b else r


def ball(b, reference_radius):
    volume = 4*np.pi*reference_radius**3/3
    def volume_at(ell):
        return 4*np.pi*quad(lambda r: s_b(b,r)**2,0,ell)[0]
    ell = brentq(lambda r: volume_at(r)-volume, .75*reference_radius, 1.1*reference_radius,
                 xtol=2e-15)
    def lapse(r):
        if not b:
            return (ell**2-r**2)/(2*ell)
        return (2*np.sinh(b*(ell+r)/2)*np.sinh(b*(ell-r)/2))/(b*np.sinh(b*ell))
    lapse_volume = 4*np.pi*quad(lambda r: lapse(r)*s_b(b,r)**2,0,ell)[0]
    return dict(b=b, proper_radius=ell, fixed_volume=volume_at(ell), areal_radius=s_b(b,ell),
                area=4*np.pi*s_b(b,ell)**2, lapse_volume=lapse_volume)


def mean_count(rho,a):
    link = np.sqrt(3)*a
    if link > 2*rho:
        return 8*np.pi*rho**3/(3*a**3)
    return (2*np.pi*rho*rho*link-np.pi*link**3/6)/a**3


def direct_count(a,rho,n_offsets):
    """Count actual outgoing+incoming BCC bonds over a uniformly shifted unit cell."""
    limit = int(np.ceil(rho/a))+3
    grid = np.indices((2*limit+1,)*3).reshape(3,-1).T-limit
    points = grid[np.all((grid-grid[:,:1])%2==0,axis=1)]*a
    uvw = qmc.Sobol(3,scramble=True,seed=1906).random_base2(n_offsets)
    # A conventional cube of side 2a is two BCC primitive volumes.
    shifts = (uvw-.5)*2*a
    counts = []
    for centers in np.array_split(shifts,len(shifts)//32):
        dx = points[None,:,:]-centers[:,None,:]
        inside = np.einsum("...i,...i->...",dx,dx)<rho**2
        count = np.zeros(len(centers),dtype=int)
        for e in PORTS:
            end = dx+a*e
            outside = (np.einsum("...i,...i->...",end,end)<rho**2) != inside
            count += outside.sum(axis=1)
        counts.extend(count)
    return dict(offsets=len(shifts), mean=float(np.mean(counts)), analytic=mean_count(rho,a),
                spread=float(np.std(counts)), min=int(min(counts)),max=int(max(counts)))


def main():
    a = .2
    flat_radius = 1.
    # Calibrate on independent flat spherical cuts; curvature data do not enter.
    eta_in_bonds = (mean_count(.95,a)-mean_count(.75,a))/(4*np.pi*(.95**2-.75**2))
    rows = []
    for b in (0.,.06,.12,.18):
        row = ball(b,flat_radius)
        row["unit_center_gain_count"] = mean_count(row["areal_radius"],a)
        row["fixed_coordinate_radius_gain"] = flat_radius/row["areal_radius"]
        row["fixed_coordinate_radius_count"] = mean_count(flat_radius,a)
        row["finite_counter_check"] = direct_count(a,row["areal_radius"],11)
        rows.append(row)
    center = .12
    delta = .0001
    plus, minus = (ball(v,flat_radius) for v in (center+delta,center-delta))
    dA = (plus["area"]-minus["area"])/(2*delta)
    dN = (mean_count(plus["areal_radius"],a)-mean_count(minus["areal_radius"],a))/(2*delta)
    geom = 6*center*ball(center,flat_radius)["lapse_volume"]
    assert abs(dN/eta_in_bonds - geom) < 2e-8
    assert abs(dA-geom)<2e-8
    out = dict(spacing=a,volume_radius=flat_radius, flat_calibration_radii=[.75,.95],
               eta_in_crossing_bonds_per_area=eta_in_bonds,flat_calibration_checks=[
                   direct_count(a,r,12) for r in (.75,.95)],
               gradient_derivative=dict(reference=center,step=delta,area=dA,
                                        curvature_side_per_eta=geom,cut_count=dN),
               cases=rows)
    path=ROOT/"results"/"cut_density.json"
    path.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(eta_in_bonds, geom, dN, max(abs(r["finite_counter_check"]["mean"]-
                                          r["unit_center_gain_count"]) for r in rows))


if __name__ == "__main__":
    main()
