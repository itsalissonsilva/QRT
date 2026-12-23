"""Mean width of the Euclidean spectral price versus physical wiring cost (WP8E4-E5).

W(S) = sqrt(2 pi) E max_{s in S} <g, s> (normalised so a segment has W = length) is the
shared-label price per bit in the Euclidean spectral flat.  By Crofton's formula every connected
network containing S has length >= W(S), with equality only for collinear S.  We compare W(S),
the Steiner minimal tree length and the minimum spanning tree for test configurations.
"""
import itertools
import numpy as np
from scipy.optimize import minimize
from spectral_core import save


def mean_width(S, samples=400000, rng=None):
    S = np.asarray(S, float)
    dim = S.shape[1]
    if dim == 2:
        th = np.linspace(0, np.pi, 20001)[:-1]
        u = np.stack([np.cos(th), np.sin(th)], 1)
        widths = (S @ u.T).max(0) - (S @ u.T).min(0)
        return float(np.mean(widths) * np.pi / 2)        # V_1 = perimeter/2 = (pi/2) * mean width
    rng = rng or np.random.default_rng(0)
    g = rng.normal(size=(samples, dim))
    return float(np.sqrt(2 * np.pi) * np.mean((g @ S.T).max(1)))


def mst(S):
    S = np.asarray(S, float); n = len(S)
    inT = [0]; tot = 0.0
    while len(inT) < n:
        best = min(((np.linalg.norm(S[a] - S[b]), b) for a in inT for b in range(n) if b not in inT))
        tot += best[0]; inT.append(best[1])
    return float(tot)


def steiner(S, rng):
    """Minimal Steiner tree by optimising up to n-2 Steiner points over all full topologies (n <= 4)."""
    S = np.asarray(S, float); n, dim = S.shape
    best = mst(S)
    if n == 3:
        f = lambda p: sum(np.linalg.norm(p - s) for s in S)
        for _ in range(5):
            r = minimize(f, S.mean(0) + 0.01 * rng.normal(size=dim), method="Nelder-Mead",
                         options=dict(xatol=1e-12, fatol=1e-12, maxiter=20000))
            best = min(best, r.fun)
    elif n == 4:
        for (a, b), (c, d) in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
            def f(z):
                p, q = z[:dim], z[dim:]
                return (np.linalg.norm(p - S[a]) + np.linalg.norm(p - S[b]) + np.linalg.norm(q - S[c])
                        + np.linalg.norm(q - S[d]) + np.linalg.norm(p - q))
            mab, mcd = (S[a] + S[b]) / 2, (S[c] + S[d]) / 2
            for t0 in (0.2, 0.3, 0.4):
                for _ in range(4):
                    z0 = np.concatenate([mab + t0 * (mcd - mab), mcd - t0 * (mcd - mab)]) + 0.02 * rng.normal(size=2 * dim)
                    r = minimize(f, z0, method="BFGS", options=dict(gtol=1e-12, maxiter=20000))
                    r = minimize(f, r.x, method="Nelder-Mead", options=dict(xatol=1e-13, fatol=1e-13, maxiter=40000))
                    best = min(best, r.fun)
        for k in range(4):                       # degenerate topologies: 3-point Steiner + edge
            rest = [i for i in range(4) if i != k]
            sub = steiner(S[rest], rng)
            best = min(best, sub + min(np.linalg.norm(S[k] - S[i]) for i in rest))
    return float(best)


def run():
    rng = np.random.default_rng(8401)
    s3 = np.sqrt(3)
    configs = {
        "collinear_3": [[0, 0], [1, 0], [2.5, 0]],
        "equilateral_triangle": [[0, 0], [1, 0], [0.5, s3 / 2]],
        "obtuse_triangle": [[0, 0], [1, 0], [0.2, 0.15]],
        "unit_square": [[0, 0], [1, 0], [1, 1], [0, 1]],
        "regular_tetrahedron": [[0, 0, 0], [1, 0, 0], [0.5, s3 / 2, 0], [0.5, s3 / 6, np.sqrt(2 / 3)]],
        "triangle_with_interior_site": [[0, 0], [1, 0], [0.5, s3 / 2], [0.5, s3 / 6]],
    }
    rows = {}
    for name, S in configs.items():
        S = np.array(S, float)
        rows[name] = dict(mean_width_price=mean_width(S, rng=rng), steiner=steiner(S, rng), mst=mst(S))
    rows["regular_tetrahedron"]["mean_width_exact"] = 3 * np.arccos(-1 / 3) / np.pi
    return dict(rows=rows, statement="W(S) <= Steiner(S) <= MST(S); equality W = Steiner iff S collinear; "
                                     "interior sites leave W unchanged (shared-label freeness) but not wiring costs")


if __name__ == "__main__":
    save("crofton", run())
