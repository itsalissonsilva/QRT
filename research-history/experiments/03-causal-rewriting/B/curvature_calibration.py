"""WP3B-B4: calibrate discrete curvature estimators before applying them to emergent histories.

(1) Causal sets: eps-smeared 2D Benincasa-Dowker/Dowker-Glaser scalar-curvature estimator on
    Poisson sprinklings of 2D Minkowski (R = 0), de Sitter (R = +2) and AdS (R = -2).
    Then applied to emergent causal sets (Wolfram-2d rewriting, transitive percolation) with
    an effective density; a non-manifold-like input makes the output uninterpretable, which we
    show by its sensitivity to the assumed density and smearing.
(2) Ollivier-Ricci curvature (lazy walk alpha = 1/2) on reference graphs and emergent slices.
(3) Simplicial-reconstruction ambiguity of emergent spatial graphs (clique complexes).
"""
import itertools
import json
import os
import sys

import networkx as nx
import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from common import causal as cz  # noqa: E402
from common.rewriting import run, R_WOLFRAM2D  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(3)
res = {}

# ---------------------------------------------------------------- (1) BD curvature calibration
cal = {}
setups = {
    "Minkowski (R=0)": ((0.0, 2.0, 0.0, 1.5), lambda t, x: np.ones_like(t), 0.0, lambda t, x: (t > 1.5) & (x > 0.45) & (x < 1.05)),
    "de Sitter, H=1 (R=+2)": ((-2.0, -0.5, 0.0, 2.0), lambda t, x: 1 / t ** 2, 2.0, lambda t, x: (t > -0.75) & (x > 0.7) & (x < 1.3)),
    "AdS, l=1 (R=-2)": ((0.0, 2.0, 0.5, 2.0), lambda t, z: 1 / z ** 2, -2.0, lambda t, z: (t > 1.5) & (z > 0.9) & (z < 1.4)),
}
rho = 1200.0
for name, (reg, w, Rex, sel) in setups.items():
    vals = {}
    for xi in (0.15, 0.25):
        eps = 1.0 / (rho * xi ** 2)
        allR = []
        for rep in range(3):
            t, x = cz.sprinkle_conformal_2d(rho, reg, w, rng)
            C = cz.causal_matrix_2d(t, x)
            M = cz.interval_interiors(C)
            pts = np.nonzero(sel(t, x))[0]
            allR.append(cz.bd_curvature_2d(C, M, rho, eps, pts))
        allR = np.concatenate(allR)
        vals[f"xi={xi}"] = {"eps": eps, "mean": float(allR.mean()), "sem": float(allR.std() / np.sqrt(len(allR))),
                            "sd_single_point": float(allR.std()), "n_points": int(len(allR))}
    cal[name] = {"exact_R": Rex, "estimates": vals, "N_typical": int(C.shape[0])}
    print(name, json.dumps(cal[name]), flush=True)
res["bd_curvature_calibration"] = cal

# BD action densities for the same sprinklings (flat should be ~0 per element in the bulk)
# applied to emergent causal sets: the result depends on the *assumed* density (no intrinsic l)
emer = {}
H = run([R_WOLFRAM2D], [(0, 0), (0, 0)], 12, seed=1)
par = H.causal_parents()
C = cz.closure_from_edges(len(par), par)
M = cz.interval_interiors(C)
late = np.nonzero(np.array(H.ev_gen) >= 10)[0]
pts = rng.choice(late, min(400, len(late)), replace=False)
for rho_assumed in (1.0, 10.0):
    for xi_rel in (2.0, 4.0):  # nonlocality in units of the assumed discreteness length
        eps = 1.0 / xi_rel ** 2
        R = cz.bd_curvature_2d(C, M, rho_assumed, eps, pts)
        emer[f"rho={rho_assumed},xi/l={xi_rel}"] = {"mean": float(R.mean()), "sem": float(R.std() / np.sqrt(len(R)))}
res["bd_estimator_on_wolfram2d_history(assumed density)"] = emer
print("emergent", emer, flush=True)


