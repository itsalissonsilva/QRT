"""WP3B-B5: geometric response to matter in a relational rewriting model.

Geometry rule (vacuum relations only):  {{x,y}0,{x,z}0} -> {{x,z}0,{x,w}0,{y,w}0,{z,w}0}
Matter rule (token hops along relations): {{x,y}m,{y,z}0} -> {{x,y}0,{y,z}m}
Both rules compete for the same relations inside each maximal update; no coupling constant
is introduced.  Species A hops whenever matched; species B accepts a match with probability
1/2 (but still occupies the relations it matched, as an attempted interaction).
Independent matter 'energy' density: matter activity = matter events per token per generation.

Measured (generations g0..G after seeding K tokens):
  * local lapse  = geometry-event rate per vertex near matter / far from matter
  * global expansion deficit versus K (linear response)
  * volume deficit of balls around matter-visited vertices in the final slice
  * Ollivier-Ricci curvature near / far from matter
"""
import json
import os
import sys

import networkx as nx
import numpy as np
from scipy.sparse.csgraph import shortest_path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from common.rewriting import History, Rule  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)

GEO = Rule([("x", "y"), ("x", "z")], [("x", "z"), ("x", "w"), ("y", "w"), ("z", "w")], "geo",
           lhs_labels=[0, 0], rhs_labels=[0, 0, 0, 0])


def matter_rule(p):
    return Rule([("x", "y"), ("y", "z")], [("x", "y"), ("y", "z")], "matter",
                lhs_labels=[1, 0], rhs_labels=[0, 1], p_accept=p)


