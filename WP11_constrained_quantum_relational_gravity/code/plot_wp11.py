"""WP11 summary figure (six panels) from saved results.  Scope as in WP11_SIGN_AUDIT.md."""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
R = lambda n: json.loads((HERE / "results" / f"{n}.json").read_text(encoding="utf-8"))
C1, C2, C3, C4 = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"
INK, MUTED = "#222222", "#888888"
plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
                     "legend.frameon": False})
fig, ax = plt.subplots(2, 3, figsize=(10.5, 6.2))

# (a) same operator, two prescriptions: a2 signs (xi = 0)
same = R("same_operator_comparison")["rows"]
a = ax[0, 0]
groups = [("conformal", 0.4), ("TT", 0.4), ("conformal", 0.6), ("TT", 0.6)]
x = np.arange(len(groups)); wd = 0.36
for off, pres, col, lab in ((-wd / 2, "F", C2, "spectral energy (positive weight)"), (wd / 2, "PT", C1, "proper-time determinant")):
    vals = []; cont = []
    for sec, L in groups:
        r = [q for q in same if q["sector"] == sec and q["Lambda"] == L and q["xi"] == 0.0 and q["prescription"] == pres][0]
        vals.append(1e4 * r["a2"]); cont.append(1e4 * r["a2_continuum"])
    a.bar(x + off, vals, wd, color=col, label=lab)
    a.plot(x + off, cont, "_", color=INK, ms=10, mew=1.5)
a.axhline(0, color=MUTED, lw=0.8)
a.set_xticks(x); a.set_xticklabels([f"{s}\n$\\Lambda$={L}" for s, L in groups])
a.set_ylabel(r"$a_2\;(\times10^{-4})$")
a.set_title("(a) same operator, two regulated functionals", loc="left")
a.plot([], [], "_", color=INK, ms=10, mew=1.5, label=r"continuum heat-kernel value ($\xi=0$)")
a.set_ylim(-4.5, 15.5)
a.legend(fontsize=6.5, loc="upper left")

# (b) static covariance test: TT / conformal ratio
b = ax[0, 1]
hard = [r for r in R("covariant_regulator")["summary"]["hard_lattice"] if r["xi"] == 0.0][0]["ratio_TT_over_conf"]
ref = R("covariant_regulator_refined")
labels = ["hard\nlattice"]; vals = [hard]; cols = [C4]
for reg, lab in (("gauss_L0.4", "F, Gauss\n0.4"), ("gauss_L0.6", "F, Gauss\n0.6"), ("power3_L0.6", "F, power\n0.6")):
    labels.append(lab); vals.append(ref["TT_xi=0.0000"][reg]["a2"] / ref["conformal_xi=0.0000"][reg]["a2"]); cols.append(C2)
for L in (0.4, 0.6):
    pt = {q["sector"]: q["a2"] for q in same if q["Lambda"] == L and q["xi"] == 0.0 and q["prescription"] == "PT"}
    labels.append(f"PT\n{L}"); vals.append(pt["TT"] / pt["conformal"]); cols.append(C1)
xb = np.arange(len(vals))
b.bar(xb, vals, 0.6, color=cols)
b.axhline(-0.25, color=INK, lw=0.9, ls="--"); b.text(-0.3, -0.238, "covariant $-1/4$", fontsize=6.5, ha="left", color=INK)
b.axhline(0, color=MUTED, lw=0.8)
b.set_xticks(xb); b.set_xticklabels(labels, fontsize=6.5)
b.set_ylabel(r"$a_2^{\rm TT}/a_2^{\rm conf}$ ($\xi=0$)")
b.set_title("(b) static covariance test", loc="left")

