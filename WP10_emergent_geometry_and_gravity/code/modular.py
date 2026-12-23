"""WP10C: spectral versus modular data.

(1) Relative modular operator.  Delta_{sigma|rho} X = sigma X rho^{-1} on Hilbert-Schmidt space.
    Petz quasi-entropy Q_alpha(rho||sigma) = Tr rho^alpha sigma^{1-alpha} = <rho^{1/2}, Delta^{1-alpha} rho^{1/2}>.
    Hence the whole Petz family is the Laplace transform of ONE scalar spectral measure
        mu_{rho,sigma} = sum_{ij} r_j |<f_i|e_j>|^2  delta_{log(s_i/r_j)},
    and cannot determine Delta itself: an explicit pair with equal mu but different Delta spectra is exhibited.

(2) Modular versus spectral propagation in a harmonic chain (no Poincare generator inserted).
    H = sum pi_x^2/(2 m_x) + sum J_{x,x+1}(phi_x - phi_{x+1})^2/2.  Ground state, half-chain A = {x > x_c}.
    Modular Hamiltonian K_A = (1/2) phi K_phi phi + (1/2) pi K_pi pi (exact Gaussian formula).
    Spectral side: arrival times of the commutator [phi_x(t), pi_c] from the site next to the cut.
    Bisognano-Wichmann/conformal prediction (allowed calibration: the 2 pi):
        K_pi(x,x) m_x  ~  2 pi u(x),   u(x) = optical distance from the cut = arrival time.
    Cases: homogeneous (v = 1.5); impedance-matched inhomogeneous (m J = 1: the chain is a covariant
    massless scalar on ds^2 = -v^2 dt^2 + dx^2, conformal to flat); impedance-mismatched (m = 1, J = v^2:
    identical characteristic speeds and arrival times, but not a conformally coupled field).
"""
import json
from pathlib import Path
import numpy as np
from scipy.linalg import sqrtm

RES = Path(__file__).resolve().parent / "results"
NCHAIN = 100


def petz_modular(rng, d=4):
    def rnd(d):
        A = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)); r = A @ A.conj().T; return r / np.trace(r).real
    rho, sig = rnd(d), rnd(d)
    r, E = np.linalg.eigh(rho); s, F = np.linalg.eigh(sig)
    out = []
    for a in (0.3, 0.7, 1.4, 1.9, 2.6, -0.5):
        Q_direct = np.trace(E @ np.diag(r ** a) @ E.conj().T @ F @ np.diag(s ** (1 - a)) @ F.conj().T).real
        ov = np.abs(F.conj().T @ E) ** 2            # |<f_i|e_j>|^2
        p = ov * r[None, :]; lam = s[:, None] / r[None, :]
        Q_modular = float((p * lam ** (1 - a)).sum())
        # brute force on Hilbert-Schmidt space: Delta = sigma (x) rho^{-T}
        Dl = np.kron(sig, np.linalg.inv(rho).T)
        w, V = np.linalg.eig(Dl)
        vec = sqrtm(rho).reshape(-1)
        Dpow = V @ np.diag(w ** (1 - a)) @ np.linalg.inv(V)
        Q_hs = float((vec.conj() @ Dpow @ vec).real)
        out.append(dict(alpha=a, direct=float(Q_direct), spectral_measure=Q_modular, hilbert_schmidt=Q_hs))
    # non-uniqueness: equal scalar measures, different Delta
    A = dict(r=[0.5, 0.5], s=[0.25, 0.75])
    B = dict(r=[0.25, 0.25, 0.5], s=[0.125, 0.125, 0.75])
    def meas(P):
        return sorted((round(ri, 6), round(si / ri, 6)) for ri, si in zip(P["r"], P["s"]))
    def spec(P):
        return sorted({round(si / rj, 6) for si in P["s"] for rj in P["r"]})
    def Q(P, a):
        return sum(ri ** a * si ** (1 - a) for ri, si in zip(P["r"], P["s"]))
    merged = lambda m: {v: sum(w for w2, v2 in m if v2 == v) for _, v in m for w in [0]}
    mA = {}; mB = {}
    for w, v in meas(A): mA[v] = mA.get(v, 0) + w
    for w, v in meas(B): mB[v] = mB.get(v, 0) + w
    nonuniq = dict(measure_A=mA, measure_B=mB, Delta_spectrum_A=spec(A), Delta_spectrum_B=spec(B),
                   Q_A=[Q(A, a) for a in (0.3, 1.5, 2.5)], Q_B=[Q(B, a) for a in (0.3, 1.5, 2.5)],
                   dims=(2, 3))
    return dict(checks=out, max_abs_dev=max(max(abs(c["direct"] - c["spectral_measure"]), abs(c["direct"] - c["hilbert_schmidt"])) for c in out),
                nonuniqueness=nonuniq)


