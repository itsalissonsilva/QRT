"""WP9A: exact Petz--Jensen--Vrana--Strassen correspondence and its audit.

Claim (unitary W, input set I, output set J):
  Tr J^alpha sigma^(1-alpha) = (d_I e_J / d)^(alpha-1) Tr tau^(2-alpha),
  tau = Tr_{R_I} J,  sigma = I_{R_I}/d_I (x) tau,
so D^Petz_alpha(J||sigma) = log(d_I e_J/d) + S_{2-alpha}(tau), with tau's spectrum the Schmidt
spectrum of the Choi vector across C_IJ.  alpha in [1,2] <-> Jensen--Vrana f_{2-alpha};
alpha = 2 <-> flattening rank; alpha = 0 <-> quadratic response chi_gen = e_J^2 (1 - e^{-D_0}).
"""
from common9 import *


def check_unitary(w, dims, I, J, alphas):
    n = len(dims)
    P = Process.unitary(w, dims)
    Jm = choi_group(P, J); sig = erase_group(P, I, J)
    d = int(np.prod(dims)); dI = int(np.prod([dims[k] for k in I])); eJ = int(np.prod([dims[k] for k in J]))
    lam = schmidt_weights(choi_vector(w, dims), dims + dims, cut_IJ(n, I, J))
    out = dict(flat_J_error=float(np.abs(Jm @ Jm - (eJ / d) * Jm).max()), rows=[])
    for a in alphas:
        lhs = petz_Q(Jm, sig, a)
        rhs = (dI * eJ / d) ** (a - 1) * jv_f(lam, 2 - a)
        out["rows"].append(dict(alpha=a, lhs=lhs, rhs=rhs, rel_err=abs(lhs - rhs) / max(1e-300, abs(rhs)),
                                petz_D=petz_D(Jm, sig, a) if a != 1 else petz_D(Jm, sig, 1.0),
                                sandwiched_D=(sandwiched_D(Jm, sig, a) if a >= 0.5 else None)))
    r = len(lam)
    out.update(d=d, dI=dI, eJ=eJ, rank=r, min_rank=d / (dI * eJ),
               max_rank=min(d * eJ / dI, dI * d / eJ),
               D2_formula=float(np.log(dI * eJ * r / d)), D2_numeric=petz_D(Jm, sig, 2.0))
    # quadratic response from D_0
    sig0 = np.eye(Jm.shape[0]) / Jm.shape[0]
    chi_gen = g_metric(Jm - sig, sig0)
    out["chi_gen"] = chi_gen
    out["chi_from_D0"] = eJ ** 2 * (1 - np.exp(-petz_D(Jm, sig, 0.0)))
    return out