# (c) fixed-metric matter bracket: structure coefficient vs hidden metric
c = ax[0, 2]
sf = R("pft_constraints")["structure_function"]
n = np.array([r["n"] for r in sf]); a_sp = 2 * np.pi / n
c.loglog(a_sp, [r["rel_err_constraint_vs_hidden"] for r in sf], "-o", color=C1, ms=4, lw=1.5, label="structure coeff. vs hidden metric")
c.loglog(a_sp, [r["closure_residual"] for r in sf], "-s", color=C2, ms=4, lw=1.5, label="closure defect")
c.loglog(a_sp, 0.25 * a_sp ** 2 / a_sp[0] ** 2 * sf[0]["rel_err_constraint_vs_hidden"] * 4, ":", color=MUTED, lw=1)
spec = R("pft_constraints")["spectral_metric"]["h_spectral_rel_err_median"]
c.axhline(spec, color=C3, lw=1.2, ls="--"); c.text(a_sp[-1], spec * 1.15, "arrival tomography (n=400)", fontsize=6.5, color=INK)
c.set_xlabel("lattice spacing a"); c.set_ylabel("relative error")
c.set_title("(c) matter bracket on a fixed metric", loc="left")
c.legend(fontsize=6.5, loc="lower right")
c.text(a_sp[1], 3e-4, r"$\propto a^2$", fontsize=7, color=MUTED)

# (d) 1D diffeomorphism Ward identity
d = ax[1, 0]
rows = R("pft_constraints")["ward_1d"]["rows"][1:]
kh = np.array([r["khat2"] for r in rows])
eh = np.array([r["e2_hard"] for r in rows]); ec = np.array([r["e2_cov"] for r in rows])
d.plot(kh, 1e4 * (eh - eh[0]), "-o", color=C4, ms=4, lw=1.5, label="coordinate lattice cutoff")
d.plot(kh, 1e4 * (ec - ec[0]), "-o", color=C2, ms=4, lw=1.5, label="covariant spectral-energy regulator")
d.axhline(0, color=MUTED, lw=0.8)
d.set_xlabel(r"$\hat k^2$"); d.set_ylabel(r"$e_2(k)-e_2(k_1)\;(\times10^{-4})$")
d.set_title("(d) 1D diffeomorphism Ward identity", loc="left")
d.legend(fontsize=6.5, loc="lower left")

# (e) weak-source lapse response
e = ax[1, 1]
ws = [r for r in R("wp10_corrections")["weak_source"]["rows"] if r["E_s"] <= 1e-2]
Es = np.array([r["E_s"] for r in ws])
e.loglog(Es, [r["nonlinearity"] for r in ws], "-o", color=C1, ms=4, lw=1.5, label="nonlinearity (BO vs linear)")
e.loglog(Es, [r["max_abs_dn"] for r in ws], "-s", color=C2, ms=4, lw=1.5, label=r"max $|\delta n|$")
e.loglog(Es, [r["tail_weight_beyond_3"] for r in ws], "-^", color=C3, ms=4, lw=1.5, label="weight beyond 3 sites")
e.set_xlabel(r"source energy $E_s$"); e.set_ylabel("value")
e.set_title("(e) weak-source lapse response", loc="left")
e.legend(fontsize=6.5, loc="upper left")

# (f) 4D determinant: temporal = spatial TT coefficients
f = ax[1, 2]
fr = [r for r in R("common_measure_audit")["four_dimensional"]["rows"] if r["m2"] == 0.01]
xi = np.array([r["xi"] for r in fr])
f.plot(xi, 1e5 * np.array([r["TT_expected"] for r in fr]), "-", color=MUTED, lw=1.2, label=r"$-B_{\rm PT}/4$ (smooth coefficient)")
f.plot(xi, 1e5 * np.array([r["TT_temporal"] for r in fr]), "o", color=C1, ms=6, mfc="none", mew=1.5, label="temporal $q^2$ coefficient")
f.plot(xi, 1e5 * np.array([r["TT_spatial"] for r in fr]), "x", color=C2, ms=6, mew=1.5, label="spatial $q^2$ coefficient")
f.axhline(0, color=MUTED, lw=0.8)
f.set_xlabel(r"$\xi$"); f.set_ylabel(r"TT coefficient $(\times10^{-5})$")
f.set_title("(f) 4D proper-time determinant", loc="left")
f.legend(fontsize=6.5, loc="upper right")
wmax = max(r["maximum_mixed_Ward_residual"] for r in R("common_measure_audit")["four_dimensional"]["rows"])
f.text(0.03, 0.05, f"all-component Ward residual $\\leq$ {wmax:.1e}", transform=f.transAxes, fontsize=6.5, color=INK)

fig.tight_layout()
out = HERE / "figures" / "wp11_summary.pdf"
out.parent.mkdir(exist_ok=True)
fig.savefig(out); fig.savefig(out.with_suffix(".png"), dpi=150)
print(out)
