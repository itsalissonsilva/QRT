"""WP9F/G: cut-section Euler characteristics and Regge curvature; double cuts and V_2.

For an abstract simplicial complex K and a vertex bipartition C, the PL level set K_C (zero set of
the PL function equal to +1 on C and -1 off C) satisfies
   chi(K_C) = sum_{sigma split by C} (-1)^{dim sigma - 1} = chi(K[C]) + chi(K[C^c]) - chi(K).
Hence for any cut measure mu with valuations P_mu(sigma) = mu{C : C splits sigma}:
   sum_sigma (-1)^{dim sigma - 1} P_mu(sigma) = int chi(K_C) d mu(C).
If P_mu(sigma) = V_1(sigma) for every simplex of a piecewise-flat metric (a compatible cut
realisation), the left side is (1/2pi)[sum_int l eps + sum_bd l psi] (Regge).
"""
from common9 import *
from scipy.optimize import linprog


def simplices_of(tets):
    S = set()
    for t in tets:
        for k in range(1, 5):
            for f in itertools.combinations(sorted(t), k):
                S.add(f)
    return sorted(S, key=lambda s: (len(s), s))


def euler(simplices):
    return sum((-1) ** (len(s) - 1) for s in simplices)


def full_sub(simplices, V):
    return [s for s in simplices if set(s) <= V]


def V1_simplex(s, L):
    """First intrinsic volume of a Euclidean simplex with edge lengths L[(a,b)]."""
    if len(s) == 1:
        return 0.0
    if len(s) == 2:
        return L[tuple(sorted(s))]
    if len(s) == 3:
        a, b, c = s
        return 0.5 * (L[tuple(sorted((a, b)))] + L[tuple(sorted((b, c)))] + L[tuple(sorted((a, c)))])
    # tetrahedron: V_1 = (1/2pi) sum_e l_e (pi - theta_e)
    return sum(L[tuple(sorted(e))] * (np.pi - dihedral(s, e, L)) for e in itertools.combinations(s, 2)) / (2 * np.pi)


def embed_tet(s, L):
    a, b, c, d = s
    l = lambda x, y: L[tuple(sorted((x, y)))]
    P = np.zeros((4, 3))
    P[1] = [l(a, b), 0, 0]
    x = (l(a, c) ** 2 - l(b, c) ** 2 + l(a, b) ** 2) / (2 * l(a, b))
    P[2] = [x, np.sqrt(max(l(a, c) ** 2 - x ** 2, 0)), 0]
    x4 = (l(a, d) ** 2 - l(b, d) ** 2 + l(a, b) ** 2) / (2 * l(a, b))
    y4 = (l(a, d) ** 2 - l(c, d) ** 2 + P[2, 0] ** 2 + P[2, 1] ** 2 - 2 * x4 * P[2, 0]) / (2 * P[2, 1])
    P[3] = [x4, y4, np.sqrt(max(l(a, d) ** 2 - x4 ** 2 - y4 ** 2, 0))]
    return dict(zip(s, P))


def dihedral(tet, e, L):
    P = embed_tet(tuple(tet), L)
    u, v = e
    w1, w2 = [x for x in tet if x not in e]
    axis = P[v] - P[u]; axis /= np.linalg.norm(axis)
    p1 = P[w1] - P[u]; p1 -= axis * (p1 @ axis)
    p2 = P[w2] - P[u]; p2 -= axis * (p2 @ axis)
    return float(np.arccos(np.clip(p1 @ p2 / np.linalg.norm(p1) / np.linalg.norm(p2), -1, 1)))


def regge_side(tets, L):
    """(1/2pi) sum_h l_h [2pi - pi chi(lk h) - sum theta]  (general formula incl. boundary)."""
    tot = 0.0
    edges = [s for s in simplices_of(tets) if len(s) == 2]
    for e in edges:
        incident = [t for t in tets if set(e) <= set(t)]
        tris = set()
        for t in incident:
            for f in itertools.combinations(sorted(t), 3):
                if set(e) <= set(f):
                    tris.add(f)
        chi_lk = len(tris) - len(incident)          # link graph: vertices = triangles, edges = tets
        theta = sum(dihedral(t, e, L) for t in incident)
        tot += L[e] * (2 * np.pi - np.pi * chi_lk - theta)
    return tot / (2 * np.pi)


