"""Spectral influence of quantum processes: identities, bounds and controls (WP8B/C).

Every quantity is computed from first principles (Choi states, Heisenberg images, Schmidt
weights) and compared with the closed-form statements of the manuscript.
"""
from spectral_core import *

LOG2 = np.log(2)


def random_channel(din, dout, rank, rng):
    g = rng.normal(size=(rank * dout, din)) + 1j * rng.normal(size=(rank * dout, din))
    q, _ = np.linalg.qr(g)                      # isometry din -> rank*dout
    return [q[r * dout:(r + 1) * dout, :] for r in range(rank)]


def eb_qubit_channel(rng, outcomes=4):
    """Random measure-and-prepare (entanglement-breaking) channel C^2 -> C^2."""
    v = haar(2 * outcomes, rng)[:, :2]          # isometry: POVM via Naimark
    kraus = []
    for x in range(outcomes):
        row = v[2 * x:2 * x + 2, :]             # 2x2 block
        f = row.conj().T @ row                  # POVM element
        w, u = np.linalg.eigh(f)
        psi = haar(2, rng)[:, 0]
        for k in range(2):
            if w[k] > 1e-14:
                kraus.append(np.sqrt(w[k]) * np.outer(psi, u[:, k].conj()))
    return kraus


def run():
    rng = np.random.default_rng(8101)
    out = {}

    # 1. Bridge identity g_{sigma0}(Delta J) = chi_gen = 3 chi (qubit ports), unitary and general channels
    rows = []
    for trial in range(4):
        dims = [2, 2, 2]
        w = haar(8, rng)
        U = Process.unitary(w, dims)
        kr = random_channel(8, 8, 3, rng)
        C = Process(kr, dims, dims)
        for name, proc in (("unitary", U), ("channel", C)):
            for (i, j) in ((0, 1), (2, 0)):
                J = choi_port(proc, j); Jp = choi_port_erased(proc, i, j)
                s0 = np.eye(J.shape[0]) / J.shape[0]
                rows.append(dict(kind=name, i=i, j=j, g_sigma0=g_metric(J - Jp, s0),
                                 chi_gen=chi_gen(proc, i, j), three_chi=3 * chi_qubit_commutator(proc, i, j),
                                 support_gap=float(np.linalg.eigvalsh(Jp - J / proc.in_dims[i] ** 2).min())))
    out["bridge_identity"] = dict(rows=rows, max_error=max(max(abs(r["g_sigma0"] - r["chi_gen"]),
                                                               abs(r["chi_gen"] - r["three_chi"])) for r in rows),
                                  min_support_gap=min(r["support_gap"] for r in rows))
    # mixed port dimensions: qutrit input, qubit output
    dims = [3, 2]
    w = haar(6, rng); P = Process.unitary(w, dims)
    J = choi_port(P, 1); Jp = choi_port_erased(P, 0, 1)
    out["bridge_mixed_dims"] = dict(g_sigma0=g_metric(J - Jp, np.eye(12) / 12), chi_gen=chi_gen(P, 0, 1))

    # 2. Noisy realisation: exact Q2 identity and two-sided bounds; Renyi-alpha second order
    dims = [2, 2, 2]
    w = haar(8, rng); U = Process.unitary(w, dims)
    i, j = 0, 2
    J = choi_port(U, j); Jp = choi_port_erased(U, i, j)
    D = J.shape[0]; s0 = np.eye(D) / D
    cg = chi_gen(U, i, j); lam = float(np.linalg.eigvalsh(Jp).max())
    noisy = []
    for eps in (1.0, 0.5, 0.2, 0.1, 0.05, 0.02, 0.01):
        r_e = (1 - eps) * s0 + eps * J; s_e = (1 - eps) * s0 + eps * Jp
        q2 = sandwiched_Q(r_e, s_e, 2.0)
        lower = cg / (1 + eps * (D * lam - 1)); upper = cg / (1 - eps) if eps < 1 else float("inf")
        rec = dict(eps=eps, Q2=q2, ratio=(q2 - 1) / eps ** 2, exact_metric=g_metric(r_e - s_e, s_e) / eps ** 2,
                   lower=lower, upper=(upper if np.isfinite(upper) else None))
        for a in (0.5, 1.0, 2.0, 5.0):
            rec[f"D_alpha_{a}_over_eps2"] = sandwiched_D(r_e, s_e, a) / eps ** 2
        noisy.append(rec)
    out["noisy_bridge"] = dict(chi_gen=cg, lambda_max_comparator=lam, D=D, rows=noisy,
                               note="second order: D_alpha ~ (alpha/2) eps^2 chi_gen")

    # 3. Parallel additivity and data processing
    w1 = haar(4, rng); w2 = haar(4, rng)
    P1 = Process.unitary(w1, [2, 2]); P2 = Process.unitary(w2, [2, 2])
    Pp = Process.unitary(np.kron(w1, w2), [2, 2, 2, 2])
    add = {}
    for a in (0.5, 1.0, 2.0, 3.0):
        # composite: input ports (0,2) erased together vs output ports (1,3): use joint erasure via grouping
        J12 = np.kron(choi_port(P1, 1), choi_port(P2, 1))
        J12p = np.kron(choi_port_erased(P1, 0, 1), choi_port_erased(P2, 0, 1))
        add[str(a)] = dict(composite=sandwiched_D(J12, J12p, a),
                           sum=spectral_influence(P1, 0, 1, a) + spectral_influence(P2, 0, 1, a))
    out["parallel_additivity"] = add
    # output post-processing (amplitude damping on output j) and unital input preprocessing on i
    dims = [2, 2]
    w = haar(4, rng); U = Process.unitary(w, dims)
    ad = [np.array([[1, 0], [0, np.sqrt(0.6)]]), np.array([[0, np.sqrt(0.4)], [0, 0]])]
    post = Process([kron(I2, k) @ w for k in ad], dims, dims)
    phase = [np.sqrt(0.5) * I2, np.sqrt(0.5) * Z]                 # unital (dephasing) on input 0
    pre = Process([w @ kron(k, I2) for k in phase], dims, dims)
    dp = {}
    for a in (0.5, 1.0, 2.0, 4.0):
        dp[str(a)] = dict(original=spectral_influence(U, 0, 1, a), postprocessed=spectral_influence(post, 0, 1, a),
                          unital_preprocessed=spectral_influence(pre, 0, 1, a))
    out["data_processing"] = dp

    # 4. Quantum-transmission certificate: D_max > log d_i  =>  not entanglement breaking
    ident = Process.unitary(np.eye(2), [2])
    dephase_copy = Process([np.diag([1, 0]).astype(complex), np.diag([0, 1]).astype(complex)], [2], [2])
    eb_vals = []
    chi_eb = []
    for _ in range(300):
        eb = Process(eb_qubit_channel(rng), [2], [2])
        eb_vals.append(spectral_influence(eb, 0, 0, np.inf))
        chi_eb.append(chi_gen(eb, 0, 0) / 3)
    unit_vals = [spectral_influence(Process.unitary(haar(2, rng), [2]), 0, 0, np.inf) for _ in range(20)]
    # amplitude damping family: EB only at eta = 0
    ampd = []
    for eta in (0.0, 0.05, 0.2, 0.5, 0.9):
        kk = [np.array([[1, 0], [0, np.sqrt(eta)]], complex), np.array([[0, np.sqrt(1 - eta)], [0, 0]], complex)]
        pr = Process(kk, [2], [2])
        ampd.append(dict(eta=eta, Dmax_bits=spectral_influence(pr, 0, 0, np.inf) / LOG2,
                         chi=chi_gen(pr, 0, 0) / 3))
    out["quantum_certificate"] = dict(
        identity_Dmax_bits=spectral_influence(ident, 0, 0, np.inf) / LOG2,
        identity_I_alpha_bits={str(a): spectral_influence(ident, 0, 0, a) / LOG2 for a in (0.5, 1.0, 2.0)},
        identity_chi=chi_gen(ident, 0, 0) / 3,
        dephase_copy_Dmax_bits=spectral_influence(dephase_copy, 0, 0, np.inf) / LOG2,
        dephase_copy_chi=chi_gen(dephase_copy, 0, 0) / 3,
        eb_max_Dmax_bits=max(eb_vals) / LOG2, eb_max_chi=max(chi_eb), eb_samples=len(eb_vals),
        unitary_min_Dmax_bits=min(unit_vals) / LOG2, amplitude_damping=ampd)

    # 5. Preparation identity and LOCC-spectral bounds (pure Choi tensor across the influence cut)
    prep = []
    for n in (3, 4):
        dims = [2] * n
        for trial in range(2):
            w = haar(2 ** n, rng); U = Process.unitary(w, dims)
            psi = choi_vector(w, dims)
            for (i, j) in ((0, 1), (n - 1, 0)):
                lam_c = schmidt_weights(psi, dims + dims, influence_cut(n, i, j))
                F2 = float(np.sum(lam_c ** 2)); d = 2 ** n; di = dj = 2
                cg = chi_gen(U, i, j)
                bounds = {}
                for a in (0.0, 0.5, 0.9):
                    Fa = float(np.sum(lam_c ** a)) if a > 0 else float(len(lam_c))
                    bounds[str(a)] = dj ** 2 - (d * dj / di) * Fa ** (-1 / (1 - a))
                prep.append(dict(n=n, i=i, j=j, chi_gen=cg, identity_rhs=dj ** 2 - (d * dj / di) * F2,
                                 bounds=bounds, rank=int(len(lam_c))))
    # structured examples: identity (no cross influence), SWAP chains
    dims = [2, 2, 2]
    perm = np.zeros((8, 8), complex)                  # cyclic shift 0->1->2->0
    for b in range(8):
        bits = [(b >> (2 - k)) & 1 for k in range(3)]
        nb = [bits[2], bits[0], bits[1]]
        perm[sum(v << (2 - k) for k, v in enumerate(nb)), b] = 1
    S = Process.unitary(perm, dims)
    shift = {f"{i}->{j}": chi_gen(S, i, j) / 3 for i in range(3) for j in range(3)}
    out["preparation_identity"] = dict(rows=prep, max_error=max(abs(r["chi_gen"] - r["identity_rhs"]) for r in prep),
                                       bounds_hold=all(r["chi_gen"] <= b + 1e-10 for r in prep for b in r["bounds"].values()),
                                       cyclic_shift_chi=shift)
    # bipartite unitaries: chi = (4/3)(1 - sum lambda^2) both directions
    bip = []
    cnot = np.eye(4, dtype=complex)[[0, 1, 3, 2]]
    swap = np.eye(4, dtype=complex)[[0, 2, 1, 3]]
    for name, w in (("CNOT", cnot), ("SWAP", swap), ("product", np.kron(haar(2, rng), haar(2, rng))),
                    ("haar", haar(4, rng))):
        U = Process.unitary(w, [2, 2])
        lam_ab = schmidt_weights(choi_vector(w, [2, 2]), [2, 2, 2, 2], [1, 3])
        bip.append(dict(name=name, chi_A_to_B=chi_gen(U, 0, 1) / 3, chi_B_to_A=chi_gen(U, 1, 0) / 3,
                        formula=4 / 3 * (1 - float(np.sum(lam_ab ** 2))), op_schmidt_rank=int(len(lam_ab))))
    out["bipartite"] = bip

    # 6. Bottleneck composition: influence i->k through Psi o Lambda bounded by influence into the middle interface
    comp = []
    for trial in range(5):
        L = haar(8, rng); Pm = haar(8, rng)
        lam_proc = Process.unitary(L, [2, 2, 2]); full = Process.unitary(Pm @ L, [2, 2, 2])
        for a in (1.0, 2.0):
            Jm = choi_port_full(lam_proc); Jmp = erase_full(lam_proc, 0)
            comp.append(dict(alpha=a, composite_0_to_2=spectral_influence(full, 0, 2, a),
                             into_middle=sandwiched_D(Jm, Jmp, a)))
    out["bottleneck"] = dict(rows=comp, holds=all(r["composite_0_to_2"] <= r["into_middle"] + 1e-9 for r in comp))
    return out


def choi_port_full(proc):
    """Choi state of the whole channel (all outputs)."""
    d = proc.d_in; do = proc.d_out
    J = np.zeros((d * do, d * do), complex)
    for e in matrix_units(do):
        J += np.kron(proc.heis(e.conj().T).T, e)
    return J / d


def erase_full(proc, i):
    J = choi_port_full(proc)
    dims = proc.in_dims + [proc.d_out]
    keep = [k for k in range(len(dims)) if k != i]
    return insert_identity(ptrace(J, dims, keep), i, dims) / proc.in_dims[i]


if __name__ == "__main__":
    save("spectral_influence", run())
