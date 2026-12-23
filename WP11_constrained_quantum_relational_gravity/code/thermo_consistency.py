"""Historical unmatched-comparison diagnostic, corrected by the WP11 sign audit.

These numbers compare spectral-energy action slopes with a separately weighted
oscillator variance. They are not a common-measure replica test or a physical-norm
no-go. Use common_measure_audit.py for the matched proper-time calculation.
The old F' omission and massless-identity qualification are explained in WP11H.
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
                         continuum_identity="Massless leading-UV identity for the unmatched positive-weight comparison; not the full regulated-action variance."))
    # proper-time (WP5) benchmark: 1/(4G) = (1 - 6 xi) J/(48 pi), contact -2 pi xi <phi^2> with <phi^2> = J/(16 pi^2)
    J = 1.0
    bench = dict(slope_inv4G=-6 * J / (48 * np.pi), slope_Sgen=-2 * np.pi * J / (16 * np.pi ** 2))
    bench["equal"] = bool(abs(bench["slope_inv4G"] - bench["slope_Sgen"]) < 1e-12)
    out = dict(rows=rows, proper_time_benchmark=bench,
               status="Historical unmatched prescription comparison, not a common-measure no-go.",
               corollary="The old H.2 interpretation is withdrawn: no replica functional of the spectral energy was constructed.",
               theorem="Proper time uses positive-norm scalar matter and matches action, entropy and contact terms. See common_measure_audit.json.",
               regulator_variation="Differentiating spectral energy includes F prime; positive weighted field variance is not the complete action response.")
    for r in rows:
        print(r)
    print(bench)
    return out


if __name__ == "__main__":
    (RES / "thermo_consistency.json").write_text(json.dumps(run(), indent=2) + "\n", encoding="utf-8")