def alternating(tets, L):
    return sum((-1) ** (len(s) - 2) * V1_simplex(s, L) for s in simplices_of(tets) if len(s) >= 2)


def cut_realisation(tets, L):
    simp = [s for s in simplices_of(tets) if len(s) >= 2]
    verts = sorted({v for t in tets for v in t})
    v0 = verts[0]
    cuts = [frozenset(c) for r in range(1, len(verts)) for c in itertools.combinations(verts, r) if v0 in c]
    A = np.array([[1.0 if (set(s) & C and set(s) - C) else 0.0 for C in cuts] for s in simp])
    b = np.array([V1_simplex(s, L) for s in simp])
    res = linprog(c=np.zeros(len(cuts)), A_eq=A, b_eq=b, bounds=[(0, None)] * len(cuts), method="highs")
    if not res.success:
        return dict(feasible=False)
    mu = res.x
    full = simplices_of(tets)
    chiK = euler(full)
    sec = [euler(full_sub(full, set(C))) + euler(full_sub(full, set(verts) - set(C))) - chiK for C in cuts]
    return dict(feasible=True, total_measure=float(mu.sum()),
                section_integral=float(np.dot(mu, sec)),
                section_chis_used=sorted({int(sec[k]) for k in range(len(cuts)) if mu[k] > 1e-9}),
                max_residual=float(np.abs(A @ mu - b).max()))


def unit_lengths(tets, val=1.0):
    return {e: val for e in {tuple(sorted(e)) for t in tets for e in itertools.combinations(t, 2)}}