import mpmath as mp


def mp_eigsy(A):
    E, Q = mp.eigsy(A)
    return E, Q


def mp_diag_fun(Q, vals):
    n = len(vals)
    D = mp.matrix(n, n)
    for i in range(n):
        D[i, i] = vals[i]
    return Q * D * Q.T


def modular_hp(m, J, xc, mu2=0.0, dps=150):
    """Exact Gaussian modular Hamiltonian of A = {x > xc} in high precision (eps up to ~dps ln 10)."""
    mp.mp.dps = dps
    N = len(m)
    W = mp.matrix(N, N)
    for x in range(N - 1):
        W[x, x] += J[x]; W[x + 1, x + 1] += J[x]; W[x, x + 1] -= J[x]; W[x + 1, x] -= J[x]
    W[0, 0] += J[0]; W[N - 1, N - 1] += J[N - 1]
    for x in range(N):
        W[x, x] += mu2 * m[x]
    for i in range(N):
        for j in range(N):
            if W[i, j] != 0:
                W[i, j] = W[i, j] / mp.sqrt(mp.mpf(m[i]) * mp.mpf(m[j]))
    w, U = mp_eigsy(W)
    Om = [mp.sqrt(w[i]) for i in range(N)]
    Xf = mp_diag_fun(U, [1 / (2 * o) for o in Om]); Pf = mp_diag_fun(U, [o / 2 for o in Om])
    A = list(range(xc + 1, N)); n = len(A)
    XA = mp.matrix(n, n); PA = mp.matrix(n, n)
    for a, i in enumerate(A):
        for b, j in enumerate(A):
            XA[a, b] = Xf[i, j] / mp.sqrt(mp.mpf(m[i]) * mp.mpf(m[j]))
            PA[a, b] = Pf[i, j] * mp.sqrt(mp.mpf(m[i]) * mp.mpf(m[j]))
    xe, R = mp_eigsy(XA)
    Xh = mp_diag_fun(R, [mp.sqrt(xe[i]) for i in range(n)])
    Xih = mp_diag_fun(R, [1 / mp.sqrt(xe[i]) for i in range(n)])
    nu2, O = mp_eigsy(Xh * PA * Xh)
    floor = mp.mpf(1) / 2 + mp.mpf(10) ** (-(dps - 10))
    nclip = sum(1 for i in range(n) if nu2[i] <= floor ** 2)
    nu = [mp.sqrt(max(nu2[i], floor ** 2)) for i in range(n)]
    eps = [mp.log((v + mp.mpf(1) / 2) / (v - mp.mpf(1) / 2)) for v in nu]
    Kpi = Xh * mp_diag_fun(O, [e / v for e, v in zip(eps, nu)]) * Xh
    Kphi = Xih * mp_diag_fun(O, [e * v for e, v in zip(eps, nu)]) * Xih
    to = lambda M_: np.array([[float(M_[i, j]) for j in range(n)] for i in range(n)])
    return to(Kphi), to(Kpi), np.array([float(e) for e in eps]), nclip


