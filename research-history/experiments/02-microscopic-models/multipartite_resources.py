"""Probe 3: irreducible multipartite resources.

(a) LOCAL 3-body resources: Delaunay triangles of a Poisson point set carry GHZ_3 resources
    of unit price (no geometry in the price).  The exact hypergraph Steiner cut LP (via a
    shared-capacity multicommodity flow on the star expansion, exact for 3-uniform hyperedges)
    lower-bounds the asymptotic price of a shared label.  Question: does the interior-site
    increment survive with multipartite (but local) resources?
(b) COLLECTIVE interface-priced resource: an ordered phase on a geometry-free graph (unit bond
    energy).  The cat branch "flip a finite domain R containing S" shares one label on S; its
    cost is the domain-wall energy |delta(R)|.  Price(S) = min cut separating S from the
    exterior.  2D (random Delaunay graph) and 3D (cubic lattice) versions.
"""
import itertools
import json
import os
import sys
import time

import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog
from scipy.sparse.csgraph import maximum_flow, shortest_path
from scipy.spatial import Delaunay

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "01-spectral-geometry"))
from sgeom.meanwidth import mean_width  # noqa: E402
from sgeom import network_price as npz  # noqa: E402
from sgeom.metrics import cat0_four_point  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(11)
res = {}


def poisson_disc(n, R=1.0):
    r = R * np.sqrt(rng.random(n))
    t = 2 * np.pi * rng.random(n)
    return np.c_[r * np.cos(t), r * np.sin(t)]


def nearest(P, x):
    return int(np.argmin(np.linalg.norm(P - x, axis=1)))


def eq_triangle(s, rot=0.0):
    a = np.array([[np.cos(rot + k * 2 * np.pi / 3), np.sin(rot + k * 2 * np.pi / 3)] for k in range(3)])
    return a * s / np.sqrt(3)  # circumradius s/sqrt3 -> side s; centroid at origin


# ============================================================ (a) local 3-body resources
def hyper_cut_lp(P, tris, S):
    """Exact Steiner cut LP with unit-price 3-body hyperedges (shared-capacity flows)."""
    n, H = len(P), len(tris)
    nodes = n + H
    arcs = []  # (tail, head, hyperedge)
    for h, tri in enumerate(tris):
        c = n + h
        for v in tri:
            arcs.append((v, c, h)); arcs.append((c, v, h))
    arcs = np.array(arcs)
    A = len(arcs)
    s0, others = S[0], S[1:]
    K = len(others)
    nvar = H + K * A
    # conservation equalities
    rows, cols, vals, beq = [], [], [], []
    r0 = 0
    for k, t in enumerate(others):
        off = H + k * A
        # out - in at each node
        rows += list(r0 + arcs[:, 0]); cols += list(off + np.arange(A)); vals += [1.0] * A
        rows += list(r0 + arcs[:, 1]); cols += list(off + np.arange(A)); vals += [-1.0] * A
        b = np.zeros(nodes); b[s0] = 1; b[t] = -1
        beq += list(b)
        r0 += nodes
    Aeq = sp.csr_matrix((vals, (rows, cols)), shape=(r0, nvar))
    # capacities f <= r_h
    rows, cols, vals = [], [], []
    for k in range(K):
        off = H + k * A
        idx = np.arange(A)
        rows += list(k * A + idx); cols += list(off + idx); vals += [1.0] * A
        rows += list(k * A + idx); cols += list(arcs[:, 2]); vals += [-1.0] * A
    Aub = sp.csr_matrix((vals, (rows, cols)), shape=(K * A, nvar))
    c = np.r_[np.ones(H), np.zeros(K * A)]
    r = linprog(c, A_ub=Aub, b_ub=np.zeros(K * A), A_eq=Aeq, b_eq=np.array(beq),
                bounds=(0, None), method="highs")
    if not r.success:
        raise RuntimeError(r.message)
    return r.fun


