"""Mean width of the convex hull of a finite point set.

Normalisation follows the paper (Theorem 1.1 / Section 5.2): a segment has mean width
equal to its length.  Equivalently W(S) = sqrt(2 pi) E max_s <g, s> for a standard Gaussian
g in the span of S, and W = V_1 (first intrinsic volume) of conv(S).

Exact formulas used:
  affine dim 0 : 0
  affine dim 1 : diameter
  affine dim 2 : perimeter(conv S) / 2
  affine dim 3 : sum over hull edges  l_e * phi_e / (2 pi),  phi_e = angle between the
                 outward normals of the two facets meeting at e (external dihedral angle)
  higher       : Monte-Carlo Gaussian estimate (with standard error)
"""
from __future__ import annotations

import numpy as np
from scipy.spatial import ConvexHull


def affine_reduce(P: np.ndarray, tol: float = 1e-9) -> np.ndarray:
    """Return coordinates of the points in an orthonormal basis of their affine hull."""
    P = np.asarray(P, dtype=float)
    if P.ndim == 1:
        P = P[:, None]
    c = P - P.mean(axis=0, keepdims=True)
    if len(P) == 1:
        return np.zeros((1, 0))
    U, s, Vt = np.linalg.svd(c, full_matrices=False)
    if s.size == 0 or s[0] == 0:
        return np.zeros((len(P), 0))
    k = int(np.sum(s > tol * max(1.0, s[0])))
    return c @ Vt[:k].T


def _w_mc(Q: np.ndarray, n_samples: int = 400_000, seed: int = 0, batch: int = 50_000):
    rng = np.random.default_rng(seed)
    d = Q.shape[1]
    tot, tot2, n = 0.0, 0.0, 0
    while n < n_samples:
        m = min(batch, n_samples - n)
        g = rng.standard_normal((m, d))
        v = (g @ Q.T).max(axis=1)
        tot += v.sum()
        tot2 += (v ** 2).sum()
        n += m
    mean = tot / n
    var = tot2 / n - mean ** 2
    c = np.sqrt(2 * np.pi)
    return c * mean, c * np.sqrt(max(var, 0) / n)


def _w3_exact(Q: np.ndarray) -> float:
    hull = ConvexHull(Q)
    eq = hull.equations  # outward normals in [:, :3]
    total = 0.0
    seen = set()
    for f, simplex in enumerate(hull.simplices):
        for k in range(3):
            nb = hull.neighbors[f][k]
            # edge opposite vertex k of facet f is shared with neighbour nb
            edge = tuple(sorted(np.delete(simplex, k)))
            if edge in seen:
                continue
            seen.add(edge)
            n1, n2 = eq[f, :3], eq[nb, :3]
            cosang = np.clip(np.dot(n1, n2) / (np.linalg.norm(n1) * np.linalg.norm(n2)), -1, 1)
            phi = np.arccos(cosang)
            le = np.linalg.norm(Q[edge[0]] - Q[edge[1]])
            total += le * phi / (2 * np.pi)
    return float(total)


def mean_width(P, method: str = "auto", n_samples: int = 400_000, seed: int = 0,
               return_error: bool = False):
    """Mean width W(S) of the finite set of rows of P (segment-normalised)."""
    Q = affine_reduce(np.asarray(P, dtype=float))
    d = Q.shape[1]
    err = 0.0
    if d == 0:
        w = 0.0
    elif method == "mc":
        w, err = _w_mc(Q, n_samples, seed)
    elif d == 1:
        w = float(Q[:, 0].max() - Q[:, 0].min())
    elif d == 2:
        if len(Q) == 3:
            w = 0.5 * sum(np.linalg.norm(Q[i] - Q[j]) for i, j in ((0, 1), (1, 2), (0, 2)))
        else:
            w = ConvexHull(Q).area / 2.0  # in 2D .area is the perimeter
    elif d == 3:
        w = _w3_exact(Q)
    else:
        w, err = _w_mc(Q, n_samples, seed)
    return (w, err) if return_error else w


def embed_metric(D: np.ndarray, tol: float = 1e-9):
    """Classical MDS of a distance matrix.

    Returns (X, eigvals) where X are coordinates on the positive-eigenvalue directions and
    eigvals the full spectrum of B = -1/2 J D^2 J (descending).  D is Euclidean iff B >= 0.
    """
    D = np.asarray(D, dtype=float)
    n = len(D)
    J = np.eye(n) - np.ones((n, n)) / n
    B = -0.5 * J @ (D ** 2) @ J
    w, V = np.linalg.eigh(B)
    idx = np.argsort(w)[::-1]
    w, V = w[idx], V[:, idx]
    scale = max(1.0, abs(w).max())
    pos = w > tol * scale
    X = V[:, pos] * np.sqrt(w[pos])
    return X, w