def arrivals(m, J, c, T, width=2.0, direction=0, sponge=0, return_width=False):
    """Peak time of the smeared commutator response |d/dt G_xc(t)| (Gaussian source of `width` sites).
    direction = +1/-1 launches a one-sided pulse (phi = g, dphi/dt = -direction v_c g') so that the
    wall-reflected copy never competes with the direct pulse."""
    N = len(m)
    vmax = np.sqrt(np.max(J[:N - 1] / np.minimum(m[:-1], m[1:])))
    dt = 0.1 / vmax
    xs = np.arange(N)
    g = np.exp(-(xs - c) ** 2 / (2 * width ** 2))
    if direction == 0:
        phi = np.zeros(N); vel = g / m
    else:
        vc = np.sqrt(J[c] / m[c])
        phi = g.copy(); vel = direction * vc * g * (xs - c) / width ** 2
    prev = phi - dt * vel
    peak = np.zeros(N); tpk = np.zeros(N); before = np.zeros(N); after = np.zeros(N)
    pending = np.zeros(N, bool); a_prev = np.zeros(N)
    gam = np.zeros(N)
    if sponge:      # absorbing end zones (measurement protocol only): no wall echoes competing with the pulse
        r = np.clip((sponge - np.minimum(xs, N - 1 - xs)) / sponge, 0, 1)
        gam = 0.15 * r ** 2
    for n in range(int(T / dt)):
        f = np.zeros(N); d = J[:N - 1] * (phi[1:] - phi[:-1]); f[:-1] += d; f[1:] -= d
        f[0] -= J[0] * phi[0]; f[-1] -= J[-1] * phi[-1]
        new = phi + (1 - gam) * (phi - prev) + dt * dt * f / m
        a = np.abs(new - phi) / dt
        prev, phi = phi, new
        upd = a > peak; fin = pending & ~upd
        after[fin] = a[fin]; pending[fin] = False
        before[upd] = a_prev[upd]; peak[upd] = a[upd]; tpk[upd] = (n + 1) * dt; pending[upd] = True
        a_prev = a
    den = before - 2 * peak + after; ok = (~pending) & (den < 0)
    sh = np.zeros(N); sh[ok] = 0.5 * dt * (before[ok] - after[ok]) / den[ok]
    if return_width:      # temporal pulse width at each site (peak curvature): large width = low wavenumber
        wt = np.full(N, np.nan); wt[ok] = dt * np.sqrt(peak[ok] / -den[ok])
        return tpk + np.clip(sh, -dt, dt), wt
    return tpk + np.clip(sh, -dt, dt)


def optical_coordinate(m, J, width=4.0):
    """Operational optical coordinate s(x) from arrival-time increments (offset-free).  Two interior sources;
    each increment is taken from the source on the far side (>= 3 widths away); increments within 6 sites
    (3 widths) of a wall are extrapolated from the nearest valid one; the Dirichlet walls sit one link beyond the end
    sites."""
    N = len(m)
    vmin = np.min(np.sqrt(J[:N - 1] / np.maximum(m[:-1], m[1:])))
    sp = 10
    cL, cR = sp + int(width), N - 1 - sp - int(width)
    aL, wL = arrivals(m, J, cL, T=1.1 * N / vmin, width=width, direction=+1, sponge=sp, return_width=True)
    aR, wR = arrivals(m, J, cR, T=1.1 * N / vmin, width=width, direction=-1, sponge=sp, return_width=True)
    # per increment, use the pulse with the larger temporal width (lower wavenumber, less lattice dispersion);
    # never within 6 widths of a source (launch transients)
    incL = np.diff(aL); incR = -np.diff(aR)
    wl = 0.5 * (wL[:-1] + wL[1:]); wr = 0.5 * (wR[:-1] + wR[1:])
    i = np.arange(N - 1)
    okL = i >= cL + 6 * width; okR = i + 1 <= cR - 6 * width
    useL = okL & (~okR | (np.nan_to_num(wl) >= np.nan_to_num(wr)))
    inc = np.where(useL, incL, incR)
    mg = sp + int(2 * width) + 1                  # absorbing zone + pulse width: extrapolate nearest clean increment
    inc[:mg] = inc[mg]; inc[N - 1 - mg:] = inc[N - 2 - mg]
    s = np.concatenate([[inc[0]], inc[0] + np.cumsum(inc)])
    U = s[-1] + inc[-1]
    return s, U


