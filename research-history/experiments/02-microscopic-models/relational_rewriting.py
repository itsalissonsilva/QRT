"""Probe 4: Wolfram-style relational rewriting with event tensors.

Rule (Wolfram 2020, a standard 2D-like example):
    {{x,y},{x,z}} -> {{x,z},{x,w},{y,w},{z,w}}        (w a new vertex)
Initial condition {{0,0},{0,0}}.  Each generation applies a maximal set of non-overlapping
matches, in an update order that we randomise to probe (statistical) causal invariance.

Measured:
  * spatial dimension of the final hypergraph (ball growth)
  * causal graph statistics; dependence on update order
  * HISTORY min-cuts: the history is a tensor network (events = tensors, causal links = bonds,
    final relations = open legs).  For any event tensors with qubit bonds, the Schmidt rank of
    the final state across a spatial region A satisfies log2 rank <= mincut_history(A)
    (a flattening-rank spectral point bounded by the history), with equality for generic
    random event tensors of large bond dimension.  We test area law vs volume law.
"""
import json
import os
import sys
from collections import defaultdict

import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import maximum_flow, shortest_path, connected_components

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)


def evolve(G, seed=None):
    rng = np.random.default_rng(seed)
    tail, head, creator, alive = [0, 0], [0, 0], [-1, -1], [True, True]
    out = defaultdict(list)
    out[0] = [0, 1]
    nv = 1
    ev_gen, ev_parents, ev_in, ev_out = [], [], [], []
    for g in range(G):
        verts = list(out.keys())
        if seed is None:
            verts.sort()
        else:
            rng.shuffle(verts)
        used = set()
        matches = []
        for x in verts:
            es = [e for e in out[x] if alive[e] and e not in used]
            if seed is not None:
                rng.shuffle(es)
            for k in range(0, len(es) - 1, 2):
                matches.append((es[k], es[k + 1]))
                used.update((es[k], es[k + 1]))
        if not matches:
            break
        for e1, e2 in matches:
            x, y, z = tail[e1], head[e1], head[e2]
            w = nv; nv += 1
            eid = len(ev_gen)
            ev_gen.append(g)
            ev_parents.append([creator[e1], creator[e2]])
            ev_in.append([e1, e2])
            alive[e1] = alive[e2] = False
            outs = []
            for a, b in ((x, z), (x, w), (y, w), (z, w)):
                tail.append(a); head.append(b); creator.append(eid); alive.append(True)
                out[a].append(len(tail) - 1)
                outs.append(len(tail) - 1)
            ev_out.append(outs)
        for v in list(out.keys()):
            out[v] = [e for e in out[v] if alive[e]]
    alive_ids = [i for i, a in enumerate(alive) if a]
    return dict(tail=np.array(tail), head=np.array(head), creator=np.array(creator),
                alive=np.array(alive_ids), nv=nv, ev_gen=np.array(ev_gen), ev_parents=ev_parents)


def spatial_graph(H):
    t, h = H["tail"][H["alive"]], H["head"][H["alive"]]
    m = t != h
    A = sp.coo_matrix((np.ones(m.sum()), (t[m], h[m])), shape=(H["nv"], H["nv"])).tocsr()
    return ((A + A.T) > 0).astype(float)


def ball_dimension(A, n_centres=25, seed=0):
    rng = np.random.default_rng(seed)
    ncomp, lab = connected_components(A, directed=False)
    big = np.argmax(np.bincount(lab))
    nodes = np.nonzero(lab == big)[0]
    cent = rng.choice(nodes, min(n_centres, len(nodes)), replace=False)
    D = shortest_path(A, directed=False, unweighted=True, indices=cent)
    rmax = int(np.nanmax(D[np.isfinite(D)]))
    rs = np.arange(1, rmax + 1)
    V = np.array([np.mean((D <= r).sum(1)) for r in rs])
    ok = (V > 10) & (V < 0.2 * len(nodes))
    if ok.sum() < 3:
        return np.nan, rs, V
    slope = np.polyfit(np.log(rs[ok]), np.log(V[ok]), 1)[0]
    return float(slope), rs, V


