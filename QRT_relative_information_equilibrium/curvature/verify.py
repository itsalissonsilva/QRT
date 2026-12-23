"""Check reported shape derivatives against the archived flat-mask entropies."""
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent


def read(filename):
    return json.loads((HERE/filename).read_text())


def mask_gradient(cuts, measured):
    gradient = []
    for i in range(len(cuts)):
        values = []
        for offset in (-2,-1,1,2):
            shifted = list(cuts)
            shifted[i] += offset
            values.append(measured[tuple(shifted)])
        gradient.append(np.dot([1,-8,8,-1],values)/12)
    return np.array(gradient)


def main():
    for row in read("results.json")["direct_scalar_radial_covariance"]:
        obs = {(r["inner"],r["outer"]):r["half_information"] for r in row["mask_information"]}
        g = mask_gradient([row["inner"],row["outer"]],obs)
        np.testing.assert_allclose(g,[row["partial_inner"],row["partial_outer"]],rtol=1e-11)
        r = row["profiles"]["zero_area_zero_boundary_scalar"]
        t = r["gap_over_R"]/2
        exact = -4*t*t/9-6*t**4/25+6*t**6/7
        np.testing.assert_allclose(exact,r["exact_displacement"])
        assert abs(r["direct_covariance_displacement"]-exact)<.00003
    for row in read("four_interfaces.json"):
        G = np.array(row["flat_interface_slopes"])
        for trial in row["individual_flat_experiments"]:
            qminus,qplus = trial["half_information_at_opposite_steps"]
            numerical = (qplus-qminus)/(2*trial["step"])
            contracted = G@np.array([-1.5,-.5,.5,1.5])**trial["power"]
            np.testing.assert_allclose(numerical,contracted,atol=1e-11)
        for name,reading in row["profiles"].items():
            np.testing.assert_allclose(G@reading["interface_velocities"],reading["flat_calibration_prediction"])
            measured = reading["observed_slope"]
            if measured is not None:
                assert abs(measured-reading["flat_calibration_prediction"]) < .0006
    for row in read("matched_detectors.json"):
        obs = {tuple(r["cuts"]):r["half_mi"] for r in row["mask_measurements"]}
        changes = []
        for name in ("inner_exterior","finite_shells"):
            r = row["detectors"][name]
            cuts = np.array(r["material_boundaries"],dtype=float)-.5
            gradient = mask_gradient(cuts,obs)
            np.testing.assert_allclose(gradient,r["flat_interface_slopes"])
            for profile,data in r["profiles"].items():
                value = gradient@data["velocities"]
                np.testing.assert_allclose(value,data["entropy_slope_nats"])
                if profile=="zero_area_zero_boundary_scalar":
                    changes.append(value)
        assert changes[0]<0<changes[1]
    print("Reconstructed all scalar and Wilson interface gradients, sextic response and aperture sign checks.")


if __name__=="__main__":
    main()
