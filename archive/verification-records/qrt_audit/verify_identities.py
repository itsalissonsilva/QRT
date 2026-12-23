"""Independent checks of identities stated in the QRT manuscript.

Small symbolic/numerical verifications only; no physical model is built.
Run:  python -X utf8 archive/previous-manuscripts/original/code/verify_identities.py
Writes archive/previous-manuscripts/original/code/verify_identities.json
"""
import itertools, json, math, os
import numpy as np
import sympy as sp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "verify_identities.json")
res = {}

def ok(name, cond, **info):
    res[name] = {"pass": bool(cond), **{k: (float(v) if isinstance(v, (np.floating, float)) else str(v)) for k, v in info.items()}}
    print(("PASS " if cond else "FAIL ") + name, info)
    assert cond, name

# 1. kernel mass and second moment of w_B on a 3-ball
r, l = sp.symbols("r ell", positive=True)
w = (l**2 - r**2) / (2 * l)
M = sp.integrate(w * 4 * sp.pi * r**2, (r, 0, l))
m2 = sp.integrate(w * r**2 * 4 * sp.pi * r**2, (r, 0, l)) / 3
ok("kernel_mass", sp.simplify(M - 4 * sp.pi * l**4 / 15) == 0, M=M)
ok("kernel_second_moment", sp.simplify(m2 / M - l**2 / 7) == 0, ratio=sp.simplify(m2 / M))

# 2. adjoint equation for w_B in flat R^3 and boundary data
x = sp.symbols("x0:3", real=True)
wx = (l**2 - sum(xi**2 for xi in x)) / (2 * l)
H = sp.Matrix(3, 3, lambda i, j: sp.diff(wx, x[i], x[j]))
DRstar = H - sp.eye(3) * H.trace()
ok("adjoint_DRstar_equals_2_over_l", sp.simplify(DRstar - 2 / l * sp.eye(3)) == sp.zeros(3, 3))
ok("boundary_w_zero_and_dnu_minus_one", sp.simplify(w.subs(r, l)) == 0 and sp.simplify(sp.diff(w, r).subs(r, l) + 1) == 0)

# 3. Einstein normalization chain
hbar, eta, G = sp.symbols("hbar eta G", positive=True)
# (eta/2) dR = (2 pi/hbar) dT ; dR = 2 dG  =>  dG = (2 pi/(hbar eta)) dT
coef = sp.Rational(2) * sp.pi / (hbar * eta)
ok("einstein_coefficient", sp.simplify(coef.subs(eta, 1 / (4 * hbar * G)) - 8 * sp.pi * G) == 0, coef=coef)
# 2 pi eta * (1/4pi) = eta/2
ok("central_to_curvature_factor", sp.simplify(2 * sp.pi * eta / (4 * sp.pi) - eta / 2) == 0)

# helpers for Euclidean simplices from edge lengths
def coords_from_lengths(L):
    n = L.shape[0]
    G0 = np.array([[(L[0, i]**2 + L[0, j]**2 - L[i, j]**2) / 2 for j in range(1, n)] for i in range(1, n)])
    C = np.linalg.cholesky(G0)
    return np.vstack([np.zeros(n - 1), C])

def dihedral(P, e):  # interior dihedral angle of tetra P at edge e=(i,j)
    i, j = e
    k, m = [t for t in range(4) if t not in e]
    a = P[j] - P[i]; a = a / np.linalg.norm(a)
    u = P[k] - P[i]; u = u - (u @ a) * a
    v = P[m] - P[i]; v = v - (v @ a) * a
    return math.acos(max(-1, min(1, (u @ v) / (np.linalg.norm(u) * np.linalg.norm(v)))))

def tri_area(p, q, s):
    return 0.5 * np.linalg.norm(np.cross(q - p, s - p))

