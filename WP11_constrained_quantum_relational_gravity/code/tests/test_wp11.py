"""WP11 regression tests for the pre-audit scripts (complementing test_common_measure_audit.py).

Heavy runs are checked from saved JSON; cheap pieces are recomputed.  Scope follows WP11_SIGN_AUDIT.md:
- the pft_constraints lattice tests only the fixed-metric matter normal-normal energy-density bracket;
- covariant_regulator is the positive spectral-ENERGY prescription only (its induced sign is prescription-specific).
"""
import json
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
R = lambda n: json.loads((ROOT / "results" / f"{n}.json").read_text(encoding="utf-8"))


# ---------------------------------------------------------------- wp10_corrections
def test_hellmann_feynman_gradient_fresh():
    import wp10_corrections as w
    n = 1 + 0.05 * np.random.default_rng(1).normal(size=32)
    _, g = w.E0_and_grad(n)
    h = 1e-6; e = np.zeros(32); e[5] = h
    fd = (w.E0_and_grad(n + e)[0] - w.E0_and_grad(n - e)[0]) / (2 * h)
    assert abs(g[5] - fd) < 1e-7


def test_weak_source_linearity_and_contact_profile():
    ws = R("wp10_corrections")["weak_source"]
    rows = {r["E_s"]: r for r in ws["rows"]}
    assert ws["vacuum_tadpole_per_site"] > 0.5                    # explicit tadpole tuning is required
    assert rows[1e-4]["nonlinearity"] < 1e-4 and rows[1e-3]["nonlinearity"] < 1e-2
    assert rows[1e-2]["nonlinearity"] < 0.05
    for Es in (1e-4, 1e-3, 1e-2):
        assert rows[Es]["converged"] and rows[Es]["tail_weight_beyond_3"] < 0.01
        assert rows[Es]["max_abs_dn"] < 0.1                       # weak, controlled regime
    assert ws["hessian_eig_range"][1] < 1e-8                      # Hess E0 <= 0 (lapse concavity)


def test_gaussian_influence_tracks_commutator_kernel():
    for r in R("wp10_corrections")["gaussian_influence"]["rows"]:
        assert abs(r["t_peak_D1"] - r["t_peak_kernel_envelope"]) <= 0.5 + 1e-9
        assert r["corr_D1_envelope"] > 0.9


# ---------------------------------------------------------------- protected_algebras (fresh)
def test_protected_algebras_fresh():
    import protected_algebras as pa
    out = pa.run()
    a3, a4 = out["n=3"], out["n=4"]
    assert (a3["dim_fixed_algebra"], a3["dim_centre"]) == (5, 2)          # C + M2
    assert (a4["dim_fixed_algebra"], a4["dim_centre"]) == (14, 3)         # C + M3 + M2
    assert a3["dirac_physical_dim"] == 0 and a4["dirac_physical_dim"] == 2
    for a in (a3, a4):
        assert a["semigroup_limit_vs_haar_twirl"] < 1e-12
        assert a["haar_twirl_vs_kernel_projector"] < 1e-12
        assert a["group_average_is_singlet_projector"] < 1e-12
        assert a["Jz_outcome_TV_distance_between_gauge_related_states"] > 0.1
        assert a["commutant_observable_expectation_difference"] < 1e-12
    assert a4["physical_algebra_dim"] == 4 and a4["physical_dynamics_nontrivial"]
    assert a4["code_condition_PUgP_minus_P"] < 1e-12
    assert a4["dim_commutant_H_and_J"] < a4["dim_fixed_algebra"] < a4["dim_commutant_H"]
    assert out["sector_identity"]["max_err"] < 1e-12


# ---------------------------------------------------------------- pft_constraints (fixed-metric matter bracket)
def test_matter_bracket_structure_coefficient_converges():
    sf = R("pft_constraints")["structure_function"]
    errs = [r["rel_err_constraint_vs_hidden"] for r in sf]
    defects = [r["closure_residual"] for r in sf]
    assert [r["n"] for r in sf] == [64, 128, 256]
    assert errs[-1] < 1e-4
    for e1, e2 in zip(errs, errs[1:]):
        assert 3.0 < e1 / e2 < 5.0                                # O(a^2) structure coefficient
    for d1, d2 in zip(defects, defects[1:]):
        assert 1.7 < d1 / d2 < 2.3                                # O(a) closure defect


def test_matter_bracket_fresh_small():
    import pft_constraints as p
    r = p.structure_function(n=64)
    assert r["rel_err_constraint_vs_hidden"] < 2e-3 and abs(r["closure_residual"] - 0.2366) < 1e-3


def test_spectral_metric_and_central_charges():
    d = R("pft_constraints")
    assert d["spectral_metric"]["h_spectral_rel_err_median"] < 0.02
    assert abs(d["entropy"]["c_entropy"] - 0.99) < 0.02
    assert abs(d["casimir"]["c_casimir"] - 1.0) < 1e-6
    assert d["schwinger"]["verdict"].startswith("INCONCLUSIVE")   # lattice anomaly not claimed


def test_one_dimensional_ward_identity():
    w = R("pft_constraints")["ward_1d"]
    assert abs(w["a2_covariant"]) < 0.02 * abs(w["a2_hard"])
    assert w["e2_cov_spread_over_k"] < 0.02 * w["e2_hard_spread_over_k"]


def test_two_species_excess_is_resolution_independent():
    ts = R("pft_constraints")["two_species"]
    exc = [np.sqrt(ts[n]["mismatched"]["closure_residual_single_structure_function"] ** 2
                   - ts[n]["equal"]["closure_residual_single_structure_function"] ** 2) for n in ("64", "128")]
    assert all(abs(e - 0.1) < 0.02 for e in exc) and abs(exc[0] - exc[1]) < 0.01


# ---------------------------------------------------------------- covariant_regulator (spectral-ENERGY prescription only)
def test_hard_lattice_noncovariant_ratio():
    hard = [r for r in R("covariant_regulator")["summary"]["hard_lattice"] if r["xi"] == 0.0][0]
    assert abs(hard["ratio_TT_over_conf"] - 0.0104) < 0.001


def test_spectral_energy_prescription_restores_static_ratio():
    """Spectral-energy prescription at xi = 0: TT/conformal ~ -1/4 (covariant static ratio).  Its NEGATIVE induced
    curvature coefficient is specific to this prescription; proper time gives the opposite sign (audit)."""
    ref = R("covariant_regulator_refined")
    for reg in ("gauss_L0.4", "gauss_L0.6", "power3_L0.6"):
        c = ref["conformal_xi=0.0000"][reg]["a2"]; t = ref["TT_xi=0.0000"][reg]["a2"]
        assert abs(t / c + 0.25) < 0.02
        assert c > 0 and t < 0                                    # spectral-energy sign (prescription-specific)
    same = R("same_operator_comparison")["rows"]
    for sector in ("conformal", "TT"):
        f = [r for r in same if r["sector"] == sector and r["xi"] == 0.0 and r["Lambda"] == 0.4 and r["prescription"] == "F"][0]
        p = [r for r in same if r["sector"] == sector and r["xi"] == 0.0 and r["Lambda"] == 0.4 and r["prescription"] != "F"][0]
        assert np.sign(f["a2"]) == -np.sign(p["a2"])              # opposite signs on identical eigenvalues