def run_with_matter(K, p_accept, seed, g0=9, G=13, r_near=1):
    rng = np.random.default_rng(seed)
    H = History([(0, 0), (0, 0)])
    for g in range(g0):
        H.generation([GEO], g, rng)
    alive = H.alive_ids()
    for e in rng.choice(alive, K, replace=False) if K else []:
        H.label[e] = 1
    near_rates, far_rates, activity, visited = [], [], [], set()
    for g in range(g0, G):
        alive = H.alive_ids()
        mat = [e for e in alive if H.label[e] == 1]
        A = H.spatial_graph()
        if mat:
            src = sorted({H.tail[e] for e in mat} | {H.head[e] for e in mat})
            D = shortest_path(A, directed=False, unweighted=True, indices=src)
            dmin = D.min(axis=0)
        else:
            dmin = np.full(H.nv, np.inf)
        verts = np.unique(np.r_[np.array(H.tail)[alive], np.array(H.head)[alive]])
        near = set(v for v in verts if dmin[v] <= r_near)
        far = set(verts) - near
        n_before = len(H.ev_gen)
        rules = [GEO, matter_rule(p_accept)] if K else [GEO]
        H.generation(rules, g, rng)
        geo_sites = [H.tail[H.ev_in[e][0]] for e in range(n_before, len(H.ev_gen)) if H.ev_rule[e] == "geo"]
        n_mat = sum(1 for e in range(n_before, len(H.ev_gen)) if H.ev_rule[e] == "matter")
        for e in range(n_before, len(H.ev_gen)):
            if H.ev_rule[e] == "matter":
                for ed in H.ev_out[e]:
                    visited.update((H.tail[ed], H.head[ed]))
        outdeg = {}
        for e in alive:
            if H.label[e] == 0:
                outdeg[H.tail[e]] = outdeg.get(H.tail[e], 0) + 1
        cap_near = sum(outdeg.get(v, 0) // 2 for v in near)
        cap_far = sum(outdeg.get(v, 0) // 2 for v in far)
        if near and cap_near:
            near_rates.append(sum(1 for x in geo_sites if x in near) / cap_near)
        far_rates.append(sum(1 for x in geo_sites if x in far) / max(cap_far, 1))
        activity.append(n_mat / K if K else 0.0)
    return H, np.array(near_rates), np.array(far_rates), np.array(activity), visited


def ball_profile(G, centres, rmax=5):
    out = []
    for c in centres:
        d = nx.single_source_shortest_path_length(G, c, cutoff=rmax)
        cnt = np.bincount(list(d.values()), minlength=rmax + 1)
        out.append(np.cumsum(cnt))
    return np.mean(out, axis=0)


res = {}
for species, p in (("A (always hops)", 1.0), ("B (hops w.p. 1/2)", 0.5)):
    for K in (0, 10, 20, 40):
        rows = []
        for seed in range(5):
            H, nr, fr, act, visited = run_with_matter(K, p, seed)
            G = nx.from_scipy_sparse_array(H.spatial_graph())
            G = G.subgraph(max(nx.connected_components(G), key=len)).copy()
            vis = [v for v in visited if v in G]
            rng = np.random.default_rng(100 + seed)
            ctrl = list(rng.choice(list(G.nodes()), 40, replace=False))
            row = {"geo_events_total": int(sum(1 for r in H.ev_rule if r == "geo")),
                   "lapse_near/far(capacity-normalised)": float(nr.mean() / fr.mean()) if K and len(nr) else None,
                   "matter_activity": float(act.mean()) if K else 0.0}
            if K and len(vis) >= 5:
                pick = list(rng.choice(vis, min(40, len(vis)), replace=False))
                vm = ball_profile(G, pick)
                vc = ball_profile(G, ctrl)
                row["ball_volume_ratio_r3,r5(matter/control)"] = [float(vm[3] / vc[3]), float(vm[5] / vc[5])]
                # degree-matched control: for each matter vertex pick a non-visited vertex of equal degree
                deg = dict(G.degree())
                pool = {}
                for v in G.nodes():
                    if v not in visited:
                        pool.setdefault(deg[v], []).append(v)
                dm = [rng.choice(pool[deg[v]]) for v in pick if deg[v] in pool]
                if len(dm) >= 5:
                    vd = ball_profile(G, dm)
                    vm2 = ball_profile(G, [v for v in pick if deg[v] in pool])
                    row["ball_volume_ratio_r3,r5(matter/degree-matched)"] = [float(vm2[3] / vd[3]), float(vm2[5] / vd[5])]
            rows.append(row)
        agg = {"geo_events_mean": float(np.mean([r["geo_events_total"] for r in rows])),
               "geo_events_sd": float(np.std([r["geo_events_total"] for r in rows]))}
        if K:
            lap = [r["lapse_near/far(capacity-normalised)"] for r in rows if r["lapse_near/far(capacity-normalised)"] is not None]
            agg["lapse_mean"] = float(np.mean(lap)); agg["lapse_sem"] = float(np.std(lap) / np.sqrt(len(lap)))
            agg["matter_activity"] = float(np.mean([r["matter_activity"] for r in rows]))
            bv = np.array([r["ball_volume_ratio_r3,r5(matter/control)"] for r in rows if "ball_volume_ratio_r3,r5(matter/control)" in r])
            agg["ball_volume_ratio_r3,r5"] = bv.mean(0).tolist() if len(bv) else None
            bd = np.array([r["ball_volume_ratio_r3,r5(matter/degree-matched)"] for r in rows if "ball_volume_ratio_r3,r5(matter/degree-matched)" in r])
            agg["ball_volume_ratio_r3,r5_degree_matched"] = bd.mean(0).tolist() if len(bd) else None
            agg["ball_volume_ratio_degree_matched_sem"] = (bd.std(0) / np.sqrt(len(bd))).tolist() if len(bd) else None
        res[f"{species}, K={K}"] = agg
        print(species, K, json.dumps(agg), flush=True)

# linear response and universality: expansion deficit per unit matter activity
base = res["A (always hops), K=0"]["geo_events_mean"]
lin = {}
for species in ("A (always hops)", "B (hops w.p. 1/2)"):
    xs, ys = [], []
    for K in (10, 20, 40):
        a = res[f"{species}, K={K}"]
        xs.append(K * a["matter_activity"]); ys.append(base - a["geo_events_mean"])
        lin.setdefault(species, {})[f"K={K}"] = {"activity_total_per_gen": K * a["matter_activity"],
                                                 "expansion_deficit": base - a["geo_events_mean"],
                                                 "deficit_per_token": (base - a["geo_events_mean"]) / K}
    slope = np.polyfit(xs, ys, 1)
    lin[species]["deficit_vs_activity_slope"] = float(slope[0])
res["linear_response_and_universality"] = lin
print(json.dumps(lin, indent=1))
json.dump(res, open(os.path.join(OUT, "matter_response.json"), "w"), indent=2)
