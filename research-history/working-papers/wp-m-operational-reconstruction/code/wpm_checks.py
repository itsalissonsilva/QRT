"""WP-M exact/finite checks.

These are small, exact or floating-point-exact (tolerance 1e-10) checks of
finite-dimensional illustrations of the general theorems in WPM_proofs.md.
They do NOT prove the infinite-dimensional theorems; they verify conventions,
algebraic identities and the counterexample constructions that are finite.

Run from the workspace root:
    python -X utf8 research-history/working-papers/wp-m-operational-reconstruction/code/wpm_checks.py
Writes only research-history/working-papers/wp-m-operational-reconstruction/data/wpm_checks.json.
"""
from __future__ import annotations

import itertools
import json
import os
import platform
import sys

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "data", "wpm_checks.json")
TOL = 1e-10
results: dict = {"checks": {}, "environment": {
    "python": sys.version.split()[0], "numpy": np.__version__,
    "sympy": sp.__version__, "platform": platform.platform()}}


def record(name: str, ok: bool, **info):
    results["checks"][name] = {"pass": bool(ok), **info}
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}: {info}")
    if not ok:
        raise AssertionError(name)


# ---------------------------------------------------------------- helpers
def span_basis(mats, tol=TOL):
    """Orthonormal basis (as vectors) of the complex span of matrices."""
    if not mats:
        return np.zeros((0, 0))
    V = np.array([m.reshape(-1) for m in mats]).T
    u, s, _ = np.linalg.svd(V, full_matrices=False)
    r = int((s > tol * max(1.0, s.max())).sum())
    return u[:, :r]


def commutant_basis(gens, dim, tol=TOL):
    """Basis of {X in M_dim : [X,g]=0 for all g in gens} via nullspace."""
    I = np.eye(dim)
    rows = []
    for g in gens:
        # vec(Xg - gX) = (g^T kron I - I kron g) vec(X)  (column-major vec)
        rows.append(np.kron(g.T, I) - np.kron(I, g))
    A = np.vstack(rows) if rows else np.zeros((1, dim * dim))
    _, s, vh = np.linalg.svd(A)
    rank = int((s > tol * max(1.0, s.max())).sum())
    null = vh[rank:].conj().T  # columns span nullspace (column-major vec)
    return [null[:, k].reshape(dim, dim, order="F") for k in range(null.shape[1])]


def same_span(A, B, tol=1e-8):
    a = span_basis(A)
    b = span_basis(B)
    if a.shape[1] != b.shape[1]:
        return False, a.shape[1], b.shape[1]
    # projector comparison
    Pa = a @ a.conj().T
    Pb = b @ b.conj().T
    return bool(np.linalg.norm(Pa - Pb) < tol), a.shape[1], b.shape[1]


def E(n, j, k):
    m = np.zeros((n, n), dtype=complex)
    m[j, k] = 1.0
    return m


# ------------------------------------------------- C1: Lemma D5.3 (finite)
def check_gauge_restriction():
    """(F^G|_{H0})' = (F')^G|_{H0} on H0, but (F^G)' != (F')^G on H."""
    q = [0, 1, 1, 2, 0]           # charges of basis vectors of C^n
    n = len(q)
    p = np.array([0.31, 0.22, 0.17, 0.12, 0.18])
    p = p / p.sum()
    Om = sum(np.sqrt(p[k]) * np.kron(np.eye(n)[k], np.eye(n)[k]) for k in range(n))
    # U(theta) = u (x) conj(u): check invariance of Omega for random theta
    th = 0.7371
    u = np.diag(np.exp(1j * th * np.array(q)))
    U = np.kron(u, u.conj())
    inv = np.linalg.norm(U @ Om - Om)
    # H0 = span{e_j (x) e_k : q_j = q_k}
    idx = [j * n + k for j in range(n) for k in range(n) if q[j] == q[k]]
    P0 = np.zeros((n * n, len(idx)), dtype=complex)
    for c, i in enumerate(idx):
        P0[i, c] = 1.0
    Fg = [np.kron(E(n, j, k), np.eye(n)) for j in range(n) for k in range(n) if q[j] == q[k]]
    Fpg = [np.kron(np.eye(n), E(n, j, k)) for j in range(n) for k in range(n) if q[j] == q[k]]
    A = [P0.conj().T @ X @ P0 for X in Fg]       # F^G restricted to H0
    B = [P0.conj().T @ Y @ P0 for Y in Fpg]      # (F')^G restricted to H0
    d0 = len(idx)
    Acomm = commutant_basis(A, d0)
    eq, da, db = same_span(Acomm, B)
    # Omega cyclic for A on H0 and separating (dimension test)
    Om0 = P0.conj().T @ Om
    cyc = np.linalg.matrix_rank(np.array([a @ Om0 for a in A]).T, tol=1e-10)
    # full-space comparison
    full_comm = commutant_basis(Fg, n * n)
    strict = len(full_comm) > len(span_basis(Fpg).T)
    record("C1_gauge_restriction_commutant", inv < TOL and eq and cyc == d0 and strict,
           omega_invariance_error=float(inv), dim_H0=d0,
           dim_commutant_on_H0=da, dim_FprimeG_on_H0=db,
           omega_cyclic_rank=int(cyc),
           dim_full_commutant_of_FG=len(full_comm),
           dim_FprimeG_full=int(span_basis(Fpg).shape[1]))


