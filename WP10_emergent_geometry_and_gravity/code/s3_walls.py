"""WP10B1: global arrival walls on the round S^3 versus Regge curvature.

Discrete check: points on S^3 (R = 1), convex hull in R^4 = triangulation of S^3 by flat tetrahedra.
 * Regge/2pi from chordal edge lengths (closed manifold, interior deficits only) -> (1/4pi) int R dV = 3 pi.
 * Global arrival walls: sources at every vertex, a_c(x) = geodesic distance; wall measure normalised by
   matching wire prices to edge lengths (a single constant, fixed by pairs, not by curvature);
   functional = int chi(K_C) d mu  (cut-section theorem)  -> 4 pi in the continuum.
"""
import itertools, json
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull

RES = Path(__file__).resolve().parent / "results"


def fibonacci_s3(n, rng):
    x = rng.normal(size=(n, 4)); x /= np.linalg.norm(x, axis=1, keepdims=True)
    # mild repulsion for quasi-uniformity
    for _ in range(30):
        d = x[:, None, :] - x[None, :, :]
        r2 = (d ** 2).sum(-1) + np.eye(n)
        f = (d / r2[..., None] ** 2).sum(1)
        x += 0.002 * f / np.abs(f).max()
        x /= np.linalg.norm(x, axis=1, keepdims=True)
    return x


def dihedral(P, e, tet):
    u, v = e
    w1, w2 = [t for t in tet if t not in e]
    ax = P[v] - P[u]; ax /= np.linalg.norm(ax)
    a = P[w1] - P[u]; a -= ax * (a @ ax)
    b = P[w2] - P[u]; b -= ax * (b @ ax)
    # angle inside the tetrahedron's 3-plane
    return np.arccos(np.clip(a @ b / np.linalg.norm(a) / np.linalg.norm(b), -1, 1))


def run_one(n, rng):
    P = fibonacci_s3(n, rng)
    tets = [tuple(sorted(s)) for s in ConvexHull(P).simplices]
    edges = sorted({e for t in tets for e in itertools.combinations(t, 2)})
    tris = sorted({f for t in tets for f in itertools.combinations(t, 3)})
    inc = {e: [] for e in edges}
    for t in tets:
        for e in itertools.combinations(t, 2):
            inc[e].append(t)
    regge = sum(np.linalg.norm(P[a] - P[b]) * (2 * np.pi - sum(dihedral(P, (a, b), t) for t in inc[(a, b)]))
                for (a, b) in edges) / (2 * np.pi)
    # global arrival walls
    A = np.arccos(np.clip(P @ P.T, -1, 1))                    # a_c(x), rows = sources
    E = np.array(edges); F = np.array(tris); Tt = np.array(tets)
    chord = np.linalg.norm(P[E[:, 0]] - P[E[:, 1]], axis=1)
    mean_abs = np.abs(A[:, E[:, 0]] - A[:, E[:, 1]]).mean(0)
    kappa = float(np.mean(chord / mean_abs))                   # wire calibration (pairs only)
    ts = np.linspace(0, np.pi, 2001)[1:-1]; dt = ts[1] - ts[0]
    chiK = n - len(edges) + len(tris) - len(tets)
    total = 0.0
    for c in range(n):
        a = A[c]
        def cnt(S, k_in):
            mx = a[S].max(1) if S.ndim > 1 else a[S]
            mn = a[S].min(1) if S.ndim > 1 else a[S]
            return np.sort(mx), np.sort(mn)
        counts_in = 0; counts_out = 0
        chi_in = np.zeros(len(ts)); chi_out = np.zeros(len(ts))
        for S, sgn in ((np.arange(n), 1), (E, -1), (F, 1), (Tt, -1)):
            mx, mn = cnt(S, None)
            chi_in += sgn * np.searchsorted(mx, ts, side="left")          # simplices with max < t
            chi_out += sgn * (len(mn) - np.searchsorted(mn, ts, side="left"))  # min >= t
        total += np.sum(chi_in + chi_out - chiK) * dt
    walls = kappa * total / n
    return dict(n=n, tets=len(tets), euler=int(chiK), regge_over_2pi=float(regge), kappa=kappa,
                walls_functional=float(walls))


def run():
    rng = np.random.default_rng(10201)
    rows = [run_one(n, rng) for n in (120, 250, 500)]
    return dict(rows=rows, continuum_regge=3 * np.pi, continuum_walls=4 * np.pi, kappa_continuum=2.0,
                statement="Global walls converge to 4 pi R, Regge to 3 pi R: correct metric, wrong curvature.")


if __name__ == "__main__":
    RES.mkdir(exist_ok=True)
    out = run()
    (RES / "s3_walls.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1))
