"""WP3A-A3/A4: model zoo and emergent causal-spacetime diagnostics.

Models (relational): Wolfram-2d (WP2), alt-path, alt-star, tree, 1D subdivision,
transitive percolation (Rideout-Sorkin sequential growth), brickwork-circuit causal history,
NONLOCAL branching history (each event has 2 parents drawn at random from the previous
generation: a growth-matched control with no spatial locality).
Controls (geometric): Poisson sprinklings of 2D/3D Minkowski diamonds, 2D de Sitter, 2D AdS.

Diagnostics on the transitively closed causal order: Myrheim-Meyer dimension, longest-chain
dimension, interval abundances, spectral dimension and Gromov delta of the link (Hasse) graph;
for rewriting models also spatial ball dimension of the final slice and its dependence on the
foliation (random linear extensions cut at the same number of events).
"""
import json
import os
import sys
import time

import numpy as np
import scipy.sparse as sp

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from common import causal as cz  # noqa: E402
from common.rewriting import (run, R_WOLFRAM2D, R_ALT, R_ALT2, R_TREE, R_SUBDIV,  # noqa: E402
                              random_linear_extension)

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(42)


def link_graph(C, M):
    Lk = cz.links(C, M)
    A = sp.csr_matrix(Lk | Lk.T)
    return A


def diagnostics(C, name, rng, spatial=None):
    t0 = time.time()
    M = cz.interval_interiors(C)
    out = {"N": int(C.shape[0]), "relations_fraction": float(C.sum() / (C.shape[0] * (C.shape[0] - 1) / 2))}
    st = cz.interval_statistics(C, M, rng, n_samples=200, nmin=20, nmax=300)
    out["intervals"] = st
    ab = cz.interval_abundance(C, M, 6)
    out["interval_abundance_k0..6(normalised to links)"] = (np.array(ab) / max(ab[0], 1)).round(4).tolist()
    A = link_graph(C, M)
    try:
        out["link_graph_spectral_dim"] = cz.spectral_dimension(A)[0]
    except Exception as e:  # noqa: BLE001
        out["link_graph_spectral_dim"] = None
    src = rng.choice(C.shape[0], min(250, C.shape[0]), replace=False)
    D = cz.graph_distances(A, src)[:, src]
    D[~np.isfinite(D)] = np.nan
    ok = ~np.isnan(D).any(0)
    if ok.sum() > 10:
        D2 = D[np.ix_(ok, ok)]
        out["link_graph_gromov"] = cz.gromov_delta(D2, rng, 8000)
    if spatial is not None:
        out.update(spatial)
    out["seconds"] = round(time.time() - t0, 1)
    print(name, json.dumps(out, default=float)[:600], flush=True)
    return out


def rewriting_model(rule, init, G, seed=1):
    H = run([rule], init, G, seed=seed)
    parents = H.causal_parents()
    C = cz.closure_from_edges(len(parents), parents)
    sp_info = {"spatial_ball_dim(final)": cz.ball_dimension(H.spatial_graph(), rng)}
    # foliation dependence: random linear extensions cut at the same number of events
    k = int(0.6 * len(parents))
    dims = []
    for _ in range(4):
        order = random_linear_extension(parents, rng)
        ids = H.alive_after_prefix(order, k)
        dims.append(cz.ball_dimension(H.spatial_graph(ids), rng))
    gen_cut = [e for e in range(len(parents)) if H.ev_gen[e] < np.sort(H.ev_gen)[k]]
    sp_info["foliation_cut_dims(random extensions, 60% events)"] = [round(x, 3) for x in dims]
    sp_info["generation_cut_dim(60% events)"] = cz.ball_dimension(
        H.spatial_graph(H.alive_after_prefix(gen_cut, len(gen_cut))), rng)
    return C, sp_info, H


def transitive_percolation(N, p, rng):
    C = np.zeros((N, N), dtype=bool)
    for j in range(1, N):
        par = np.nonzero(rng.random(j) < p)[0]
        if par.size:
            C[:, j] = C[:, par].any(axis=1)
            C[par, j] = True
    return C


def brickwork_history(L, T):
    """Causal graph of gates in a 1+1 brickwork circuit (L sites, T layers)."""
    idx = {}
    parents = []
    last = [-1] * L
    for t in range(T):
        for i in range(t % 2, L - 1, 2):
            e = len(parents)
            parents.append([p for p in {last[i], last[i + 1]} if p >= 0])
            last[i] = last[i + 1] = e
    return cz.closure_from_edges(len(parents), parents)


