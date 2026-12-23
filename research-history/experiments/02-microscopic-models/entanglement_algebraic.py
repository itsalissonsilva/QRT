"""Probe 5: regional entanglement, conditional mutual information and entanglement networks.

For N = 12 XXZ ground states (Delta = 0.5, weak fields) on geometry-free coupling ensembles:
  * S(A) for all 2047 bipartitions; nonnegative fit S(A) ~ sum_{i<j} w_ij [i,j separated]
    (the best graph-tensor / bit-thread network reproducing ALL regional entropies)
  * CMI screening strength m2(i,j) = min_{|B|=2} I(i:j|B)  (Markov / separation structure)
  * reconstruction quality vs hidden geometry, compared with pairwise MI and couplings.
The fitted network G_w is a graph tensor, whose [EG] prices are computable: sum w_ij |x_i-x_j|.
"""
import itertools
import json
import os
import sys

import numpy as np
from scipy.optimize import nnls
from scipy.stats import spearmanr

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "01-spectral-geometry"))
from sgeom import hamiltonians as hm  # noqa: E402
from sgeom import quantum as qm  # noqa: E402
from sgeom import network_price as npz  # noqa: E402
from sgeom import metrics as mt  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
N = 12


def all_subset_entropies(psi, N):
    T = psi.reshape([2] * N)
    S = np.zeros(2 ** N)
    for mask in range(1, 2 ** N - 1):
        if mask >= (2 ** N - 1) ^ mask:  # pure state: S(A) = S(complement)
            continue
        A = [i for i in range(N) if mask >> (N - 1 - i) & 1]
        B = [i for i in range(N) if not mask >> (N - 1 - i) & 1]
        M = np.transpose(T, A + B).reshape(2 ** len(A), -1)
        s = np.linalg.svd(M, compute_uv=False) ** 2
        s = s[s > 1e-14]
        S[mask] = S[(2 ** N - 1) ^ mask] = float(-(s * np.log2(s)).sum())
    return S


def bit(mask, i, N):
    return mask >> (N - 1 - i) & 1


ens = {
    "random geometric 2D (hidden)": hm.random_geometric(N, 2, xi=0.2, seed=5),
    "grid 4x3": hm.grid(4, 3),
    "random weighted (lognormal)": hm.random_weighted(N, 1.0, seed=4),
}
res = {}
for name, (J, pos) in ens.items():
    rng = np.random.default_rng(11)
    H = hm.xxz_hamiltonian(J, 0.5, rng.uniform(-0.05, 0.05, N))
    E0, psi, gap = qm.ground_state(H)
    S = all_subset_entropies(psi, N)
    pairs = list(itertools.combinations(range(N), 2))
    masks = [m for m in range(1, 2 ** (N - 1))]  # bipartitions with site 0 outside A? (bit0 = 0)
    X = np.array([[1.0 if bit(m, i, N) != bit(m, j, N) else 0.0 for i, j in pairs] for m in masks])
    y = np.array([S[m] for m in masks])
    w, rn = nnls(X, y)
    rel_resid = float(np.linalg.norm(X @ w - y) / np.linalg.norm(y))
    W = np.zeros((N, N))
    for (i, j), v in zip(pairs, w):
        W[i, j] = W[j, i] = v
    # pairwise MI and CMI screening
    single = [S[1 << (N - 1 - i)] for i in range(N)]
    I = np.zeros((N, N)); m2 = np.zeros((N, N))
    for i, j in pairs:
        mi, mj = 1 << (N - 1 - i), 1 << (N - 1 - j)
        I[i, j] = I[j, i] = single[i] + single[j] - S[mi | mj]
        best = np.inf
        others = [k for k in range(N) if k not in (i, j)]
        for b1, b2 in itertools.combinations(others, 2):
            mb = (1 << (N - 1 - b1)) | (1 << (N - 1 - b2))
            cmi = S[mi | mb] + S[mj | mb] - S[mb] - S[mi | mj | mb]
            best = min(best, cmi)
        m2[i, j] = m2[j, i] = max(best, 0.0)

    def dist_from_strength(Wm):
        L = npz.lengths_from_couplings(np.where(Wm > 1e-6 * Wm.max(), Wm, 0))
        return npz.shortest_path_metric(L)

    cand = {"d_w (regional-entropy network)": dist_from_strength(W),
            "d_CMI (screening network)": dist_from_strength(m2),
            "d_MI = -log2(I/2)": -np.log2(np.clip(I, 1e-300, None) / 2),
            "d_J (couplings)": npz.shortest_path_metric(npz.lengths_from_couplings(J))}
    out = {"gap": float(gap), "cut_fit_rel_residual": rel_resid,
           "network_density": float(np.mean(w > 1e-3 * w.max()))}
    off = ~np.eye(N, dtype=bool)
    if pos is not None:
        Dh = np.linalg.norm(pos[:, None] - pos[None], axis=-1)
        for k, D in cand.items():
            ok = np.isfinite(D[off])
            out[f"spearman({k}, hidden)"] = float(spearmanr(D[off][ok], Dh[off][ok])[0])
    for k, D in cand.items():
        if k.startswith("d_J"):
            continue
        ok = np.isfinite(D[off]) & np.isfinite(cand["d_J (couplings)"][off])
        out[f"spearman({k}, d_J)"] = float(spearmanr(D[off][ok], cand["d_J (couplings)"][off][ok])[0])
        if np.isfinite(D).all():
            out[f"cat0_viol({k})"] = mt.cat0_four_point(mt.metric_closure(D), max_quads=None)["quad_fraction"]
    res[name] = out
    print(name, json.dumps(out, default=float), flush=True)
json.dump(res, open(os.path.join(OUT, "entanglement_algebraic.json"), "w"), indent=2, default=float)
