"""Dirac quantum-walk continuum: independent reproduction (WP7D).

U_a(k) = exp(-i m a X) exp(-i k a Z),  h(k) = m X + k Z.
Checks: band bound ||(U_a^n - e^{-ith}) 1_{|k|<=K}|| <= t a |m| K, exact dispersion
cos(a E) = cos(a m) cos(a k), held-out boost covariance, vacuum projector convergence,
exact finite causal support, port-adjacency reconstruction with relabelling, and the
unequal-velocity negative control.  The effective generator is computed here by a
principal matrix logarithm (WP6 used an explicit arctan formula).
"""
from common7 import *


def walk_symbol(k, a, m=0.7, v=1):
    return expm(-1j * m * a * X) @ expm(-1j * v * k * a * Z)


def h_eff(k, a, m=0.7, v=1):
    return (1j / a) * logm(walk_symbol(k, a, m, v))


def e_eff(k, a, m=0.7, v=1):
    return float(np.max(np.linalg.eigvalsh((h_eff(k, a, m, v) + h_eff(k, a, m, v).conj().T) / 2)))


def table(m=0.7, t=2.0, K=2.0, nk=161):
    ks = np.linspace(-K, K, nk)
    rows = []
    for a in (0.2, 0.1, 0.05, 0.025):
        n = int(round(t / a))
        ev = pr = ms = cov = disp = 0.0
        for k in ks:
            h = m * X + k * Z
            ev = max(ev, op_norm(np.linalg.matrix_power(walk_symbol(k, a, m), n) - expm(-1j * t * h)))
            ha = h_eff(k, a, m); ea = e_eff(k, a, m)
            pr = max(pr, op_norm(ha / ea - h / np.sqrt(m * m + k * k)) / 2)
            ms = max(ms, abs(ea * ea - m * m - k * k))
            disp = max(disp, abs(np.cos(a * ea) - np.cos(a * m) * np.cos(a * k)))
        bres = 0.0
        for k in (-1.7, -0.8, 0.35, 1.4):
            e = e_eff(k, a, m)
            for eta in (0.2, 0.6):
                ep = e * np.cosh(eta) - k * np.sinh(eta); kp = k * np.cosh(eta) - e * np.sinh(eta)
                s = expm(-eta * Z / 2)
                d0 = X @ (e * I2 - h_eff(k, a, m)); d1 = X @ (ep * I2 - h_eff(kp, a, m))
                cov = max(cov, op_norm(s @ d0 @ np.linalg.inv(s) - d1))
                bres = max(bres, abs(2 * (np.cos(a * ep) - np.cos(a * m) * np.cos(a * kp)) / a ** 2))
        rows.append(dict(a=a, evolution_error=ev, bound=t * a * m * K, vacuum_projector_error=pr,
                         heldout_boost_error=cov, mass_shell_error=ms, exact_dispersion_residual=disp,
                         boosted_dispersion_residual=bres))
    return rows


def realspace(cells, a, m=0.7, v=1):
    shift = np.zeros((2 * cells, 2 * cells), complex)
    for j in range(cells):
        shift[2 * ((j + v) % cells), 2 * j] = 1
        shift[2 * ((j - v) % cells) + 1, 2 * j + 1] = 1
    return np.kron(np.eye(cells), expm(-1j * m * a * X)) @ shift


def run():
    out = {"continuum": table()}
    cells, steps = 101, 18
    u = realspace(cells, 0.1)
    psi = np.zeros(2 * cells, complex); psi[2 * (cells // 2)] = 1
    for _ in range(steps):
        psi = u @ psi
    p = (abs(psi.reshape(cells, 2)) ** 2).sum(1)
    outside = abs(np.arange(cells) - cells // 2) > steps
    out["causal_support"] = dict(outside_probability=float(p[outside].sum()), norm=float(p.sum()))
    # Port reconstruction: one-step transition weights are sums of squared moduli (no cancellation)
    rng = np.random.default_rng(737)
    c2 = 11
    uu = realspace(c2, 0.1); g = haar(2 * c2, rng)
    ports = [np.kron(np.diag(np.eye(c2)[j]), I2) for j in rng.permutation(c2)]
    wfun = lambda U, Ps: np.array([[np.linalg.norm(P @ U @ Q) ** 2 / 2 for Q in Ps] for P in Ps])
    w0 = wfun(uu, ports); w1 = wfun(g @ uu @ g.conj().T, [g @ P @ g.conj().T for P in ports])
    out["port_reconstruction"] = dict(degree=[int(x) for x in (w0 > 1e-10).sum(1)],
                                      conjugation_invariance=float(abs(w0 - w1).max()),
                                      haar_degree=[int(x) for x in (wfun(haar(2 * c2, rng), ports) > 1e-10).sum(1)])
    # Unequal-velocity control: species with shift 2 tested against the unit-speed boost
    neg = []
    for a in (0.1, 0.05, 0.025):
        k, eta = 1.1, 0.4
        e = e_eff(k, a, v=2)
        ep = e * np.cosh(eta) - k * np.sinh(eta); kp = k * np.cosh(eta) - e * np.sinh(eta)
        neg.append(dict(a=a, residual=float(abs(ep ** 2 - 4 * kp ** 2 - 0.49))))
    E = np.sqrt(0.49 + 4 * 1.21); eta = 0.4
    ep = E * np.cosh(eta) - 1.1 * np.sinh(eta); kp = 1.1 * np.cosh(eta) - E * np.sinh(eta)
    out["unequal_velocity"] = dict(rows=neg, continuum_limit=float(ep ** 2 - 4 * kp ** 2 - 0.49))
    out["scope"] = "Cells, adjacency, components, step order and time calibration are supplied inputs."
    return out


if __name__ == "__main__":
    save("dirac", run())
