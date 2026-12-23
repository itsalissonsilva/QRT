"""Causal-set and graph-geometry diagnostics shared by WP3.

Conventions (checked against Benincasa-Dowker arXiv:1001.2725, Dowker-Glaser arXiv:1305.2588,
Surya arXiv:1903.11544):
  * C[i, j] = True  iff  i < j (strict causal precedence), transitively closed.
  * n(x, y) = number of elements strictly between x and y (interior of the order interval).
  * Myrheim-Meyer: r = R / (n(n-1)/2) for an interval with n elements and R related pairs;
    in d-dim Minkowski  r(d) = Gamma(d+1) Gamma(d/2) / (2 Gamma(3d/2))   (r(2)=1/2, r(4)=1/10).
  * 2D causal-set d'Alembertian (Dowker-Glaser eq. 1, 40) and its eps-smeared version
    (eqs. 25-26):  R_eps(x) = -2 B_eps(1)(x),
        B_eps phi(x) = (eps / l^2) ( -2 phi(x) + 4 eps sum_{y<x} f(n(x,y), eps) phi(y) ),
        f(n, eps) = (1-eps)^n [ 1 - 2 n eps/(1-eps) + n(n-1)/2 (eps/(1-eps))^2 ],  l^2 = 1/rho.
  * Benincasa-Dowker 2D action:  S/hbar = N - 2 N_1 + 4 N_2 - 2 N_3,  N_i = #pairs with n = i-1.
"""
from __future__ import annotations

import numpy as np
from scipy.special import gammaln
from scipy.optimize import brentq
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path


# ----------------------------------------------------------------------------- order structure
def closure_from_edges(n, parents):
    """Transitive closure of a DAG given parents[i] (list of predecessors); nodes must be
    indexed in a topological order (parents have smaller index).  Returns bool matrix C."""
    C = np.zeros((n, n), dtype=bool)
    for i in range(n):
        for p in parents[i]:
            if p >= 0:
                C[:, i] |= C[:, p]
                C[p, i] = True
    return C


def interval_interiors(C):
    """M[x, y] = |{z: x < z < y}| for all pairs (float32 matrix product)."""
    Cf = C.astype(np.float32)
    return Cf @ Cf


def links(C, M=None):
    if M is None:
        M = interval_interiors(C)
    return C & (M == 0)


def mm_ratio(d):
    return np.exp(gammaln(d + 1) + gammaln(d / 2) - np.log(2) - gammaln(3 * d / 2))


def mm_dimension(r):
    if r >= 1:
        return 1.0
    if r <= mm_ratio(12):
        return 12.0
    return brentq(lambda d: mm_ratio(d) - r, 1.0, 12.0)


def interval_members(C, x, y):
    return np.nonzero(C[x] & C[:, y])[0]


def longest_chain(C, members):
    """Longest chain (number of elements) inside a set of members, endpoints excluded."""
    if len(members) == 0:
        return 0
    sub = C[np.ix_(members, members)]
    # topological order by number of predecessors inside the set
    order = np.argsort(sub.sum(0))
    L = np.ones(len(members), dtype=int)
    for k in order:
        preds = np.nonzero(sub[:, k])[0]
        if preds.size:
            L[k] = 1 + L[preds].max()
    return int(L.max())


def interval_statistics(C, M, rng, n_samples=300, nmin=20, nmax=400):
    """Myrheim-Meyer dimension and longest chains for random intervals with nmin<=n<=nmax."""
    xs, ys = np.nonzero(C & (M >= nmin) & (M <= nmax))
    if xs.size == 0:
        return None
    pick = rng.choice(xs.size, min(n_samples, xs.size), replace=False)
    rows = []
    for k in pick:
        x, y = xs[k], ys[k]
        mem = interval_members(C, x, y)
        n = len(mem)
        sub = C[np.ix_(mem, mem)]
        r = sub.sum() / (n * (n - 1) / 2)
        rows.append((n, r, mm_dimension(r), longest_chain(C, mem)))
    a = np.array(rows, float)
    # chain-length scaling L ~ n^{1/d}
    slope = np.polyfit(np.log(a[:, 0]), np.log(np.maximum(a[:, 3], 1)), 1)[0] if len(a) > 5 else np.nan
    return {"n_intervals": len(a), "n_range": [float(a[:, 0].min()), float(a[:, 0].max())],
            "mm_dim_median": float(np.median(a[:, 2])), "mm_dim_iqr": np.percentile(a[:, 2], [25, 75]).tolist(),
            "chain_dim": float(1 / slope) if slope > 0 else np.nan}


def interval_abundance(C, M, kmax=8):
    out = []
    for k in range(kmax + 1):
        out.append(int(np.sum(C & (M == k))))
    return out


def bd_action_2d(C, M):
    N = C.shape[0]
    N1, N2, N3 = (int(np.sum(C & (M == k))) for k in (0, 1, 2))
    return N - 2 * N1 + 4 * N2 - 2 * N3