def nonlocal_branching(gens, rng):
    """Events per generation as in the Wolfram-2d run; each event picks 2 random parents in the
    previous generation (growth-matched, no locality)."""
    sizes = [1, 2, 3, 6, 10, 18, 35, 66, 121, 221, 412, 764]
    parents, prev = [], []
    for g, s in enumerate(sizes[:gens]):
        cur = []
        for _ in range(s):
            ps = list(rng.choice(prev, min(2, len(prev)), replace=False)) if prev else []
            parents.append([int(p) for p in ps])
            cur.append(len(parents) - 1)
        prev = cur
    return cz.closure_from_edges(len(parents), parents)


res = {}
# ---------------- relational models
for rule, init, G in ((R_WOLFRAM2D, [(0, 0), (0, 0)], 12), (R_ALT, [(0, 1), (1, 2), (2, 0)], 10),
                      (R_ALT2, [(0, 0), (0, 0)], 11), (R_TREE, [(0, 1)], 10), (R_SUBDIV, [(0, 1), (1, 2), (2, 0)], 9)):
    C, sp_info, H = rewriting_model(rule, init, G)
    res[f"rewriting:{rule.name}"] = diagnostics(C, rule.name, rng, sp_info)
res["transitive_percolation(p=0.005,N=1500)"] = diagnostics(transitive_percolation(1500, 0.005, rng), "TP", rng)
res["brickwork_circuit_history(L=40,T=60)"] = diagnostics(brickwork_history(40, 60), "brickwork", rng)
res["nonlocal_branching(growth-matched)"] = diagnostics(nonlocal_branching(12, rng), "nonlocal branching", rng)

# ---------------- geometric controls
res["sprinkle:Minkowski2D(N=1500)"] = diagnostics(cz.sprinkle_diamond_md(1500, 2, rng), "Mink2", rng)
res["sprinkle:Minkowski3D(N=1500)"] = diagnostics(cz.sprinkle_diamond_md(1500, 3, rng), "Mink3", rng)
# de Sitter 2D (flat slicing): ds^2 = (-d eta^2 + dx^2)/(H eta)^2, eta in [-2,-0.5]
t, x = cz.sprinkle_conformal_2d(250.0, (-2.0, -0.5, 0, 2.0), lambda t, x: 1 / t ** 2, rng)
res["sprinkle:deSitter2D"] = diagnostics(cz.causal_matrix_2d(t, x), "dS2", rng)
# AdS 2D (Poincare): ds^2 = (-dt^2 + dz^2)/z^2, z in [0.5, 2]
t, x = cz.sprinkle_conformal_2d(250.0, (0, 2.0, 0.5, 2.0), lambda t, z: 1 / z ** 2, rng)
res["sprinkle:AdS2D"] = diagnostics(cz.causal_matrix_2d(t, x), "AdS2", rng)

# ---------------- hyperbolicity controls on undirected graphs (Gromov delta vs size)
import networkx as nx  # noqa: E402


def delta_of(G):
    A = nx.to_scipy_sparse_array(G)
    src = rng.choice(G.number_of_nodes(), min(300, G.number_of_nodes()), replace=False)
    D = cz.graph_distances(A, src)[:, src]
    return cz.gromov_delta(D, rng, 8000)


hyp = {}
for name, mk in (("binary tree", lambda n: nx.balanced_tree(2, n)),
                 ("2D grid", lambda n: nx.grid_2d_graph(2 ** (n // 2 + 2), 2 ** (n // 2 + 2))),
                 ("random 3-regular", lambda n: nx.random_regular_graph(3, 2 ** (n + 1), seed=1))):
    hyp[name] = {str(n): delta_of(nx.convert_node_labels_to_integers(mk(n))) for n in (7, 9)}
for G_ in (9, 12):
    H = run([R_WOLFRAM2D], [(0, 0), (0, 0)], G_, seed=1)
    par = H.causal_parents()
    u = [p for i, ps in enumerate(par) for p in ps]; v = [i for i, ps in enumerate(par) for p in ps]
    A = sp.coo_matrix((np.ones(len(u)), (u, v)), shape=(len(par), len(par))).tocsr()
    G = nx.from_scipy_sparse_array(A + A.T)
    hyp.setdefault("wolfram-2d history (undirected dependency graph)", {})[str(G_)] = delta_of(G)
    hyp.setdefault("wolfram-2d spatial slice", {})[str(G_)] = delta_of(
        nx.convert_node_labels_to_integers(nx.from_scipy_sparse_array(H.spatial_graph()).subgraph(
            max(nx.connected_components(nx.from_scipy_sparse_array(H.spatial_graph())), key=len))))
res["gromov_hyperbolicity_controls"] = hyp
print(json.dumps(hyp, indent=1, default=float))
json.dump(res, open(os.path.join(OUT, "causal_spacetime.json"), "w"), indent=2, default=float)
