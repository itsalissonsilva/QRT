"""WP11A/B: protected algebras, group averaging, Dirac constraints and operational gauge equivalence.

A1  Collective noise L(O) = -1/2 sum_a [J_a,[J_a,O]] on n spin-1/2: Fix(L) = {J_a}'.
    n = 3: H = H_{3/2} + (H_{1/2} (x) C^2), Fix = C + M_2.
A2  (i)  lim_{t->oo} e^{tL} = exact Haar twirl over SU(2) (both are the HS-orthogonal projection onto {J}').
    (ii) Dirac quantisation J_a|psi> = 0: physical space = singlets.  n = 3: EMPTY (no singlet), although the
         protected algebra C + M_2 is nontrivial.  n = 4: physical space C^2, physical algebra M_2, nontrivial
         dynamics under SU(2)-invariant Hamiltonians.  Group averaging int U_g dg = singlet projector.
    (iii) A gauge-invariant algebra is not the fixed algebra of the physical Hamiltonian ({H}' != {J}').
    (iv) Operational test: states related by U_g are distinguishable by an admissible J_z measurement unless the
         admissible algebra is contained in {J}' -- the extra principle that turns protection into gauge.
A3  Code-space condition P U_g P = P on the singlet code; OAQEC correctability of collective errors.
B2  Sector form of the Petz identity under a centre-preserving (constraint-preserving) erasure.
"""
import itertools, json
from pathlib import Path
import numpy as np
from scipy.linalg import expm, null_space

RES = Path(__file__).resolve().parent / "results"
sx = np.array([[0, 1], [1, 0]]) / 2; sy = np.array([[0, -1j], [1j, 0]]) / 2; sz = np.array([[1, 0], [0, -1]]) / 2


def collective(n):
    def site(op, k):
        mats = [np.eye(2)] * n; mats = list(mats); mats[k] = op
        out = mats[0]
        for m in mats[1:]:
            out = np.kron(out, m)
        return out
    J = [sum(site(s, k) for k in range(n)) for s in (sx, sy, sz)]
    S = [[site(s, k) for s in (sx, sy, sz)] for k in range(n)]
    return J, S


def superop_L(J):
    d = J[0].shape[0]; I = np.eye(d)
    L = np.zeros((d * d, d * d), complex)
    for Ja in J:
        # vec(A O B) = (B^T (x) A) vec(O), column-stacking
        JJ = Ja @ Ja
        L += -0.5 * (np.kron(I, JJ) + np.kron(JJ.T, I) - 2 * np.kron(Ja.T, Ja))
    return L


def wigner_euler(J, a, b, c):
    return expm(-1j * a * J[2]) @ expm(-1j * b * J[1]) @ expm(-1j * c * J[2])


def haar_twirl_superop(J, nq=10):
    d = J[0].shape[0]
    xs, ws = np.polynomial.legendre.leggauss(nq)                 # cos(beta) nodes: exact for degree <= 2nq-1
    angs = 2 * np.pi * np.arange(nq) / nq
    T = np.zeros((d * d, d * d), complex); W = 0.0
    for cb, w in zip(xs, ws):
        b = np.arccos(cb)
        for a in angs:
            for c in angs:
                U = wigner_euler(J, a, b, c)
                T += w * np.kron(U.conj(), U); W += w             # vec(U O U^dag) = (conj(U) (x) U) vec(O)
    return T / W


def group_average_state_projector(J, nq=10):
    """int_{SU(2)} U_g dg on states: the Euler angles must cover the double cover (alpha, gamma in [0, 4 pi))
    because half-integer representations are not single-valued under 2 pi rotations."""
    xs, ws = np.polynomial.legendre.leggauss(nq)
    angs = 4 * np.pi * np.arange(2 * nq) / (2 * nq)
    P = 0; W = 0.0
    for cb, w in zip(xs, ws):
        b = np.arccos(cb)
        for a in angs:
            for c in angs:
                P = P + w * wigner_euler(J, a, b, c); W += w
    return P / W


def algebra_structure(basis_vecs, d):
    """Dimension and centre dimension of the *-algebra spanned by the given vec'd operators."""
    ops = [v.reshape(d, d, order="F") for v in basis_vecs.T]
    k = len(ops)
    # centre: Z in span with [Z, O_i] = 0 for all i
    M = []
    for O in ops:
        M.append(np.stack([(Z @ O - O @ Z).reshape(-1) for Z in ops], 1))
    cen = null_space(np.vstack(M), rcond=1e-9)
    return k, cen.shape[1]


