"""Four-panel manuscript figure generated only from saved WP7 JSON results."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
R = lambda n: json.loads((ROOT / "results" / f"{n}.json").read_text(encoding="utf-8"))
C1, C2, C3 = "#2a78d6", "#eb6834", "#1baf7a"       # validated categorical slots 1-3 (reference palette)
INK, MUTED, GRID = "#222222", "#666666", "#dddddd"

plt.rcParams.update({"font.size": 8.5, "axes.edgecolor": MUTED, "axes.labelcolor": INK,
                     "xtick.color": MUTED, "ytick.color": MUTED, "axes.grid": True,
                     "grid.color": GRID, "grid.linewidth": 0.6, "lines.linewidth": 2,
                     "legend.frameon": False, "axes.spines.top": False, "axes.spines.right": False})

fig, ax = plt.subplots(2, 2, figsize=(7.2, 5.6))

# (a) conditional preparation bounds
ob = R("obstruction")["resource_bounds"]
eps = np.array([r["epsilon"] for r in ob])
a = ax[0, 0]
a.loglog(eps, [r["min_norm"] for r in ob], "-o", color=C1, ms=5, label=r"min $\|y\|$")
a.loglog(eps, [r["p_bound_normalised_branch"] for r in ob], "--s", color=C2, ms=5, label=r"max success $p$")
a.set_xlabel(r"state-preservation defect $\epsilon$")
a.set_title("(a) Conditional access cost ($a=\\|x\\|=1$, $\\eta=0.1$)", fontsize=8.5, color=INK, loc="left")
a.legend(loc="center right")

# (b) interface selection
s = R("interface_selection")
ms = [1, 2, 3, 4]
true = [s[f"family_m{m}"]["true_score"] for m in ms]
best = [s[f"family_m{m}"]["best_random_score"] for m in ms]
near = [s[f"family_m{m}"]["near_truth_start"]["final_score"] for m in ms]
b = ax[0, 1]
b.plot(ms, np.array(true) / ms, "-o", color=C1, ms=5, label="physical interfaces")
b.plot(ms, np.array(near) / ms, ":^", color=C3, ms=5, label="local min. near physical")
b.plot(ms, np.array(best) / ms, "--s", color=C2, ms=5, label="best of random starts")
b.set_xticks(ms)
b.set_xlabel("number of training dynamics $m$")
b.set_ylabel("sparsity score per dynamics")
b.set_title("(b) Interface selection from dynamics", fontsize=8.5, color=INK, loc="left")
b.legend(loc="lower right")

# (c) Dirac continuum
d = R("dirac")["continuum"]
aa = np.array([r["a"] for r in d])
c = ax[1, 0]
c.loglog(aa, [r["bound"] for r in d], "-", color=MUTED, lw=1.2, label=r"bound $t a |m| K$")
c.loglog(aa, [r["evolution_error"] for r in d], "-o", color=C1, ms=5, label="evolution error")
c.loglog(aa, [r["heldout_boost_error"] for r in d], "--s", color=C2, ms=5, label="held-out boost defect")
c.loglog(aa, [r["mass_shell_error"] for r in d], ":^", color=C3, ms=5, label="mass-shell error")
c.set_xticks([0.025, 0.05, 0.1, 0.2])
c.set_xticklabels(["0.025", "0.05", "0.1", "0.2"])
c.minorticks_off()
c.set_xlabel("lattice spacing $a$")
c.set_title("(c) Dirac walk on supplied cells ($m=0.7,t=2,K=2$)", fontsize=8.5, color=INK, loc="left")
c.legend(loc="lower right", fontsize=7.5)

# (d) velocity universality
u = R("universality")
tr = u["model_B_flow"]["trajectory"]
dd = ax[1, 1]
for g0, col, sty in ((0.5, C1, "-o"), (2.0, C2, "--s")):
    rows = [t for t in tr if t["g0_squared"] == g0]
    dd.plot([t["L"] for t in rows], [t["delta"] for t in rows], sty, color=col, ms=5,
            label=fr"3+1 Yukawa, $g_0^2={g0}$")
gA = [r for r in u["model_A_exact_1p1"]["rows"] if r["v2"] == 1.0 and r["g"] == 0.3][0]
dd.plot([0, 200], [np.log(gA["u_plus"] / gA["u_minus"])] * 2, ":", color=C3,
        label=r"1+1 Gaussian, $v_1=v_2$, $g=0.3$ (exact)")
dd.axvline(43.7, color=MUTED, lw=0.8)
dd.text(46, 0.22, r"$\Lambda/\mu=10^{19}$", color=MUTED, fontsize=7.5)
dd.set_xlabel(r"RG time $L=\ln(\Lambda/\mu)$")
dd.set_ylabel(r"velocity mismatch $\ln(c_1/c_2)$")
dd.set_ylim(0, 0.62)
dd.set_title("(d) Species velocities under RG", fontsize=8.5, color=INK, loc="left")
dd.legend(loc="upper right", fontsize=7.5, frameon=True, facecolor="white", edgecolor="none", framealpha=1)

fig.tight_layout()
out = ROOT / "figures"
out.mkdir(exist_ok=True)
for ext in ("png", "pdf"):
    fig.savefig(out / f"wp7_summary.{ext}", dpi=200)
print(out / "wp7_summary.png")
