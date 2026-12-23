"""Read-only checks of the shared-sector evidence and its reported normalizations."""
import ast
import json
from pathlib import Path
import re

import numpy as np
from scipy.integrate import simpson
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"


def read(name):
    return json.loads((RESULTS / (name + ".json")).read_text(encoding="utf-8"))


def check_links_and_sources():
    for path in (ROOT / "code").glob("*.py"):
        ast.parse(path.read_text(encoding="utf-8"))
    for page in ROOT.rglob("*.md"):
        for target in re.findall(r"\]\(([^)\s]+)\)", page.read_text(encoding="utf-8")):
            if "://" not in target and not (page.parent / target.split("#")[0]).exists():
                raise FileNotFoundError(f"{page.name}: {target}")
    for path in RESULTS.glob("*.json"):
        read(path.stem)


def check_geometry_and_field():
    geometry = read("affine_geometry")
    assert geometry["evolved_ball_max_initial_abs_x"] < geometry["affine_slab_half_width"]
    assert geometry["max_embedding_error"] < 1e-8
    for row in geometry["slices"]:
        expected = 2*row["slope"]/np.tanh(row["slope"]*row["proper_radius"])
        np.testing.assert_allclose(row["eigenvalue"], expected)
        assert row["max_relative_tensor_residual"] < 2e-12
    sea = read("evolved_sea")
    large = [r for r in sea["complete"] if r["box"] == [8., 8., 8.]]
    assert len(large) >= 2
    assert all(r["fibers"] == 256 and r["covariance_relative_fro"] < 1.1e-6 for r in large)
    flat_ref = read("affine_modular_ball")
    assert len(flat_ref["runs"]) == 4
    last = flat_ref["runs"][-1]
    assert last["period"] == 48
    assert 0.83 < last["delta_relative_error"] < 0.85
    assert all(0.04 < err < 0.05 for err in last["curved"]["projected_relative_errors"])
    shell = read("affine_shell_average")["runs"][-1]
    assert shell["grid"] == 48 and shell["membership_intervals"] == 36
    assert 0.27 < shell["window"]["relative_error"] < 0.30
    with np.load(RESULTS / "affine_shell_matrices.npz", allow_pickle=False) as matrices:
        for run in read("affine_shell_average")["runs"]:
            prefix = f"P{run['grid']}_"
            def even(label):
                return ((matrices[prefix+label+"plus"] + matrices[prefix+label+"minus"])/2
                        - matrices[prefix+label+"zero"])
            measured, predicted = even(""), even("geom_")
            error = np.linalg.norm(measured-predicted)/np.linalg.norm(measured)
            np.testing.assert_allclose(error, run["even_window"]["relative_error"], atol=1e-13)


def check_independent_kinematics():
    packet = read("affine_packet")
    for row in packet["geometry"]:
        expected = -6*(packet["gradient"]*np.sin(row["time"]))**2
        np.testing.assert_allclose(row["curvature_from_rods"], expected, atol=3.1e-6)
    native = packet["runs"][-1]
    assert native["wilson"] == 0.5 and native["max_norm_error"] < 1e-8
    for flight in native["flights"].values():
        assert abs(flight["measured"]-flight["rod_ray"]) < abs(flight["measured"]-flight["unit_rods_ray"])
        np.testing.assert_allclose(simpson(flight["velocity"], x=native["time"]), flight["measured"], atol=1e-7)
    pde = packet["continuum_dirac_grid_checks"][-1]
    assert abs(pde["ramsey_rate"]/pde["rod_rate"]-1) < .003
    event = read("modular_event")
    inertial_time = event["proper_radius_at_initial_slice"]*np.tanh(np.pi*event["modular_parameter"])
    np.testing.assert_allclose(event["minkowski_target_TX"], [inertial_time, 0])
    last = event["runs"][-1]
    observed = np.subtract(last["observed_affine_tx"], last["observed_flat_tx"])
    np.testing.assert_allclose(observed, last["differential_tx"], atol=1e-13)
    np.testing.assert_allclose(observed, event["predicted_differential_tx"], rtol=.003)
    controller = read("controller")["clock"]["mixture"]
    assert controller["initial_snapshot_rms_J"] > controller["initial_snapshot_mean_J"]
    assert controller["carrier_purity"] < .999
    for case in read("autonomous_rotor")["cases"]:
        assert case["joint_norm_error_max"] <= case["duhamel_norm_bound"] + 1e-12
    assert read("propagation")["four_component_current_max_error"] < 1e-8


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        check_links_and_sources()
        check_geometry_and_field()
        check_independent_kinematics()
    print("Verified linked files, geometric lapse, affine sea, modular comparisons, native flights, clocks and event shifts.")
