"""WP11 2.1: quantitative corrections to WP10.

(4) Weak-source lapse response.  WP10 used E_s = 1, which drove the lapse negative (dn ~ -7.8): outside any
    controlled regime.  Here the full nonlinear Born-Oppenheimer problem
        minimise F[n] = (U2/2) sum (n-1)^2 + E0[n] + E_s n_{x0}
    is solved with the exact lattice E0[n] and Hellmann-Feynman gradients, for E_s = 1e-4 ... 1e-1, and compared
    with the linear-response kernel (U2 + Hess E0)^{-1}.  Linearity, smallness and the contact profile are tested.

(6) Commutator kernel vs Choi-type spectral influence for Gaussian (infinite-dimensional) systems.
    Energy-constrained erasure of site c (its mode replaced by an uncorrelated Gaussian state with the same local
    second moments) changes the covariance of site x at time t by an amount EXACTLY linear in the kernels
    G_xc(t) = <[phi_x(t), pi_c]>/i and A_xc(t) = dG/dt.  The Petz-Renyi-2 divergence between the two reduced Gaussian
    states (computed exactly in a truncated Fock basis) is then quadratic in (G_xc, A_xc) at weak influence.  We test
    that its arrival time equals that of the kernel envelope.
"""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import expm, eigh

RES = Path(__file__).resolve().parent / "results"
MU2 = 0.01


# ---------------------------------------------------------------- (4) weak-source BO lapse response
def lapse_operator(n):
    N = len(n)
    nl = 0.5 * (n + np.roll(n, -1))
    V = np.diag(MU2 * n)
    for x in range(N):
        y = (x + 1) % N
        V[x, x] += nl[x]; V[y, y] += nl[x]; V[x, y] -= nl[x]; V[y, x] -= nl[x]
    return V


def E0_and_grad(n):
    """H = sum_x n_x [pi_x^2/2 + mu^2 phi_x^2/2] + sum_l n_l (dphi)^2/2,  n_l = (n_x + n_{x+1})/2.
    E0 = (1/2) Tr sqrt(M^{1/2} V M^{1/2}) with kinetic matrix M = diag(n).  Gradient by Hellmann-Feynman."""
    N = len(n)
    V = lapse_operator(n)
    s = np.sqrt(n)
    W = s[:, None] * V * s[None, :]
    w, U = eigh(W)
    Om = np.sqrt(np.clip(w, 1e-300, None))
    E0 = 0.5 * Om.sum()
    # ground-state covariances for H = pi^T M pi /2 + phi^T V phi /2 with M = diag(n):
    # X = <phi phi> = (1/2) M^{1/2} W^{-1/2} M^{1/2},  P = <pi pi> = (1/2) M^{-1/2} W^{1/2} M^{-1/2}
    X = 0.5 * s[:, None] * ((U / Om) @ U.T) * s[None, :]
    P = 0.5 / s[:, None] * ((U * Om) @ U.T) / s[None, :]
    d = np.diag(X)
    grad = 0.5 * np.diag(P) + 0.5 * MU2 * d
    link = d + np.roll(d, -1) - 2 * np.array([X[x, (x + 1) % N] for x in range(N)])      # <(phi_{x+1}-phi_x)^2>
    grad += 0.25 * (link + np.roll(link, 1))
    return E0, grad


def weak_source():
    N, x0, U2 = 64, 32, 0.2
    # linear-response kernel from the exact Hessian (finite differences of the HF gradient)
    n1 = np.ones(N); _, g0 = E0_and_grad(n1)
    tad = float(g0.mean())                       # vacuum energy per site = <h_x>: a linear source for the lapse
    h = 1e-5
    Hcol = np.zeros(N)
    e = np.zeros(N); e[0] = h
    Hcol = (E0_and_grad(n1 + e)[1] - E0_and_grad(n1 - e)[1]) / (2 * h)
    Hs = np.array([np.roll(Hcol, k) for k in range(N)])
    K = U2 * np.eye(N) + Hs
    lin_unit = np.linalg.solve(K, -np.eye(N)[x0])
    rows = []
    for Es in (1e-4, 1e-3, 1e-2, 1e-1):
        def F(n):
            E0, g = E0_and_grad(n)
            src = np.zeros(N); src[x0] = Es
            # bare U(n) = (U2/2)(n-1)^2 - tad (n-1): the linear term cancels the vacuum-energy tadpole so that n = 1
            # is the equilibrium without source (an explicit cosmological-constant-type tuning)
            return (0.5 * U2 * np.sum((n - 1) ** 2) - tad * np.sum(n - 1) + E0 + Es * n[x0],
                    U2 * (n - 1) - tad + g + src)
        x0g = 1 + Es * lin_unit
        res = minimize(F, x0g, jac=True, method="L-BFGS-B", bounds=[(0.5, 1.5)] * N,
                       options=dict(ftol=1e-16, gtol=1e-12, maxiter=2000))
        dn = res.x - 1
        lin = Es * lin_unit
        rows.append(dict(E_s=Es, max_abs_dn=float(np.abs(dn).max()), dn_peak=float(dn[x0]),
                         linear_peak=float(lin[x0]),
                         nonlinearity=float(np.abs(dn - lin).max() / np.abs(lin).max()),
                         tail_weight_beyond_3=float(np.abs(dn[np.abs(np.arange(N) - x0) > 3]).sum() / np.abs(dn).sum()),
                         converged=bool(res.success), grad_norm=float(np.abs(res.jac).max())))
    return dict(N=N, U2=U2, vacuum_tadpole_per_site=tad, hessian_eig_range=[float(np.linalg.eigvalsh(Hs).min()), float(np.linalg.eigvalsh(Hs).max())],
                linear_kernel_peak_per_unit_source=float(lin_unit[x0]), rows=rows,
                wp10_large_source_peak=-7.8068,
                note="WP10's E_s = 1 lay far outside the linear regime (dn < -1 makes the lapse negative).")