def bd_curvature_2d(C, M, rho, eps, points):
    """eps-smeared 2D scalar-curvature estimator at the given elements (Dowker-Glaser)."""
    l2 = 1.0 / rho
    out = []
    a = eps / (1 - eps)
    for x in points:
        past = np.nonzero(C[:, x])[0]
        n = M[past, x].astype(float)
        f = (1 - eps) ** n * (1 - 2 * n * a + 0.5 * n * (n - 1) * a * a)
        B1 = (eps / l2) * (-2.0 + 4.0 * eps * f.sum())
        out.append(-2.0 * B1)
    return np.array(out)


# ----------------------------------------------------------------------------- sprinklings (1+1 D)
def sprinkle_conformal_2d(rho, region, weight, rng):
    """Poisson sprinkling with density rho w.r.t. sqrt|g| = weight(t,x) * (flat conformal measure)
    in a rectangle region=(t0,t1,x0,x1) of conformal coordinates; causal order = flat order."""
    t0, t1, x0, x1 = region
    # rejection sampling with the max weight on a grid
    tt, xx = np.meshgrid(np.linspace(t0, t1, 200), np.linspace(x0, x1, 200))
    wmax = weight(tt, xx).max()
    Vbox = (t1 - t0) * (x1 - x0)
    n_try = rng.poisson(rho * wmax * Vbox)
    t = rng.uniform(t0, t1, n_try)
    x = rng.uniform(x0, x1, n_try)
    keep = rng.random(n_try) < weight(t, x) / wmax
    t, x = t[keep], x[keep]
    o = np.argsort(t)
    return t[o], x[o]


def causal_matrix_2d(t, x):
    dt = t[None, :] - t[:, None]
    dx = np.abs(x[None, :] - x[:, None])
    return dt > dx


def sprinkle_diamond_md(N, d, rng):
    """N points in a d-dim Minkowski causal diamond (unit height); returns C."""
    pts = []
    while len(pts) < N:
        t = rng.uniform(-1, 1, 4 * N)
        x = rng.uniform(-1, 1, (4 * N, d - 1))
        r = np.linalg.norm(x, axis=1)
        ok = r < 1 - np.abs(t)
        for p in np.c_[t[ok], x[ok]]:
            pts.append(p)
            if len(pts) == N:
                break
    P = np.array(pts)
    P = P[np.argsort(P[:, 0])]
    dt = P[None, :, 0] - P[:, None, 0]
    dx = np.linalg.norm(P[None, :, 1:] - P[:, None, 1:], axis=-1)
    return dt > dx


# ----------------------------------------------------------------------------- graph geometry
def graph_distances(A, sources=None):
    A = csr_matrix(A)
    return shortest_path(A, directed=False, unweighted=True, indices=sources)


def gromov_delta(D, rng, n_quads=20000):
    """Gromov four-point delta on sampled quadruples of a (finite) distance matrix D (square)."""
    n = D.shape[0]
    best, vals = 0.0, []
    for _ in range(n_quads):
        a, b, c, d = rng.choice(n, 4, replace=False)
        s = sorted([D[a, b] + D[c, d], D[a, c] + D[b, d], D[a, d] + D[b, c]])
        dl = (s[2] - s[1]) / 2
        vals.append(dl)
        best = max(best, dl)
    diam = np.max(D[np.isfinite(D)])
    return {"delta_max": float(best), "delta_mean": float(np.mean(vals)), "diam": float(diam),
            "delta_max/diam": float(best / diam)}


def ball_dimension(A, rng, n_centres=20, vmin=10, vfrac=0.2):
    from scipy.sparse.csgraph import connected_components
    A = csr_matrix(A)
    nc, lab = connected_components(A, directed=False)
    nodes = np.nonzero(lab == np.argmax(np.bincount(lab)))[0]
    cent = rng.choice(nodes, min(n_centres, len(nodes)), replace=False)
    D = shortest_path(A, directed=False, unweighted=True, indices=cent)
    rmax = int(np.nanmax(D[np.isfinite(D)]))
    rs = np.arange(1, rmax + 1)
    V = np.array([np.mean((D <= r).sum(1)) for r in rs])
    ok = (V > vmin) & (V < vfrac * len(nodes))
    if ok.sum() < 3:
        return np.nan
    return float(np.polyfit(np.log(rs[ok]), np.log(V[ok]), 1)[0])


def spectral_dimension(A, sig=(2.0, 20.0)):
    A = np.asarray(A.todense() if hasattr(A, "todense") else A, float)
    deg = A.sum(1)
    keep = deg > 0
    A = A[np.ix_(keep, keep)]
    deg = deg[keep]
    Dm = np.diag(1 / np.sqrt(deg))
    lam = np.clip(np.linalg.eigvalsh(np.eye(len(A)) - Dm @ A @ Dm), 0, None)
    s = np.geomspace(0.5, 200, 60)
    p = np.array([np.mean(np.exp(-x * lam)) for x in s])
    ds = -2 * np.gradient(np.log(p), np.log(s))
    m = (s >= sig[0]) & (s <= sig[1])
    return float(np.median(ds[m])), (s, ds)