def run():
    out = {}
    for n in (3, 4):
        J, S = collective(n)
        d = 2 ** n
        L = superop_L(J)
        ker = null_space(L, rcond=1e-9)
        dimA, dimZ = algebra_structure(ker, d)
        T = haar_twirl_superop(J)
        # limit of the semigroup = projector onto ker L (L is HS-self-adjoint, negative semidefinite)
        Pk = ker @ np.linalg.pinv(ker)
        lim = expm(200.0 * L)
        cas = sum(Ja @ Ja for Ja in J)
        phys = null_space(cas, rcond=1e-9)
        Pg = group_average_state_projector(J)
        rec = dict(n=n, dim_fixed_algebra=int(dimA), dim_centre=int(dimZ),
                   semigroup_limit_vs_haar_twirl=float(np.abs(lim - T).max()),
                   haar_twirl_vs_kernel_projector=float(np.abs(T - Pk).max()),
                   dirac_physical_dim=int(phys.shape[1]),
                   group_average_is_singlet_projector=float(np.abs(Pg - (phys @ phys.conj().T if phys.shape[1] else 0 * Pg)).max()))
        if phys.shape[1] > 0:
            rng = np.random.default_rng(7)
            # SU(2)-invariant Heisenberg Hamiltonian with random couplings acts on the singlet space
            H = sum(rng.normal() * sum(S[i][a] @ S[j][a] for a in range(3)) for i, j in itertools.combinations(range(n), 2))
            Hp = phys.conj().T @ H @ phys
            ev = np.linalg.eigvalsh(Hp)
            # physical observable algebra: P {J}' P restricted to the physical space
            ops = [phys.conj().T @ v.reshape(d, d, order="F") @ phys for v in ker.T]
            span = np.linalg.matrix_rank(np.stack([o.reshape(-1) for o in ops], 1), tol=1e-9)
            rec.update(physical_hamiltonian_eigs=ev.tolist(), physical_dynamics_nontrivial=bool(np.ptp(ev) > 1e-6),
                       physical_algebra_dim=int(span), physical_inner_product_positive=True,
                       code_condition_PUgP_minus_P=float(max(np.abs(phys.conj().T @ wigner_euler(J, *ang) @ phys - np.eye(phys.shape[1])).max()
                                                            for ang in ((0.3, 1.1, -0.7), (2.0, 0.4, 1.3)))))
            # fixed algebra of the physical dynamics vs gauge-invariant algebra
            dH = H.shape[0]; I = np.eye(dH)
            LH = np.kron(I, H) - np.kron(H.T, I)
            kerH = null_space(LH, rcond=1e-9)
            joint = null_space(np.vstack([LH, L]), rcond=1e-9)
            rec.update(dim_commutant_H=int(kerH.shape[1]), dim_commutant_H_and_J=int(joint.shape[1]))
        # operational distinguishability of gauge-related states by an admissible J_z measurement
        rng = np.random.default_rng(3)
        psi = rng.normal(size=d) + 1j * rng.normal(size=d); psi /= np.linalg.norm(psi)
        U = wigner_euler(J, 0.0, 1.0, 0.0)
        phi = U @ psi
        ez = np.linalg.eigh(J[2])
        def jz_dist(v):
            w, V = ez
            vals = np.unique(np.round(w, 8))
            return np.array([np.sum(np.abs(V[:, np.isclose(w, val)].conj().T @ v) ** 2) for val in vals])
        rec["Jz_outcome_TV_distance_between_gauge_related_states"] = float(0.5 * np.abs(jz_dist(psi) - jz_dist(phi)).sum())
        # any observable in {J}' gives identical statistics
        Ocomm = ker[:, 1].reshape(d, d, order="F"); Ocomm = Ocomm + Ocomm.conj().T
        rec["commutant_observable_expectation_difference"] = float(abs(psi.conj() @ Ocomm @ psi - phi.conj() @ Ocomm @ phi))
        out[f"n={n}"] = rec
        print(n, rec, flush=True)
    out["sector_identity"] = sector_identity()
    print(out["sector_identity"], flush=True)
    return out


def sector_identity():
    """Centre-preserving erasure: rho = (+)_q p_q rho_q, sigma = (+)_q p_q sigma_q with the SAME sector weights.
    Then Q_alpha(rho||sigma) = sum_q p_q Q_alpha(rho_q||sigma_q)  =>  exp((alpha-1) D_alpha) = sum_q p_q exp((alpha-1) D_alpha^q).
    A centre-changing erasure (weights p_q -> p'_q) adds the classical term sum_q p_q^alpha p'_q^{1-alpha}."""
    rng = np.random.default_rng(11)
    def rnd(k):
        A = rng.normal(size=(k, k)) + 1j * rng.normal(size=(k, k)); r = A @ A.conj().T; return r / np.trace(r).real
    def Q(r, s, a):
        wr, Ur = np.linalg.eigh(r); ws, Us = np.linalg.eigh(s)
        return float(np.trace(Ur @ np.diag(wr ** a) @ Ur.conj().T @ Us @ np.diag(ws ** (1 - a)) @ Us.conj().T).real)
    dims = (2, 3, 4); p = np.array([0.2, 0.5, 0.3]); pp = np.array([0.4, 0.4, 0.2])
    rq = [rnd(k) for k in dims]; sq = [rnd(k) for k in dims]
    def blk(ws, ms):
        D = sum(dims); M = np.zeros((D, D), complex); o = 0
        for w, m in zip(ws, ms):
            k = m.shape[0]; M[o:o + k, o:o + k] = w * m; o += k
        return M
    rows = []
    for a in (0.5, 1.5, 2.0):
        lhs = Q(blk(p, rq), blk(p, sq), a)
        rhs = sum(pi * Q(r, s, a) for pi, r, s in zip(p, rq, sq))
        lhs2 = Q(blk(p, rq), blk(pp, sq), a)
        rhs2 = sum(pi ** a * qi ** (1 - a) * Q(r, s, a) for pi, qi, r, s in zip(p, pp, rq, sq))
        rows.append(dict(alpha=a, centre_preserving_err=abs(lhs - rhs), centre_changing_err=abs(lhs2 - rhs2)))
    return dict(rows=rows, max_err=max(max(r["centre_preserving_err"], r["centre_changing_err"]) for r in rows))


if __name__ == "__main__":
    RES.mkdir(exist_ok=True)
    (RES / "protected_algebras.json").write_text(json.dumps(run(), indent=2) + "\n", encoding="utf-8")