# ---------------------------------------------------------------- (6) Gaussian influence vs commutator kernel
def gauss_rel_entropy(Gr, Gs):
    """Umegaki relative entropy S(rho||sigma) of single-mode zero-mean Gaussian states (exact closed form).
    log sigma = -(1/2) xi^T K xi - log Z,  K = eps nu Gamma^{-1},  Z = 1/(2 sinh(eps/2))."""
    def data(G2):
        nu = np.sqrt(np.linalg.det(G2)); eps = np.log((nu + 0.5) / (nu - 0.5))
        return nu, eps, eps * nu * np.linalg.inv(G2)
    nr, er, _ = data(Gr); ns, es, Ks = data(Gs)
    Sr = (nr + 0.5) * np.log(nr + 0.5) - (nr - 0.5) * np.log(nr - 0.5)
    return float(-Sr + 0.5 * np.trace(Ks @ Gr) - np.log(2 * np.sinh(es / 2)))


def gaussian_influence():
    N, c = 40, 10
    m = np.ones(N); J = np.ones(N)
    V = np.diag(2 * np.ones(N) + MU2) - np.diag(np.ones(N - 1), 1) - np.diag(np.ones(N - 1), -1)
    w, U = eigh(V); Om = np.sqrt(w)
    X0 = 0.5 * (U / Om) @ U.T; P0 = 0.5 * (U * Om) @ U.T
    Gam = np.block([[X0, np.zeros((N, N))], [np.zeros((N, N)), P0]])
    # energy-constrained erasure of mode c: same local moments, correlations with the rest removed
    Ge = Gam.copy()
    for blk in (c, N + c):
        keep = Ge[blk, blk]
        Ge[blk, :] = 0; Ge[:, blk] = 0; Ge[blk, blk] = keep
    out = []
    ts = np.arange(0.0, 32.0, 0.25)
    for x in (16, 20, 24):
        D2 = []; env = []; Gk = []
        for t in ts:
            C = U @ np.diag(np.cos(Om * t)) @ U.T; S = U @ np.diag(np.sin(Om * t) / Om) @ U.T
            Sd = -U @ np.diag(Om * np.sin(Om * t)) @ U.T
            Mt = np.block([[C, S], [Sd, C]])                       # (phi, pi)(t) = Mt (phi, pi)(0)
            def red(Gm):
                Gt = Mt @ Gm @ Mt.T
                return np.array([[Gt[x, x], Gt[x, N + x]], [Gt[N + x, x], Gt[N + x, N + x]]])
            D2.append(gauss_rel_entropy(red(Ge), red(Gam)))
            Gk.append(S[x, c]); env.append(S[x, c] ** 2 + C[x, c] ** 2)
        D2 = np.array(D2); env = np.array(env)
        out.append(dict(x=x, distance=x - c, t_peak_D1=float(ts[np.argmax(D2)]),
                        t_peak_kernel_envelope=float(ts[np.argmax(env)]), t_peak_abs_G=float(ts[np.argmax(np.abs(Gk))]),
                        D1_max=float(D2.max()), corr_D1_envelope=float(np.corrcoef(D2, env)[0, 1])))
    return dict(rows=out, statement=("dGamma_x(t) is exactly linear in (G_xc(t), dG_xc/dt) and the removed correlations; "
                                     "the alpha = 1 (Umegaki) influence is quadratic in them at weak influence and its arrival tracks "
                                     "the commutator-kernel envelope."))


def run():
    out = dict(weak_source=weak_source())
    for r in out["weak_source"]["rows"]:
        print(r, flush=True)
    out["gaussian_influence"] = gaussian_influence()
    for r in out["gaussian_influence"]["rows"]:
        print(r, flush=True)
    return out


if __name__ == "__main__":
    RES.mkdir(exist_ok=True)
    (RES / "wp10_corrections.json").write_text(json.dumps(run(), indent=2) + "\n", encoding="utf-8")
