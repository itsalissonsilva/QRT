"""Probe B: dynamical connectivity (quantum-graphity-type Model B of the proposal).

5 matter qubits + 10 link qubits (one per pair), 15 qubits total:
  H = mu sum n_ij - kappa sum X_ij + J sum n_ij (X_i X_j + Y_i Y_j + Delta Z_i Z_j) + h Z_0
Questions:
  * permutation symmetry: is there any geometry in the ground state itself?
  * conditional geometry: graphs sampled by measuring links (the relational / quotient view)
  * matter -> geometry response: does a local perturbation on matter site 0 change mainly
    the links attached to site 0?
"""
import itertools
import json
import os
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
NM = 5
pairs = list(itertools.combinations(range(NM), 2))
NL = len(pairs)
NQ = NM + NL  # qubit order: matter 0..4, then links
dim = 2 ** NQ
idx = np.arange(dim)
bits = ((idx[:, None] >> (NQ - 1 - np.arange(NQ))[None]) & 1).astype(np.int8)
z = 1 - 2 * bits


def build(mu, kappa, J=1.0, Delta=0.5, h=0.0):
    diag = np.zeros(dim)
    rows, cols, vals = [], [], []
    for l, (i, j) in enumerate(pairs):
        q = NM + l
        n = bits[:, q].astype(float)  # n = (1 - Z)/2 = bit value
        diag += mu * n
        # -kappa X on link
        rows.append(idx ^ (1 << (NQ - 1 - q))); cols.append(idx); vals.append(-kappa * np.ones(dim))
        # J n (XX + YY): flips anti-aligned matter pair when link occupied
        diag += J * Delta * n * z[:, i] * z[:, j]
        anti = (bits[:, i] != bits[:, j]) & (bits[:, q] == 1)
        src = idx[anti]
        rows.append(src ^ ((1 << (NQ - 1 - i)) | (1 << (NQ - 1 - j)))); cols.append(src)
        vals.append(2 * J * np.ones(src.size))
    diag += h * z[:, 0]
    rows.append(idx); cols.append(idx); vals.append(diag)
    return sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(dim, dim))


def gs(H, k=10, tol=1e-7):
    """Lowest levels and the projector-averaged ground-state probability distribution.

    The ground level is generically degenerate (permutation / Sz multiplets); averaging over
    the whole ground manifold gives the symmetric (unbroken) expectation values."""
    w, v = sla.eigsh(H, k=k, which="SA", tol=1e-12)
    o = np.argsort(w)
    w, v = w[o], v[:, o]
    g = w < w[0] + tol
    p = (np.abs(v[:, g]) ** 2).mean(axis=1)
    return w, p, int(g.sum())


res = {"scan": []}
for mu in (-1.0, 0.0, 0.5, 1.0, 2.0):
    w, p, deg = gs(build(mu, kappa=0.5))
    n_avg = [(p * bits[:, NM + l]).sum() for l in range(NL)]
    # distribution of measured graphs: edge count and degree spread
    link_conf = bits[:, NM:]
    ecount = link_conf.sum(1)
    pe = np.bincount(ecount, weights=p, minlength=NL + 1)
    res["scan"].append({"mu": mu, "ground_degeneracy": deg, "gap_above_ground_manifold": float(w[deg] - w[0]), "mean_n": float(np.mean(n_avg)),
                        "P(edge count)": pe.round(4).tolist()})
    print(res["scan"][-1], flush=True)

# response of geometry to matter: local field on matter site 0
mu0 = 0.5
_, p0, deg0 = gs(build(mu0, 0.5, h=0.0))
_, p1, deg1 = gs(build(mu0, 0.5, h=0.6))
n0 = np.array([(p0 * bits[:, NM + l]).sum() for l in range(NL)])
n1 = np.array([(p1 * bits[:, NM + l]).sum() for l in range(NL)])
d = n1 - n0
att = [l for l, (i, j) in enumerate(pairs) if 0 in (i, j)]
non = [l for l in range(NL) if l not in att]
# Lanczos may return any vector of a degenerate multiplet; symmetric expectation values are
# recovered exactly by averaging over symmetry orbits of links (Schur): S5 at h=0, S4 at h!=0.
base = float(np.mean(n0))
att_h, non_h = float(np.mean(n1[att])), float(np.mean(n1[non]))
res["matter_to_geometry_response"] = {
    "mu": mu0, "h_on_site0": 0.6,
    "n_all_links_h0(S5-symmetric)": base,
    "n_links_attached_to_0(h)": att_h, "n_other_links(h)": non_h,
    "delta_attached": att_h - base, "delta_other": non_h - base}
print(res["matter_to_geometry_response"], flush=True)
json.dump(res, open(os.path.join(OUT, "quantum_graphity.json"), "w"), indent=2)
