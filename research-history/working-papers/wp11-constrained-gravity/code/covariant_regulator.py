"""WP11F: induced static action with a spatially covariant positive spectral regulator.

WP10 computed E0 = (1/2) sum omega with the bare lattice cutoff (regulator density fixed in coordinate units) and
found a non-covariant static functional (a2_TT / a2_conf = +0.010 instead of -1/4).

Here the matter operator is the same discretised covariant operator
    A = M^{-1/2} V M^{-1/2},  V = -div(sqrt h h^{ab} grad) + sqrt h (mu^2 + xi R(h)),  M = sqrt h,
but the energy is regulated by a positive function of A itself:
    E0_F = (1/2) sum_n omega_n F(omega_n^2 / Lambda^2),   F >= 0,   Lambda << lattice cutoff.
Because only eigenmodes with omega <~ Lambda contribute, lattice artefacts are suppressed by (Lambda a)^2 and the
regulator is a function of the covariant operator: a spatially covariant positive spectral-weight prescription, not a condition on physical Hilbert-space norm.

Theorem F.1 (massless/leading-UV heat kernel; finite-mass correction in common_measure_audit.py):  E0_F = int sqrt h [rho_F + B_F R + ...] with
    B_F = (1/6 - xi) Lambda^2 Fbar / (16 pi^2),   Fbar = int_0^oo F(u) du > 0.
Consequences (static EH energy is -(1/16 pi G) int sqrt h R):
    a2_conf = 2 B_F,  a2_TT = -B_F/2 (ratio -1/4),  a0_TT/a0_conf = -1/9,
    G_ind = -1/(16 pi B_F)  <  0  for xi < 1/6;   > 0 for xi > 1/6.
"""
import json
from pathlib import Path
import numpy as np
import sympy as sp

RES = Path(__file__).resolve().parent / "results"
MU2 = 0.01

