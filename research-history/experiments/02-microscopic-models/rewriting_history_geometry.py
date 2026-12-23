"""Probe 4b: geometry of the history (causal) network versus the spatial slice.

For pairs of final relations, compare the spatial graph distance between them with the
undirected distance between their creator events through the history network.  In an
expanding rewriting universe the history acts as a 'bulk': if history distances grow like
log(spatial distance), the history is hyperbolic (MERA / AdS-like) with the current slice as
its boundary.
"""
import json
import os
import sys

import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import shortest_path, connected_components

sys.path.insert(0, os.path.dirname(__file__))
from relational_rewriting import evolve, spatial_graph  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "results")
H = evolve(12, seed=1)
A = spatial_graph(H)
ne = len(H["ev_gen"])
u, v = [], []
for e, ps in enumerate(H["ev_parents"]):
    for p in ps:
        if p >= 0:
            u.append(p); v.append(e)
C = sp.coo_matrix((np.ones(len(u)), (u, v)), shape=(ne, ne)).tocsr()
rng = np.random.default_rng(3)
alive = H["alive"]
tails = H["tail"][alive]
creators = H["creator"][alive]
ok = creators >= 0
idx = rng.choice(np.nonzero(ok)[0], 60, replace=False)
Ds = shortest_path(A, directed=False, unweighted=True, indices=tails[idx])[:, tails[idx]]
Dc = shortest_path(C, directed=False, unweighted=True, indices=creators[idx])[:, creators[idx]]
iu = np.triu_indices(len(idx), 1)
ds, dc = Ds[iu], Dc[iu]
m = np.isfinite(ds) & np.isfinite(dc) & (ds > 0)
ds, dc = ds[m], dc[m]
lin = np.polyfit(ds, dc, 1)
lg = np.polyfit(np.log(ds), dc, 1)
r_lin = np.corrcoef(ds, dc)[0, 1]
r_log = np.corrcoef(np.log(ds), dc)[0, 1]
bins = {}
for s_, c_ in zip(ds, dc):
    bins.setdefault(int(s_), []).append(c_)
table = {k: float(np.mean(v)) for k, v in sorted(bins.items())}
res = {"pairs": int(m.sum()), "corr(history, spatial)": float(r_lin), "corr(history, log spatial)": float(r_log),
       "linear_fit": lin.tolist(), "log_fit": lg.tolist(), "mean_history_distance_by_spatial_distance": table,
       "max_spatial": float(ds.max()), "max_history": float(dc.max())}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(OUT, "rewriting_history_geometry.json"), "w"), indent=2)
