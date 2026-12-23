"""Geometry-free XXZ Hamiltonians (Model A of the proposal) and coupling ensembles.

H = sum_{i<j} J_ij (X_i X_j + Y_i Y_j + Delta Z_i Z_j) + sum_i h_i Z_i
Only the coupling matrix J is supplied; no coordinates enter H.  The 'geometric' ensemble
draws hidden positions to generate J and keeps them only for validation.
"""
from __future__ import annotations

import itertools

import numpy as np
import scipy.sparse as sp


# ----------------------------------------------------------------------------- ensembles
def ring(N, J=1.0):
    M = np.zeros((N, N))
    for i in range(N):
        M[i, (i + 1) % N] = M[(i + 1) % N, i] = J
    return M, None


def grid(Lx, Ly, J=1.0, periodic=False):
    N = Lx * Ly
    M = np.zeros((N, N))
    pos = np.array([(x, y) for y in range(Ly) for x in range(Lx)], float)
    for y in range(Ly):
        for x in range(Lx):
            i = y * Lx + x
            for dx, dy in ((1, 0), (0, 1)):
                xx, yy = x + dx, y + dy
                if periodic:
                    xx %= Lx
                    yy %= Ly
                if xx < Lx and yy < Ly:
                    j = yy * Lx + xx
                    if j != i:
                        M[i, j] = M[j, i] = J
    return M, pos


def fully_connected(N, J=1.0):
    M = J * (np.ones((N, N)) - np.eye(N))
    return M, None


def random_regular(N, d=3, seed=0, J=1.0):
    import networkx as nx
    G = nx.random_regular_graph(d, N, seed=seed)
    M = np.zeros((N, N))
    for i, j in G.edges():
        M[i, j] = M[j, i] = J
    return M, None


def random_weighted(N, sigma=1.0, seed=0):
    rng = np.random.default_rng(seed)
    M = np.zeros((N, N))
    for i, j in itertools.combinations(range(N), 2):
        M[i, j] = M[j, i] = rng.lognormal(0.0, sigma)
    return M / np.median(M[M > 0]), None


def hierarchical(levels, alpha=1.0):
    """Binary-tree ultrametric couplings J_ij = 2^{-alpha * (level of lowest common ancestor)}."""
    N = 2 ** levels
    M = np.zeros((N, N))
    for i, j in itertools.combinations(range(N), 2):
        lca = (i ^ j).bit_length()  # 1..levels
        M[i, j] = M[j, i] = 2.0 ** (-alpha * (lca - 1))
    return M, None


def random_geometric(N, dim=2, xi=0.35, cutoff=None, seed=0, kind="exp"):
    """Hidden positions in the unit cube; J_ij = exp(-r/xi) (or r^-xi power law)."""
    rng = np.random.default_rng(seed)
    pos = rng.random((N, dim))
    r = np.linalg.norm(pos[:, None] - pos[None], axis=-1)
    if kind == "exp":
        M = np.exp(-r / xi)
    else:
        with np.errstate(divide="ignore"):
            M = r ** (-xi)
    np.fill_diagonal(M, 0.0)
    if cutoff is not None:
        M[r > cutoff] = 0.0
    return M, pos


# ----------------------------------------------------------------------------- operators
def _bits(N):
    idx = np.arange(2 ** N)
    return ((idx[:, None] >> (N - 1 - np.arange(N))[None]) & 1).astype(np.int8)


def xxz_hamiltonian(J: np.ndarray, Delta: float = 1.0, h=None, sparse: bool = True):
    """Sparse XXZ Hamiltonian; qubit 0 is the most significant bit."""
    N = len(J)
    dim = 2 ** N
    b = _bits(N)
    z = 1 - 2 * b  # Z eigenvalues
    diag = np.zeros(dim)
    rows, cols, vals = [], [], []
    idx = np.arange(dim)
    for i, j in itertools.combinations(range(N), 2):
        if J[i, j] == 0:
            continue
        diag += Delta * J[i, j] * z[:, i] * z[:, j]
        # XX+YY = 2 (s+ s- + s- s+): flips anti-aligned pairs with amplitude 2J
        anti = b[:, i] != b[:, j]
        src = idx[anti]
        dst = src ^ ((1 << (N - 1 - i)) | (1 << (N - 1 - j)))
        rows.append(dst)
        cols.append(src)
        vals.append(np.full(src.size, 2.0 * J[i, j]))
    if h is not None:
        diag += (z * np.asarray(h)[None]).sum(axis=1)
    rows.append(idx)
    cols.append(idx)
    vals.append(diag)
    H = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
                      shape=(dim, dim))
    return H if sparse else H.toarray()


def pauli_on(N, i, which):
    """Dense diagonal or permutation representation helpers for single-site Paulis."""
    dim = 2 ** N
    b = _bits(N)
    idx = np.arange(dim)
    if which == "Z":
        return sp.diags((1 - 2 * b[:, i]).astype(float))
    flip = idx ^ (1 << (N - 1 - i))
    if which == "X":
        return sp.csr_matrix((np.ones(dim), (flip, idx)), shape=(dim, dim))
    if which == "Y":
        # Y|0> = i|1>, Y|1> = -i|0>
        phase = np.where(b[:, i] == 0, 1j, -1j)
        return sp.csr_matrix((phase, (flip, idx)), shape=(dim, dim))
    raise ValueError(which)