def run():
    rng = np.random.default_rng(9101)
    res = {}
    alphas = [0.0, 0.3, 0.5, 0.99, 1.0, 1.25, 1.5, 1.75, 2.0, 2.5]
    cases = []
    for dims, I, J in (([2, 2, 2], [0], [1]), ([2, 2, 2], [0, 1], [2]), ([2, 2, 2], [2], [0, 1]),
                       ([3, 2], [0], [1]), ([2, 3], [1], [1]), ([2, 2, 2, 2], [0, 3], [1, 2])):
        w = haar(int(np.prod(dims)), rng)
        c = check_unitary(w, dims, I, J, alphas)
        c.update(dims=dims, I=I, J=J)
        cases.append(c)
    res["identity_cases"] = cases
    res["max_rel_err"] = max(r["rel_err"] for c in cases for r in c["rows"])
    res["max_D2_err"] = max(abs(c["D2_formula"] - c["D2_numeric"]) for c in cases)
    res["max_chi_D0_err"] = max(abs(c["chi_gen"] - c["chi_from_D0"]) for c in cases)
    res["petz_ge_sandwiched"] = all(r["sandwiched_D"] is None or r["petz_D"] >= r["sandwiched_D"] - 1e-9
                                    for c in cases for r in c["rows"] if r["alpha"] not in (1.0,))

    # Strassen endpoint: faithfulness and discontinuity
    dims = [2, 2]
    disc = []
    for eps in (0.0, 1e-6, 1e-3, 0.1):
        w = expm(-1j * eps * np.kron(Z, Z)) @ np.kron(haar(2, rng), haar(2, rng)) if eps > 0 else np.kron(haar(2, rng), haar(2, rng))
        c = check_unitary(w, dims, [0], [1], [1.0, 2.0])
        disc.append(dict(eps=eps, rank=c["rank"], D2=c["D2_numeric"], D1=c["rows"][0]["petz_D"], chi_gen=c["chi_gen"]))
    res["strassen_discontinuity"] = disc

    # Petz is not monotone in the first argument (relative submajorisation condition T(rho) >= rho')
    viol = None
    for trial in range(4000):
        a = rng.uniform(1.2, 2.0)
        g = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); rho = g @ g.conj().T; rho /= np.trace(rho).real
        g = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); sig = g @ g.conj().T; sig /= np.trace(sig).real
        v = rng.normal(size=2) + 1j * rng.normal(size=2); v /= np.linalg.norm(v)
        t = rng.uniform(0.05, 1.0) * np.real(1 / (np.vdot(v, np.linalg.inv(rho) @ v)))
        rho_p = rho - t * np.outer(v, v.conj())        # 0 <= rho_p <= rho
        if np.linalg.eigvalsh(rho_p).min() < -1e-12:
            continue
        qp = petz_Q(rho_p, sig, a); q = petz_Q(rho, sig, a)
        if qp > q + 1e-9:
            viol = dict(alpha=a, Q_rho=q, Q_rho_prime=qp, sandwiched_rho=float(np.exp((a - 1) * sandwiched_D(rho, sig, a))),
                        sandwiched_rho_prime=float(np.trace(np.linalg.matrix_power(psd_power(sig, (1 - a) / (2 * a)) @ rho_p @ psd_power(sig, (1 - a) / (2 * a)), 1)).real))
            viol["sandwiched_rho_prime"] = float(np.sum(np.clip(np.linalg.eigvalsh(psd_power(sig, (1 - a) / (2 * a)) @ rho_p @ psd_power(sig, (1 - a) / (2 * a))), 0, None) ** a))
            viol["trial"] = trial
            break
    res["petz_first_argument_violation"] = viol

    # Multiplicativity and block additivity of Petz Q (exact identities)
    g = lambda: (lambda m: m @ m.conj().T)(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))
    r1, s1, r2, s2 = g(), g(), g(), g()
    a = 1.6
    res["petz_multiplicative_err"] = abs(petz_Q(np.kron(r1, r2), np.kron(s1, s2), a) - petz_Q(r1, s1, a) * petz_Q(r2, s2, a))
    blk = lambda x, y: np.block([[x, np.zeros((2, 2))], [np.zeros((2, 2)), y]])
    res["petz_block_additive_err"] = abs(petz_Q(blk(r1, r2), blk(s1, s2), a) - petz_Q(r1, s1, a) - petz_Q(r2, s2, a))

    # Monotonicity in the erased input set: alpha=1 chain rule; other alphas tested
    mono = {}
    for a in (0.0, 0.5, 1.0, 1.5, 2.0):
        worst = np.inf
        for trial in range(30):
            dims = [2, 2, 2]
            w = haar(8, rng); P = Process.unitary(w, dims)
            Jm = choi_group(P, [2])
            small = petz_D(Jm, erase_group(P, [0], [2]), a)
            big = petz_D(Jm, erase_group(P, [0, 1], [2]), a)
            worst = min(worst, big - small)
        mono[str(a)] = float(worst)
    res["monotone_in_input_set_min_gap"] = mono
    return res


if __name__ == "__main__":
    save("petz_jv", run())
