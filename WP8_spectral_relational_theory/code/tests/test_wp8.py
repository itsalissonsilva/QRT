"""Regression tests for the WP8 spectral-influence package (fresh recomputation + saved data)."""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from spectral_core import *                  # noqa: E402,F401
import spectral_influence as si               # noqa: E402
import control_algebra as ca                  # noqa: E402
import propagation_geometry as pg             # noqa: E402

R = lambda n: json.loads((ROOT / "results" / f"{n}.json").read_text(encoding="utf-8"))


def test_choi_convention_matches_pure_choi_vector():
    rng = np.random.default_rng(1)
    w = haar(8, rng); P = Process.unitary(w, [2, 2, 2])
    psi = choi_vector(w, [2, 2, 2]); rho = np.outer(psi, psi.conj())
    for j in range(3):
        assert np.abs(choi_port(P, j) - ptrace(rho, [2] * 6, [0, 1, 2, 3 + j])).max() < 1e-14


def test_bridge_identity_fresh_general_channel_and_dims():
    rng = np.random.default_rng(2)
    for dims in ([2, 2], [3, 2], [2, 3]):
        d = int(np.prod(dims))
        P = Process(si.random_channel(d, d, 2, rng), dims, dims)
        for i in range(2):
            for j in range(2):
                J = choi_port(P, j); Jp = choi_port_erased(P, i, j)
                s0 = np.eye(J.shape[0]) / J.shape[0]
                assert abs(g_metric(J - Jp, s0) - chi_gen(P, i, j)) < 1e-12
                # support: J' >= J / d_i^2
                assert np.linalg.eigvalsh(Jp - J / dims[i] ** 2).min() > -1e-12


def test_three_chi_for_qubits():
    rng = np.random.default_rng(3)
    P = Process.unitary(haar(8, rng), [2, 2, 2])
    assert abs(chi_gen(P, 0, 2) - 3 * chi_qubit_commutator(P, 0, 2)) < 1e-12


def test_no_influence_equivalences():
    # U = SWAP(0,1) (x) u on qubit 2: no influence from 0 or 1 into output 2
    rng = np.random.default_rng(4)
    sw = np.eye(4, dtype=complex)[[0, 2, 1, 3]]
    P = Process.unitary(np.kron(sw, haar(2, rng)), [2, 2, 2])
    for i in (0, 1):
        assert chi_gen(P, i, 2) < 1e-13
        assert spectral_influence(P, i, 2, 2.0) < 1e-10
        m = P.heis_port(X, 2)
        assert np.abs(m - cond_exp(m, i, [2, 2, 2])).max() < 1e-13
    assert spectral_influence(P, 0, 1, 1.0) > 1.0


def test_noisy_bridge_exact_and_bounds():
    r = R("spectral_influence")["noisy_bridge"]
    for row in r["rows"]:
        assert abs(row["ratio"] - row["exact_metric"]) < 1e-9
        assert row["lower"] <= row["ratio"] + 1e-12
        if row["upper"] is not None:
            assert row["ratio"] <= row["upper"] + 1e-12
    small = [row for row in r["rows"] if row["eps"] == 0.01][0]
    for a in (0.5, 1.0, 2.0):
        assert abs(small[f"D_alpha_{a}_over_eps2"] / (a / 2 * r["chi_gen"]) - 1) < 0.02


def test_additivity_and_data_processing():
    r = R("spectral_influence")
    for a, v in r["parallel_additivity"].items():
        assert abs(v["composite"] - v["sum"]) < 1e-6
    for a, v in r["data_processing"].items():
        assert v["postprocessed"] <= v["original"] + 1e-10
        assert v["unital_preprocessed"] <= v["original"] + 1e-10


