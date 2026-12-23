"""Independently check the saved observables and the claims that connect the experiments."""
import ast
import hashlib
import json
from pathlib import Path
import re

import numpy as np
from scipy.linalg import expm, solve
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parents[1]


def read_result(name):
    return json.loads((ROOT / "results" / (name + ".json")).read_text(encoding="utf-8"))


def check_archive_links():
    for script in (ROOT / "code").glob("*.py"):
        ast.parse(script.read_text(encoding="utf-8"))
    for document in ROOT.rglob("*.md"):
        for target in re.findall(r"\]\(([^)\s]+)\)", document.read_text(encoding="utf-8")):
            if "://" not in target and not (document.parent / target.split("#", 1)[0]).exists():
                raise FileNotFoundError(f"{document.name} references {target}")


def check_pulse():
    pulse = read_result("correlation_pulse")
    assert pulse["pair_nu"] >= 0.5 and pulse["pair_partial_transpose_min"] < 0.5
    assert pulse["direct_evolution_covariance_max_error"] < 1e-12
    assert pulse["zero_mean_control"]["max_abs_delta_R"] == 0
    one, crossing = pulse["snapshots"][2:4]
    np.testing.assert_allclose(crossing["time"], np.pi / 2)
    assert crossing["max_abs_delta_R"] == 0 and crossing["delta_S"] > 0.08
    assert one["minus"]["central_R"] < 0 < one["plus"]["central_R"]
    for box in pulse["box_controls"]:
        np.testing.assert_allclose([box["delta_S"], box["delta_R_at_kick"]],
                                   [one["delta_S"], one["delta_R_at_kick"]], atol=1e-12)

    max_error = 0.0
    lapse = read_result("pulse_lapse_test")["snapshots"]
    with np.load(ROOT / "results" / "pulse_fields.npz", allow_pickle=False) as data:
        sites = data["sites"]
        identity = np.eye(2 * len(sites))
        one_site = np.eye(len(sites))
        zero = np.zeros_like(one_site)
        iJ = 1j * np.block([[zero, one_site], [-one_site, zero]])
        for name, row in (("one", one), ("crossing", crossing)):
            fields = {}
            for sign in ("minus", "plus"):
                prefix = f"{name}_{sign}_"
                cov, gibbs = data[prefix + "covariance"], data[prefix + "gibbs"]
                # Invert the Gibbs matrix with a matrix exponential, independently
                # of the covariance diagonalization used to obtain it.
                propagator = expm(iJ @ gibbs)
                recovered = 0.5 * solve(propagator - identity, (propagator + identity) @ iJ)
                max_error = max(max_error, float(np.max(abs(cov - recovered))))
                entropy = 0.5 * np.trace(cov @ gibbs) + data[prefix + "log_Z"]
                np.testing.assert_allclose(entropy, row[sign]["S_osc"], atol=1e-10)
                sine = data[prefix + "sine_mean"]
                edge = 1 / (1 + (sine[0, 0, 0] + sine[1, 0, 0]) / 8)
                np.testing.assert_allclose(edge, row[sign]["central_edge_length"], atol=1e-13)
                fields[sign] = data[prefix + "regge_scalar"]
            np.testing.assert_allclose(np.max(abs(fields["plus"] - fields["minus"])),
                                       row["max_abs_delta_R"], atol=1e-13)
            change = data[name + "_plus_gibbs"] - data[name + "_minus_gibbs"]
            outside = change.copy()
            # Remove every term allowed by scalar weighting of the native energy.
            for i, first in enumerate(sites):
                outside[i + len(sites), i + len(sites)] = 0
                near = np.flatnonzero(np.abs(sites - first).sum(axis=1) <= 1)
                outside[i, near] = 0
            lower_bound = np.linalg.norm(outside) / np.linalg.norm(change)
            reported = lapse[name]["plus_minus_difference"]["fraction_of_norm"]
            np.testing.assert_allclose(lower_bound, reported["outside_native_scalar_support"], atol=1e-14)
        assert max_error < 1e-11
    return max_error


def check_bcc():
    ref = read_result("curved_baseline_check")
    curved = read_result("curved_state_variation")
    source = ROOT.parent / "../modular-theory/curved-modular-ball" / "results" / curved["archive"]
    assert hashlib.sha256(source.read_bytes()).hexdigest() == ref["archive_sha256"] == curved["archive_sha256"]
    assert ref["regenerated_rod_membership_and_order_equal"]
    assert ref["covariance_difference"]["max_abs"] < 1e-13
    assert all(entry["clipped_modes"] == 0 for entry in ref["regularization"].values())
    for row in curved["directions"].values():
        np.testing.assert_allclose(row["dS"], row["fixed_lapse_matter_energy"] + row["residual"], atol=2e-12)
        assert all(step["relative_entropy"] >= -1e-10 for step in row["steps"])
    for lattice in read_result("bcc_states"):
        assert lattice["covariance_fourier_check"] < 1e-12
        for row in lattice["directions"].values():
            np.testing.assert_allclose(row["first_law_entropy_derivative"],
                                       row["residual_energy_derivative"] + row["geometric_energy_derivative"],
                                       atol=2e-12)


def check_other_states():
    cases = read_result("controller_states")["cases"]
    invisible = cases["energy_matched_record_preserving"]
    derivative = invisible["derivatives"]
    assert abs(derivative["energy"]) < 1e-12 and derivative["full_record_L1"] == 0
    assert invisible["regions"]["R0"]["dS"] > 0.006
    rotated = cases["controller_y_rotation"]
    assert abs(rotated["regions"]["R0"]["dS"]) < 1e-10
    assert rotated["derivatives"]["log2_F01_normalized"] < 0
    for arrival in cases["stationary_inverse_temperature"]["derivatives"]["arrival"].values():
        assert 0.60 < arrival["measured_derivative"] / arrival["price_predicted_derivative"] < 0.66
    interval = [r for r in read_result("thermal_interval")["primary"] if r["n"] == 256]
    assert len(interval) == 2
    for row in interval:
        assert abs(row["entropy_change"] - row["entropy_change_cft"]) < 1e-4
        assert row["relative_modular_difference"] < 1e-3


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        check_archive_links()
        error = check_pulse()
        check_bcc()
        check_other_states()
    print(f"Verified source links and fixed-H comparisons. Pulse covariance recovery max error {error:.2e}.")