# ------------------------------- C2: fermionic relative commutants (2 modes)
a = np.array([[0, 1], [0, 0]], dtype=complex)  # annihilator, |0>=(1,0)
Zp = np.diag([1.0, -1.0]).astype(complex)
I2 = np.eye(2, dtype=complex)


def check_fermion_relative_commutants():
    c1 = np.kron(a, I2)
    c2 = np.kron(Zp, a)
    n1 = c1.conj().T @ c1
    n2 = c2.conj().T @ c2
    Ntot = n1 + n2
    Gamma = np.diag(np.exp(1j * np.pi * np.diag(Ntot).real))
    M_all = [E(4, j, k) for j in range(4) for k in range(4)]
    # U(1) fixed points of M: commute with Ntot
    MG = commutant_basis([Ntot], 4)
    # N = algebra generated by c1 (= M2 (x) 1 in JW)
    N = [np.kron(E(2, j, k), I2) for j in range(2) for k in range(2)]
    NG = [X for X in [I2.copy()]]  # placeholder
    NG = [np.kron(I2, I2), n1]       # U(1)-invariant part of alg(c1)
    # (N^G)' ∩ M^G
    C_a = commutant_basis(NG + [Ntot], 4)
    # (N' ∩ M)^G
    C_b = commutant_basis(N + [Ntot], 4)
    # twisted (graded) commutant of N intersected with M, then fixed points:
    # graded commutant = even part of N' plus odd operators anticommuting with odd N
    # Here it is generated by c2; its U(1) part is span{1, n2}.
    C_c = [np.eye(4, dtype=complex), n2]
    P1 = np.diag((-1) ** np.diag(n1).real).astype(complex)  # (-1)^{n1}
    in_a = np.linalg.norm(P1 - sum(np.vdot(b, P1) * b for b in
                                   [v.reshape(4, 4) for v in span_basis(C_a).T])) < 1e-9
    in_b = np.linalg.norm(P1 - sum(np.vdot(b, P1) * b for b in
                                   [v.reshape(4, 4) for v in span_basis(C_b).T])) < 1e-9
    eq_bc, db, dc = same_span(C_b, C_c)
    # Z2 version: even sector H0 = span{|00>,|11>}; (-1)^{n1} = (-1)^{n2} there
    even = [0, 3]
    P2 = np.diag((-1) ** np.diag(n2).real).astype(complex)
    coincide = np.linalg.norm(P1[np.ix_(even, even)] - P2[np.ix_(even, even)]) < TOL
    record("C2_fermion_relative_commutants",
           len(MG) == 6 and len(C_a) == 4 and in_a and (not in_b) and eq_bc and coincide,
           dim_MG=len(MG), dim_NGprime_cap_MG=len(C_a),
           dim_Nprime_cap_M_G=db, dim_twisted_cap_M_G=dc,
           parity_n1_in_ordinary_after_fixed_points=bool(in_a),
           parity_n1_in_fixed_points_of_commutant=bool(in_b),
           parities_coincide_on_even_sector=bool(coincide))