def test_quantum_certificate():
    q = R("spectral_influence")["quantum_certificate"]
    assert abs(q["identity_Dmax_bits"] - 2) < 1e-9 and abs(q["dephase_copy_Dmax_bits"] - 1) < 1e-9
    assert q["eb_max_Dmax_bits"] <= 1 + 1e-9 and q["eb_max_chi"] <= 1 / 3 + 1e-9
    ad = {row["eta"]: row for row in q["amplitude_damping"]}
    assert ad[0.05]["Dmax_bits"] > 1 and ad[0.05]["chi"] < 1 / 3     # certificate beyond chi


def test_preparation_identity_and_bounds():
    p = R("spectral_influence")["preparation_identity"]
    assert p["max_error"] < 1e-10 and p["bounds_hold"]
    for b in R("spectral_influence")["bipartite"]:
        assert abs(b["chi_A_to_B"] - b["formula"]) < 1e-10 and abs(b["chi_B_to_A"] - b["formula"]) < 1e-10
    assert R("spectral_influence")["bottleneck"]["holds"]


def test_control_algebra_selection():
    c = R("control_algebra")
    assert c["hidden_local_qubits"]["factor_dims"] == [2, 2, 2]
    assert c["hidden_local_qubits"]["max_projector_distance_to_truth"] < 1e-10
    assert sorted(c["hidden_qutrit_qubit"]["factor_dims"]) == [2, 3]
    assert sorted(c["with_entangling_generator"]["factor_dims"]) == [2, 4]
    assert not c["collective_controls"]["irreducible"] and c["collective_controls"]["commutant_dim"] == 5
    assert c["random_controls"]["factor_dims"] == [8]
    lk = c["leakage"]
    assert lk["true_interface"] < 1e-12 and lk["coarse_grained_true"] < 1e-12 and lk["random_interface"] > 1


def test_lie_closure_small_fresh():
    rng = np.random.default_rng(5)
    G = haar(4, rng)
    ctr = [G @ embed(p, k, [2, 2]) @ G.conj().T for k in range(2) for p in (X, Z)]
    sel = ca.select_interface(ctr, rng)
    assert sel["lie_dim"] == 6 and sorted(sel["factor_dims"]) == [2, 2] and sel["irreducible"]


def test_propagation_geometry():
    g = R("propagation_geometry")
    assert g["chain"]["lightcone_violations"] == 0 and 0.9 < g["chain"]["growth_dimension"] < 1.2
    assert 1.6 < g["grid"]["growth_dimension"] < 2.2
    assert g["all_to_all"]["exponential_rate_per_step"] > 0.6
    assert g["grid_square_test"]["gram_min_eigenvalue"] > -1e-9
    for row in g["dirac_qca"]:
        if row["shift"] == 1 or row["t"] == 1:
            assert row["support_radius"] == min(row["shift"] * row["t"], 2)
    for f in g["dirac_walk_front"]:
        assert abs(f["support_radius"] - f["t"]) < 1e-9


def test_clifford_chi_matches_dense_for_cnot():
    # chi from binary support rule versus dense computation for a CNOT on 2 qubits
    n = 2
    P = np.zeros((2, 4), dtype=np.uint8); P[0, 0] = 1; P[1, 2] = 1
    pg.apply_gate(P, pg._elementary("CX", 0, 1), 0, 1, n)
    sx, sz = pg.support(P[0], n), pg.support(P[1], n); sy = pg.support(P[0] ^ P[1], n)
    chi_rule = (sx.astype(int) + sy + sz)[1] / 3
    cn = np.eye(4, dtype=complex)[[0, 1, 3, 2]]
    assert abs(chi_rule - chi_qubit_commutator(Process.unitary(cn, [2, 2]), 0, 1)) < 1e-12


def test_crofton():
    c = R("crofton")["rows"]
    for k, v in c.items():
        assert v["mean_width_price"] <= v["steiner"] + 1e-3 <= v["mst"] + 2e-3
    assert abs(c["collinear_3"]["mean_width_price"] - c["collinear_3"]["steiner"]) < 1e-6
    assert c["equilateral_triangle"]["steiner"] - c["equilateral_triangle"]["mean_width_price"] > 0.2
