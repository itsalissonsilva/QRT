"""Benchmark B: large-N geometry of the *network* wire metric of Model A coupling ensembles.

The asymptotic network price of a wire is the shortest path with price 1/|J| (classical to
compute), so this part scales to N ~ 500 with no quantum simulation.  For each ensemble:
  * emergent dimension: volume growth (Hausdorff) and heat-kernel spectral dimension
  * CAT(0) four-point inequality (4.5) violation rate (necessary for a spectral wire metric)
  * Euclidean defect of classical MDS
  * 4-site mean-width residual of the network price on Euclidean-embeddable quadruples
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from sgeom import hamiltonians as hm  # noqa: E402
from sgeom import metrics as mt  # noqa: E402
from sgeom import network_price as npz  # noqa: E402
from sgeom.meanwidth import mean_width, embed_metric  # noqa: E402

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "results")
rng = np.random.default_rng(99)

ens = {
    "ring N=400": hm.ring(400),
    "grid 20x20": hm.grid(20, 20),
    "random geometric 2D N=400": hm.random_geometric(400, 2, xi=0.03, cutoff=0.1, seed=1),
    "random geometric 3D N=512": hm.random_geometric(512, 3, xi=0.05, cutoff=0.17, seed=2),
    "random 3-regular N=400": hm.random_regular(400, 3, seed=3),
    "hierarchical N=512": hm.hierarchical(9, alpha=1.0),
    "random weighted complete N=400": hm.random_weighted(400, 1.0, seed=4),
}


def mw_test(D, n_quads=1500):
    eps, n_emb = [], 0
    n = len(D)
    for _ in range(n_quads):
        S = rng.choice(n, 4, replace=False)
        sub = D[np.ix_(S, S)]
        X, w = embed_metric(sub)
        if w.min() < -1e-9 * abs(w).max():
            continue
        n_emb += 1
        W = mean_width(X)
        eps.append((npz.tsp_length(sub) / 2 - W) / W)
    eps = np.array(eps)
    return {"frac_euclidean_quadruples": n_emb / n_quads,
            "frac_law_holds(eps<1e-6)": float(np.mean(eps < 1e-6)) if eps.size else None,
            "eps_median": float(np.median(eps)) if eps.size else None}


results = {}
curves = {}
for name, (J, pos) in ens.items():
    D = npz.shortest_path_metric(npz.lengths_from_couplings(J))
    if not np.isfinite(D).all():
        print(name, "disconnected; skipping")
        continue
    dh, vg = mt.volume_growth_dimension(D)
    sig, ds, p = mt.spectral_dimension(J)
    mid = (sig > 2) & (sig < 50)
    ed = mt.euclidean_defect(D)
    res = {"hausdorff_dim": dh,
           "spectral_dim_median(2<s<50)": float(np.median(ds[mid])),
           "cat0": mt.cat0_four_point(D, max_quads=20000),
           "euclid_neg_mass": ed["neg_mass_ratio"], "pr_dimension": ed["pr_dimension"],
           "meanwidth_test": mw_test(D)}
    if pos is not None:
        Dtrue = np.linalg.norm(pos[:, None] - pos[None], axis=-1)
        m = ~np.eye(len(D), dtype=bool)
        res["corr(d_J, hidden distance)"] = float(np.corrcoef(D[m], Dtrue[m])[0, 1])
    results[name] = res
    curves[name] = (vg, (sig, ds))
    print(name, json.dumps(res, default=float)[:400], flush=True)

with open(os.path.join(OUT, "network_geometry_largeN.json"), "w") as f:
    json.dump(results, f, indent=2, default=float)

fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
for name, (vg, (sig, ds)) in curves.items():
    if vg is not None:
        rs, V = vg
        ax[0].loglog(rs, V, "o-", ms=3, label=name)
    ax[1].semilogx(sig, ds, lw=1.5, label=name)
ax[0].set_xlabel("r (network price)"); ax[0].set_ylabel("mean ball volume V(r)")
ax[0].set_title("Volume growth of network-price balls")
ax[1].set_xlabel("diffusion time σ"); ax[1].set_ylabel("spectral dimension d_s(σ)")
ax[1].set_ylim(0, 8)
ax[1].set_title("Heat-kernel spectral dimension")
ax[1].legend(fontsize=7, frameon=False)
plt.tight_layout()
plt.savefig(os.path.join(OUT, "fig_network_geometry_largeN.png"), dpi=130)
print("done")
