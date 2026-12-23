"""WP4A/B-B1: emergent subsystems and an interaction graph from the spectrum alone.

Start from a Hamiltonian H' = W H W^dagger with W Haar on U(32): no privileged tensor
factorisation is given; only the unitary orbit (i.e. the spectrum) of H' is used.
Search over V in U(32) for a tensor-product structure (TPS) in which X = V H' V^dagger is as
'local' as possible: minimise the Hilbert-Schmidt weight of Pauli strings of weight >= 2
(1-local target), by Riemannian gradient descent with restarts.
  * weakly interacting chain H = sum_i h_i . sigma_i + lambda sum_{i} S_i . S_{i+1}:
    the residual weight >= 2 part is what cannot be rotated away (second order in lambda);
    its pattern over pairs (i, j) defines an EMERGENT interaction graph -> compare with the chain
    up to relabelling (gauge: local unitaries x permutations).
  * control: random Hermitian matrix with the same norm (generic spectrum, no structure).
Dimension count: 2-local Hamiltonians have O(n^2) parameters, spectra have 2^n entries, so
locality-from-spectrum (Cotler-Penington-Ranard) only discriminates 2-locality for n >~ 9;
at n = 5 we can only test 1-local + weak-coupling structure, which we do.
"""
import itertools
import json
import os

import networkx as nx
import numpy as np
from scipy.linalg import expm

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(12)
n = 5
d = 2 ** n
I2 = np.eye(2); X = np.array([[0, 1], [1, 0]]); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1., -1.])
P1 = [I2, X, Y, Z]
labels = list(itertools.product(range(4), repeat=n))
paulis = []
for lab in labels:
    M = np.array([[1.0]])
    for l in lab:
        M = np.kron(M, P1[l])
    paulis.append(M)
paulis = np.array(paulis)                       # (4^n, d, d)
weight = np.array([sum(1 for l in lab if l) for lab in labels])
mask_nonlocal = weight >= 2


def coeffs(Xm):
    return np.einsum("pij,ji->p", paulis, Xm).real / d


def cost_grad(Xm):
    c = coeffs(Xm)
    cn = np.where(mask_nonlocal, c, 0.0)
    f = float((cn ** 2).sum())
    G = np.einsum("p,pij->ij", 2 * cn, paulis) / d
    return f, G


def optimise(Hp, restarts=6, iters=1500):
    best = (np.inf, None)
    for r in range(restarts):
        z = rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d))
        V, _ = np.linalg.qr(z)
        eta = 0.05
        Xm = V @ Hp @ V.conj().T
        f, G = cost_grad(Xm)
        for it in range(iters):
            A = Xm @ G - G @ Xm                     # anti-Hermitian [X, G]
            Vn = expm(eta * A) @ V
            Xn = Vn @ Hp @ Vn.conj().T
            fn, Gn = cost_grad(Xn)
            if fn < f:
                V, Xm, f, G = Vn, Xn, fn, Gn
                eta *= 1.1
            else:
                eta *= 0.5
                if eta < 1e-10:
                    break
        if f < best[0]:
            best = (f, Xm)
    return best


def pair_strength(Xm):
    c = coeffs(Xm)
    S = np.zeros((n, n))
    for lab, ci in zip(labels, c):
        sup = [i for i, l in enumerate(lab) if l]
        if len(sup) == 2:
            S[sup[0], sup[1]] += ci ** 2
            S[sup[1], sup[0]] += ci ** 2
    return np.sqrt(S)


def chain_H(lam):
    H = np.zeros((d, d), complex)
    for i in range(n):
        h = rng.normal(0, 1, 3)
        for k, P in enumerate((X, Y, Z)):
            lab = [0] * n; lab[i] = k + 1
            H += h[k] * paulis[labels.index(tuple(lab))]
    for i in range(n - 1):
        for k in range(1, 4):
            lab = [0] * n; lab[i] = k; lab[i + 1] = k
            H += lam * paulis[labels.index(tuple(lab))]
    return H


res = {}
for name, lam in (("weakly coupled chain, lambda=0.15", 0.15), ("chain, lambda=0.4", 0.4)):
    H = chain_H(lam)
    norm = np.linalg.norm(H)
    Wh, _ = np.linalg.qr(rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d)))
    Hp = Wh @ H @ Wh.conj().T
    f0 = cost_grad(H)[0] / norm ** 2 * d
    f, Xm = optimise(Hp)
    S = pair_strength(Xm)
    # emergent graph: the n-1 strongest pairs; is it a path (chain) up to relabelling?
    pairs = sorted(((S[i, j], i, j) for i in range(n) for j in range(i + 1, n)), reverse=True)
    G = nx.Graph(); G.add_nodes_from(range(n))
    G.add_edges_from([(i, j) for _, i, j in pairs[: n - 1]])
    ratio = pairs[n - 2][0] / max(pairs[n - 1][0], 1e-12)
    res[name] = {"nonlocal_weight_original_frame": f0, "nonlocal_weight_recovered": f / norm ** 2 * d,
                 "emergent_graph_is_path": bool(nx.is_isomorphic(G, nx.path_graph(n))),
                 "edge_strength_gap(weakest kept / strongest dropped)": float(ratio),
                 "pair_strengths": S.round(4).tolist()}
    print(name, json.dumps({k: v for k, v in res[name].items() if k != "pair_strengths"}), flush=True)
# control: generic spectrum
A = rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d))
Hr = (A + A.conj().T) / 2
Hr *= np.linalg.norm(chain_H(0.15)) / np.linalg.norm(Hr)
f, Xm = optimise(Hr)
res["random spectrum (control)"] = {"nonlocal_weight_recovered": f / np.linalg.norm(Hr) ** 2 * d}
print("random", res["random spectrum (control)"])
json.dump(res, open(os.path.join(OUT, "tps_from_spectrum.json"), "w"), indent=2)
