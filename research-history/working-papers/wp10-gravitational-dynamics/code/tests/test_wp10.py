"""WP10 regression tests (fast checks recomputed; heavy runs checked from saved results)."""
import json
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import tomography2d as tg      # noqa: E402
import modular as md           # noqa: E402
import induced_action as ia    # noqa: E402

R = lambda n: json.loads((ROOT / "results" / f"{n}.json").read_text(encoding="utf-8"))


def test_inverse_eikonal_exact_and_finsler_flags():
    fc = tg.finsler_control()
    assert fc["p=2"]["eikonal_residual_median"] < 1e-3
    assert fc["p=4"]["eikonal_residual_median"] > 0.05            # non-quadratic speed function flagged
    assert fc["p=1"]["min_singular_value_median"] < 1e-8          # support arrival: non-unique quadratic fit


def test_gauss_bonnet_on_exact_metrics():
    xs = np.arange(-0.6, 0.6 + 1e-9, 0.015)
    X, Y = np.meshgrid(xs, xs, indexing="ij")
    for name in ("flat", "sphere", "cone"):
        sig = tg.METRICS[name]["sigma"]; g = np.exp(2 * sig(X, Y))
        gb = tg.gauss_bonnet_disc(g, 0 * g, g, xs, 0.3)
        assert abs(gb - tg.true_total_K(sig, 0.3)) < 0.03


def test_tomography_saved():
    r = R("tomography2d")
    for name in ("flat", "sphere", "hyperbolic", "cone", "bump", "anisotropic"):
        assert r[name]["metric_rel_err_after_scale_median"] < 0.02
        assert r[name]["offset_invariance"] < 1e-9
        assert r[name]["positive_definite_fraction"] == 1.0
    assert abs(r["hyperbolic"]["K_brioschi_mean"]["6"] + 1) < 0.03
    for name in ("sphere", "hyperbolic"):
        for rho, d in r[name]["gauss_bonnet"].items():
            assert abs(d["tomography"] - d["true"]) < 0.08 * abs(d["true"]) + 0.02
    a = r["anisotropic"]["anisotropic_G"]
    assert abs(a["G_ratio"] - 1.6) < 0.03
    for name in ("sphere", "hyperbolic", "bump"):
        rg = r[name]["regge"]
        assert abs(rg["sum_deficit_operational"] - rg["sum_deficit_exact_lengths"]) < 0.1 * abs(rg["sum_deficit_exact_lengths"]) + 0.03


def test_s3_wall_obstruction():
    r = R("s3_walls")
    last = r["rows"][-1]
    assert abs(last["kappa"] - 2.0) < 0.02
    ratios = [row["walls_functional"] / row["regge_over_2pi"] for row in r["rows"]]
    assert all(b > a for a, b in zip(ratios, ratios[1:]))          # monotone approach to 4/3
    assert 1.25 < ratios[-1] < 4 / 3
    assert all(row["regge_over_2pi"] < 3 * np.pi and row["walls_functional"] < 4 * np.pi for row in r["rows"])


def test_regge3d_interior_deficits():
    r = R("regge3d")
    for row in r["rows"]:
        op, ex = row["operational"]["interior_l_eps"], row["exact"]["interior_l_eps"]
        assert op > 0 and abs(op - ex) < 0.2 * ex


def test_petz_relative_modular_identity_and_nonuniqueness():
    out = md.petz_modular(np.random.default_rng(5))
    assert out["max_abs_dev"] < 1e-8          # brute-force eig of a non-normal Kronecker operator
    nu = out["nonuniqueness"]
    assert nu["measure_A"] == nu["measure_B"] and nu["Delta_spectrum_A"] != nu["Delta_spectrum_B"]
    assert np.allclose(nu["Q_A"], nu["Q_B"])


def test_bw_saved():
    r = R("modular")
    c = {x["case"]: x for x in r["bw"]}
    hom, mat, mis = c["homogeneous_v1.5"], c["matched_inhomogeneous_mJ=1"], c["mismatched_inhomogeneous_m=1"]
    assert hom["beta_rel_dev_median"] < 0.02 and hom["beta_rel_dev_max"] < 0.05
    near = slice(0, 7)                                            # homogeneous slow zone next to the cut
    assert max(mat["rel_dev_profile"][near]) < 0.015              # matched: BW in operational coordinate
    assert min(mis["rel_dev_profile"][0:3]) > 2 * max(mat["rel_dev_profile"][0:3])   # mismatch seen near cut
    for x in r["bw"]:
        assert x["n_modes_at_precision_floor"] == 0
    # locality of the modular Hamiltonian degrades beyond the inhomogeneity
    assert mat["K_pi_offdiag_weight"] > 2 * hom["K_pi_offdiag_weight"]
    sm = r["bw_smooth"][0]                                        # smooth gradient restores BW and locality
    assert sm["beta_rel_dev_max"] < 0.03 and sm["K_pi_offdiag_weight"] < 0.03
    rev = {x["case"]: x for x in r["bw_reversed"]}                # cut on the fast side: deviation persists
    assert rev["reversed_matched_mJ=1"]["beta_rel_dev_exact_optical_max"] > 0.08


def test_induced_action_small_lattice():
    lap = ia.e2_curve("lapse", L=12, Nz=24, js=(0, 1, 2, 3))
    assert abs(lap["curve"][0]["e2"]) < 1e-9                    # E0 linear under uniform lapse rescaling
    assert all(o["e2"] <= 1e-9 for o in lap["curve"])           # concavity: H linear in n
    bo = ia.bo_kinetic(L=24)
    assert min(bo["eigenvalues"]) > 0 and bo["lambda_eff"] < 1 / 3


def test_induced_action_saved():
    r = R("induced_action")
    ct = r["covariance_test"]
    assert ct["ratio_TT_over_conformal"] > 0                     # covariance would require -1/4
    assert r["sectors"]["conformal"]["a2"] > 0 and r["sectors"]["TT"]["a2"] > 0
    assert r["bo_kinetic"]["lambda_eff"] < 1 / 3
    g = r["newton_constants"]
    assert g["G_conformal"] < 0 < g["G_TT"] and g["G_entropy"] > 0


def test_dynamics_saved():
    r = R("dynamics")
    assert r["bo_backreaction"]["hessian_eigs_max"] < 1e-6
    for k, v in r["bo_backreaction"]["profiles"].items():
        assert v["stable"] and v["tail_weight_beyond_3"] < 0.02
    wf = r["weak_field"]["conformal"]["tuned_U2=-a0"]
    assert abs(wf["ratio"] - 1) < 0.15
    assert r["weak_field"]["conformal"]["untuned_U2=0"]["yukawa_range"] < 1
    ro = r["route_I_II"]
    assert abs(abs(ro["shift_reconstructed"]) - ro["hidden_shift"]) < 0.03
    assert abs(ro["lapse_times_speed_reconstructed"] - ro["hidden_speed"]) < 0.03
