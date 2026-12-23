"""WP9B: multipartite influence, correlation-only transmission and operator-support weights."""
from common9 import *


def cnot_like_classical_share():
    """Classical channel x -> (A,B) = (r, x xor r) with an internal uniform bit r (Kraus form)."""
    kr = []
    for r in (0, 1):
        K = np.zeros((4, 2), complex)
        for x in (0, 1):
            K[2 * r + (x ^ r), x] = 1 / np.sqrt(2)
        for x in (0, 1):   # dephasing of the input: measure x (classical channel)
            pass
        # include classical measurement of x: separate Kraus per (r, x)
        for x in (0, 1):
            Kx = np.zeros((4, 2), complex)
            Kx[2 * r + (x ^ r), x] = 1 / np.sqrt(2)
            kr.append(Kx)
    return Process(kr, [2], [2, 2])


def xor_readout():
    """Channel (A,B) -> C = A xor B (classical)."""
    kr = []
    for a in (0, 1):
        for b in (0, 1):
            K = np.zeros((2, 4), complex)
            K[a ^ b, 2 * a + b] = 1
            kr.append(K)
    return Process(kr, [2, 2], [2])


def compose(P2, P1):
    """Sequential composition P2 o P1 (P1 outputs = P2 inputs)."""
    kr = [k2 @ k1 for k1 in P1.kraus for k2 in P2.kraus]
    return Process(kr, P1.in_dims, P2.out_dims)


def qutrit_secret_sharing():
    """((2,3)) threshold scheme: |s> -> sum_r |r, r+s, r+2s> / sqrt 3 (mod 3); isometry C^3 -> (C^3)^3."""
    V = np.zeros((27, 3), complex)
    for s in range(3):
        for r in range(3):
            V[9 * r + 3 * ((r + s) % 3) + ((r + 2 * s) % 3), s] = 1 / np.sqrt(3)
    return Process([V], [3], [3, 3, 3])


def repetition_ghz():
    V = np.zeros((8, 2), complex); V[0, 0] = 1; V[7, 1] = 1
    return Process([V], [2], [2, 2, 2])


def influence(P, I, J, alpha):
    Jm = choi_group(P, J); s = erase_group(P, I, J)
    if np.isinf(alpha):
        return dmax(Jm, s)
    return sandwiched_D(Jm, s, alpha)


def support_weights(P, J):
    """w_{S|J} = (e_J/d) sum_a ||M_{a,S}||^2 over the orthogonal support decomposition of the
    Heisenberg images M_a = Phi_J^*(G_a) (qubit inputs; Pauli basis)."""
    n = len(P.in_dims); d = P.d_in
    dJ = int(np.prod([P.out_dims[k] for k in J]))
    # Pauli strings on inputs, grouped by support
    pa = [I2, X, Y, Z]
    weights = {}
    Ms = []
    for e in matrix_units(dJ):
        # Heisenberg image of e on grouped outputs J (reuse choi_group logic via embedding)
        idx_rest = [k for k in range(len(P.out_dims)) if k not in J]
        perm = list(J) + idx_rest
        dr = int(np.prod([P.out_dims[k] for k in idx_rest])) if idx_rest else 1
        big = np.kron(e, np.eye(dr))
        sh = [P.out_dims[k] for k in perm]
        t = big.reshape(sh + sh); inv = np.argsort(perm); m = len(P.out_dims)
        op = t.transpose(list(inv) + [m + i for i in inv]).reshape(P.d_out, P.d_out)
        Ms.append(P.heis(op))
    for idx in itertools.product(range(4), repeat=n):
        S = tuple(k for k in range(n) if idx[k] != 0)
        Pm = kron(*[pa[i] for i in idx])
        c = sum(abs(np.trace(Pm @ M)) ** 2 / d for M in Ms)      # ||component||_2^2 = |Tr(P M)|^2 / d
        weights[S] = weights.get(S, 0.0) + dJ * c / d
    return weights


def chi_gen_group(P, I, J):
    Jm = choi_group(P, J); s = erase_group(P, I, J)
    return g_metric(Jm - s, np.eye(Jm.shape[0]) / Jm.shape[0])


