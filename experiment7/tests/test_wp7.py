"""WP7 regression tests: fresh recomputation of finite identities plus checks of saved results."""
import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from common7 import *                     # noqa: E402,F401
import influence as inf                   # noqa: E402
import output_windows as ow               # noqa: E402
import obstruction as ob                  # noqa: E402
import dirac as dr                        # noqa: E402
import universality as un                 # noqa: E402
import interface_selection as isel        # noqa: E402


def load(name):
    return json.loads((ROOT / "results" / f"{name}.json").read_text(encoding="utf-8"))


# ---------- influence ----------
def test_chi_formula_matches_commutators():
    rng = np.random.default_rng(1)
    u = haar(8, rng)
    c = inf.chi_matrix(u, 3)
    for j in range(3):
        for i in range(3):
            if i != j:
                assert abs(c[j, i] - inf.commutator_chi(u, 3, j, i)) < 1e-12


def test_chi_faithful_on_local_and_product_unitaries():
    rng = np.random.default_rng(2)
    u = kron(haar(2, rng), haar(2, rng), haar(2, rng))
    assert inf.chi_matrix(u, 3).max() < 1e-12


def test_cnot_mixed_background_error():
    rng = np.random.default_rng(3)
    c = inf.cnot()
    chi = inf.chi_matrix(c, 2)
    assert abs(chi[1, 0] - 2 / 3) < 1e-12 and abs(chi[0, 1] - 2 / 3) < 1e-12
    assert inf.mixed_background_signal(c, 2, 1, 0, rng, trials=50) < 1e-12
    assert inf.product_background_signal(c, 2, 1, 0, rng, trials=50) > 0.3


def test_no_signalling_iff_commutation():
    # U = SWAP(0,1) (x) I: output 2 receives nothing from inputs 0,1
    sw = np.eye(4)[[0, 2, 1, 3]].astype(complex)
    u = np.kron(sw, I2)
    chi = inf.chi_matrix(u, 3)
    assert chi[2, 0] < 1e-12 and chi[2, 1] < 1e-12 and chi[1, 0] > 0.5 and chi[0, 1] > 0.5


# ---------- output windows ----------
def test_output_window_results():
    r = load("output_windows")
    assert r["lattice"]["intersection_12_23"] == r["lattice"]["expected_intersection_dim"] == 4
    assert r["lattice"]["join_12_23_generated_dim"] == 64
    assert r["lattice"]["disjoint_commutator"] < 1e-12
    assert r["history_consistency_max_error"] < 1e-12
    expected = [0.351308, 0.452789, 0.505799]
    for row, e in zip(r["preserving_expectation_test"], expected):
        assert abs(row["product_state_trace_norm"] - e) < 2e-6
    assert r["amplitudes"]["max_error"] < 1e-12
    errs = [x["error"] for x in r["amplitudes"]["scaling_limit"]]
    assert all(abs(errs[k] / errs[k + 1] - 2) < 0.02 for k in range(3))
    ch = r["channel_operator_system"]
    assert ch["operator_system_dim"] == 4 and ch["generated_algebra_dim"] == 16 and not ch["is_algebra"]
    assert ch["dilation_independence_projector_error"] < 1e-10


def test_window_history_fresh():
    w3 = ow.collision(0.3, 2)
    w4 = ow.collision(0.3, 3)
    a = ow.window_ops(w3, 3, (1,))
    b = ow.window_ops(w4, 4, (1,))
    assert max(op_norm(np.kron(x, I2) - y) for x, y in zip(a, b)) < 1e-12


def test_expectation_classification_forces_product():
    rng = np.random.default_rng(4)
    w = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
    rho = w @ w.conj().T; rho /= np.trace(rho).real
    taus = [ptrace(rho, [2, 2], [1]), I2 / 2]
    errs = [ob.dual_norm_error(rho, t) for t in taus]
    assert min(errs) > 1e-3          # correlated faithful state: no preserving expectation


# ---------- obstruction ----------
def test_obstruction_family_exact():
    r = load("obstruction")
    for row in r["diagnostic_family"]:
        assert abs(row["epsilon"] - row["epsilon_exact"]) < 1e-10
        assert abs(row["distance"] - row["distance_exact"]) < 1e-8
        assert abs(row["gap_over_all_tau"] - row["epsilon_exact"]) < 1e-6
        assert row["cyclic_rank"] == 4
    assert r["cross_term_random_tests"]["max_ratio_lhs_over_bound"] <= 1 + 1e-12
    rb = r["resource_bounds"]
    assert [round(x["min_norm"], 6) for x in rb[:3]] == [9.0, 30.0, 90.0]
    assert abs(rb[0]["p_bound_conservative"] - 0.0149383) < 1e-6


