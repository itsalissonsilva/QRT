"""WP10 summary figure (six panels) from saved results."""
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

# (a) tomography: three curvature methods, reconstructed / truth
tg = R("tomography2d")
cases = ["sphere", "hyperbolic", "cone", "bump"]
gb = [tg[c]["gauss_bonnet"]["0.15" if c == "hyperbolic" else "0.3"] for c in cases]
gbr = [g["tomography"] / g["true"] for g in gb]
rgr = [tg[c]["regge"]["sum_deficit_operational"] / tg[c]["regge"]["sum_deficit_exact_lengths"] for c in cases]
br = [tg["sphere"]["K_brioschi_mean"]["6"] / 1.0, tg["hyperbolic"]["K_brioschi_mean"]["6"] / -1.0, np.nan, np.nan]
x = np.arange(len(cases)); wd = 0.26
a = ax[0, 0]
a.bar(x - wd, gbr, wd, color=C1, label="Gauss–Bonnet (tomographic metric)")
a.bar(x, rgr, wd, color=C2, label="local Regge (pair arrivals)")
a.bar(x + wd, br, wd, color=C3, label="Brioschi (polynomial prior)")
a.axhline(1, color=MUTED, lw=0.8, ls="--")
a.set_xticks(x); a.set_xticklabels(cases); a.set_ylim(0.6, 1.42)
a.set_ylabel("reconstructed / reference"); a.set_title("(a) operational curvature, 2D calibrations", loc="left")
a.legend(fontsize=6.5, loc="upper left", ncol=1)

# (b) S^3 global walls vs Regge
s3 = R("s3_walls")
n = [r["n"] for r in s3["rows"]]
b = ax[0, 1]
b.plot(n, [r["walls_functional"] for r in s3["rows"]], "-o", color=C2, ms=4, lw=1.5, label="global arrival walls")
b.plot(n, [r["regge_over_2pi"] for r in s3["rows"]], "-s", color=C1, ms=4, lw=1.5, label=r"Regge$/2\pi$")
b.axhline(4 * np.pi, color=C2, lw=0.8, ls="--"); b.axhline(3 * np.pi, color=C1, lw=0.8, ls="--")
b.text(130, 4 * np.pi + 0.15, r"$4\pi R$", color=INK, fontsize=7); b.text(130, 3 * np.pi + 0.15, r"$3\pi R$", color=INK, fontsize=7)
b.set_xlabel("vertices on $S^3$"); b.set_ylabel("functional"); b.set_title("(b) global-wall obstruction on $S^3$", loc="left")
b.legend(fontsize=7, loc="center right")

# (c) Bisognano-Wichmann: modular temperature vs 2 pi x arrival-time (BCFT form)
md = R("modular")
c = ax[0, 2]
for case, col, lab in (("homogeneous_v1.5", C1, "homogeneous"), ("matched_inhomogeneous_mJ=1", C3, "matched ($mJ=1$)"),
                       ("mismatched_inhomogeneous_m=1", C2, "mismatched ($m=1$)")):
    row = [r for r in md["bw"] if r["case"] == case][0]
    beta = np.array(row["beta"]); pred = np.array(row["pred"])
    k = min(30, int(np.sum(pred < 130)))
    c.plot(np.arange(k), beta[:k], "o", color=col, ms=3, label=lab + r": $\beta(x)$")
    c.plot(np.arange(k), pred[:k], "-", color=col, lw=1.2)
sm = md["bw_smooth"][0]
beta = np.array(sm["beta"]); pred = np.array(sm["pred"]); k = min(30, int(np.sum(pred < 130)))
c.plot(np.arange(k), beta[:k], "^", color=C4, ms=3, label="smooth matched (width 10)")
c.plot(np.arange(k), pred[:k], "-", color=C4, lw=1.2)
c.set_xlabel("sites from the cut"); c.set_ylabel(r"$m_x K_\pi(x,x)$")
c.set_title("(c) modular temperature vs arrival time", loc="left")
c.legend(fontsize=6.2, loc="lower right")