# R for g = diag(A(z), B(z), 1) (TT sector) and for conformal g = e^{2 s(z)} delta, exact symbolic
_z, _h, _s = sp.symbols("z h s")
def _ricci_scalar(g, coords):
    n = len(coords); ginv = g.inv()
    Gam = [[[sum(ginv[a, d] * (sp.diff(g[d, b], coords[c]) + sp.diff(g[d, c], coords[b]) - sp.diff(g[b, c], coords[d]))
                 for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    Ric = sp.zeros(n)
    for b in range(n):
        for c in range(n):
            Ric[b, c] = sum(sp.diff(Gam[a][b][c], coords[a]) - sp.diff(Gam[a][b][a], coords[c])
                            + sum(Gam[a][a][d] * Gam[d][b][c] - Gam[a][c][d] * Gam[d][b][a] for d in range(n))
                            for a in range(n))
    return sp.simplify(sum(ginv[b, c] * Ric[b, c] for b in range(n) for c in range(n)))

_x, _y = sp.symbols("x y")
_f = sp.Function("f")(_z)
_R_TT = _ricci_scalar(sp.diag(1 + _f, 1 - _f, 1), (_x, _y, _z))
_R_conf = _ricci_scalar(sp.diag(sp.exp(2 * _f), sp.exp(2 * _f), sp.exp(2 * _f)), (_x, _y, _z))
_f0, _f1, _f2 = sp.symbols("f0 f1 f2")
def _lamb(expr):
    e = expr.subs(sp.Derivative(_f, (_z, 2)), _f2).subs(sp.Derivative(_f, _z), _f1).subs(_f, _f0)
    return sp.lambdify((_f0, _f1, _f2), e, "numpy")
R_TT = _lamb(_R_TT); R_CONF = _lamb(_R_conf)


def regulators():
    return {"gauss_L0.4": (lambda u: np.exp(-u), 0.4, 1.0), "gauss_L0.6": (lambda u: np.exp(-u), 0.6, 1.0),
            "gauss_L0.8": (lambda u: np.exp(-u), 0.8, 1.0), "power3_L0.6": (lambda u: (1 + u) ** -3, 0.6, 0.5)}


def spectrum(sector, eps, kk, Nz, L, xi):
    z = np.arange(Nz)
    if sector == "conformal":
        f = eps * np.cos(kk * z); f1 = -eps * kk * np.sin(kk * z); f2 = -eps * kk ** 2 * np.cos(kk * z)
        m = np.exp(3 * f); jx = jy = np.exp(f); jz = np.exp(eps * np.cos(kk * (z + 0.5)))
        R = R_CONF(f, f1, f2) * np.ones(Nz)
    else:
        f = eps * np.cos(kk * z); f1 = -eps * kk * np.sin(kk * z); f2 = -eps * kk ** 2 * np.cos(kk * z)
        sg = np.sqrt((1 + f) * (1 - f)); m = sg; jx = sg / (1 + f); jy = sg / (1 - f)
        fm = eps * np.cos(kk * (z + 0.5)); jz = np.sqrt((1 + fm) * (1 - fm))
        R = R_TT(f, f1, f2) * np.ones(Nz)
    k = 2 * np.pi * np.arange(L) / L
    s = 2 - 2 * np.cos(k)
    SX = np.repeat(s, L); SY = np.tile(s, L)
    idx = np.arange(Nz)
    K = np.zeros((L * L, Nz, Nz))
    K[:, idx, idx] = (jz + np.roll(jz, 1))[None, :] + jx[None, :] * SX[:, None] + jy[None, :] * SY[:, None] \
        + (m * (MU2 + xi * R))[None, :]
    K[:, idx, (idx + 1) % Nz] -= jz[None, :]
    K[:, (idx + 1) % Nz, idx] -= jz[None, :]
    d = 1 / np.sqrt(m)
    K = K * d[None, :, None] * d[None, None, :]
    return np.linalg.eigvalsh(K).ravel()


def energies(w):
    w = np.clip(w, 0, None); om = np.sqrt(w)
    out = {"hard_lattice": 0.5 * om.sum()}
    for name, (F, Lam, _) in regulators().items():
        out[name] = 0.5 * float(np.sum(om * F(w / Lam ** 2)))
    return out


def e2_curves(sector, xi, L=48, Nz=96, eps=0.02, js=(0, 1, 2, 3, 4)):
    V = L * L * Nz
    E00 = energies(spectrum(sector, 0.0, 0.0, Nz, L, xi))
    curves = {k: [] for k in E00}
    for j in js:
        kk = 2 * np.pi * j / Nz
        c2 = 1.0 if j == 0 else 0.5
        Ep = energies(spectrum(sector, eps, kk, Nz, L, xi)); Em = energies(spectrum(sector, -eps, kk, Nz, L, xi))
        for k in curves:
            curves[k].append((float(2 - 2 * np.cos(kk)), (Ep[k] + Em[k] - 2 * E00[k]) / (2 * eps * eps * V * c2)))
    fits = {}
    for k, pts in curves.items():
        kh = np.array([p[0] for p in pts[1:]]); e = np.array([p[1] for p in pts[1:]])
        A = np.stack([np.ones_like(kh), kh, kh ** 2], 1)
        c, *_ = np.linalg.lstsq(A, e, rcond=None)
        fits[k] = dict(a0=float(c[0]), a2=float(c[1]), a4=float(c[2]), e2_uniform=float(pts[0][1]), rho=E00[k] / V)
    return fits


def run():
    out = {}
    for xi in (0.0, 1 / 6, 1 / 3):
        for sector in ("conformal", "TT"):
            out[f"{sector}_xi={xi:.4f}"] = e2_curves(sector, xi)
            print(sector, round(xi, 4), {k: (round(v["a0"], 6), round(v["a2"], 7)) for k, v in out[f"{sector}_xi={xi:.4f}"].items()}, flush=True)
    summary = {}
    for name, (F, Lam, Fbar) in list(regulators().items()) + [("hard_lattice", (None, None, None))]:
        rows = []
        for xi in (0.0, 1 / 6, 1 / 3):
            c = out[f"conformal_xi={xi:.4f}"][name]; t = out[f"TT_xi={xi:.4f}"][name]
            row = dict(xi=xi, a2_conf=c["a2"], a2_TT=t["a2"], ratio_TT_over_conf=t["a2"] / c["a2"] if abs(c["a2"]) > 1e-12 else None,
                       a0_conf=c["a0"], a0_TT=t["a0"], a0_ratio=t["a0"] / c["a0"], rho=c["rho"])
            if Lam is not None:
                B = (1 / 6 - xi) * Lam ** 2 * Fbar / (16 * np.pi ** 2)
                row.update(B_theory=B, a2_conf_theory=2 * B, a2_TT_theory=-B / 2,
                           G_static_from_conf=(-1 / (8 * np.pi * c["a2"])) if abs(c["a2"]) > 1e-12 else None,
                           G_static_from_TT=(1 / (32 * np.pi * t["a2"])) if abs(t["a2"]) > 1e-12 else None)
            rows.append(row)
        summary[name] = rows
    out["summary"] = summary
    for name, rows in summary.items():
        for r in rows:
            print(name, {k: (round(v, 6) if isinstance(v, float) else v) for k, v in r.items()}, flush=True)
    return out


if __name__ == "__main__":
    RES.mkdir(exist_ok=True)
    (RES / "covariant_regulator.json").write_text(json.dumps(run(), indent=2) + "\n", encoding="utf-8")