t0 = time.time()
P = poisson_disc(900)
tri = Delaunay(P).simplices
# wire metric of the triangle resources (a GHZ_3 restricts to a wire between any two members)
E = set()
for t in tri:
    for a, b in itertools.combinations(sorted(t), 2):
        E.add((a, b))
E = np.array(sorted(E))
G = sp.coo_matrix((np.ones(len(E)), (E[:, 0], E[:, 1])), shape=(len(P), len(P))).tocsr()
hop = None
rows_a = []
for s in (0.6, 0.9):
    for rot in (0.0, 0.7):
        X = eq_triangle(s, rot)
        A3 = [nearest(P, x) for x in X]
        Dc = nearest(P, np.zeros(2))
        S3, S4 = A3, A3 + [Dc]
        lp3 = hyper_cut_lp(P, tri, S3)
        lp4 = hyper_cut_lp(P, tri, S4)
        Dh = shortest_path(G, directed=False, indices=S4)[:, S4]
        rows_a.append({"side": s, "rot": rot, "hyperLP_ABC": lp3, "hyperLP_ABCD": lp4,
                       "ratio_hyper": lp4 / lp3,
                       "wire(hop)_TSP/2_ABC": npz.tsp_length(Dh[:3, :3]) / 2,
                       "wire(hop)_TSP/2_ABCD": npz.tsp_length(Dh) / 2,
                       "ratio_wire_hop": npz.tsp_length(Dh) / npz.tsp_length(Dh[:3, :3]),
                       "euclid_prediction_ratio": float((2 + 2 / np.sqrt(3)) / 3)})
        print("(a)", rows_a[-1], f"{time.time() - t0:.0f}s", flush=True)
res["a_local_3body_resources"] = rows_a


# ============================================================ (b) interface-priced collective resource
def mincut_price(nnodes, edges, inside_sink, S):
    """min |delta(R)| over R containing S and avoiding the exterior (unit bonds)."""
    src, snk = nnodes, nnodes + 1
    big = 10 ** 6
    u = np.r_[edges[:, 0], edges[:, 1], [src] * len(S), list(inside_sink)]
    v = np.r_[edges[:, 1], edges[:, 0], S, [snk] * len(inside_sink)]
    cap = np.r_[np.ones(2 * len(edges), dtype=np.int64), [big] * len(S), [big] * len(inside_sink)]
    M = sp.csr_matrix((cap.astype(np.int32), (u, v)), shape=(nnodes + 2, nnodes + 2))
    return maximum_flow(M, src, snk).flow_value


# --- 2D: random Delaunay graph in the unit disc, exterior = rim
P2 = poisson_disc(20000)
E2 = set()
for t in Delaunay(P2).simplices:
    for a, b in itertools.combinations(sorted(t), 2):
        E2.add((a, b))
E2 = np.array(sorted(E2))
rim = np.nonzero(np.linalg.norm(P2, axis=1) > 0.97)[0]
price2 = lambda S: mincut_price(len(P2), E2, rim, S)  # noqa: E731
single = np.mean([price2([nearest(P2, rng.uniform(-0.4, 0.4, 2))]) for _ in range(10)])
wires = []
for s in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6):
    for _ in range(3):
        th = rng.uniform(0, np.pi)
        a = np.array([np.cos(th), np.sin(th)]) * s / 2
        wires.append((s, price2([nearest(P2, a), nearest(P2, -a)])))
wires = np.array(wires)
slope, icpt = np.polyfit(wires[:, 0], wires[:, 1], 1)  # price ~ icpt + slope * length
sigma2 = slope  # = 2*tension in our normalisation: wire = W(segment)*slope
b2 = {"single_site_price": float(single), "wire_fit_slope": float(slope), "wire_fit_intercept": float(icpt),
      "wire_fit_max_rel_resid": float(np.max(np.abs(wires[:, 1] - (icpt + slope * wires[:, 0])) / wires[:, 1]))}
