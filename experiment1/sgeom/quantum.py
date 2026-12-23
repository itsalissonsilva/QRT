"""Exact diagonalisation, mutual information and information-propagation diagnostics."""
from __future__ import annotations

import itertools

import numpy as np
import scipy.sparse.linalg as sla

from .hamiltonians import pauli_on


def ground_state(H, k: int = 2):
    """Lowest eigenpair(s) of a sparse Hermitian H; returns (E0, psi0, gap)."""
    dim = H.shape[0]
    if dim <= 512:
        w, V = np.linalg.eigh(H.toarray())
    else:
        w, V = sla.eigsh(H, k=max(k, 2), which="SA", tol=1e-12)
        o = np.argsort(w)
        w, V = w[o], V[:, o]
    return w[0], V[:, 0], w[1] - w[0]


def reduced_dm(psi: np.ndarray, N: int, keep):
    keep = list(keep)
    T = psi.reshape([2] * N)
    rest = [a for a in range(N) if a not in keep]
    T = np.transpose(T, keep + rest).reshape(2 ** len(keep), -1)
    return T @ T.conj().T


def vn_entropy(rho, base=2):
    w = np.linalg.eigvalsh(rho)
    w = w[w > 1e-14]
    return float(-(w * np.log(w)).sum() / np.log(base))


def mutual_information_matrix(psi: np.ndarray, N: int):
    S1 = np.array([vn_entropy(reduced_dm(psi, N, [i])) for i in range(N)])
    I = np.zeros((N, N))
    for i, j in itertools.combinations(range(N), 2):
        Sij = vn_entropy(reduced_dm(psi, N, [i, j]))
        I[i, j] = I[j, i] = max(S1[i] + S1[j] - Sij, 0.0)
    return I, S1


def otoc_matrix(H, N: int, times: np.ndarray, op: str = "Z", n_vec: int = 2, seed: int = 0):
    """Infinite-temperature squared commutator C_ij(t) = 2^-N Tr |[O_i(t), O_j]|^2,
    estimated by typicality with n_vec Haar-random vectors; exact time evolution through
    the full eigendecomposition of H.  Returns array C[t, i, j]."""
    Hd = H.toarray() if hasattr(H, "toarray") else np.asarray(H)
    E, V = np.linalg.eigh(Hd)
    dim = len(E)
    rng = np.random.default_rng(seed)
    ops = [pauli_on(N, i, op).toarray() if op != "Z" else None for i in range(N)]
    zdiag = [np.asarray(pauli_on(N, i, "Z").diagonal()).real for i in range(N)]

    def apply_O(i, X):
        if op == "Z":
            return zdiag[i][:, None] * X
        return ops[i] @ X

    C = np.zeros((len(times), N, N))
    for _ in range(n_vec):
        r = rng.standard_normal(dim) + 1j * rng.standard_normal(dim)
        r /= np.linalg.norm(r)
        Oj_r = np.stack([apply_O(j, r[:, None])[:, 0] for j in range(N)], axis=1)  # dim x N
        R = np.concatenate([r[:, None], Oj_r], axis=1)  # columns: r, O_1 r, ..., O_N r
        Rt = V.conj().T @ R  # eigenbasis
        for ti, t in enumerate(times):
            ph = np.exp(-1j * E * t)[:, None]
            UR = V @ (ph * Rt)                 # U(t) R
            for i in range(N):
                OUR = apply_O(i, UR)            # O_i U R
                Oi_t_R = V @ (np.conj(ph) * (V.conj().T @ OUR))  # U^dag O_i U R = O_i(t) R
                # [O_i(t), O_j] r = O_i(t) O_j r - O_j O_i(t) r
                a = Oi_t_R[:, 1:]               # O_i(t) O_j r  (dim x N)
                b = np.stack([apply_O(j, Oi_t_R[:, :1])[:, 0] for j in range(N)], axis=1)
                C[ti, i] += (np.abs(a - b) ** 2).sum(axis=0)
    return C / n_vec


def arrival_times(C: np.ndarray, times: np.ndarray, eps: float):
    """tau_ij(eps) = first time C_ij(t) >= eps (linear interpolation); inf if never."""
    nt, N, _ = C.shape
    tau = np.full((N, N), np.inf)
    for i in range(N):
        for j in range(N):
            if i == j:
                tau[i, j] = 0.0
                continue
            c = C[:, i, j]
            above = np.nonzero(c >= eps)[0]
            if above.size == 0:
                continue
            k = above[0]
            if k == 0:
                tau[i, j] = times[0]
            else:
                t0, t1, c0, c1 = times[k - 1], times[k], c[k - 1], c[k]
                tau[i, j] = t0 + (eps - c0) * (t1 - t0) / (c1 - c0)
    return tau
