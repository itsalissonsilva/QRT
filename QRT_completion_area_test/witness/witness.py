"""Two static sources, one independent cancellation of the spatial rod response."""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits


WORKSPACE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WORKSPACE / "QRT_native_partition" / "response"))
sys.path.insert(0, str(WORKSPACE / "QRT_relational_refinement" / "finitegap"))
from energy import make_band, areas
from finitegap import frames, local_terms, actual_replicas, decoded_vacuum_map


def gain_slope(length, mode, co):
    """Leading chi_(closure,energy)/t in the finite native cube."""
    p = 2*np.pi*(np.arange(length)+.5)/length
    q = 2*np.pi*mode/length
    d = np.stack(np.meshgrid(*([np.cos(p)]*3), indexing="ij"), axis=-1)
    shifted = d.copy()
    shifted[..., 0] = np.cos(p+q)[:, None, None]
    a, b = np.linalg.norm(d, axis=-1), np.linalg.norm(shifted, axis=-1)
    ov = (1-np.sum(d*shifted, axis=-1)/(a*b))/2
    z = ov/(2*(a+b))
    stress = np.mean(z*(b-a)**2)
    odd = np.mean(4*a*b*z)
    k2 = 4*np.sin(q/2)**2
    bond = a.mean()/6
    assert abs(odd+stress-bond*k2/2) < 1e-12
    delta_p = co["p1"]-co["p0"]
    mixed = (bond*co["high_rod_matrix"]*k2+co["dlogJ"]*co["J"]*stress
             -delta_p/co["J"]*(co["path_asym"]*odd+co["energy_gradient_asym"]*k2*z.mean()))
    return mixed/(2-(co["p1"]+co["p0"])/2)


