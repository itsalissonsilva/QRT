"""WP10D/E/H: backreaction, weak field, Lorentzian reconstruction and controls in the principal model.

A. Genuine Born-Oppenheimer backreaction of a dynamical lapse field n_x (H = H_Q + sum_x n_x h_x, H_Q
   ultralocal: p^2/2M + U2 (n-1)^2/2).  A heavy matter excitation (energy E_s at x_0, coupled like all matter
   through n) sources n; the matter vacuum readjusts adiabatically.  Static BO equation:
        [U2 + Hess E_0] dn = -E_s e_{x0},  Hess E_0 = exact Hessian of the matter zero-point energy.
   The Hessian is negative semidefinite (H linear in n), so vacuum polarisation SOFTENS the response; it
   produces no long-range tail.
B. Point-source response in 3D from the measured induced kernels K(k) = U'' + e2(k) of induced_action.py
   (cubic-isotropic continuation of the axis data).  1/r is not inserted: it appears iff K(k) ~ a2 k^2.
C. Lorentzian Route I/II in a 1+1 moving medium: H = sum pi^2/2 + c^2 (dphi)^2/2 + u pi dphi.
   Forward/backward arrival times give the two null speeds; hence shift, lapse*speed and the conformal class
   of the acoustic metric; a local clock (massive mode frequency) fixes the conformal factor.
D. Species universality: two species on the same couplings with different coupling functions.
"""
import json
from pathlib import Path
import numpy as np

RES = Path(__file__).resolve().parent / "results"


# ---------------------------------------------------------------- A. BO backreaction of the lapse (1D)
def E0_lapse(n, nlink, mu2=0.01):
    N = len(n)
    V = np.zeros((N, N))
    for x in range(N):
        V[x, x] += mu2 * n[x]
    for x in range(N):                      # periodic
        y = (x + 1) % N
        V[x, x] += nlink[x]; V[y, y] += nlink[x]; V[x, y] -= nlink[x]; V[y, x] -= nlink[x]
    m = 1 / n
    d = 1 / np.sqrt(m)
    w = np.linalg.eigvalsh(V * d[:, None] * d[None, :])
    return 0.5 * np.sqrt(np.clip(w, 0, None)).sum()


def lapse_hessian(N=64, h=1e-3):
    """Exact second derivatives of E_0 w.r.t. site lapses n_x (links carry the mean of their end sites)."""
    def E(nvec):
        return E0_lapse(nvec, 0.5 * (nvec + np.roll(nvec, -1)))
    base = np.ones(N)
    E00 = E(base)
    H = np.zeros((N, N))
    # translation invariance: one row suffices
    for y in range(N):
        e0 = np.zeros(N); e0[0] = h
        ey = np.zeros(N); ey[y] = h
        if y == 0:
            H[0, 0] = (E(base + e0) + E(base - e0) - 2 * E00) / h ** 2
        else:
            H[0, y] = (E(base + e0 + ey) - E(base + e0 - ey) - E(base - e0 + ey) + E(base - e0 - ey)) / (4 * h * h)
    row = H[0]
    return np.array([np.roll(row, x) for x in range(N)])


