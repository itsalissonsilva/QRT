"""Independent flat interface calibrations for the four-boundary Wilson detector."""
import json
from pathlib import Path
import sys

import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import quad
from threadpoolctl import threadpool_limits

from response import HERE, PREVIOUS, test_profiles

sys.path.insert(0, str(PREVIOUS / "dirac_shell"))
from radial import shell


def deformation_response(b, n, step, displacement):
    endpoints = []
    for c in (-step, step):
        row = shell(b, n, c, profile="flat_mask_deformation", interface_shift=displacement)
        # The matter vacuum is fixed. Only the prescribed material masks enter.
        endpoints.append(row["half_mi"])
    return dict(step=step, half_information_at_opposite_steps=endpoints,
                slope=(endpoints[1]-endpoints[0])/(2*step))


def flat_modes(b, n, relative_step):
    gap = 1/b
    nodes = np.array([-1.5,-.5,.5,1.5])
    records = []
    for k in range(4):
        def mode(x):
            # Continue the readout smoothly past the four radii. Bounding the
            # polynomial outside the domain prevents the radial cells folding.
            s = (x-1)/gap
            clipped = np.where(np.abs(s) < 1.5, s, np.sign(s)*(1.5+np.tanh(np.abs(s)-1.5)))
            return clipped**k
        result = deformation_response(b,n,relative_step*gap/3**k,mode)
        result["power"] = k
        records.append(result)
    moments = [r["slope"] for r in records]
    derivatives = np.linalg.solve(np.vander(nodes,4,increasing=True).T,moments)
    return nodes, derivatives, records


def run(b, n, relative_step):
    nodes, derivatives, records = flat_modes(b,n,relative_step)
    radii = 1+nodes/b
    archive_map = {}
    for name, fname in (("quadratic","results.json"),("axial","standing_shells.json"),
                        ("localized","waveband_shells.json")):
        data = json.loads((PREVIOUS/"dirac_shell"/fname).read_text())
        rows = data if isinstance(data,list) else data["runs"]
        match = next((v for v in rows if v["radius_over_gap"]==b and v["cells_per_gap"]==n),None)
        if match:
            archive_map[name] = match["entropy_slope"]
    profiles = {}
    null_polynomial = Polynomial([-8/15,0,7/3,0,-14/5,0,1]).integ()
    direct = deformation_response(b,n,.002,lambda x:null_polynomial(x)-null_polynomial(1.))
    for name, (f,first,second) in test_profiles().items():
        v = np.array([quad(f,1,r)[0] for r in radii])
        exact = derivatives @ v
        truncated = -derivatives.sum()*f(1.) + (
            first*(derivatives @ (radii-1)**2)/2 + second*(derivatives @ (radii-1)**3)/6)
        observed = direct["slope"] if name=="zero_area_zero_boundary_scalar" else archive_map.get(name)
        profiles[name] = dict(interface_velocities=v.tolist(), flat_calibration_prediction=exact,
                              cubic_velocity_expansion_using_scale_invariance=truncated,
                              observed_slope=observed)
    return dict(radius=1,cells_per_gap=n,radius_over_gap=b,flat_interface_slopes=derivatives.tolist(),
                flat_nats_per_area_spherical=derivatives.sum()/(8*np.pi),
                scale_ward_residual=derivatives @ radii,
                individual_flat_experiments=records,profiles=profiles,direct_null_area_run=direct)


def main():
    with threadpool_limits(limits=1):
        rows = []
        for b,n,step in ((4,12,.003),(4,16,.0015),(6,12,.002)):
            rows.append(run(b,n,step))
            r = rows[-1]
            print(b,n, r["scale_ward_residual"],
                  [(k,v["flat_calibration_prediction"],v["observed_slope"])
                   for k,v in r["profiles"].items()],flush=True)
    (HERE/"four_interfaces.json").write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n")


if __name__ == "__main__":
    main()
