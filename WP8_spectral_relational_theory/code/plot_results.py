"""Figure for the WP8 manuscript, generated only from saved JSON results."""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
R = lambda n: json.loads((ROOT / "results" / f"{n}.json").read_text(encoding="utf-8"))
C1, C2, C3, C4 = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"
INK, MUTED, GRID = "#222222", "#666666", "#dddddd"
plt.rcParams.update({"font.size": 8.5, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "lines.linewidth": 2, "legend.frameon": False, "axes.spines.top": False,
                     "axes.spines.right": False})
fig, ax = plt.subplots(2, 2, figsize=(7.2, 5.6))

# (a) noisy bridge
nb = R("spectral_influence")["noisy_bridge"]
rows = [r for r in nb["rows"] if r["eps"] < 1]
eps = np.array([r["eps"] for r in rows])
a = ax[0, 0]
a.semilogx(eps, [r["ratio"] for r in rows], "-o", color=C1, ms=5, label=r"$(\widetilde Q_2-1)/\epsilon^2$")
a.semilogx(eps, [r["D_alpha_1.0_over_eps2"] / 0.5 for r in rows], "--s", color=C2, ms=5,
           label=r"$2D(\rho_\epsilon\Vert\sigma_\epsilon)/\epsilon^2$")
a.semilogx(eps, [r["D_alpha_5.0_over_eps2"] / 2.5 for r in rows], ":^", color=C3, ms=5,
           label=r"$\frac{2}{5}\widetilde D_5/\epsilon^2$")
a.fill_between(eps, [r["lower"] for r in rows], [r["upper"] for r in rows], color=C1, alpha=0.12, lw=0,
               label="exact two-sided bound")
a.axhline(nb["chi_gen"], color=MUTED, lw=1)
a.text(0.011, nb["chi_gen"] + 0.08, r"$\chi_{\rm gen}=g_{\sigma_0}(\Delta J,\Delta J)$", color=MUTED, fontsize=7.5)
a.set_xlabel(r"signal fraction $\epsilon$ (noise $1-\epsilon$)")
a.set_ylim(0, 4.6)
a.set_title("(a) Spectral influence of a noisy process", fontsize=8.5, color=INK, loc="left")
a.legend(loc="upper right", fontsize=7)

# (b) quantum-transmission certificate
q = R("spectral_influence")["quantum_certificate"]
ad = q["amplitude_damping"]
eta = [r["eta"] for r in ad]
b = ax[0, 1]
b.plot(eta, [r["Dmax_bits"] for r in ad], "-o", color=C1, ms=5, label=r"$\mathcal{I}_\infty(i\to j)$ [bits]")
b.plot(eta, [3 * r["chi"] for r in ad], "--s", color=C2, ms=5, label=r"$3\chi$ (quadratic response)")
b.axhline(1.0, color=C1, lw=1, ls=":")
b.text(0.52, 1.05, r"EB bound $\log_2 d_i$ for $\mathcal{I}_\infty$", color=C1, fontsize=7.5)
b.axhline(1.0, color=MUTED, lw=0)
b.set_xlabel(r"amplitude-damping transmissivity $\eta$")
b.set_title("(b) Certifying quantum transmission", fontsize=8.5, color=INK, loc="left")
b.legend(loc="lower right", fontsize=7.5)

# (c) influence-ball growth
g = R("propagation_geometry")
c = ax[1, 0]
ch = g["all_to_all"]["ball_sizes"]
c.loglog(range(1, len(ch) + 1), ch, "-^", color=C3, ms=5, label="all-to-all control")
c.set_xlabel("time step $t$")
c.set_ylabel(r"influence-ball size $N(t)$")
c.set_title("(c) Dimension from spectral influence", fontsize=8.5, color=INK, loc="left")
for key, col, sty, lab in (("chain", C1, "-o", "1D chain"), ("grid", C2, "--s", "2D grid")):
    N = g[key]["ball_sizes"]
    c.loglog(range(1, len(N) + 1), N, sty, color=col, ms=3, label=f"{lab} (slope {g[key]['growth_dimension']:.2f})")
c.legend(loc="lower right", fontsize=7.5)

# (d) mean width versus wiring
cr = R("crofton")["rows"]
names = ["equilateral_triangle", "unit_square", "regular_tetrahedron", "triangle_with_interior_site"]
labels = ["triangle", "square", "tetrahedron", "triangle +\ninterior site"]
xpos = np.arange(len(names)); wdt = 0.26
d = ax[1, 1]
d.bar(xpos - wdt, [cr[n].get("mean_width_exact", cr[n]["mean_width_price"]) for n in names], wdt, color=C1,
      label=r"spectral price $W(S)$")
d.bar(xpos, [cr[n]["steiner"] for n in names], wdt, color=C2, label="Steiner wiring")
d.bar(xpos + wdt, [cr[n]["mst"] for n in names], wdt, color=C3, label="spanning-tree wiring")
d.set_xticks(xpos); d.set_xticklabels(labels, fontsize=7.5)
d.set_ylabel("cost per bit (unit edges)")
d.set_title("(d) Mean-width price versus wiring cost", fontsize=8.5, color=INK, loc="left")
d.legend(loc="upper left", fontsize=7.5)
fig.tight_layout()
out = ROOT / "figures"; out.mkdir(exist_ok=True)
for ext in ("png", "pdf"):
    fig.savefig(out / f"wp8_summary.{ext}", dpi=200)
print(out / "wp8_summary.png")