# 4. tetrahedral obstruction: xi*sum r - V1(T) = xi/(2 pi) sum r_i Omega_i
rng = np.random.default_rng(1)
xi = 1.0
for trial in range(3):
    while True:
        rr = rng.uniform(0.6, 1.6, 4)
        L = np.array([[0 if i == j else xi * (rr[i] + rr[j]) for j in range(4)] for i in range(4)])
        G0 = np.array([[(L[0, i]**2 + L[0, j]**2 - L[i, j]**2) / 2 for j in range(1, 4)] for i in range(1, 4)])
        if np.linalg.eigvalsh(G0).min() > 1e-6:
            break
    P = coords_from_lengths(L)
    edges = list(itertools.combinations(range(4), 2))
    th = {e: dihedral(P, e) for e in edges}
    V1 = sum(L[e] * (math.pi - th[e]) for e in edges) / (2 * math.pi)
    Om = [sum(th[e] for e in edges if i in e) - math.pi for i in range(4)]
    lhs = xi * rr.sum() - V1
    rhs = xi / (2 * math.pi) * sum(rr[i] * Om[i] for i in range(4))
    ok(f"tetrahedral_discrepancy_trial{trial}", abs(lhs - rhs) < 1e-10 and rhs > 0, lhs=lhs, rhs=rhs)

# 5. mean-width normalization V1 = 2 E_n W_n for that tetrahedron (quadrature on sphere)
N = 400
us = (np.arange(N) + 0.5) / N * 2 - 1
phis = (np.arange(2 * N) + 0.5) / (2 * N) * 2 * math.pi
Wsum = 0.0
for uu in us:
    s = math.sqrt(1 - uu * uu)
    for ph in phis:
        n = np.array([s * math.cos(ph), s * math.sin(ph), uu])
        proj = P @ n
        Wsum += proj.max() - proj.min()
EW = Wsum / (N * 2 * N)
ok("mean_width_normalization", abs(2 * EW - V1) < 2e-4, V1=V1, two_mean_width=2 * EW)

# 6. intrinsic-volume curvature identity on a curved 3-complex:
# k tetrahedra (a,b,p_i,p_{i+1}) around an interior edge ab, abstract lengths
k, ab, s_, t_ = 5, 1.8, 1.3, 1.1
verts = ["a", "b"] + [f"p{i}" for i in range(k)]
length = {}
def setL(u, v, val): length[frozenset((u, v))] = val
setL("a", "b", ab)
for i in range(k):
    setL("a", f"p{i}", s_); setL("b", f"p{i}", s_); setL(f"p{i}", f"p{(i+1)%k}", t_)
tets = [("a", "b", f"p{i}", f"p{(i+1)%k}") for i in range(k)]
def tet_coords(T):
    L = np.array([[0 if u == v else length[frozenset((u, v))] for v in T] for u in T])
    return coords_from_lengths(L)
faces, edges3 = set(), set()
for T in tets:
    for f in itertools.combinations(T, 3): faces.add(frozenset(f))
    for e in itertools.combinations(T, 2): edges3.add(frozenset(e))
sumV1T, theta = 0.0, {}
for T in tets:
    P = tet_coords(T)
    for (i, j) in itertools.combinations(range(4), 2):
        e = frozenset((T[i], T[j])); th = dihedral(P, (i, j))
        theta.setdefault(e, []).append(th)
        sumV1T += length[e] * (math.pi - th) / (2 * math.pi)
def V1_face(f):
    f = list(f)
    return 0.5 * sum(length[frozenset(p)] for p in itertools.combinations(f, 2))
sumV1F = sum(V1_face(f) for f in faces)
sumE = sum(length[e] for e in edges3)
calV1 = sumV1T - sumV1F + sumE
interior = {frozenset(("a", "b"))}
rhs = 0.0
for e in edges3:
    tot = sum(theta[e])
    if e in interior:
        rhs += length[e] * (2 * math.pi - tot)
    else:
        rhs += length[e] * (math.pi - tot)
deficit = 2 * math.pi - sum(theta[frozenset(('a', 'b'))])
ok("intrinsic_volume_regge_identity", abs(2 * math.pi * calV1 - rhs) < 1e-10 and abs(deficit) > 1e-3,
   lhs=2 * math.pi * calV1, rhs=rhs, interior_deficit=deficit)

json.dump(res, open(OUT, "w"), indent=2)
print("all pass:", all(v["pass"] for v in res.values()))