def history_mincut(H, region_edges):
    """Min number of history bonds separating the open legs in region from the others."""
    ne = len(H["ev_gen"])
    alive = H["alive"]
    regset = set(region_edges.tolist())
    # nodes: events 0..ne-1, initial-state node ne, source ne+1, sink ne+2
    INIT, SRC, SNK = ne, ne + 1, ne + 2
    u, v = [], []
    for e, ps in enumerate(H["ev_parents"]):
        for p in ps:
            q = INIT if p < 0 else p
            u.append(q); v.append(e)
    u = np.array(u); v = np.array(v)
    # open legs: final edge -> its creator, capacity 1, attached to source or sink
    cr = H["creator"][alive]
    cr = np.where(cr < 0, INIT, cr)
    inA = np.array([e in regset for e in alive])
    big = 10 ** 6
    # leg capacity 1 between creator and terminal: aggregate per creator
    capA = np.bincount(cr[inA], minlength=ne + 1)
    capB = np.bincount(cr[~inA], minlength=ne + 1)
    rows = list(u) + list(v)
    cols = list(v) + list(u)
    caps = [1] * (2 * len(u))
    nzA = np.nonzero(capA)[0]
    nzB = np.nonzero(capB)[0]
    rows += [SRC] * len(nzA) + list(nzB)
    cols += list(nzA) + [SNK] * len(nzB)
    caps += list(capA[nzA]) + list(capB[nzB])
    M = sp.coo_matrix((np.array(caps, dtype=np.int32), (rows, cols)), shape=(ne + 3, ne + 3)).tocsr()
    return maximum_flow(M, SRC, SNK).flow_value


if __name__ == "__main__":
    res = {}
    G = 12
    runs = {"canonical": None, "random1": 1, "random2": 2, "random3": 3}
    hists = {}
    for name, seed in runs.items():
        H = evolve(G, seed)
        hists[name] = H
        A = spatial_graph(H)
        dim, rs, V = ball_dimension(A, seed=5)
        deg = np.asarray(A.sum(1)).ravel()
        deg = deg[deg > 0]
        ev_per_gen = np.bincount(H["ev_gen"]).tolist()
        res[name] = {"n_vertices": int(H["nv"]), "n_edges": int(len(H["alive"])), "n_events": int(len(H["ev_gen"])),
                     "events_per_generation": ev_per_gen, "spatial_ball_dimension": dim,
                     "degree_hist": np.bincount(deg.astype(int)).tolist()[:12]}
        print(name, json.dumps(res[name])[:400], flush=True)

    # history min-cut scaling on the canonical run: balls in the spatial graph
    H = hists["random1"]
    A = spatial_graph(H)
    t, h = H["tail"][H["alive"]], H["head"][H["alive"]]
    rng = np.random.default_rng(7)
    ncomp, lab = connected_components(A, directed=False)
    nodes = np.nonzero(lab == np.argmax(np.bincount(lab)))[0]
    rows = []
    for c in rng.choice(nodes, 6, replace=False):
        dist = shortest_path(A, directed=False, unweighted=True, indices=[c])[0]
        for r in range(1, 9):
            inball = dist <= r
            reg = H["alive"][inball[t] & inball[h]]
            if len(reg) == 0 or len(reg) > len(H["alive"]) / 2:
                continue
            bnd = int(np.sum(inball[t] ^ inball[h]))
            cut = history_mincut(H, reg)
            rows.append({"r": r, "volume_edges": int(len(reg)), "boundary_edges": bnd, "history_mincut": int(cut)})
    rows_arr = np.array([[x["volume_edges"], x["boundary_edges"], x["history_mincut"]] for x in rows], float)
    ok = rows_arr[:, 2] > 0
    fit_vol = np.polyfit(np.log(rows_arr[ok, 0]), np.log(rows_arr[ok, 2]), 1)[0]
    fit_bnd = np.polyfit(np.log(rows_arr[ok, 1]), np.log(rows_arr[ok, 2]), 1)[0]
    res["history_mincut_balls"] = {"rows": rows, "loglog_slope_vs_volume": float(fit_vol),
                                   "loglog_slope_vs_boundary": float(fit_bnd),
                                   "median_mincut/boundary": float(np.median(rows_arr[ok, 2] / rows_arr[ok, 1])),
                                   "median_mincut/volume": float(np.median(rows_arr[ok, 2] / rows_arr[ok, 0]))}
    print(json.dumps(res["history_mincut_balls"], default=float)[:800])
    json.dump(res, open(os.path.join(OUT, "relational_rewriting.json"), "w"), indent=2, default=float)