# ------------------------------- C3: split toy: transporter not generated
def check_split_transporter():
    cl = np.kron(a, I2)
    cr = np.kron(Zp, a)
    nl = cl.conj().T @ cl
    nr = cr.conj().T @ cr
    Ntot = nl + nr
    gen_sep = [np.eye(4, dtype=complex), nl, nr, nl @ nr]        # F_l^G v F_r^G
    full_G = commutant_basis([Ntot], 4)                          # (F_l v F_r)^G
    T = cl @ cr.conj().T                                          # transporter
    basis = [v.reshape(4, 4) for v in span_basis(gen_sep).T]
    resid = np.linalg.norm(T - sum(np.vdot(b, T) * b for b in basis))
    Ul = np.diag(np.exp(1j * 0.9 * np.diag(nl).real))
    moved = np.linalg.norm(Ul @ T @ Ul.conj().T - T)
    record("C3_split_transporter_not_neutral_generated",
           len(span_basis(gen_sep).T) == 4 and len(full_G) == 6 and resid > 0.5 and moved > 0.5,
           dim_generated_by_separately_neutral=4, dim_neutral_part_of_join=len(full_G),
           transporter_residual=float(resid), product_gauge_moves_transporter=float(moved))


# ------------------------------- C4: diamond generator from chiral data
def check_diamond_generator():
    t, x, l, r = sp.symbols("t x ell r", real=True)
    u, v = t - x, t + x
    # chiral interval (-l,l) modular vector field (per 2*pi): (l^2-s^2)/(2l) d_s
    zu = (l**2 - u**2) / (2 * l)
    zv = (l**2 - v**2) / (2 * l)
    # d_u = (d_t - d_x)/2 , d_v = (d_t + d_x)/2  for u=t-x, v=t+x
    zt = sp.simplify((zu + zv) / 2)
    zx = sp.simplify((-zu + zv) / 2)
    ok1 = sp.simplify(zt - (l**2 - t**2 - x**2) / (2 * l)) == 0
    ok2 = sp.simplify(zx - (-t * x / l)) == 0
    lapse = sp.simplify(zt.subs(t, 0))
    ok3 = sp.simplify(lapse - (l**2 - x**2) / (2 * l)) == 0
    # central slice: tau(p,x)=tau(x,q) for p=(-l,0), q=(l,0)  <=>  t=0
    tau_px2 = (t + l)**2 - x**2
    tau_xq2 = (l - t)**2 - x**2
    sol = sp.solve(sp.Eq(tau_px2, tau_xq2), t)
    ok4 = sol == [0]
    record("C4_chiral_to_diamond_generator", ok1 and ok2 and ok3 and ok4,
           zeta_t=str(zt), zeta_x=str(zx), lapse=str(lapse), central_slice_solution=str(sol))


def check_adjoint_identity():
    out = {}
    ok = True
    for n in (2, 3):
        xs = sp.symbols(" ".join(f"x{i}" for i in range(n)), real=True)
        l = sp.symbols("ell", positive=True)
        r2 = sum(xi**2 for xi in xs)
        w = (l**2 - r2) / (2 * l)
        H = sp.Matrix(n, n, lambda i, j: sp.diff(w, xs[i], xs[j]))
        lap = sum(H[i, i] for i in range(n))
        DRstar = H - sp.eye(n) * lap   # flat: Ric = 0
        target = sp.eye(n) * (n - 1) / l
        good = sp.simplify(DRstar - target) == sp.zeros(n, n)
        # boundary: w=0 at r=l and radial derivative -1
        rr = sp.symbols("rr", positive=True)
        wr = (l**2 - rr**2) / (2 * l)
        bd = sp.simplify(wr.subs(rr, l)) == 0 and sp.simplify(sp.diff(wr, rr).subs(rr, l) + 1) == 0
        out[f"n={n}"] = {"DRstar_equals_(n-1)/l_delta": bool(good), "boundary_ok": bool(bd)}
        ok = ok and good and bd
    record("C5_curvature_adjoint_identity_flat", ok, **out)