def run():
    rng = np.random.default_rng(9201)
    out = {}
    # B1: classical secret sharing counterexample to pairwise causal composition
    Sh = cnot_like_classical_share(); R = xor_readout(); C = compose(R, Sh)
    out["classical_sharing"] = dict(
        x_to_A=influence(Sh, [0], [0], 1.0), x_to_B=influence(Sh, [0], [1], 1.0),
        x_to_AB=influence(Sh, [0], [0, 1], 1.0), composite_x_to_C=influence(C, [0], [0], 1.0),
        A_to_C=influence(R, [0], [0], 1.0), B_to_C=influence(R, [1], [0], 1.0))
    # unitary version: pairwise chain is necessary (check on random composites)
    chain_ok = True
    for trial in range(20):
        dims = [2, 2, 2]
        w1 = kron(haar(4, rng), I2); w2 = kron(I2, haar(4, rng))       # 0-1 coupled, then 1-2 coupled
        P1 = Process.unitary(w1, dims); P2 = Process.unitary(w2, dims); P = Process.unitary(w2 @ w1, dims)
        direct = {(i, j): chi_gen_group(P1, [i], [j]) > 1e-10 for i in range(3) for j in range(3)}
        direct2 = {(i, j): chi_gen_group(P2, [i], [j]) > 1e-10 for i in range(3) for j in range(3)}
        for i in range(3):
            for k in range(3):
                comp = chi_gen_group(P, [i], [k]) > 1e-10
                chain = any(direct[(i, m)] and direct2[(m, k)] for m in range(3))
                if comp and not chain:
                    chain_ok = False
    out["unitary_chain_necessary"] = chain_ok
    # B2: quantum secret sharing and GHZ repetition
    Q = qutrit_secret_sharing()
    out["qutrit_secret_sharing"] = dict(
        single_share=[influence(Q, [0], [j], 1.0) for j in range(3)],
        pair_shares=[influence(Q, [0], list(p), 1.0) for p in ((0, 1), (0, 2), (1, 2))],
        all_shares=influence(Q, [0], [0, 1, 2], 1.0), log9=float(np.log(9)))
    G = repetition_ghz()
    out["ghz_repetition"] = dict(single_Dmax=influence(G, [0], [0], np.inf), log2=float(np.log(2)),
                                 pair_Dmax=influence(G, [0], [0, 1], np.inf),
                                 all_Dmax=influence(G, [0], [0, 1, 2], np.inf), log4=float(np.log(4)))
    # B3: operator-support weights, influence decomposition and Moebius inversion
    dims = [2, 2, 2]
    w = haar(8, rng); P = Process.unitary(w, dims)
    J = [1]
    W = support_weights(P, J)
    errs = []
    subsets = [s for r in range(1, 4) for s in itertools.combinations(range(3), r)]
    F = {}
    for I in subsets:
        lhs = chi_gen_group(P, list(I), J)
        rhs = sum(v for S, v in W.items() if set(S) & set(I))
        F[I] = lhs
        errs.append(abs(lhs - rhs))
    # Moebius recovery: G(A) = sum_{S subseteq A} w_S = Wtot - F(complement of A) (+ w_empty)
    Wtot = sum(v for S, v in W.items() if S)
    rec = {}
    full = (0, 1, 2)
    def Gfun(A):
        comp = tuple(k for k in full if k not in A)
        return W[()] + (Wtot - (F[comp] if comp else 0.0))
    for S in [()] + subsets:
        val = 0.0
        for r in range(len(S) + 1):
            for A in itertools.combinations(S, r):
                val += (-1) ** (len(S) - len(A)) * Gfun(A)
        rec[S] = val
    moeb = max(abs(rec[S] - W[S]) for S in rec)
    # Boolean influence: Inf_k = sum_{S contains k} w_S = chi_gen({k} -> J)
    boolean = max(abs(sum(v for S, v in W.items() if k in S) - F[(k,)]) for k in range(3))
    out["support_weights"] = dict(weights={str(k): v for k, v in W.items()}, decomposition_max_err=float(max(errs)),
                                  moebius_max_err=float(moeb), boolean_influence_err=float(boolean),
                                  all_nonnegative=bool(min(W.values()) >= -1e-14))
    # secret-sharing weights: irreducible multipartite support
    Wq = support_weights(G, [0, 1, 2]) if False else None
    # B4: composition does not close on weights (coherent interference): compare composite weights with
    # the classical 'support-propagation' prediction from the factors' weights
    w1 = kron(haar(4, rng), I2); w2 = kron(I2, haar(4, rng))
    Pc = Process.unitary(w2 @ w1, dims)
    Wc = support_weights(Pc, [2])
    out["composite_weights_example"] = {str(k): v for k, v in Wc.items() if v > 1e-12}
    return out


if __name__ == "__main__":
    save("multipartite", run())