def bo_backreaction():
    N = 64
    Hs = lapse_hessian(N)
    ev = np.linalg.eigvalsh(Hs)
    out = dict(hessian_eigs_min=float(ev.min()), hessian_eigs_max=float(ev.max()),
               hessian_row=Hs[0, :12].tolist())
    Es = 1.0
    prof = {}
    for U2 in (0.5, 0.2, 2 * max(1e-6, -ev.min())):
        K = U2 * np.eye(N) + Hs
        dn = np.linalg.solve(K, -Es * np.eye(N)[N // 2])
        dn_loc = -Es / U2 * np.eye(N)[N // 2]
        r = np.abs(np.arange(N) - N // 2)
        prof[f"U2={U2:.4g}"] = dict(dn=dn.tolist(), dn_ultralocal_peak=float(dn_loc[N // 2]),
                                    tail_weight_beyond_3=float(np.abs(dn[r > 3]).sum() / np.abs(dn).sum()),
                                    stable=bool(np.linalg.eigvalsh(K).min() > 0))
    out["profiles"] = prof
    out["statement"] = ("Hess E_0 <= 0 (H linear in n); with any stable ultralocal U2 the BO response is "
                        "confined to a few lattice spacings: genuine backreaction, no Newtonian tail.")
    return out


# ---------------------------------------------------------------- B. point-source responses in 3D
def point_response(a0, a2, U2, L=96):
    """Lattice Green function of the long-wavelength kernel K = U2 + a0 + a2 khat^2 (the measured a0, a2;
    the a4 extrapolation beyond the fitted k-range is not used).  Zero mode removed (periodic box)."""
    k = 2 * np.pi * np.fft.fftfreq(L)
    s = 2 - 2 * np.cos(k)
    S = s[:, None, None] + s[None, :, None] + s[None, None, :]
    K = U2 + a0 + a2 * S
    stable = bool(K.ravel()[1:].min() > 0)
    Ki = np.where(np.abs(K) > 1e-14, 1.0 / np.where(np.abs(K) > 1e-14, K, 1.0), 0.0)
    G = np.real(np.fft.ifftn(Ki))
    r = np.arange(1, L // 4)
    g = np.array([G[i, 0, 0] for i in r])
    return r, g, stable


def weak_field():
    ia = json.loads((RES / "induced_action.json").read_text())
    out = {}
    for sec in ("conformal", "TT"):
        a0, a2 = ia["sectors"][sec]["a0"], ia["sectors"][sec]["a2"]
        rows = {}
        for label, U2 in (("untuned_U2=0", 0.0), ("tuned_U2=-a0", -a0)):
            r, g, stable = point_response(a0, a2, U2)
            sel = (r >= 3) & (r <= 16)
            A = np.stack([1 / r[sel], np.ones(sel.sum()), r[sel] ** 2], 1)
            coef, *_ = np.linalg.lstsq(A, g[sel], rcond=None)
            rows[label] = dict(stable=stable, r=r.tolist(), G=g.tolist(),
                               fitted_1_over_r_coefficient=float(coef[0]),
                               continuum_1_over_4pi_a2=float(1 / (4 * np.pi * a2)),
                               ratio=float(coef[0] * 4 * np.pi * a2),
                               G_at_r_3_6=[float(g[2]), float(g[5])],
                               yukawa_range=(float(np.sqrt(a2 / (a0 + U2))) if a0 + U2 > 0 else None))
        out[sec] = rows
    la = ia["sectors"]["lapse"]
    out["lapse"] = dict(a0=la["a0"], a2=la["a2"], a4=la["a4"],
                        statement=("No k^2 stiffness (a0 = 0 exactly by uniform rescaling; a2 consistent with 0); "
                                   "leading term -|a4| k^4 < 0. Any stable ultralocal U2 gives a contact response; "
                                   "tuning U2 -> 0 leaves an unstable k^4 kernel. No 1/r."))
    out["statement"] = ("1/r arises only with U2 = -a0 tuned, in the conformal or TT sector separately (two "
                        "independent tunings, no symmetry relates them); untuned ranges are sub-lattice.")
    return out


# ---------------------------------------------------------------- C. Lorentzian Route I/II
def moving_medium_arrivals(c, u, src, T, dt=0.05, width=3.0, mu2=0.0):
    N = len(c)
    xs = np.arange(N)
    phi = np.exp(-(xs - src) ** 2 / (2 * width ** 2)); pi = np.zeros(N)
    peakR = np.zeros(N); tR = np.zeros(N)
    def rhs(phi, pi):
        dphi = 0.5 * (np.roll(phi, -1) - np.roll(phi, 1))
        cl = 0.5 * (c ** 2 + np.roll(c ** 2, -1))
        flux = cl * (np.roll(phi, -1) - phi)
        div = flux - np.roll(flux, 1)
        dpi_u = 0.5 * (np.roll(u * pi, -1) - np.roll(u * pi, 1))
        return pi + u * dphi, div + dpi_u - mu2 * phi
    for n in range(int(T / dt)):
        k1 = rhs(phi, pi); k2 = rhs(phi + 0.5 * dt * k1[0], pi + 0.5 * dt * k1[1])
        k3 = rhs(phi + 0.5 * dt * k2[0], pi + 0.5 * dt * k2[1]); k4 = rhs(phi + dt * k3[0], pi + dt * k3[1])
        phi = phi + dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        pi = pi + dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        a = np.abs(phi); upd = a > peakR; peakR[upd] = a[upd]; tR[upd] = (n + 1) * dt
    return tR


def route_I_II():
    N = 400
    c = np.full(N, 1.0); u = np.full(N, 0.3)
    src = N // 2
    t = moving_medium_arrivals(c, u, src, T=120)
    d = 60
    vR = d / (t[src + d] - t[src + 20]) * (d - 20) / d
    vL = d / (t[src - d] - t[src - 20]) * (d - 20) / d
    beta = 0.5 * (vR - vL); alpha = 0.5 * (vR + vL)
    # local clock: massive mode at k = 0 oscillates at omega = mu * (local clock rate); here clock rate = 1
    return dict(null_speed_right=float(vR), null_speed_left=float(vL), shift_reconstructed=float(beta),
                lapse_times_speed_reconstructed=float(alpha), hidden_shift=float(u[0]), hidden_speed=float(c[0]),
                acoustic_metric="ds^2 = Omega^2 [-(alpha^2 - beta^2) dt^2 - 2 beta dt dx + dx^2] (sign of beta: flow direction)",
                note=("Causal order (two null speeds) fixes the conformal class; the factor Omega needs a clock or "
                      "volume standard (massive-mode frequency), not supplied by causal order alone."))


# ---------------------------------------------------------------- D. species universality
def species():
    hs = np.array([0.05, 0.1, 0.2])
    out = []
    for p in (1.0, 1.5, 2.0):
        # species A: link couplings J = 1 + h along x; species B: J^p.  Speeds along x: sqrt(J), sqrt(J^p)
        vA = np.sqrt(1 + hs); vB = np.sqrt((1 + hs) ** p)
        out.append(dict(p=p, h=hs.tolist(), speed_ratio=(vB / vA).tolist(),
                        eotvos_like=(np.abs(vB / vA - 1)).tolist()))
    return dict(rows=out, statement=("Universal light cones require identical coupling functions (p = 1); the "
                                     "Gaussian dynamics and BO backreaction do not equalise them."))


def run():
    out = dict(bo_backreaction=bo_backreaction())
    print("BO", {k: v for k, v in out["bo_backreaction"].items() if k != "profiles"}, flush=True)
    for k, v in out["bo_backreaction"]["profiles"].items():
        print("  ", k, v["stable"], round(v["tail_weight_beyond_3"], 4), np.round(v["dn"][28:37], 4))
    out["weak_field"] = weak_field()
    for sec in ("conformal", "TT"):
        for lab, row in out["weak_field"][sec].items():
            print(sec, lab, row["stable"], round(row["fitted_1_over_r_coefficient"], 4), round(row["continuum_1_over_4pi_a2"], 4),
                  row["yukawa_range"], np.round(row["G_at_r_3_6"], 6))
    out["route_I_II"] = route_I_II()
    print(out["route_I_II"])
    out["species"] = species()
    return out


if __name__ == "__main__":
    out = run()
    (RES / "dynamics.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