def test_fq_counterexample():
    for row in load("obstruction")["Fq_counterexample"]:
        q = row["q"]
        assert abs(row["inner"] - (1 - q)) < 1e-12
        assert abs(row["bimodule_defect"] - (1 - q)) < 1e-12
        assert abs(row["projection_defect"] - q * (1 - q)) < 1e-12


# ---------- Dirac ----------
def test_dirac_band_bound_and_reproduction():
    r = load("dirac")
    ref = {0.2: 0.119145, 0.1: 0.0589709, 0.05: 0.0294108, 0.025: 0.0146961}
    for row in r["continuum"]:
        assert row["evolution_error"] <= row["bound"]
        assert abs(row["evolution_error"] - ref[row["a"]]) < 2e-6
        assert row["exact_dispersion_residual"] < 1e-12
    assert r["causal_support"]["outside_probability"] < 1e-14
    assert set(r["port_reconstruction"]["degree"]) == {2}
    assert abs(r["unequal_velocity"]["continuum_limit"] - 3.455924) < 1e-5


def test_dirac_fresh_trotter_bound():
    for a in (0.1, 0.03):
        for k in (-2.0, 0.7, 2.0):
            u = dr.walk_symbol(k, a)
            exact = expm(-1j * a * (0.7 * X + k * Z))
            assert op_norm(u - exact) <= a * a * abs(0.7 * k) + 1e-15


# ---------- universality ----------
def test_gaussian_two_species_exact():
    u = un.gaussian_mode_velocities(1.0, 1.0, 0.3)
    assert abs(u[0] ** 2 - 0.7) < 1e-12 and abs(u[1] ** 2 - 1.3) < 1e-12
    assert abs(un.gaussian_mode_velocities(1.0, 1.0, 0.0)[1] - 1.0) < 1e-12


def test_one_loop_coefficients():
    assert abs(un.a_coef(1.0) - 1 / (16 * np.pi ** 2)) < 1e-14
    assert abs(un.b_coef(1.0) - 1 / (16 * np.pi ** 2)) < 1e-14
    for r in (0.3, 0.9, 1.7, 3.0):
        assert abs(un.a_coef(r) - un.a_closed(r)) < 1e-14
        assert abs(un.b_coef(r) - un.b_closed(r)) < 1e-14
    res = load("universality")
    assert abs(res["model_B_linearisation"]["d_bminusa_dr_at_1_numeric"] - 1 / (24 * np.pi ** 2)) < 1e-9


def test_flow_attracts_but_slowly():
    traj = load("universality")["model_B_flow"]["trajectory"]
    for g0 in (0.5, 2.0):
        d = [t["delta"] for t in traj if t["g0_squared"] == g0]
        assert all(d[k + 1] < d[k] for k in range(len(d) - 1))
        assert d[-1] > 0.2 * d[0]      # far from universality after L = 200


# ---------- interface selection ----------
def test_gradient_matches_finite_difference():
    rng = np.random.default_rng(5)
    fam = [isel.brickwork(rng)]
    v = haar(isel.D, rng)
    f, K = isel.score_and_grad(v, fam)
    A = rng.normal(size=(16, 16)) + 1j * rng.normal(size=(16, 16)); A = (A + A.conj().T) / 2
    e = 1e-6
    fp, _ = isel.score_and_grad(expm(1j * e * A) @ v, fam)
    fm, _ = isel.score_and_grad(expm(-1j * e * A) @ v, fam)
    assert abs((fp - fm) / (2 * e) + np.trace(A @ K).real) < 1e-5


def test_commutant_gauge_is_invisible_to_single_dynamics():
    r = load("interface_selection")["gauge_commutant_of_U1"]
    assert r["commutator_norm_W_U1"] < 1e-10
    assert r["chi_matrix_difference_U1"] < 1e-10
    assert r["heldout_dynamics_U5"]["total_chi"] > r["U1"]["total_chi"] + 2


def test_selection_outcomes():
    r = load("interface_selection")
    true = r["true_interfaces"]
    # single dynamics: selector finds non-physical minima below the physical score, held-out fails
    m1 = r["family_m1"]
    assert m1["best_random_score"] < m1["true_score"]
    assert all(x["heldout"]["heldout_dynamics_U5"]["total_chi"] > true["heldout_dynamics_U5"]["total_chi"] + 1
               for x in m1["random_starts"])
    # nonlocal controls are made to look comparably sparse: non-discriminating
    assert r["control_m1_haar"]["best_random_score"] < m1["true_score"]
    # richer families: physical interfaces beat every minimum found from random starts
    for m in (3, 4):
        assert r[f"family_m{m}"]["physical_interfaces_beat_all_found_minima"]
        nt = r[f"family_m{m}"]["near_truth_start"]
        assert nt["heldout"]["heldout_dynamics_U5"]["total_chi"] < true["heldout_dynamics_U5"]["total_chi"] + 0.5
