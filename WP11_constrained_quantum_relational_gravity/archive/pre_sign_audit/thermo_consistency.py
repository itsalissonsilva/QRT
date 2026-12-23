"""WP11H: action-entropy consistency under positive spectral regulators (slope theorem).

Induced static coupling (Thm F.1):  1/(4 G_ind) = -4 pi B = (xi - 1/6) Lambda^2 Fbar / (4 pi)   ->  d(1/4G)/dxi > 0.
Generalised entropy density of a nonminimally coupled scalar (Wald contact term):
    S_gen / A = s_ent - 2 pi xi <phi^2>,   s_ent independent of xi (flat entangling plane)  ->  dS_gen/dxi = -2 pi <phi^2>.
Any positive regulator gives <phi^2> > 0, so the two xi-slopes have OPPOSITE signs: the identity S_gen = A/(4 G_ind)
cannot hold as a function of xi.  The WP5 proper-time benchmark has both slopes negative (consistent), because its
spectral weight is not positive.

Numerics: measured slope of 1/(4G) from the covariant-regulator runs (TT sector, the better-converged one) vs
-2 pi <phi^2>_F computed with the same positive weight on the flat lattice; and the proper-time pair.
"""
import json
from pathlib import Path
import numpy as np

RES = Path(__file__).resolve().parent / "results"


def phi2_flat(Lam, F, L=48, mu2=0.01):
    k = 2 * np.pi * np.arange(L) / L
    s = 2 - 2 * np.cos(k)
    S = s[:, None, None] + s[None, :, None] + s[None, None, :] + mu2
    om = np.sqrt(S)
    return float(np.mean(0.5 / om * F(S / Lam ** 2)))


def run():
    cov = json.loads((RES / "covariant_regulator.json").read_text(encoding="utf-8"))["summary"]
    regs = {"gauss_L0.4": (lambda u: np.exp(-u), 0.4, 1.0), "gauss_L0.6": (lambda u: np.exp(-u), 0.6, 1.0),
            "power3_L0.6": (lambda u: (1 + u) ** -3, 0.6, 0.5)}
    rows = []
    for name, (F, Lam, Fbar) in regs.items():
        r0 = [r for r in cov[name] if abs(r["xi"]) < 1e-9][0]; r3 = [r for r in cov[name] if abs(r["xi"] - 1 / 3) < 1e-6][0]
        inv4G = lambda a2t: 4 * np.pi * 2 * a2t * 4 / 4        # 1/(4G) = -4 pi B = 8 pi a2_TT  (a2_TT = -B/2)
        slope_meas = (8 * np.pi * r3["a2_TT"] - 8 * np.pi * r0["a2_TT"]) / (1 / 3)
        slope_theory = Lam ** 2 * Fbar / (4 * np.pi)
        p2 = phi2_flat(Lam, F)
        rows.append(dict(regulator=name, slope_inv4G_measured=float(slope_meas), slope_inv4G_theory=float(slope_theory),
                         phi2=p2, slope_Sgen=float(-2 * np.pi * p2),
                         opposite_signs=bool(np.sign(slope_meas) != np.sign(-2 * np.pi * p2)),
                         ratio_theory_slope_to_2pi_phi2=float(slope_theory / (2 * np.pi * p2)),
                         continuum_identity="d(1/4G)/dxi = Lambda^2 Fbar/(4 pi) = +2 pi <phi^2>_F (exact, heat kernel)"))
    # proper-time (WP5) benchmark: 1/(4G) = (1 - 6 xi) J/(48 pi), contact -2 pi xi <phi^2> with <phi^2> = J/(16 pi^2)
    J = 1.0
    bench = dict(slope_inv4G=-6 * J / (48 * np.pi), slope_Sgen=-2 * np.pi * J / (16 * np.pi ** 2))
    bench["equal"] = bool(abs(bench["slope_inv4G"] - bench["slope_Sgen"]) < 1e-12)
    out = dict(rows=rows, proper_time_benchmark=bench,
               corollary=("If the xi-independent entanglement density takes its heat-kernel value s = (2 pi/6)<phi^2>, then "
                          "S_gen = -A/(4 G_ind) exactly: magnitude agreement, opposite sign. No positive-regulator choice of xi "
                          "gives both G_ind > 0 and S_gen = +A/(4 G_ind)."),
               theorem=("Positive spectral regulators: d(1/4G_ind)/dxi > 0 while dS_gen/dxi = -2 pi <phi^2> < 0, so "
                        "S_gen = A/(4G_ind) fails as an identity in xi.  The WP5 correspondence requires a regulator with "
                        "non-positive spectral weight (proper time / Pauli-Villars)."))
    for r in rows:
        print(r)
    print(bench)
    return out


if __name__ == "__main__":
    (RES / "thermo_consistency.json").write_text(json.dumps(run(), indent=2) + "\n", encoding="utf-8")
