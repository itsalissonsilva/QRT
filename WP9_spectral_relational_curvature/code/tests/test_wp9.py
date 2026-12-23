"""WP9 regression tests."""
import json
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from common9 import *          # noqa: E402,F401
import petz_jv as pj           # noqa: E402
import multipartite as mp      # noqa: E402
import regge_sections as rs    # noqa: E402

R = lambda n: json.loads((ROOT / "results" / f"{n}.json").read_text(encoding="utf-8"))


def test_petz_jv_identity_fresh():
    rng = np.random.default_rng(11)
    for dims, I, J in (([2, 2], [0], [1]), ([2, 2, 2], [0, 2], [1]), ([3, 2], [1], [0])):
        c = pj.check_unitary(haar(int(np.prod(dims)), rng), dims, I, J, [0.0, 0.5, 1.5, 2.0])
        assert max(r["rel_err"] for r in c["rows"]) < 1e-10
        assert abs(c["D2_formula"] - c["D2_numeric"]) < 1e-10
        assert abs(c["chi_gen"] - c["chi_from_D0"]) < 1e-10
        assert c["flat_J_error"] < 1e-12


def test_petz_saved_results():
    r = R("petz_jv")
    assert r["max_rel_err"] < 1e-10 and r["petz_ge_sandwiched"]
    assert r["petz_multiplicative_err"] < 1e-10 and r["petz_block_additive_err"] < 1e-12
    assert r["petz_first_argument_violation"] is not None
    v = r["petz_first_argument_violation"]
    assert v["Q_rho_prime"] > v["Q_rho"] and v["sandwiched_rho_prime"] <= v["sandwiched_rho"] + 1e-12
    assert all(g > -1e-9 for g in r["monotone_in_input_set_min_gap"].values())
    d = {row["eps"]: row for row in r["strassen_discontinuity"]}
    assert abs(d[0.001]["D2"] - np.log(2)) < 1e-9 and d[0.001]["D1"] < 1e-4


def test_multipartite():
    r = R("multipartite")
    cs = r["classical_sharing"]
    assert cs["x_to_A"] < 1e-12 and cs["x_to_B"] < 1e-12 and abs(cs["x_to_AB"] - np.log(2)) < 1e-9
    assert abs(cs["composite_x_to_C"] - np.log(2)) < 1e-9
    assert r["unitary_chain_necessary"]
    q = r["qutrit_secret_sharing"]
    assert max(q["single_share"]) < 1e-10 and min(q["pair_shares"]) > np.log(9) - 1e-9
    g = r["ghz_repetition"]
    assert abs(g["single_Dmax"] - np.log(2)) < 1e-9 and abs(g["all_Dmax"] - np.log(4)) < 1e-9
    w = r["support_weights"]
    assert w["decomposition_max_err"] < 1e-10 and w["moebius_max_err"] < 1e-10 and w["all_nonnegative"]


def test_support_weights_fresh():
    rng = np.random.default_rng(12)
    P = Process.unitary(haar(8, rng), [2, 2, 2])
    W = mp.support_weights(P, [0])
    assert abs(sum(W.values()) - 4.0) < 1e-10
    for I in ([1], [0, 2], [0, 1, 2]):
        assert abs(mp.chi_gen_group(P, I, [0]) - sum(v for S, v in W.items() if set(S) & set(I))) < 1e-10


def test_cut_geometry():
    r = R("cuts_geometry")
    u = r["underdetermination"]
    assert u["dA"] == u["dB"] == 1.0 and u["HA"] == 2.0 and u["HB"] == 1.5
    assert r["moebius_cut_recovery_max_err"] < 1e-10
    ds = r["direct_sum_obstruction"]
    assert ds["ranks_T"] == [2, 1] and ds["ranks_U"] == [1, 2] and ds["ranks_sum"] == [3, 3]
    assert abs(ds["F_T_plus_F_U"] - 2 * np.sqrt(2)) < 1e-12 and ds["F_of_sum"] == 3.0
    for name, rows in r["arrival_walls_euclidean"].items():
        last = rows[-1]
        assert abs(last["H_over_scale"] - last["W_true"]) / last["W_true"] < 0.01
        assert last["independent_prediction_rel_err"] < 0.01
    for name, v in r["crofton"].items():
        assert abs(v["W_hyperplane_mc"] - v["W_exact"]) / v["W_exact"] < 0.01
    assert all(x["H_increase_rel"] < 1e-12 for x in r["interior_freeness"])


def test_section_identity_fresh():
    rng = np.random.default_rng(13)
    for _ in range(50):
        tets = [tuple(sorted(rng.choice(7, 4, replace=False))) for _ in range(4)]
        S = rs.simplices_of(tets)
        C = set(rng.choice(7, 3, replace=False).tolist())
        verts = {v for t in tets for v in t}
        lhs = sum((-1) ** (len(s) - 2) for s in S if len(s) >= 2 and set(s) & C and set(s) - C)
        rhs = rs.euler(rs.full_sub(S, C & verts)) + rs.euler(rs.full_sub(S, verts - C)) - rs.euler(S)
        assert lhs == rhs


def test_regge_and_sections():
    r = R("regge_sections")
    assert r["section_identity_max_err"] == 0
    for key in ("flat_cube", "S3_boundary_4simplex", "edge_star_5", "edge_star_6", "nonmanifold"):
        v = r[key]
        assert abs(v["alternating"] - v["regge"]) < 1e-9
        cr = v["cut_realisation"]
        assert cr["feasible"] and abs(cr["section_integral"] - v["alternating"]) < 1e-8
    assert abs(r["flat_cube"]["alternating"] - 3.0) < 1e-12
    assert abs(r["flat_cube"]["hyperplane_section_integral"] - 3.0) < 0.05
    assert r["S3_boundary_4simplex"]["cut_realisation"]["section_chis_used"] == [2]
    c = r["codim2_sign_counterexample"]
    assert c["signs_A"] == c["signs_B"] and c["A_meets"] and not c["B_meets"]
    assert abs(r["V2_double_cut"]["ratio"] / r["V2_double_cut"]["exact_V2_ratio"] - 1) < 0.15


def test_regge_formula_fresh_tetrahedron():
    tet = [(0, 1, 2, 3)]
    L = rs.unit_lengths(tet)
    assert abs(rs.alternating(tet, L) - rs.regge_side(tet, L)) < 1e-12
    assert abs(rs.V1_simplex((0, 1, 2, 3), L) - 3 * np.arccos(-1 / 3) / np.pi) < 1e-12
