"""Post-process results/xxz_ensembles_raw.npz.

Recomputes the mutual-information distance with the physical normalisation
I0 = 2 bits (the two-qubit maximum): d_I = -log2(I/2).  With I0 = max_ij I_ij, as in the
first pass, the strongest pair always sits at distance 0, which collapses
translation-invariant models.  Writes results/xxz_summary.json and a markdown table.
"""
import itertools
import json
import os
import sys

import numpy as np
from scipy.stats import spearmanr

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.stdout.reconfigure(encoding="utf-8")
from sgeom import metrics as mt  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "results")
raw = np.load(os.path.join(OUT, "xxz_ensembles_raw.npz"), allow_pickle=True)
names = sorted({k.split("|")[0] for k in raw.files}, key=lambda s: list(raw.files).index(s + "|J"))
summary = {}
rows = []
for name in names:
    g = {k.split("|")[1]: raw[k] for k in raw.files if k.startswith(name + "|")}
    I, tau, dJ = g["I"], g["tau"], g["dJ"]
    n = len(I)
    with np.errstate(divide="ignore"):
        dI = -np.log2(np.clip(I, 1e-300, None) / 2.0)
    np.fill_diagonal(dI, 0)
    dI[dI > 900] = np.inf
    m = ~np.eye(n, dtype=bool)
    out = {}
    cands = {"d_J": dJ, "d_I(I0=2)": dI, "tau": tau}
    if "pos" in g:
        cands["hidden"] = np.linalg.norm(g["pos"][:, None] - g["pos"][None], axis=-1)
    for key, D in cands.items():
        if not np.isfinite(D).all():
            out[key] = {"finite": False}
            continue
        Dc = mt.metric_closure(D)
        out[key] = {"triangle_viol": mt.triangle_violations(D)["fraction"],
                    "cat0_viol(closure)": mt.cat0_four_point(Dc, max_quads=None)["quad_fraction"],
                    "neg_mass(closure)": mt.euclidean_defect(Dc)["neg_mass_ratio"],
                    "pr_dim(closure)": mt.euclidean_defect(Dc)["pr_dimension"]}
    corr = {}
    for a, b in itertools.combinations(cands, 2):
        A, B = cands[a][m], cands[b][m]
        ok = np.isfinite(A) & np.isfinite(B)
        if ok.sum() > 3 and np.std(A[ok]) > 0 and np.std(B[ok]) > 0:
            corr[f"{a}~{b}"] = float(spearmanr(A[ok], B[ok])[0])
    out["spearman"] = corr
    out["causal_residual(d_J,tau)"] = mt.causal_residual(dJ, tau)[0] if np.std(dJ[m]) > 0 else None
    if np.isfinite(dI).all():
        out["causal_residual(d_I,tau)"] = mt.causal_residual(dI, tau)[0]
    summary[name] = out
    f = lambda x: "–" if x is None else f"{x:.2f}"  # noqa: E731
    rows.append(
        f"| {name} | {f(corr.get('d_J~tau'))} | {f(corr.get('d_J~d_I(I0=2)'))} | {f(corr.get('d_I(I0=2)~tau'))} | "
        f"{f(out['causal_residual(d_J,tau)'])} | {f(out.get('causal_residual(d_I,tau)'))} | "
        f"{f(out['d_J'].get('cat0_viol(closure)'))} | {f(out['d_I(I0=2)'].get('cat0_viol(closure)'))} | "
        f"{f(out['tau'].get('cat0_viol(closure)'))} | {f(out['d_I(I0=2)'].get('triangle_viol'))} | {f(out['tau'].get('triangle_viol'))} |")
    if "hidden" in cands:
        print(name, "hidden correlations:", {k: round(v, 3) for k, v in corr.items() if "hidden" in k})
json.dump(summary, open(os.path.join(OUT, "xxz_summary.json"), "w"), indent=2)
hdr = ("| Ensemble | ρ(d_J,τ) | ρ(d_J,d_I) | ρ(d_I,τ) | ε_c(d_J,τ) | ε_c(d_I,τ) | (4.5) viol. d_J | (4.5) viol. d_I | (4.5) viol. τ | Δ-ineq viol. d_I | Δ-ineq viol. τ |\n"
       "|---|---|---|---|---|---|---|---|---|---|---|")
print(hdr)
print("\n".join(rows))
