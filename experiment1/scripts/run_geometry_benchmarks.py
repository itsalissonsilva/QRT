"""Benchmark A: does the asymptotic *network* price of a shared label obey the mean-width law?

For sites in Euclidean space with wire price = Euclidean length:
    max(W(S), cutLP(S))  <=  P_net(Delta_S)  <=  TSP(S)/2
We report the mean-width residual interval
    eps_lo = (max(W,cutLP) - W)/W ,  eps_hi = (TSP/2 - W)/W
(eps_lo > 0 is a *proof* that the mean-width law fails for that S).
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from sgeom.meanwidth import mean_width  # noqa: E402
from sgeom import network_price as npz  # noqa: E402
from scipy.spatial import ConvexHull  # noqa: E402

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "results")
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(2026)


def dist(X):
    return np.linalg.norm(X[:, None] - X[None], axis=-1)


def convex_position_2d(X):
    return len(ConvexHull(X).vertices) == len(X)


def analyse(X):
    D = dist(X)
    W = mean_width(X)
    c = npz.cut_lp(D)
    t = npz.tsp_length(D) / 2
    return W, c, t


results = {}

# ------------------------------------------------------------------ A1: random planar sets
rows = []
for k in range(4, 9):
    for _ in range(300 if k <= 6 else 120):
        X = rng.random((k, 2))
        W, c, t = analyse(X)
        rows.append({"k": k, "convex": bool(convex_position_2d(X)), "W": W, "cutLP": c, "TSPh": t,
                     "eps_lo": (max(W, c) - W) / W, "eps_hi": (t - W) / W})
A1 = {}
for k in range(4, 9):
    for cv in (True, False):
        sel = [r for r in rows if r["k"] == k and r["convex"] == cv]
        if not sel:
            continue
        lo = np.array([r["eps_lo"] for r in sel])
        hi = np.array([r["eps_hi"] for r in sel])
        A1[f"k={k},convex={cv}"] = {
            "n": len(sel), "frac_proven_violation(eps_lo>1e-9)": float(np.mean(lo > 1e-9)),
            "eps_lo_median": float(np.median(lo)), "eps_lo_max": float(lo.max()),
            "eps_hi_median": float(np.median(hi)), "eps_hi_max": float(hi.max())}
results["A1_planar"] = A1

# ------------------------------------------------------------------ A2: 4-point Sylvester + interior increment
n4 = 4000
nonconvex = 0
incr_ok = 0
incr_rows = []
for _ in range(n4):
    X = rng.random((4, 2))
    if convex_position_2d(X):
        continue
    nonconvex += 1
    hull = ConvexHull(X).vertices
    z = [i for i in range(4) if i not in hull][0]
    T = X[hull]
    D = dist(X)
    W = mean_width(T)  # = W(X)
    t = npz.tsp_length(D) / 2
    # predicted increment: min over hull edges ab of (|az|+|zb|-|ab|)/2
    pred = min((D[a, z] + D[z, b] - D[a, b]) / 2 for a, b in ((hull[0], hull[1]), (hull[1], hull[2]),
                                                              (hull[0], hull[2])))
    incr_rows.append((W, t - W, pred))
    incr_ok += abs((t - W) - pred) < 1e-9
results["A2_four_points_square"] = {
    "n": n4, "fraction_nonconvex": nonconvex / n4, "Sylvester_prediction": 11 / 36,
    "increment_equals_half_detour_fraction": incr_ok / max(nonconvex, 1),
    "eps_median_nonconvex": float(np.median([d / w for w, d, _ in incr_rows])),
    "eps_mean_all_quadruples": float(np.sum([d / w for w, d, _ in incr_rows]) / n4)}

# ------------------------------------------------------------------ A3: random sets in R^d
A3 = {}
eps_by_dim = {}
for d in (2, 3, 4, 6):
    for k in (4, 5, 6):
        lo_l, hi_l = [], []
        for _ in range(150):
            X = rng.standard_normal((k, d))
            W, c, t = analyse(X)
            lo_l.append((max(W, c) - W) / W)
            hi_l.append((t - W) / W)
        lo, hi = np.array(lo_l), np.array(hi_l)
        A3[f"d={d},k={k}"] = {"frac_proven_violation": float(np.mean(lo > 1e-9)),
                              "eps_lo_median": float(np.median(lo)), "eps_hi_median": float(np.median(hi)),
                              "frac_cutLP_gt_W": float(np.mean(lo > 1e-9))}
        if k == 4:
            eps_by_dim[d] = hi.tolist()
results["A3_gaussian_clouds"] = A3

# ------------------------------------------------------------------ A4: regular simplices
A4 = {}
for k in range(2, 11):
    X = np.eye(k) / np.sqrt(2)  # edge length 1, lives in a (k-1)-dim affine plane
    W = mean_width(X, n_samples=3_000_000)
    D = dist(X)
    c = npz.cut_lp(D)
    t = npz.tsp_length(D) / 2
    A4[k] = {"W": W, "cutLP": c, "TSP_half": t, "ratio_Pnet_over_W": c / W}
results["A4_regular_simplex"] = A4

with open(os.path.join(OUT, "geometry_benchmarks.json"), "w") as f:
    json.dump(results, f, indent=2)

# ------------------------------------------------------------------ figures
fig, ax = plt.subplots(1, 3, figsize=(15, 4.4))
cv = [r for r in rows if r["convex"]]
nc = [r for r in rows if not r["convex"]]
ax[0].scatter([r["W"] for r in cv], [r["cutLP"] for r in cv], s=8, c="#1f77b4", label="convex position")
ax[0].scatter([r["W"] for r in nc], [r["cutLP"] for r in nc], s=8, c="#d62728", label="interior point(s)")
m = max(r["TSPh"] for r in rows)
ax[0].plot([0, m], [0, m], "k--", lw=1, label="mean-width law")
ax[0].set_xlabel("mean width W(S)")
ax[0].set_ylabel("lower bound on network price (cut LP)")
ax[0].set_title("Planar sites, 4-8 terminals")
ax[0].legend(frameon=False, fontsize=8)

for d, eps in eps_by_dim.items():
    ax[1].hist(eps, bins=30, histtype="step", lw=1.5, label=f"d={d}")
ax[1].set_xlabel("ε_W = (P_net − W)/W   (4 sites, P_net = TSP/2 exactly)")
ax[1].set_ylabel("count")
ax[1].set_title("Mean-width residual vs ambient dimension")
ax[1].legend(frameon=False)

ks = sorted(A4)
ax[2].plot(ks, [A4[k]["cutLP"] for k in ks], "o-", label="network price (= k/2)")
ax[2].plot(ks, [A4[k]["W"] for k in ks], "s-", label="mean width W")
ax[2].set_xlabel("k (regular simplex, unit edges)")
ax[2].set_ylabel("price of a shared bit")
ax[2].set_title("Shared label on a regular simplex")
ax[2].legend(frameon=False)
plt.tight_layout()
plt.savefig(os.path.join(OUT, "fig_geometry_benchmarks.png"), dpi=140)
print(json.dumps(results, indent=1)[:6000])
