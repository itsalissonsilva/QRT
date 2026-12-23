"""Probe 4c: is the interior-site obstruction weaker when shared labels are priced through the
history (hyperbolic bulk) rather than through the spatial slice?

For triples A,B,C of final vertices that are far apart in the spatial graph, let D be their
spatial 1-median (the most 'interior' vertex).  Network prices of shared labels on <= 4 sites
equal TSP/2 in the metric of the resource network (Theorem B, WP1).  Compare
    spatial increment  = TSP_space(ABCD)/TSP_space(ABC) - 1
    history increment  = TSP_hist (ABCD)/TSP_hist (ABC) - 1
where the history metric is the undirected distance through the event (causal) network,
joining each vertex to the event that created it.
"""
import json
import os
import sys

import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import shortest_path, connected_components

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "01-spectral-geometry"))
from relational_rewriting import evolve, spatial_graph  # noqa: E402
from sgeom import network_price as npz  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "results")
H = evolve(12, seed=1)
A = spatial_graph(H)
nv = H["nv"]
ne = len(H["ev_gen"])
# history network: events + vertices; vertex w is created by the event that introduced it.
# Vertex creation: vertex ids grow with events (w = nv at event time); vertex 0 is initial.
creator_of_vertex = np.full(nv, -1)
for eid in range(ne):
    creator_of_vertex[eid + 1] = eid  # evolve() creates vertex (eid+1) at event eid
u, v = [], []
for e, ps in enumerate(H["ev_parents"]):
    for p in ps:
        if p >= 0:
            u.append(p); v.append(e)
# nodes: events 0..ne-1, vertices ne..ne+nv-1 attached to creator event (initial vertex -> event 0)
for w in range(nv):
    u.append(max(creator_of_vertex[w], 0)); v.append(ne + w)
Hn = sp.coo_matrix((np.ones(len(u)), (u, v)), shape=(ne + nv, ne + nv)).tocsr()
ncomp, lab = connected_components(A, directed=False)
nodes = np.nonzero(lab == np.argmax(np.bincount(lab)))[0]
rng = np.random.default_rng(5)
rows = []
tries = 0
while len(rows) < 40 and tries < 4000:
    tries += 1
    S = rng.choice(nodes, 3, replace=False)
    Ds = shortest_path(A, directed=False, unweighted=True, indices=S)
    if min(Ds[0, S[1]], Ds[0, S[2]], Ds[1, S[2]]) < 8:
        continue
    tot = Ds.sum(0)
    tot[~np.isfinite(tot)] = np.inf
    tot[S] = np.inf
    D = int(np.argmin(tot))
    S4 = list(S) + [D]
    Dsp = shortest_path(A, directed=False, unweighted=True, indices=S4)[:, S4]
    Dh = shortest_path(Hn, directed=False, unweighted=True, indices=[ne + s for s in S4])[:, [ne + s for s in S4]]
    sp_inc = npz.tsp_length(Dsp) / npz.tsp_length(Dsp[:3, :3]) - 1
    hi_inc = npz.tsp_length(Dh) / npz.tsp_length(Dh[:3, :3]) - 1
    rows.append({"spatial_sides": [float(Dsp[0, 1]), float(Dsp[1, 2]), float(Dsp[0, 2])],
                 "history_sides": [float(Dh[0, 1]), float(Dh[1, 2]), float(Dh[0, 2])],
                 "spatial_increment": float(sp_inc), "history_increment": float(hi_inc)})
si = np.array([r["spatial_increment"] for r in rows])
hi = np.array([r["history_increment"] for r in rows])
res = {"n": len(rows), "spatial_increment_median": float(np.median(si)), "spatial_increment_mean": float(si.mean()),
       "history_increment_median": float(np.median(hi)), "history_increment_mean": float(hi.mean()),
       "fraction_history_increment_zero": float(np.mean(hi < 1e-12)),
       "fraction_spatial_increment_zero": float(np.mean(si < 1e-12)), "rows": rows}
print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=1))
json.dump(res, open(os.path.join(OUT, "history_interior_test.json"), "w"), indent=2)
