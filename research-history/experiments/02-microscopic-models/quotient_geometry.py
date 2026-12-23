"""Probe 2: spectral geometry as an auxiliary structure.

Physical geometry = quotient of a spectral (Euclidean, hence CAT(0)) space by a group G of
price-preserving isometries (here: global phase U(1) acting on C^2 = R^4, and translations).
  * quotient wire metric  d([a],[b]) = min_g |a - g b|
  * quotient shared-label price  delta_G(S) = inf over lifts of W(lifted S)
We test: (i) the quotient metric can violate the CAT(0) four-point inequality (4.5),
(ii) shared-label prices on the quotient detect holonomy/curvature (Pancharatnam phase),
(iii) the identity  W(K) = (1/2pi) * integral_{dK} (trace of extrinsic curvature) dA  in R^3
      (the Gibbons-Hawking-York boundary term of the convex hull; Hartle-Sorkin form).
"""
import itertools
import json
import os
import sys

import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "01-spectral-geometry"))
from sgeom.meanwidth import mean_width  # noqa: E402
from sgeom.metrics import cat0_four_point  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(3)
res = {}

# ---------------------------------------------------------------- (i) circle R/Z and torus
pts = np.array([0, 0.25, 0.5, 0.75])
D = np.abs(pts[:, None] - pts[None])
D = np.minimum(D, 1 - D)
res["circle_R/Z_four_equally_spaced"] = cat0_four_point(D)
T = rng.random((40, 2))
Dt = np.abs(T[:, None] - T[None])
Dt = np.linalg.norm(np.minimum(Dt, 1 - Dt), axis=-1)
res["torus_R2/Z2_random40"] = cat0_four_point(Dt, max_quads=None)


# ---------------------------------------------------------------- (ii) C^2 / U(1) -> Bloch sphere
def bloch_to_spinor(n):
    th, ph = np.arccos(np.clip(n[2], -1, 1)), np.arctan2(n[1], n[0])
    return np.array([np.cos(th / 2), np.exp(1j * ph) * np.sin(th / 2)])


def to_r4(z):
    return np.array([z[0].real, z[0].imag, z[1].real, z[1].imag])


def qdist(z, w):
    return np.sqrt(max(2 - 2 * abs(np.vdot(z, w)), 0.0))


def rand_bloch(k):
    v = rng.standard_normal((k, 3))
    return v / np.linalg.norm(v, axis=1, keepdims=True)


B = rand_bloch(40)
Z = [bloch_to_spinor(n) for n in B]
Dq = np.array([[qdist(a, b) for b in Z] for a in Z])
Dint = np.arccos(np.clip(B @ B.T, -1, 1)) / 2  # Fubini-Study = intrinsic metric of S^2(1/2)
res["CP1_quotient_metric_random40"] = cat0_four_point(Dq, max_quads=None)
res["S2_intrinsic_metric_random40"] = cat0_four_point(Dint, max_quads=None)


def quotient_price(Zs, starts=12):
    """inf over phases of the mean width of the lifted points in R^4 (first phase fixed)."""
    k = len(Zs)

    def f(ph):
        P = [to_r4(Zs[0])] + [to_r4(np.exp(1j * p) * z) for p, z in zip(ph, Zs[1:])]
        return mean_width(np.array(P))

    best = np.inf
    for s in range(starts):
        x0 = rng.uniform(-np.pi, np.pi, k - 1) if s else np.array(
            [-np.angle(np.vdot(Zs[0], z)) for z in Zs[1:]])
        r = minimize(f, x0, method="Nelder-Mead", options={"xatol": 1e-9, "fatol": 1e-12, "maxiter": 4000})
        best = min(best, r.fun)
    return best


def solid_angle(a, b, c):
    num = np.dot(a, np.cross(b, c))
    den = 1 + a @ b + b @ c + c @ a
    return 2 * np.arctan2(abs(num), den)


tri_rows = []
for _ in range(60):
    n = rand_bloch(3)
    zs = [bloch_to_spinor(v) for v in n]
    per_q = qdist(zs[0], zs[1]) + qdist(zs[1], zs[2]) + qdist(zs[0], zs[2])
    dq = quotient_price(zs)
    barg = np.angle(np.vdot(zs[0], zs[1]) * np.vdot(zs[1], zs[2]) * np.vdot(zs[2], zs[0]))
    tri_rows.append({"Omega": solid_angle(*n), "abs_bargmann_phase": abs(barg),
                     "excess": dq / (per_q / 2) - 1})
