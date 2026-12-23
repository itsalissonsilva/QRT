"""Benchmark C: continuum limit of the network wire metric for geometric coupling ensembles.

Hidden points uniform in the unit square, J_ij = exp(-r_ij/xi) for r_ij < 3 xi, wire price 1/J.
In a dense network the cheapest hop length is ~xi, so d_J -> (e/xi) * Euclidean at scales >> xi.
We check, as N grows at fixed xi, on quadruples whose pairwise hidden separations exceed 6 xi:
  * distortion of d_J relative to the best multiple of the hidden Euclidean metric
  * CAT(0) four-point violations (4.5)
  * mean-width residual of the network price (TSP/2 vs W of the 4-point embedding),
    split by whether the hidden quadruple is in convex position.
"""
import json
import os
import sys

import numpy as np
from scipy.spatial import ConvexHull

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from sgeom import network_price as npz  # noqa: E402
from sgeom.meanwidth import mean_width, embed_metric  # noqa: E402
import scipy.sparse as sp  # noqa: E402
from scipy.sparse.csgraph import shortest_path  # noqa: E402
from scipy.spatial import cKDTree  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "results")
XI = 0.04
CUT = 3 * XI
rng = np.random.default_rng(7)
results = {}
for N in (200, 400, 800, 1600, 3200):
    pos = rng.random((N, 2))
    tree = cKDTree(pos)
    pairs = np.array(sorted(tree.query_pairs(CUT)))
    r = np.linalg.norm(pos[pairs[:, 0]] - pos[pairs[:, 1]], axis=1)
    w = np.exp(r / XI)  # wire price 1/J
    G = sp.coo_matrix((w, (pairs[:, 0], pairs[:, 1])), shape=(N, N)).tocsr()
    # sample quadruples with all hidden separations > 6 xi
    quads = []
    while len(quads) < 1500:
        S = rng.choice(N, 4, replace=False)
        P = pos[S]
        R = np.linalg.norm(P[:, None] - P[None], axis=-1)
        if R[np.triu_indices(4, 1)].min() > 6 * XI:
            quads.append(S)
    srcs = np.unique(np.concatenate(quads))
    Dsrc = shortest_path(G, directed=False, indices=srcs)
    idx = {s: k for k, s in enumerate(srcs)}
    E_true, E_net = [], []
    n_cat, n_emb, eps_cv, eps_nc = 0, 0, [], []
    for S in quads:
        D = np.array([[Dsrc[idx[a], b] for b in S] for a in S])
        if not np.isfinite(D).all():
            continue
        P = pos[S]
        R = np.linalg.norm(P[:, None] - P[None], axis=-1)
        iu = np.triu_indices(4, 1)
        E_true.extend(R[iu]); E_net.extend(D[iu])
        D2 = D ** 2
        a, b, c, d = range(4)
        for (p, q), (s, t) in (((a, c), (b, d)), ((a, d), (b, c)), ((a, b), (c, d))):
            lhs = D2[p, q] + D2[s, t]
            rhs = D2[iu].sum() - lhs
            if lhs > rhs * (1 + 1e-12):
                n_cat += 1
                break
        X, ev = embed_metric(D)
        if ev.min() >= -1e-9 * abs(ev).max():
            n_emb += 1
            Wv = mean_width(X)
            e = (npz.tsp_length(D) / 2 - Wv) / Wv
            (eps_cv if len(ConvexHull(P).vertices) == 4 else eps_nc).append(e)
    E_true, E_net = np.array(E_true), np.array(E_net)
    cfit = (E_true @ E_net) / (E_true @ E_true)
    distortion = np.abs(E_net / (cfit * E_true) - 1)
    results[N] = {
        "mean_degree": 2 * len(pairs) / N,
        "fit_scale_c (theory e/xi = %.1f)" % (np.e / XI): float(cfit),
        "distortion_median": float(np.median(distortion)), "distortion_p95": float(np.percentile(distortion, 95)),
        "cat0_violating_quads": n_cat / len(quads),
        "euclidean_embeddable_quads": n_emb / len(quads),
        "eps_W_median_hidden_convex": float(np.median(eps_cv)) if eps_cv else None,
        "eps_W_median_hidden_nonconvex": float(np.median(eps_nc)) if eps_nc else None,
    }
    print(N, json.dumps(results[N]), flush=True)
json.dump(results, open(os.path.join(OUT, "continuum_limit.json"), "w"), indent=2)
