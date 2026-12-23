"""WP9 manuscript figure from saved JSON only."""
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
fig, ax = plt.subplots(2, 2, figsize=(7.2, 5.8))

# (a) Petz influence family = Renyi spectrum across the directed cut
pj = R("petz_jv")["identity_cases"][0]
al = np.array([r["alpha"] for r in pj["rows"]])
pz = np.array([r["petz_D"] for r in pj["rows"]])
sw = [r["sandwiched_D"] for r in pj["rows"]]
a = ax[0, 0]
a.axvspan(1, 2, color=C4, alpha=0.15, lw=0)
a.text(1.5, 0.04, r"Jensen-Vrana $f_{2-\alpha}$", color="#8a6100", fontsize=7.5, transform=a.get_xaxis_transform(), ha="center")
a.plot(al, pz, "-o", color=C1, ms=4, label=r"Petz $\bar D_\alpha$ = $\log\frac{d_ie_j}{d}+S_{2-\alpha}(\tau)$")
mask = [s is not None for s in sw]
a.plot(al[mask], [s for s in sw if s is not None], "--s", color=C2, ms=4, label=r"sandwiched $\widetilde D_\alpha$")
a.scatter([2.0], [pj["D2_formula"]], s=60, facecolors="none", edgecolors=INK, zorder=5)
a.annotate("Strassen endpoint\n" + r"$\log(d_ie_jr_{ij}/d)$", (2.0, pj["D2_formula"]), (2.05, pj["D2_formula"] - 0.3),
           fontsize=7.5, color=INK, arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
a.set_xlabel(r"order $\alpha$"); a.set_ylabel("influence (nats)")
a.set_title("(a) Influence spectrum of one process", fontsize=8.5, color=INK, loc="left")
a.legend(loc="upper left", fontsize=7)

# (b) operator-support weights
w = R("multipartite")["support_weights"]["weights"]
keys = [k for k in w if k != "()"]
lab = {k: "{" + ",".join(str(int(x)) for x in k.strip("()").split(",") if x.strip()) + "}" for k in keys}
keys = sorted(keys, key=lambda k: (k.count(",") + (0 if k.strip("()").strip() == "" else 1), k))
b = ax[0, 1]
b.bar(range(len(keys)), [w[k] for k in keys], color=[C1 if k.count(",") == 1 and k.endswith(",)") else (C2 if k.count(",") <= 1 else C3) for k in keys])
b.set_xticks(range(len(keys))); b.set_xticklabels([lab[k] for k in keys], fontsize=7.5)
b.set_xlabel("input support $S$"); b.set_ylabel(r"$w_{S|J}$")
b.text(0.02, 0.92, "blue: |S|=1, orange: |S|=2, green: |S|=3", transform=b.transAxes, fontsize=7, color=MUTED)
b.set_title(r"(b) Operator-support weights ($J=\{1\}$)", fontsize=8.5, color=INK, loc="left")

# (c) wall geometry: independent multipartite prediction error
cg = R("cuts_geometry")["arrival_walls_euclidean"]
c = ax[1, 0]
for name, col, sty in (("quadrilateral", C1, "-o"), ("regular_tetrahedron", C2, "--s"), ("irregular_3d", C3, ":^")):
    rows = cg[name]
    c.loglog([r["R"] for r in rows], [max(r["independent_prediction_rel_err"], 1e-5) for r in rows], sty, color=col, ms=5,
             label=name.replace("_", " "))
lw = R("lattice_walls")
c.axhline(lw["random_clifford_square"]["rel_err"], color=C1, lw=1, ls="-.")
c.text(3.2, lw["random_clifford_square"]["rel_err"] * 1.15, "random Clifford 2D", color=C1, fontsize=7)
c.axhline(lw["deterministic_clifford_square"]["rel_err"], color=C2, lw=1, ls="-.")
c.text(3.2, lw["deterministic_clifford_square"]["rel_err"] * 1.15, "fixed-gate Clifford 2D (anisotropic)", color=C2, fontsize=7)
c.set_xlabel("source radius $R$ (isotropic calibration)"); c.set_ylabel("prediction error of $W(S)$")
c.set_title("(c) Multipartite prices from pairwise walls", fontsize=8.5, color=INK, loc="left")
c.legend(loc="center right", fontsize=7)

# (d) curvature: alternating spectral functional vs Regge vs section integral
rg = R("regge_sections")
names = ["flat_cube", "edge_star_5", "edge_star_6", "S3_boundary_4simplex", "nonmanifold"]
labels = ["flat\ncube", "star\n(+def.)", "star\n(-def.)", r"$S^3$", "non-\nmanifold"]
x = np.arange(len(names)); wd = 0.26
d = ax[1, 1]
d.bar(x - wd, [rg[n]["alternating"] for n in names], wd, color=C1, label=r"$\sum(-1)^{k-1}P(\sigma)$")
d.bar(x, [rg[n]["regge"] for n in names], wd, color=C2, label=r"Regge$/2\pi$")
d.bar(x + wd, [rg[n]["cut_realisation"]["section_integral"] for n in names], wd, color=C3,
      label=r"$\int\chi(K_C)\,d\mu$")
d.set_xticks(x); d.set_xticklabels(labels, fontsize=7)
d.set_title("(d) Curvature and cut sections", fontsize=8.5, color=INK, loc="left")
d.legend(loc="upper left", fontsize=7)
fig.tight_layout()
out = ROOT / "figures"; out.mkdir(exist_ok=True)
for ext in ("png", "pdf"):
    fig.savefig(out / f"wp9_summary.{ext}", dpi=200)
print(out / "wp9_summary.png")