# ------------------------------- C6: spectral-metric lemma controls
def check_spectral_metric_lemma():
    rng = np.random.default_rng(20261128)
    pts = rng.normal(size=(12, 2))
    D = np.linalg.norm(pts[:, None, :] - pts[None, :, :], axis=-1)
    snow = np.sqrt(D)                       # E(2)-invariant snowflake metric
    # Euclidean embeddability of snowflake: centered Gram of squared distances PSD
    m = len(pts)
    Jc = np.eye(m) - np.ones((m, m)) / m
    G = -0.5 * Jc @ (snow**2) @ Jc
    ev_min = float(np.linalg.eigvalsh(G).min())
    # length of the unit segment refined into N pieces
    lens_snow = [N * np.sqrt(1.0 / N) for N in (1, 4, 16, 64, 256)]
    lens_lin = [N * (1.0 / N) for N in (1, 4, 16, 64, 256)]
    # inhomogeneous price phi(x)=x+0.3 sin x: a length metric on R, not translation invariant
    phi = lambda s: s + 0.3 * np.sin(s)
    d01 = abs(phi(1) - phi(0))
    d12 = abs(phi(2) - phi(1))
    ok = ev_min > -1e-10 and lens_snow[-1] > 15 and abs(lens_lin[-1] - 1) < TOL and abs(d01 - d12) > 1e-3
    record("C6_spectral_metric_controls", ok,
           snowflake_gram_min_eigenvalue=ev_min,
           snowflake_refined_segment_lengths=lens_snow,
           linear_refined_segment_lengths=lens_lin,
           inhomogeneous_unit_steps=[float(d01), float(d12)])


# ------------------------------- C7: relay closure of chiral light-ray influence
def check_relay_order():
    L = 6
    pts = [(u, v) for u in range(L) for v in range(L)]   # null coordinates
    idx = {p: i for i, p in enumerate(pts)}
    Npt = len(pts)
    R = np.zeros((Npt, Npt), dtype=bool)
    for (u1, v1) in pts:
        for (u2, v2) in pts:
            later = (u2 + v2) > (u1 + v1)
            # direct influence: share a chiral band and be later along it
            if later and ((u1 == u2 and v2 > v1) or (v1 == v2 and u2 > u1)):
                R[idx[(u1, v1)], idx[(u2, v2)]] = True
    np.fill_diagonal(R, True)
    # transitive closure (relays)
    C = R.copy()
    for k in range(Npt):
        C = C | (C[:, [k]] & C[[k], :])
    causal = np.array([[ (u2 >= u1 and v2 >= v1) for (u2, v2) in pts] for (u1, v1) in pts])
    direct_timelike = int(sum(1 for (u1, v1) in pts for (u2, v2) in pts
                              if u2 > u1 and v2 > v1 and R[idx[(u1, v1)], idx[(u2, v2)]]))
    ok = bool((C == causal).all()) and direct_timelike == 0
    record("C7_relay_closure_equals_causal_order", ok, grid=L,
           closure_equals_causal=bool((C == causal).all()),
           direct_timelike_links=direct_timelike)


# ------------------------------- C8: finite dimension count (no proper common-standard inclusion)
def check_finite_no_go():
    # M = M2 (x) 1 on C^2 (x) C^2 with faithful Omega; N = diagonal (x) 1
    p = np.array([0.7, 0.3])
    Om = np.sqrt(p[0]) * np.kron([1, 0], [1, 0]) + np.sqrt(p[1]) * np.kron([0, 1], [0, 1])
    N = [np.kron(E(2, 0, 0), I2), np.kron(E(2, 1, 1), I2)]
    M = [np.kron(E(2, j, k), I2) for j in range(2) for k in range(2)]
    rankN = np.linalg.matrix_rank(np.array([X @ Om for X in N]).T)
    rankM = np.linalg.matrix_rank(np.array([X @ Om for X in M]).T)
    record("C8_finite_dim_no_proper_common_standard_inclusion", rankN < 4 and rankM == 4,
           cyclic_rank_N=int(rankN), cyclic_rank_M=int(rankM), dim_H=4)


if __name__ == "__main__":
    check_gauge_restriction()
    check_fermion_relative_commutants()
    check_split_transporter()
    check_diamond_generator()
    check_adjoint_identity()
    check_spectral_metric_lemma()
    check_relay_order()
    check_finite_no_go()
    results["all_pass"] = all(c["pass"] for c in results["checks"].values())
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=2, default=str)
    print("all_pass =", results["all_pass"], "->", OUT)
