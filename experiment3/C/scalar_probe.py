"""WP3C-C2/C5: Lorentzian consistency of a free scalar probe on emergent and reference graphs.

A massless (m^2 = 1e-3) harmonic field on a graph: H = 1/2 pi^T pi + 1/2 phi^T (L + m^2) phi.
This is the hydrodynamic wave equation d_t^2 phi = -L phi on the relational structure (a probe,
not fundamental dynamics).  For balls A of radius R around a centre:
  * modular spectrum of the ground state (symplectic eigenvalues of X_A P_A)
  * Bisognano-Wichmann / Casini-Huerta-Myers ansatz with profile
        beta(x) = (2 pi / v) (R_e^2 - r(x)^2) / (2 R_e),  R_e = R + 1/2,
    using r(x) = graph distance (or Euclidean distance for lattices with known positions);
    v_mod fitted from the 12 lowest modular energies, with the relative mismatch reported
  * c_IR: group velocity of a low-pass-filtered retarded signal (peak arrival vs distance)
  * c_front: first-arrival (UV front) velocity
Graphs: square and triangular lattices (known Euclidean IR metric), Wolfram-2d rewriting slice,
random 3-regular graph (no geometry).
"""
import json
import os
import sys

import networkx as nx
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from common.rewriting import run, R_WOLFRAM2D  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
M2 = 1e-3


def ground_cov(L):
    K = L + M2 * np.eye(len(L))
    w, U = np.linalg.eigh(K)
    X = 0.5 * (U / np.sqrt(w)) @ U.T
    P = 0.5 * (U * np.sqrt(w)) @ U.T
    return X, P, w, U


def modular_energies(X, P, A):
    XA, PA = X[np.ix_(A, A)], P[np.ix_(A, A)]
    nu2 = np.linalg.eigvals(XA @ PA).real
    nu = np.sqrt(np.clip(nu2, 0.25 + 1e-14, None))
    eps = np.log((nu + 0.5) / (nu - 0.5))
    return np.sort(eps)


def bw_energies(G, A, r, Re):
    idx = {v: k for k, v in enumerate(A)}
    beta = (Re ** 2 - r ** 2) / (2 * Re) * 2 * np.pi  # times 1/v
    n = len(A)
    Q = np.zeros((n, n))
    for a in A:
        for b in G[a]:
            if b in idx and idx[a] < idx[b]:
                i, j = idx[a], idx[b]
                bb = 0.5 * (beta[i] + beta[j])
                Q[i, i] += bb; Q[j, j] += bb; Q[i, j] -= bb; Q[j, i] -= bb
    Q += np.diag(beta * M2)
    Bh = np.diag(np.sqrt(np.clip(beta, 1e-12, None)))
    om = np.sqrt(np.clip(np.linalg.eigvalsh(Bh @ Q @ Bh), 0, None))
    return np.sort(om)


def velocities(L, U, w, centre, dist, rmax):
    ts = np.linspace(0, 1.6 * rmax, 400)
    c0 = U[centre]
    shells = [np.nonzero(dist == r)[0] for r in range(1, rmax + 1)]
    out = {}
    for name, filt in (("c_IR", np.exp(-w / 0.25)), ("c_front", np.ones_like(w))):
        amp = np.array([np.abs(U @ (filt * c0 * np.sin(np.sqrt(w) * t) / np.sqrt(w))) ** 2 for t in ts])
        arr = []
        for r, sh in enumerate(shells, start=1):
            if len(sh) == 0:
                continue
            sig = amp[:, sh].mean(1)
            if name == "c_IR":
                k = np.argmax(sig >= 0.5 * sig.max())
                arr.append((r, ts[k]))
            else:
                thr = 1e-3 * sig.max()
                k = np.argmax(sig > thr)
                arr.append((r, ts[k]))
        a = np.array(arr)
        m = a[:, 0] >= 2
        out[name] = float(1 / np.polyfit(a[m, 0], a[m, 1], 1)[0])
    return out


def analyse(G, name, pos=None, R=5, n_modes=12):
    G = nx.convert_node_labels_to_integers(G, label_attribute="old")
    if pos is not None:
        pos = {v: np.asarray(pos[G.nodes[v]["old"]], float) for v in G.nodes()}
    nodes = list(G.nodes())
    L = nx.laplacian_matrix(G, nodelist=nodes).toarray().astype(float)
    X, P, w, U = ground_cov(L)
    # centre: vertex with the largest number of vertices within distance R (most interior)
    best, centre = -1, 0
    for c in np.random.default_rng(0).choice(nodes, min(60, len(nodes)), replace=False):
        d = nx.single_source_shortest_path_length(G, c, cutoff=R)
        if len(d) > best:
            best, centre = len(d), c
    dgraph = nx.single_source_shortest_path_length(G, centre)
    dist = np.array([dgraph.get(v, 10 ** 6) for v in nodes], float)
    out = {"N": len(nodes)}
    metrics = {"graph distance": dist}
    if pos is not None:
        P0 = np.array([pos[v] for v in nodes])
        metrics["euclidean distance"] = np.linalg.norm(P0 - P0[centre], axis=1)
    for mname, dd in metrics.items():
        A = [v for v in nodes if dd[v] <= R]
        eps = modular_energies(X, P, A)[:n_modes]
        om = bw_energies(G, A, dd[A], R + 0.5)[:n_modes]
        inv_v = float(eps @ om / (om @ om))
        out[f"BW[{mname}]"] = {"region_size": len(A), "v_mod": 1 / inv_v,
                               "mismatch": float(np.linalg.norm(eps - inv_v * om) / np.linalg.norm(eps))}
    out.update(velocities(L, U, w, centre, dist.astype(int), rmax=min(R + 4, int(dist[dist < 1e5].max()))))
    print(name, json.dumps(out), flush=True)
    return out


res = {}
g = nx.grid_2d_graph(31, 31)
res["square lattice 31x31"] = analyse(g, "square", pos={v: v for v in g.nodes()})
tri = nx.triangular_lattice_graph(30, 30)
res["triangular lattice"] = analyse(tri, "triangular", pos=nx.get_node_attributes(tri, "pos"))
H = run([R_WOLFRAM2D], [(0, 0), (0, 0)], 12, seed=1)
Gs = nx.from_scipy_sparse_array(H.spatial_graph())
Gs = Gs.subgraph(max(nx.connected_components(Gs), key=len)).copy()
res["wolfram-2d slice"] = analyse(Gs, "wolfram-2d", R=4)
res["random 3-regular (no geometry)"] = analyse(nx.random_regular_graph(3, 1000, seed=3), "rr3", R=4)
json.dump(res, open(os.path.join(OUT, "scalar_probe.json"), "w"), indent=2)