def projected_cube(length=8):
    positions, h = make_band(length)
    f = np.cos(2*np.pi*(positions[:, 0]-length//2)/length)
    energy, orbitals = eigh(h, driver="evd")
    occupied = energy < 0
    minus, plus = orbitals[:, occupied], orbitals[:, ~occupied]
    gaps = energy[~occupied, None] - energy[occupied]
    charge = plus.T @ (f[:, None]*minus)
    stress = charge*(energy[~occupied, None]+energy[occupied])/2
    delta_e = -stress/gaps
    delta_n = -charge/gaps
    a = frames()
    dp = a["p1"]-a["p0"]
    def rod(tangent):
        return dp*2*np.sum((plus @ tangent)*minus, axis=1)
    re, rn = rod(delta_e), rod(delta_n)
    def channel(profile):
        return float(f @ profile/(f @ f))
    beta = -channel(re)/channel(rn)
    rt = re+beta*rn
    assert max(abs(rt)) < 1e-12 and abs(channel(rn)) > 1e-5
    regions = []
    center = [length/2]*3
    bond_center = [center[0]+.5, center[1], center[2]]
    surveys = [(center, radius*length/8) for radius in (1.6, 2.2, 2.7)]
    for center, radius in surveys+[(bond_center, .6)]:
        selected = np.sum((positions-center)**2, axis=1) < radius**2
        um, up = minus[selected], plus[selected]
        prob, u = eigh(um @ um.T)
        assert np.min(np.minimum(prob, 1-prob)) > 1e-10
        k = (u*(np.log1p(-prob)-np.log(prob))) @ u.T
        vertex = up.T @ k @ um
        slopes = [float(2*np.sum(vertex*delta)) for delta in [delta_e, delta_n]]
        regions.append(dict(center=center, radius=radius, sites=int(selected.sum()),
                            covariance_gap=float(min(prob[0], 1-prob[-1])),
                            energy_modular=slopes[0], charge_modular=slopes[1],
                            compensated_modular=slopes[0]+beta*slopes[1]))
    assert max(abs(row["charge_modular"]) for row in regions) < 1e-12
    assert min(abs(row["compensated_modular"]) for row in regions) > 1e-6
    # Both next profiles use the same charge-subtracted total onsite-plus-bond energy.
    f2 = np.cos(4*np.pi*(positions[:, 0]-length//2)/length)
    delta_e2 = -(plus.T @ (f2[:, None]*minus))*(energy[~occupied, None]+energy[occupied])/(2*gaps)
    neutral_balls = []
    for reg in regions[:3]:
        center, radius = reg["center"], reg["radius"]
        selected = np.sum((positions-center)**2, axis=1) < radius**2
        um, up = minus[selected], plus[selected]
        prob, u = eigh(um @ um.T)
        k = (u*(np.log1p(-prob)-np.log(prob))) @ u.T
        vertex = up.T @ k @ um
        m1, m2 = reg["energy_modular"], float(2*np.sum(vertex*delta_e2))
        geom = []
        for mode, profile in [(1, f), (2, f2)]:
            gain = gain_slope(length, mode, a)
            area, curvature = areas((gain*profile).reshape((length,)*3), center, radius)
            assert abs(area-curvature) < 1e-12
            geom.append(area)
        mix = -geom[0]/geom[1]
        resid = m1+mix*m2
        assert abs(resid) > .0001
        record = dict(radius=radius, area_coefficients_per_t=geom, modular_limits=[m1,m2],
                      energy_source_mix=mix, modular_along_stationary_area=resid)
        if radius == 2.2:
            profile = f+mix*f2
            perturbation = (profile[:, None]+profile)*h/2
            step = .0002
            def entropy(s):
                vals, orb = eigh(h+s*perturbation, driver="evd")
                inside = orb[selected][:, vals<0]
                p = np.linalg.eigvalsh(inside @ inside.T)
                return float(-p@np.log(p)-(1-p)@np.log1p(-p))
            direct = (entropy(step)-entropy(-step))/(2*step)
            assert abs(resid-direct) < 1e-7
            record["direct_entropy_finite_difference"] = direct
        neutral_balls.append(record)
    return dict(L=length, cosine_mode=1, charge_rod=channel(rn), energy_rod=channel(re),
                compensating_charge=beta, max_remaining_closure=float(max(abs(rt))),
                stress_susceptibility=float(-2*np.sum(stress*delta_e)/(f @ f)),
                balls=regions, energy_only_fixed_volume=neutral_balls)


def exact_ring():
    co = frames()
    onsite, bonds, rods, numbers = local_terms(co)
    f = np.array([1., 0., -1., 0.])
    rod = np.array(rods)
    charge_profile = f @ np.array(numbers)
    energy0 = sum(onsite)
    kinetic = sum(bonds)
    onsite_profile = sum(f[i]*onsite[i] for i in range(4))
    bond_profile = sum((f[i]+f[(i+1)%4])/2*bonds[i] for i in range(4))
    mapping = decoded_vacuum_map()
    rows = []
    for t in (.0125, .025, .05):
        vals, u = eigh(energy0+t*kinetic, driver="evd")
        vacuum, excited = u[:, 0], u[:, 1:]
        def tangent(rhs):
            return -excited @ ((excited.T @ rhs)/(vals[1:]-vals[0]))
        de = tangent((onsite_profile+t*bond_profile)@vacuum-
                     2*co["path_asym"]*t*t*charge_profile*vacuum)
        dn = tangent(t*co["J"]*charge_profile*vacuum)
        re, rn = 2*rod @ (de*vacuum), 2*rod @ (dn*vacuum)
        beta = -float(f @ re)/float(f @ rn)
        together = de+beta*dn
        residual = 2*rod @ (together*vacuum)
        assert max(abs(residual)) < 1e-12
        def entropy_slope(step):
            def read(s):
                return np.array([row["matter"] for row in actual_replicas(vacuum+s*together, mapping)])
            return (read(step)-read(-step))/(2*step)
        low = entropy_slope(.0001)
        err = max(abs(low-entropy_slope(.0002)))
        assert abs(low[1]) > 1e-6 and err < 2e-10
        rows.append(dict(t=t, ground_gap=float(vals[1]-vals[0]), charge_weight=beta,
                         charge_closure=float(f @ rn/(f @ f)), energy_closure=float(f @ re/(f @ f)),
                         max_remaining_closure=float(max(abs(residual))), modular_intervals=low.tolist(),
                         entropy_step_check=float(err)))
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    options = parser.parse_args()
    with threadpool_limits(limits=1):
        result = dict(projected_cube=projected_cube(), larger_cube=projected_cube(12),
                      finite_hopping_ring=exact_ring())
    text = json.dumps(result, indent=2, allow_nan=False)
    if options.write:
        Path(__file__).with_suffix(".json").write_text(text+"\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