def run():
    rng = np.random.default_rng(9501)
    out = {}
    # (1) combinatorial section identity on random complexes and cuts
    worst = 0
    for trial in range(200):
        nv = rng.integers(5, 9)
        tets = [tuple(sorted(rng.choice(nv, 4, replace=False))) for _ in range(rng.integers(2, 8))]
        S = simplices_of(tets)
        verts = sorted({v for t in tets for v in t})
        C = {v for v in verts if rng.random() < 0.5}
        lhs = sum((-1) ** (len(s) - 2) for s in S if len(s) >= 2 and set(s) & C and set(s) - C)
        rhs = euler(full_sub(S, C)) + euler(full_sub(S, set(verts) - C)) - euler(S)
        worst = max(worst, abs(lhs - rhs))
    out["section_identity_max_err"] = worst
    # (2) flat embedded unit cube (Freudenthal: 6 tetrahedra)
    cube = np.array([[i, j, k] for i in (0, 1) for j in (0, 1) for k in (0, 1)], float)
    idx = lambda p: int(p[0] * 4 + p[1] * 2 + p[2])
    tets = []
    for perm in itertools.permutations(range(3)):
        p = np.zeros(3); path = [idx(p)]
        for ax in perm:
            p[ax] = 1; path.append(idx(p))
        tets.append(tuple(sorted(path)))
    Lc = {e: float(np.linalg.norm(cube[e[0]] - cube[e[1]])) for t in tets for e in itertools.combinations(sorted(t), 2)}
    alt = alternating(tets, Lc); reg = regge_side(tets, Lc)
    # hyperplane Monte Carlo of the section Euler characteristic
    nH = 200000
    u = rng.normal(size=(nH, 3)); u /= np.linalg.norm(u, axis=1, keepdims=True)
    proj = cube @ u.T
    s = rng.uniform(-np.sqrt(3), np.sqrt(3), nH)
    full = simplices_of(tets)
    chis = []
    for k in range(nH):
        C = {v for v in range(8) if proj[v, k] > s[k]}
        if 0 < len(C) < 8:
            chis.append(euler(full_sub(full, C)) + euler(full_sub(full, set(range(8)) - C)) - euler(full))
        else:
            chis.append(0)
    integral = 2.0 * 2 * np.sqrt(3) * float(np.mean(chis))      # c_3 = 2, offset range 2 sqrt 3
    out["flat_cube"] = dict(alternating=alt, regge=reg, V1_cube=3.0, hyperplane_section_integral=integral,
                            cut_realisation=cut_realisation(tets, Lc))
    # (3) curved closed S^3: boundary of the regular 4-simplex
    s3 = list(itertools.combinations(range(5), 4))
    L1 = unit_lengths(s3)
    out["S3_boundary_4simplex"] = dict(alternating=alternating(s3, L1), regge=regge_side(s3, L1),
                                       cut_realisation=cut_realisation(s3, L1))
    # (4) edge stars: 5 (positive deficit) and 6 (negative deficit) regular tetrahedra around an edge
    for k in (5, 6):
        star = [tuple(sorted((0, 1, 2 + i, 2 + (i + 1) % k))) for i in range(k)]
        Ls = unit_lengths(star)
        out[f"edge_star_{k}"] = dict(deficit=float(2 * np.pi - k * np.arccos(1 / 3)),
                                     alternating=alternating(star, Ls), regge=regge_side(star, Ls),
                                     cut_realisation=cut_realisation(star, Ls))
    # (5) nonmanifold control: two tetrahedra sharing only an edge, plus one sharing only a vertex
    nm = [(0, 1, 2, 3), (0, 1, 4, 5), (5, 6, 7, 8)]
    Ln = unit_lengths(nm)
    out["nonmanifold"] = dict(alternating=alternating(nm, Ln), regge=regge_side(nm, Ln),
                              cut_realisation=cut_realisation(nm, Ln))
    # (6) 4D obstruction: identical vertex sign patterns, different codim-2 incidence (lines through origin in R^2)
    TA = np.array([[1, 1], [-3, 1], [1, -3]], float)
    TB = np.array([[1, 1], [-1, 2], [2, -1]], float)
    def contains_origin(T):
        a, b, c = T
        m = np.column_stack([b - a, c - a])
        lam = np.linalg.solve(m, -a)
        return bool(lam.min() >= 0 and lam.sum() <= 1)
    sign = lambda T: [tuple(int(np.sign(x)) for x in v) for v in T]
    out["codim2_sign_counterexample"] = dict(signs_A=sign(TA), signs_B=sign(TB),
                                             A_meets=contains_origin(TA), B_meets=contains_origin(TB))
    # (7) V_2 from the product of two hyperplane measures (flat case): lines L = H1 n H2 meeting K
    def line_hit_fraction(P, n=200000):
        hits = 0
        R = 2.0
        u1 = rng.normal(size=(n, 3)); u1 /= np.linalg.norm(u1, axis=1, keepdims=True)
        u2 = rng.normal(size=(n, 3)); u2 /= np.linalg.norm(u2, axis=1, keepdims=True)
        s1 = rng.uniform(-R, R, n); s2 = rng.uniform(-R, R, n)
        from scipy.optimize import linprog as lp
        cnt = 0
        # line meets convex hull iff exists convex weights w with u1.Pw = s1, u2.Pw = s2
        for k in range(n // 20):
            A_eq = np.vstack([P @ u1[k], P @ u2[k], np.ones(len(P))])
            r = lp(np.zeros(len(P)), A_eq=A_eq, b_eq=[s1[k], s2[k], 1], bounds=[(0, None)] * len(P), method="highs")
            cnt += r.success
        return cnt / (n // 20)
    tetP = np.array([[0, 0, 0], [1, 0, 0], [0.5, np.sqrt(3) / 2, 0], [0.5, np.sqrt(3) / 6, np.sqrt(2 / 3)]])
    fc = line_hit_fraction(cube - 0.5); ft = line_hit_fraction(tetP - tetP.mean(0))
    out["V2_double_cut"] = dict(cube_fraction=fc, tet_fraction=ft, ratio=fc / ft,
                                exact_V2_ratio=3.0 / (np.sqrt(3) / 2))
    return out


if __name__ == "__main__":
    save("regge_sections", run())
