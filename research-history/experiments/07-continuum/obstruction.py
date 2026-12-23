"""Finite controls for the equilibrium-projection obstruction and its quantitative form (WP7C).

Independent re-implementation in the GNS (Hilbert-Schmidt) representation:
H = M_4 with <A,B> = Tr(A^dag B), Omega = rho^{1/2}, x acts by left multiplication.
N = M_2 (x) I acting on the first factor; E_tau(a (x) b) = a tau(b) (x) I.
"""
from common7 import *
from scipy.optimize import minimize

BELL = np.array([1, 0, 0, 1], complex) / np.sqrt(2)
PHI = np.outer(BELL, BELL.conj())


def rho_lam(lam):
    return lam * PHI + (1 - lam) * np.eye(4) / 4


def expectation(x, tau):
    """E_tau on M_4 = M_2 (x) M_2 onto M_2 (x) I: (id (x) tau)(x) (x) I."""
    xt = x.reshape(2, 2, 2, 2)
    red = np.einsum('ajbk,kj->ab', xt, tau)
    return np.kron(red, I2)


def dual_norm_error(rho, tau):
    """||omega - omega E_tau|| = trace norm of rho - rho_A (x) tau."""
    rho_a = ptrace(rho, [2, 2], [0])
    return trace_norm(rho - np.kron(rho_a, tau))


def nbasis():
    return [np.kron(p, I2) for p in (I2, X, Y, Z)]


def gns_distance(rho, x):
    """Distance from x Omega to N Omega, and the least-squares y in N."""
    root = sqrtm(rho)
    B = np.column_stack([(b @ root).reshape(-1) for b in nbasis()])
    coef, *_ = np.linalg.lstsq(B, (x @ root).reshape(-1), rcond=None)
    y = sum(c * b for c, b in zip(coef, nbasis()))
    return float(np.linalg.norm((x - y) @ root)), y, int(np.linalg.matrix_rank(B))


def run():
    rng = np.random.default_rng(717)
    out = {}
    rows = []
    x = np.kron(Z, Z)
    for lam in (0.0, 0.02, 0.1, 0.4, 0.8, 0.99):
        rho = rho_lam(lam)
        eps = dual_norm_error(rho, I2 / 2)
        dist, y, rank = gns_distance(rho, x)
        root = sqrtm(rho)
        z = x - expectation(x, I2 / 2)
        a = float(np.linalg.norm(z @ root))
        # gap over all expectations onto N (all tau): minimise over the Bloch ball
        def f(p):
            r = np.linalg.norm(p)
            q = p / max(r, 1.0)
            tau = (I2 + q[0] * X + q[1] * Y + q[2] * Z) / 2
            return dual_norm_error(rho, tau)
        g = min(minimize(f, rng.normal(size=3) * 0.1, method='Nelder-Mead',
                         options=dict(xatol=1e-10, fatol=1e-12)).fun for _ in range(3))
        rows.append(dict(lam=lam, epsilon=eps, epsilon_exact=1.5 * lam, a=a, distance=dist,
                         distance_exact=float(np.sqrt(1 - lam * lam)), cyclic_rank=rank, ambient_dim=16,
                         gap_over_all_tau=float(g)))
    out["diagnostic_family"] = rows
    # Random complex tests of the cross-term inequality |<y Om, z Om>| <= eps ||y|| ||x||
    worst = 0.0
    for _ in range(400):
        lam = rng.uniform(0, 0.95)
        w = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
        rho = 0.7 * rho_lam(lam) + 0.3 * (w @ w.conj().T) / np.trace(w @ w.conj().T).real
        tau = ptrace(rho, [2, 2], [1])          # the only candidate that can preserve rho
        eps = dual_norm_error(rho, tau)
        xm = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
        ya = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
        yv = np.kron(ya, I2)
        root = sqrtm(rho)
        lhs = abs(np.trace((yv @ root).conj().T @ ((xm - expectation(xm, tau)) @ root)))
        rhs = eps * op_norm(yv) * op_norm(xm)
        identity = abs(lhs - abs(np.trace(rho @ yv.conj().T @ xm) - np.trace(np.kron(ptrace(rho, [2, 2], [0]), tau) @ yv.conj().T @ xm)))
        worst = max(worst, lhs / rhs if rhs > 0 else 0.0)
        assert identity < 1e-10
    out["cross_term_random_tests"] = dict(trials=400, max_ratio_lhs_over_bound=worst)
    # Resource table (A3)
    res = []
    for e in (0.1, 0.03, 0.01, 0.003):
        a, xn, eta = 1.0, 1.0, 0.1
        res.append(dict(epsilon=e, min_norm=a * (1 - eta) / (e * xn),
                        p_bound_normalised_branch=min(1.0, e * e * xn * xn / (a * a * (1 - eta) ** 2)),
                        p_bound_conservative=min(1.0, (1 + eta) ** 2 * e * e * xn * xn / (a * a * (1 - eta) ** 2))))
    out["resource_bounds"] = res
    # F_q counterexample (A4)
    fq = []
    E = lambda m: expectation(m, I2 / 2)
    for q in (0.0, 0.3, 0.8, 1.0):
        F = lambda m: q * E(m) + (1 - q) * np.trace(m) / 4 * np.eye(4)
        xx = yy = np.kron(X, I2)
        fq.append(dict(q=q, inner=float(abs(np.trace(yy.conj().T @ (xx - F(xx))) / 4)),
                       bimodule_defect=op_norm(F(yy.conj().T @ xx) - yy.conj().T @ F(xx)),
                       projection_defect=op_norm(F(F(xx)) - F(xx))))
    out["Fq_counterexample"] = fq
    return out


if __name__ == "__main__":
    save("obstruction", run())