def bw_case(name, m, J, xc, mu2=0.0, dps=320, beta_max=130.0):
    N = len(m)
    Kphi, Kpi, eps, nclip = modular_hp(m, J, xc, mu2, dps)
    A = np.arange(xc + 1, N)
    beta = np.diag(Kpi) * m[A]
    s, U = optical_coordinate(m, J)
    sc = 0.5 * (s[xc] + s[xc + 1])                               # cut between xc and xc+1
    ell = U - sc; xb = U - s[A]                                  # distance from the right wall
    pred = 2 * U * (np.cos(np.pi * xb / U) - np.cos(np.pi * ell / U)) / np.sin(np.pi * ell / U)
    sel = pred < beta_max
    rel = np.abs(beta - pred)[sel] / pred[sel]
    # diagnostic only (hidden data): same BCFT form with the exact optical coordinate, to separate the
    # arrival-protocol error from the modular physics
    vl = np.sqrt(J[:-1] / np.sqrt(m[:-1] * m[1:]))
    se = np.concatenate([[1 / vl[0]], 1 / vl[0] + np.cumsum(1 / vl)]); Ue = se[-1] + 1 / vl[-1]
    sce = 0.5 * (se[xc] + se[xc + 1]); elle = Ue - sce; xbe = Ue - se[A]
    pred_exact = 2 * Ue * (np.cos(np.pi * xbe / Ue) - np.cos(np.pi * elle / Ue)) / np.sin(np.pi * elle / Ue)
    rel_exact = np.abs(beta - pred_exact)[sel] / pred_exact[sel]
    near = slice(0, 6)
    band = np.abs(np.subtract.outer(np.arange(len(A)), np.arange(len(A)))) <= 1
    w_far_phi = np.abs(Kphi[np.ix_(sel, sel)][~band[np.ix_(sel, sel)]]).sum() / np.abs(Kphi[np.ix_(sel, sel)]).sum()
    w_off_pi = 1 - np.abs(np.diag(Kpi)[sel]).sum() / np.abs(Kpi[np.ix_(sel, sel)]).sum()
    return dict(case=name, N=N, cut=int(xc), dps=dps, eps_max=float(eps.max()), n_modes_at_precision_floor=int(nclip), optical_length_U=float(U),
                n_compared=int(sel.sum()), beta_rel_dev_median=float(np.median(rel)), beta_rel_dev_max=float(rel.max()),
                beta_near_cut=beta[near].tolist(), pred_near_cut=pred[near].tolist(),
                K_pi_offdiag_weight=float(w_off_pi), K_phi_beyond_nn_weight=float(w_far_phi),
                beta_rel_dev_exact_optical_median=float(np.median(rel_exact)),
                beta_rel_dev_exact_optical_max=float(rel_exact.max()),
                rel_dev_profile=rel.tolist(), rel_dev_exact_profile=rel_exact.tolist(),
                beta=beta.tolist(), pred=pred.tolist(), pred_exact_optical=pred_exact.tolist())


def run():
    rng = np.random.default_rng(1010)
    out = dict(petz_modular=petz_modular(rng))
    N, xc = NCHAIN, NCHAIN // 2 - 1
    x = np.arange(N) - xc
    v_inh = 1.0 + 0.5 * np.tanh((x - 12) / 4.0)
    cases = []
    cases.append(bw_case("homogeneous_v1.5", np.ones(N), 2.25 * np.ones(N), xc))
    cases.append(bw_case("matched_inhomogeneous_mJ=1", 1 / v_inh, v_inh, xc))
    cases.append(bw_case("mismatched_inhomogeneous_m=1", np.ones(N), v_inh ** 2, xc))
    out["bw"] = cases
    for c in cases:
        print(c["case"], {k: round(v, 4) for k, v in c.items() if isinstance(v, float)}, flush=True)
    return out


if __name__ == "__main__":
    RES.mkdir(exist_ok=True)
    out = run()
    print("petz max dev", out["petz_modular"]["max_abs_dev"])
    print(json.dumps(out["petz_modular"]["nonuniqueness"], indent=1))
    (RES / "modular.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