# shared labels: normalised price (price - icpt)/slope vs mean width
sl = []
for k in (3, 4, 5, 6):
    for _ in range(8):
        X = rng.uniform(-0.45, 0.45, (k, 2))
        idx = [nearest(P2, x) for x in X]
        W = mean_width(P2[idx])
        p = price2(idx)
        D = np.linalg.norm(P2[idx][:, None] - P2[idx][None], axis=-1)
        sl.append({"k": k, "W": W, "norm_price": (p - icpt) / slope, "TSP/2": npz.tsp_length(D) / 2})
nw = np.array([[r["W"], r["norm_price"], r["TSP/2"]] for r in sl])
b2["shared_label_rel_dev_from_W_median"] = float(np.median(np.abs(nw[:, 1] / nw[:, 0] - 1)))
b2["shared_label_rel_dev_from_W_max"] = float(np.max(np.abs(nw[:, 1] / nw[:, 0] - 1)))
b2["shared_label_rel_dev_from_TSP2_median"] = float(np.median(np.abs(nw[:, 1] / nw[:, 2] - 1)))
inter = []
for s in (0.3, 0.5, 0.7):
    for rot in (0.0, 0.5, 1.0):
        X = eq_triangle(s, rot)
        A3 = [nearest(P2, x) for x in X]
        D0 = nearest(P2, np.zeros(2))
        p3, p4 = price2(A3), price2(A3 + [D0])
        inter.append({"side": s, "rot": rot, "price_ABC": int(p3), "price_ABCD": int(p4),
                      "norm_ratio": ((p4 - icpt) / slope) / ((p3 - icpt) / slope)})
b2["interior_site_equilateral_plus_centre"] = inter
# wire metric four-point test on 12 random sites
idx = [nearest(P2, x) for x in rng.uniform(-0.4, 0.4, (12, 2))]
Dw = np.array([[0 if i == j else price2([i, j]) for j in idx] for i in idx], float)
b2["wire_metric_cat0(12 sites)"] = cat0_four_point(Dw - np.where(np.eye(12) > 0, 0, icpt), max_quads=None)
res["b_interface_2D"] = b2
print("(b2)", json.dumps(b2, default=float)[:1500], flush=True)

# --- 3D: cubic lattice, exterior = outer shell
L = 34
ids = np.arange(L ** 3).reshape(L, L, L)
E3 = np.r_[np.c_[ids[:-1].ravel(), ids[1:].ravel()],
           np.c_[ids[:, :-1].ravel(), ids[:, 1:].ravel()],
           np.c_[ids[:, :, :-1].ravel(), ids[:, :, 1:].ravel()]]
shell = np.unique(np.r_[ids[0].ravel(), ids[-1].ravel(), ids[:, 0].ravel(), ids[:, -1].ravel(),
                        ids[:, :, 0].ravel(), ids[:, :, -1].ravel()])
c = L // 2
price3 = lambda pts: mincut_price(L ** 3, E3, shell, [ids[tuple(p)] for p in pts])  # noqa: E731
b3 = {"single_site_price": float(price3([(c, c, c)]))}
b3["wire_prices(len->price)"] = {s: float(price3([(c - s // 2, c, c), (c - s // 2 + s, c, c)])) for s in (2, 4, 8, 12, 16)}
tri3 = []
for s in (4, 8, 12, 16, 20):
    h = int(round(s * np.sqrt(3) / 2))
    A = (c - s // 2, c - h // 3, c)
    Bp = (c - s // 2 + s, c - h // 3, c)
    C = (c, c - h // 3 + h, c)
    D0 = (c, c, c)
    p3, p4 = price3([A, Bp, C]), price3([A, Bp, C, D0])
    tri3.append({"side": s, "price_ABC": float(p3), "price_ABCD": float(p4),
                 "ratio": float(p4 / p3)})
b3["equilateral_plus_centre"] = tri3
res["b_interface_3D_cubic"] = b3
print("(b3)", json.dumps(b3, default=float), flush=True)
json.dump(res, open(os.path.join(OUT, "multipartite_resources.json"), "w"), indent=2, default=float)
print("done", f"{time.time() - t0:.0f}s")
