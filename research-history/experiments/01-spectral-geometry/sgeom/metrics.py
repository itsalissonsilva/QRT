"""Diagnostics for candidate distance matrices.

Necessary conditions for D to be the wire metric of a spectral point (paper, Sec. 2 & 4):
  (a) pseudometric (triangle inequality)                      [Sec. 2.2]
  (b) CAT(0) four-point inequality, for every 4 sites and each of the 3 diagonal pairings
        d(A,C)^2 + d(B,D)^2 <= d(A,B)^2 + d(B,C)^2 + d(C,D)^2 + d(D,A)^2     [eq. (4.5)]
Euclidean embeddability (Gram matrix PSD) is sufficient for (b) but is not necessary for a
spectral wire metric; it is what the mean-width law needs to even be stated.
"""
from __future__ import annotations

import itertools

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path

from .meanwidth import embed_metric


def triangle_violations(D: np.ndarray, rtol: float = 1e-9):
    D = np.asarray(D, dtype=float)
    n = len(D)
    viol = 0
    worst = 0.0
    total = 0
    for i, j, k in itertools.permutations(range(n), 3):
        if i < j:
            total += 1
            excess = D[i, j] - D[i, k] - D[k, j]
            if excess > rtol * max(D[i, j], 1e-300):
                viol += 1
                worst = max(worst, excess / D[i, j])
    return {"fraction": viol / max(total, 1), "worst_rel": worst}


def metric_closure(D: np.ndarray) -> np.ndarray:
    return shortest_path(csr_matrix(np.asarray(D, dtype=float)), directed=False)


def cat0_four_point(D: np.ndarray, max_quads: int | None = 20000, seed: int = 0,
                    rtol: float = 1e-9):
    """Fraction of (quadruple, pairing) tests violating the four-point inequality (4.5)."""
    D = np.asarray(D, dtype=float)
    n = len(D)
    quads = list(itertools.combinations(range(n), 4)) if (max_quads is None or
                                                          n <= 30) else None
    rng = np.random.default_rng(seed)
    if quads is None or (max_quads is not None and len(quads) > max_quads):
        quads = [tuple(sorted(rng.choice(n, 4, replace=False))) for _ in range(max_quads)]
    n_viol, n_quad_viol, worst = 0, 0, 0.0
    D2 = D ** 2
    for a, b, c, d in quads:
        any_v = False
        for (p, q), (r, s) in (((a, c), (b, d)), ((a, d), (b, c)), ((a, b), (c, d))):
            lhs = D2[p, q] + D2[r, s]
            rhs = D2[a, b] + D2[a, c] + D2[a, d] + D2[b, c] + D2[b, d] + D2[c, d] - lhs
            if lhs > rhs * (1 + rtol) + 1e-300:
                n_viol += 1
                any_v = True
                worst = max(worst, lhs / rhs - 1 if rhs > 0 else np.inf)
        n_quad_viol += any_v
    return {"quad_fraction": n_quad_viol / len(quads), "test_fraction": n_viol / (3 * len(quads)),
            "worst_rel": worst, "n_quads": len(quads)}


def euclidean_defect(D: np.ndarray):
    """Negative-eigenvalue mass of B = -1/2 J D^2 J and effective embedding dimension."""
    X, w = embed_metric(D)
    neg = -w[w < 0].sum()
    tot = np.abs(w).sum()
    pos = w[w > 0]
    # participation-ratio dimension of the positive spectrum
    pr = (pos.sum() ** 2 / (pos ** 2).sum()) if pos.size else 0.0
    # number of eigenvalues needed for 90% of positive mass
    if pos.size:
        cs = np.cumsum(pos) / pos.sum()
        d90 = int(np.searchsorted(cs, 0.9) + 1)
    else:
        d90 = 0
    return {"neg_mass_ratio": float(neg / tot) if tot > 0 else 0.0,
            "pr_dimension": float(pr), "d90": d90, "eigs": w}


def causal_residual(D: np.ndarray, T: np.ndarray):
    """eps_c = min_c ||D - c T||_F / ||D||_F (off-diagonal entries)."""
    m = ~np.eye(len(D), dtype=bool)
    d, t = D[m], T[m]
    c = float(d @ t / (t @ t))
    return float(np.linalg.norm(d - c * t) / np.linalg.norm(d)), c


def volume_growth_dimension(D: np.ndarray, rmin_frac=0.1, rmax_frac=0.5):
    """Hausdorff-type dimension from mean ball volume V(r) ~ r^d (log-log fit)."""
    D = np.asarray(D, dtype=float)
    finite = D[np.isfinite(D) & (D > 0)]
    if finite.size == 0:
        return np.nan, None
    dmax = np.percentile(finite, 99)
    rs = np.geomspace(rmin_frac * dmax, rmax_frac * dmax, 15)
    V = np.array([np.mean((D <= r).sum(axis=1)) for r in rs])
    ok = V > 1.5
    if ok.sum() < 3:
        return np.nan, (rs, V)
    slope = np.polyfit(np.log(rs[ok]), np.log(V[ok]), 1)[0]
    return float(slope), (rs, V)


def spectral_dimension(W: np.ndarray, sigmas=None):
    """Spectral dimension from heat-kernel return probability of the weighted graph Laplacian.

    p(s) = (1/N) Tr exp(-s L_rw)  ~ s^{-d_s/2};  returns (sigmas, d_s(s)) local slopes.
    """
    W = np.abs(np.asarray(W, dtype=float))
    np.fill_diagonal(W, 0)
    deg = W.sum(1)
    Dm12 = np.diag(1 / np.sqrt(np.maximum(deg, 1e-300)))
    Lsym = np.eye(len(W)) - Dm12 @ W @ Dm12
    lam = np.clip(np.linalg.eigvalsh(Lsym), 0, None)
    if sigmas is None:
        sigmas = np.geomspace(0.5, 5e3, 60)
    p = np.array([np.mean(np.exp(-s * lam)) for s in sigmas])
    ds = -2 * np.gradient(np.log(p), np.log(sigmas))
    return sigmas, ds, p