# (d) induced static kernels
ia = R("induced_action")
d = ax[1, 0]
for sec, col in (("conformal", C1), ("TT", C2), ("lapse", C3)):
    cv = ia["sectors"][sec]["curve"]
    kh = np.array([o["khat2"] for o in cv]); e = np.array([o["e2"] for o in cv])
    e0 = cv[0]["e2"] if cv[0]["j"] == 0 else ia["sectors"][sec]["a0"]
    d.plot(kh[1:], e[1:] - e0, "-o", color=col, ms=3, lw=1.3, label=sec)
d.axhline(0, color=MUTED, lw=0.8)
d.set_yscale("symlog", linthresh=1e-4)
d.set_xlabel(r"$\hat k^2$"); d.set_ylabel(r"$e_2(k)-e_2(0)$")
d.set_title("(d) induced stiffness of the couplings", loc="left")
ct = ia["covariance_test"]
d.text(0.40, 0.42, "TT/conformal = %.3f (covariant: $-1/4$)\n$\\lambda_{\\rm eff}$ = %.2f (GR: 1)" %
       (ct["ratio_TT_over_conformal"], ia["bo_kinetic"]["lambda_eff"]), transform=d.transAxes, va="top", fontsize=6.5, color=INK)
d.legend(fontsize=7, loc="lower left")

# (e) BO backreaction of the lapse
dy = R("dynamics")
e = ax[1, 1]
prof = dy["bo_backreaction"]["profiles"]
key = [k for k in prof if k.startswith("U2=0.2")][0]
dn = np.array(prof[key]["dn"]); N = len(dn); xx = np.arange(N) - N // 2
e.plot(xx, dn, "-o", color=C1, ms=3, lw=1.2, label="BO with vacuum polarisation")
e.plot([0], [prof[key]["dn_ultralocal_peak"]], "s", color=C2, ms=5, label="ultralocal (no matter loop)")
e.set_xlim(-8, 8); e.axhline(0, color=MUTED, lw=0.8)
e.set_xlabel("site"); e.set_ylabel(r"$\delta n_x$ (lapse)"); e.set_title("(e) genuine backreaction: contact response", loc="left")
e.legend(fontsize=7, loc="lower right")

# (f) static point-source response, conformal sector
f = ax[1, 2]
wf = dy["weak_field"]["conformal"]
for lab, col, name in (("tuned_U2=-a0", C1, r"tuned $U''=-a_0$ (box terms removed)"), ("untuned_U2=0", C2, r"untuned $U''=0$")):
    r = np.array(wf[lab]["r"]); g = np.array(wf[lab]["G"])
    if lab.startswith("tuned"):      # remove the periodic-box zero-mode terms B + C r^2 (fit on 3 <= r <= 16)
        sel = (r >= 3) & (r <= 16)
        A = np.stack([1 / r[sel], np.ones(sel.sum()), r[sel] ** 2], 1)
        cf, *_ = np.linalg.lstsq(A, g[sel], rcond=None)
        g = g - cf[1] - cf[2] * r ** 2
    f.plot(r, r * g, "-o", color=col, ms=3, lw=1.3, label=name)
f.axhline(wf["tuned_U2=-a0"]["continuum_1_over_4pi_a2"], color=MUTED, lw=0.8, ls="--")
f.text(2, wf["tuned_U2=-a0"]["continuum_1_over_4pi_a2"] * 0.93, r"$1/(4\pi a_2)$", fontsize=7, color=INK)
f.set_xlabel("r (lattice units)"); f.set_ylabel(r"$r\,G(r)$")
f.set_title("(f) point source, conformal sector", loc="left")
f.set_ylim(-0.05, 1.6)
f.legend(fontsize=7, loc="center right")

fig.tight_layout()
out = HERE / "figures" / "wp10_summary.pdf"
out.parent.mkdir(exist_ok=True)
fig.savefig(out); fig.savefig(out.with_suffix(".png"), dpi=150)
pf = HERE.parent / "paper" / "figures"; pf.mkdir(parents=True, exist_ok=True)
fig.savefig(pf / "wp10_summary.pdf")
print(out)