# ---------------------------------------------------------------- (2) Ollivier-Ricci calibration
def ollivier(G, edges, alpha=0.5):
    out = []
    for x, y in edges:
        Nx = [x] + list(G[x]); Ny = [y] + list(G[y])
        mx = np.r_[alpha, np.full(len(Nx) - 1, (1 - alpha) / (len(Nx) - 1))]
        my = np.r_[alpha, np.full(len(Ny) - 1, (1 - alpha) / (len(Ny) - 1))]
        nodes = list(set(Nx) | set(Ny))
        dist = {u: nx.single_source_shortest_path_length(G, u, cutoff=3) for u in Nx}
        Cm = np.array([[dist[u].get(v, 4) for v in Ny] for u in Nx], float)
        nX, nY = len(Nx), len(Ny)
        A_eq = np.zeros((nX + nY, nX * nY)); b = np.r_[mx, my]
        for i in range(nX):
            A_eq[i, i * nY:(i + 1) * nY] = 1
        for j in range(nY):
            A_eq[nX + j, j::nY] = 1
        r = linprog(Cm.ravel(), A_eq=A_eq, b_eq=b, bounds=(0, None), method="highs")
        out.append(1 - r.fun)
    return np.array(out)


def summary(G, n=200):
    E = list(G.edges())
    E = [E[i] for i in rng.choice(len(E), min(n, len(E)), replace=False)]
    k = ollivier(G, E)
    return {"mean": float(k.mean()), "sd": float(k.std()), "frac_negative": float(np.mean(k < -1e-9))}


orc = {}
orc["square torus 20x20 (flat)"] = summary(nx.grid_2d_graph(20, 20, periodic=True))
tri = nx.triangular_lattice_graph(20, 20, periodic=True)
orc["triangular torus (flat)"] = summary(tri)
ico = nx.Graph()
# geodesic sphere: icosahedron subdivided (positive curvature)
import scipy.spatial as spt  # noqa: E402
pts = rng.standard_normal((400, 3)); pts /= np.linalg.norm(pts, axis=1, keepdims=True)
hull = spt.ConvexHull(pts)
for s in hull.simplices:
    for a, b in itertools.combinations(s, 2):
        ico.add_edge(int(a), int(b))
orc["random sphere triangulation (positive)"] = summary(ico)
orc["binary tree depth 8 (negative)"] = summary(nx.balanced_tree(2, 8))
orc["random 3-regular (expander)"] = summary(nx.random_regular_graph(3, 500, seed=2))
Gs = nx.from_scipy_sparse_array(H.spatial_graph())
Gs = Gs.subgraph(max(nx.connected_components(Gs), key=len)).copy()
orc["wolfram-2d spatial slice (G=12)"] = summary(Gs)
res["ollivier_ricci"] = orc
print(json.dumps(orc, indent=1), flush=True)

# ---------------------------------------------------------------- (3) simplicial reconstruction ambiguity
tris = [c for c in nx.enumerate_all_cliques(Gs) if len(c) == 3]
edge_tri = {}
for t in tris:
    for a, b in itertools.combinations(sorted(t), 2):
        edge_tri[(a, b)] = edge_tri.get((a, b), 0) + 1
counts = np.array([edge_tri.get(tuple(sorted(e)), 0) for e in Gs.edges()])
link_cycle = 0
for v in Gs.nodes():
    nb = list(Gs[v])
    L = Gs.subgraph(nb)
    if L.number_of_nodes() >= 3 and all(d == 2 for _, d in L.degree()) and nx.is_connected(L):
        link_cycle += 1
res["simplicial_reconstruction(wolfram-2d slice)"] = {
    "vertices": Gs.number_of_nodes(), "edges": Gs.number_of_edges(), "triangles": len(tris),
    "edge_triangle_count_hist(0..4+)": [int(np.sum(counts == k)) for k in range(4)] + [int(np.sum(counts >= 4))],
    "fraction_edges_in_exactly_2_triangles": float(np.mean(counts == 2)),
    "fraction_vertices_with_cycle_link(2-manifold interior)": link_cycle / Gs.number_of_nodes(),
}
print(res["simplicial_reconstruction(wolfram-2d slice)"])
json.dump(res, open(os.path.join(OUT, "curvature_calibration.json"), "w"), indent=2, default=float)