om = np.array([r["Omega"] for r in tri_rows])
ex = np.array([r["excess"] for r in tri_rows])
bp = np.array([r["abs_bargmann_phase"] for r in tri_rows])
res["CP1_triangles"] = {
    "n": len(tri_rows),
    "max_|bargmann| - Omega/2 (should be ~0)": float(np.max(np.abs(bp - om / 2))),
    "excess_min": float(ex.min()), "excess_median": float(np.median(ex)), "excess_max": float(ex.max()),
    "spearman(excess, Omega)": float(__import__("scipy.stats", fromlist=["spearmanr"]).spearmanr(ex, om)[0]),
}
# small-triangle scaling of the excess with solid angle (expect ~ Omega^2 / perimeter-ish)
scal = []
for eps in (0.4, 0.2, 0.1, 0.05):
    base = np.array([[np.sin(eps), 0, np.cos(eps)],
                     [np.sin(eps) * np.cos(2 * np.pi / 3), np.sin(eps) * np.sin(2 * np.pi / 3), np.cos(eps)],
                     [np.sin(eps) * np.cos(4 * np.pi / 3), np.sin(eps) * np.sin(4 * np.pi / 3), np.cos(eps)]])
    zs = [bloch_to_spinor(v) for v in base]
    per_q = qdist(zs[0], zs[1]) + qdist(zs[1], zs[2]) + qdist(zs[0], zs[2])
    dq = quotient_price(zs)
    scal.append({"eps": eps, "Omega": float(solid_angle(*base)), "excess_abs": float(dq - per_q / 2),
                 "per_q": float(per_q)})
res["CP1_small_equilateral_scaling"] = scal

# interior site on the sphere: spherical triangle + its centroid direction
int_rows = []
for _ in range(25):
    n = rand_bloch(3)
    c = n.sum(0)
    if np.linalg.norm(c) < 0.3:
        continue
    c /= np.linalg.norm(c)
    zs = [bloch_to_spinor(v) for v in n]
    zd = bloch_to_spinor(c)
    p3 = quotient_price(zs)
    p4 = quotient_price(zs + [zd])
    int_rows.append(p4 / p3 - 1)
int_rows = np.array(int_rows)
res["CP1_interior_site"] = {"n": len(int_rows), "rel_increment_median": float(np.median(int_rows)),
                            "rel_increment_max": float(int_rows.max()), "rel_increment_min": float(int_rows.min())}

# ---------------------------------------------------------------- (iii) GHY identity in R^3
from scipy.spatial import ConvexHull  # noqa: E402


def ghy_integral(P):
    """sum_edges l_e * (pi - interior dihedral) = integral of trace K dA (polytope limit)."""
    hull = ConvexHull(P)
    eq = hull.equations
    tot, seen = 0.0, set()
    for f, simp in enumerate(hull.simplices):
        for k in range(3):
            nb = hull.neighbors[f][k]
            edge = tuple(sorted(np.delete(simp, k)))
            if edge in seen:
                continue
            seen.add(edge)
            phi = np.arccos(np.clip(eq[f, :3] @ eq[nb, :3], -1, 1))
            tot += np.linalg.norm(P[edge[0]] - P[edge[1]]) * phi
    return tot


ghy = []
for _ in range(20):
    P = rng.standard_normal((12, 3)) * rng.uniform(0.5, 2, 3)
    ghy.append((ghy_integral(P) / (2 * np.pi), mean_width(P, method="mc", n_samples=1_500_000)))
# smooth body: ellipsoid sampled densely (polytope approximation)
u = rng.standard_normal((4000, 3)); u /= np.linalg.norm(u, axis=1, keepdims=True)
E = u * np.array([1.0, 2.0, 3.0])
ghy.append((ghy_integral(E) / (2 * np.pi), mean_width(E, method="mc", n_samples=1_500_000)))
g = np.array(ghy)
res["GHY_identity_R3"] = {"max_rel_dev(GHY/2pi vs W_MC)": float(np.max(np.abs(g[:, 0] / g[:, 1] - 1))),
                          "ellipsoid(1,2,3)": {"GHY/2pi": float(g[-1, 0]), "W_MC": float(g[-1, 1])}}

json.dump(res, open(os.path.join(OUT, "quotient_geometry.json"), "w"), indent=2, default=float)
print(json.dumps(res, indent=1, default=float))
