"""Experiment 1 (quantum part): geometry candidates from geometry-free XXZ models.

For each coupling ensemble (no coordinates enter H) we compute
  d_J   : network wire metric, shortest path with wire price 1/|J_ij|
  d_I   : mutual-information distance  -log(I_ij / I_max)  (ground state, ED)
  tau   : infinite-temperature OTOC arrival time  (squared commutator of Z's)
and test each against the necessary conditions for a spectral wire metric
(triangle inequality, CAT(0) four-point inequality (4.5)), Euclidean embeddability,
the causal-consistency residual, and the 4-site mean-width residual of the network price.
"""
import itertools
import json
import os
import sys
import time

import numpy as np
from scipy.stats import spearmanr

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from sgeom import hamiltonians as hm  # noqa: E402
from sgeom import quantum as qm  # noqa: E402
from sgeom import metrics as mt  # noqa: E402
from sgeom import network_price as npz  # noqa: E402
from sgeom.meanwidth import mean_width, embed_metric  # noqa: E402

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "results")
os.makedirs(OUT, exist_ok=True)
N = int(os.environ.get("SGEOM_N", 10))
DELTA = 0.5
EPS_OTOC = 0.2

ensembles = {
    "ring (lattice control)": hm.ring(N),
    "grid 5x2 (lattice control)": hm.grid(5, 2) if N == 10 else hm.grid(N // 2, 2),
    "fully connected": hm.fully_connected(N),
    "random 3-regular": hm.random_regular(N, 3, seed=3),
    "random weighted (lognormal)": hm.random_weighted(N, 1.0, seed=4),
    "hierarchical (N=8)": hm.hierarchical(3, alpha=1.0),
    "random geometric 2D (hidden)": hm.random_geometric(N, 2, xi=0.2, seed=5),
}


def four_site_meanwidth_test(D):
    """For every 4-subset: embed D|S in R^3 (if Euclidean) and compare W with P_net = TSP/2."""
    eps, n_emb, n_tot = [], 0, 0
    Dm = mt.metric_closure(D)
    for S in itertools.combinations(range(len(D)), 4):
        n_tot += 1
        sub = Dm[np.ix_(S, S)]
        X, w = embed_metric(sub)
        if w.min() < -1e-9 * abs(w).max():
            continue
        n_emb += 1
        W = mean_width(X) if X.shape[1] > 0 else 0.0
        if W <= 0:
            continue
        eps.append((npz.tsp_length(sub) / 2 - W) / W)
    eps = np.array(eps)
    return {"frac_euclidean_quadruples": n_emb / n_tot,
            "frac_law_holds(eps<1e-6)": float(np.mean(eps < 1e-6)) if eps.size else None,
            "eps_median": float(np.median(eps)) if eps.size else None,
            "eps_max": float(eps.max()) if eps.size else None}


def diagnose(D, name):
    D = np.array(D, float)
    finite = np.isfinite(D).all()
    out = {"finite": bool(finite)}
    if not finite:
        return out
    out["triangle"] = mt.triangle_violations(D)
    Dc = mt.metric_closure(D)
    out["cat0_raw"] = mt.cat0_four_point(D, max_quads=None)
    out["cat0_closure"] = mt.cat0_four_point(Dc, max_quads=None)
    ed = mt.euclidean_defect(Dc)
    out["euclid_neg_mass"] = ed["neg_mass_ratio"]
    out["pr_dimension"] = ed["pr_dimension"]
    out["meanwidth_test"] = four_site_meanwidth_test(Dc)
    return out


results = {}
store = {}
for name, (J, pos) in ensembles.items():
    t0 = time.time()
    n = len(J)
    rng = np.random.default_rng(11)
    h = rng.uniform(-0.05, 0.05, n)
    H = hm.xxz_hamiltonian(J, DELTA, h)
    E0, psi, gap = qm.ground_state(H)
    I, S1 = qm.mutual_information_matrix(psi, n)
    Imax = I.max()
    with np.errstate(divide="ignore"):
        dI = -np.log(np.maximum(I, 1e-300) / Imax)
    np.fill_diagonal(dI, 0.0)
    dI[~np.isfinite(dI)] = np.inf
    dI[dI > 690] = np.inf  # numerically zero MI -> disconnected

    # OTOC: time window scaled by the typical coupling
    jscale = np.median(np.abs(J[J != 0]))
    times = np.linspace(0, 12.0 / jscale, 241)
    C = qm.otoc_matrix(H, n, times, "Z", n_vec=2, seed=7)
    tau = qm.arrival_times(C, times, EPS_OTOC)
    tau_s = 0.5 * (tau + tau.T)

    dJ = npz.shortest_path_metric(npz.lengths_from_couplings(J))

    res = {"N": n, "E0": float(E0), "gap": float(gap), "mean_S1": float(S1.mean()),
           "I_range": [float(I[I > 0].min()) if (I > 0).any() else 0.0, float(Imax)]}
    res["d_J"] = diagnose(dJ, "d_J")
    res["d_I"] = diagnose(dI, "d_I")
    res["tau"] = diagnose(tau_s, "tau")
    m = ~np.eye(n, dtype=bool)
    pairs = {"d_J": dJ, "d_I": dI, "tau": tau_s}
    if pos is not None:
        pairs["hidden Euclidean"] = np.linalg.norm(pos[:, None] - pos[None], axis=-1)
        res["hidden"] = diagnose(pairs["hidden Euclidean"], "hidden")
    corr = {}
    for a, b in itertools.combinations(pairs, 2):
        A, B = pairs[a][m], pairs[b][m]
        ok = np.isfinite(A) & np.isfinite(B)
        if ok.sum() > 3:
            corr[f"{a}~{b}"] = float(spearmanr(A[ok], B[ok])[0])
    res["spearman"] = corr
    for a in ("d_J", "d_I"):
        if np.isfinite(pairs[a]).all() and np.isfinite(tau_s).all():
            res[f"causal_residual({a},tau)"] = mt.causal_residual(pairs[a], tau_s)[0]
    res["seconds"] = time.time() - t0
    results[name] = res
    store[name] = {"J": J, "I": I, "dI": dI, "tau": tau_s, "dJ": dJ, "C": C, "times": times, "pos": pos}
    print(f"{name}: {res['seconds']:.1f}s  gap={gap:.3g}  spearman={corr}")

with open(os.path.join(OUT, "xxz_ensembles.json"), "w") as f:
    json.dump(results, f, indent=2, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
np.savez_compressed(os.path.join(OUT, "xxz_ensembles_raw.npz"),
                    **{f"{k}|{q}": v for k, d in store.items() for q, v in d.items() if v is not None})

# ------------------------------------------------------------------ figure
names = list(store)
fig, axes = plt.subplots(3, len(names), figsize=(3.1 * len(names), 8.6))
for c, name in enumerate(names):
    d = store[name]
    axes[0, c].imshow(d["J"], cmap="viridis")
    axes[0, c].set_title(name, fontsize=8)
    axes[0, c].set_xticks([]); axes[0, c].set_yticks([])
    axes[1, c].imshow(d["I"], cmap="magma")
    axes[1, c].set_xticks([]); axes[1, c].set_yticks([])
    m = ~np.eye(len(d["J"]), dtype=bool)
    x, y = d["dJ"][m], d["tau"][m]
    axes[2, c].scatter(x, y, s=6)
    axes[2, c].set_xlabel("d_J (network)", fontsize=8)
    if c == 0:
        axes[0, c].set_ylabel("couplings J_ij")
        axes[1, c].set_ylabel("mutual information I_ij")
        axes[2, c].set_ylabel("OTOC arrival τ_ij")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "fig_xxz_ensembles.png"), dpi=130)
print("done")
