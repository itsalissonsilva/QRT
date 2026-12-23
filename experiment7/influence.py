"""Operational influence between declared input and output interfaces.

chi_{j<-i}(U) = (1/(24 d)) sum_{P in Pauli_j, Q in Pauli_i} ||[U^dag P U, Q]||_F^2
             = 1 - (1/(6 d)) sum_P ||Tr_i(U^dag P_j U)||_F^2      (qubits)

chi vanishes iff U^dag B(H_j) U commutes with B(H_i), i.e. iff no intervention on
input i, with any background state on the other inputs (including entangled
ancillas), changes the statistics of output j.  It is a declared averaged norm;
worst-case strengths are bounded separately.  The maximally-mixed-background
marginal test is NOT faithful (CNOT counterexample, see run()).
"""
from common7 import *


def chi_matrix(u, n):
    d = 2 ** n
    out = np.zeros((n, n))
    for j in range(n):
        ms = [u.conj().T @ local(p, j, n) @ u for p in PAULIS]
        for i in range(n):
            if i == j:
                continue
            s = sum(np.linalg.norm(ptrace_site(m, i, n)) ** 2 for m in ms)
            out[j, i] = 1 - s / (6 * d)
    return np.clip(out, 0, None)


def commutator_chi(u, n, j, i):
    d = 2 ** n
    tot = 0.0
    for p in PAULIS:
        m = u.conj().T @ local(p, j, n) @ u
        for q in PAULIS:
            qq = local(q, i, n)
            tot += np.linalg.norm(m @ qq - qq @ m) ** 2
    return tot / (24 * d)


def mixed_background_signal(u, n, j, i, rng, trials=200):
    """Change of output-j marginal when input i is varied and every other input is
    maximally mixed (the flawed WP4 diagnostic).  Returns max trace distance."""
    d = 2 ** n
    best = 0.0
    def out_marg(rho_i):
        ops = [np.eye(2) / 2 if k != i else rho_i for k in range(n)]
        r = u @ kron(*ops) @ u.conj().T
        return ptrace(r, [2] * n, [j])
    for _ in range(trials):
        a = haar(2, rng)[:, 0]; b = haar(2, rng)[:, 0]
        best = max(best, 0.5 * trace_norm(out_marg(np.outer(a, a.conj())) - out_marg(np.outer(b, b.conj()))))
    return best


def product_background_signal(u, n, j, i, rng, trials=200):
    """Same, but with random pure product backgrounds (still not exhaustive)."""
    best = 0.0
    for _ in range(trials):
        bg = [haar(2, rng)[:, 0] for _ in range(n)]
        def out_marg(vec_i):
            vs = [bg[k] if k != i else vec_i for k in range(n)]
            psi = u @ kron(*[v.reshape(-1, 1) for v in vs]).ravel()
            return ptrace(np.outer(psi, psi.conj()), [2] * n, [j])
        a = haar(2, rng)[:, 0]; b = haar(2, rng)[:, 0]
        best = max(best, 0.5 * trace_norm(out_marg(a) - out_marg(b)))
    return best


def cnot():
    u = np.eye(4, dtype=complex)
    u[[2, 3]] = u[[3, 2]]
    return u


def run():
    rng = np.random.default_rng(707)
    c = cnot()                                # qubit 0 control, qubit 1 target
    res = dict(
        cnot_chi_target_from_control=float(chi_matrix(c, 2)[1, 0]),
        cnot_chi_control_from_target=float(chi_matrix(c, 2)[0, 1]),
        cnot_mixed_background_signal_target_from_control=mixed_background_signal(c, 2, 1, 0, rng),
        cnot_product_background_signal_target_from_control=product_background_signal(c, 2, 1, 0, rng),
        cnot_mixed_background_signal_control_from_target=mixed_background_signal(c, 2, 0, 1, rng),
        cnot_product_background_signal_control_from_target=product_background_signal(c, 2, 0, 1, rng),
    )
    # Heisenberg images: U^dag Z_1 U = Z_0 Z_1 and U^dag X_0 U = X_0 X_1, so each output depends on both inputs.
    res["note"] = ("CNOT: chi = 2/3 in both directions. With every other input maximally mixed the marginal "
                   "test reports zero signalling in both directions; pure product backgrounds expose it "
                   "(random-trial values are lower bounds on the worst-case signalling, which equals 1).")
    # Formula check against direct commutators
    u = haar(8, rng)
    cm = chi_matrix(u, 3)
    res["formula_check_max_error"] = float(max(abs(cm[j, i] - commutator_chi(u, 3, j, i))
                                               for j in range(3) for i in range(3) if i != j))
    # Pure product inputs certify only lower bounds; give the classical-control example
    return res


if __name__ == "__main__":
    save("influence", run())
