"""Asymptotic network prices.

Setting.  Sites carry tensor legs; a binary wire E_ab(2) between sites a, b is an elementary
resource with price l_ab (e.g. Euclidean length, or 1/|J_ab| for a coupling).  The network
price of a target tensor T is

    P_net(T) = inf { sum_e r_e l_e :  (tensor_e E_e(2)^{r_e n}) >~ T^{n}  asymptotically },

i.e. the cheapest per-copy wire budget from which T can be obtained by asymptotic restriction
(SLOCC with arbitrary success probability).  Bounds implemented here:

  * wires:   P_net(E_ab) = d(a,b)  (shortest-path metric of l)
  * shared label Delta_S:
        cutLP(S)  <=  P_net(Delta_S)  <=  TSP_d(S) / 2
    lower bound: flattening ranks across every cut separating S are spectral points;
    upper bound: Behrend-type restriction of a k-cycle of wires (see behrend.py).
    For metric costs cutLP(S) = HK(S)/2 (Held-Karp / subtour bound; parsimonious property
    of Goemans-Bertsimas), checked numerically by `held_karp_lp`.
  * if l is Euclidean (sites in a Hilbert space), the paper's Theorem 1.1 also gives
        W(S) <= P_net(Delta_S).
"""
from __future__ import annotations

import itertools
from functools import lru_cache

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path, minimum_spanning_tree


# ----------------------------------------------------------------------------- metrics
def shortest_path_metric(L: np.ndarray) -> np.ndarray:
    """All-pairs shortest paths for a symmetric length matrix (np.inf / 0 = no edge off-diag)."""
    L = np.array(L, dtype=float)
    G = L.copy()
    G[~np.isfinite(G)] = 0.0
    return shortest_path(csr_matrix(G), directed=False)


def lengths_from_couplings(J: np.ndarray, power: float = 1.0) -> np.ndarray:
    """Wire price l_ij = 1/|J_ij|^power on edges with J_ij != 0, inf otherwise."""
    J = np.abs(np.asarray(J, dtype=float))
    with np.errstate(divide="ignore"):
        L = np.where(J > 0, 1.0 / J ** power, np.inf)
    np.fill_diagonal(L, 0.0)
    return L


# ----------------------------------------------------------------------------- cut LP
def _pairs(k):
    return list(itertools.combinations(range(k), 2))


def cut_lp(D: np.ndarray, S=None, return_dual: bool = False):
    """Steiner undirected-cut relaxation on the metric closure restricted to terminals S.

    min sum_{e} d_e r_e  s.t.  r(delta(C)) >= 1 for every C splitting S, r >= 0.
    """
    D = np.asarray(D, dtype=float)
    if S is None:
        S = list(range(len(D)))
    S = list(S)
    k = len(S)
    if k <= 1:
        return (0.0, None) if return_dual else 0.0
    E = _pairs(k)
    c = np.array([D[S[i], S[j]] for i, j in E])
    rows = []
    cuts = []
    for mask in range(1, 2 ** (k - 1)):  # subsets of {1..k-1}; C = complement contains 0
        inC = [False] + [bool(mask >> (t - 1) & 1) for t in range(1, k)]
        # C = vertices NOT in mask (contains terminal 0); mask nonempty -> C != S
        row = [1.0 if inC[i] != inC[j] else 0.0 for i, j in E]
        rows.append(row)
        cuts.append(tuple(t for t in range(k) if not inC[t]))
    A = -np.array(rows)
    b = -np.ones(len(rows))
    res = linprog(c, A_ub=A, b_ub=b, bounds=(0, None), method="highs")
    if not res.success:
        raise RuntimeError(res.message)
    if return_dual:
        y = -res.ineqlin.marginals
        return res.fun, {"r": dict(zip(E, res.x)), "moats": {cuts[i]: y[i] for i in range(len(y)) if y[i] > 1e-12}}
    return res.fun


def cut_lp_graph(L: np.ndarray, S, return_solution: bool = False):
    """Cut LP on an explicit graph with relay (Steiner) nodes, by full cut enumeration.

    L: symmetric length matrix, np.inf for absent edges.  Feasible for n <= ~16.
    """
    L = np.asarray(L, dtype=float)
    n = len(L)
    E = [(i, j) for i, j in itertools.combinations(range(n), 2) if np.isfinite(L[i, j])]
    c = np.array([L[i, j] for i, j in E])
    S = list(S)
    s0 = S[0]
    others = [v for v in range(n) if v != s0]
    Sset = set(S)
    rows = []
    for mask in range(0, 2 ** (n - 1)):
        C = {s0} | {others[t] for t in range(n - 1) if mask >> t & 1}
        if Sset <= C:
            continue
        rows.append([1.0 if ((i in C) != (j in C)) else 0.0 for i, j in E])
    res = linprog(c, A_ub=-np.array(rows), b_ub=-np.ones(len(rows)), bounds=(0, None), method="highs")
    if not res.success:
        raise RuntimeError(res.message)
    return (res.fun, dict(zip(E, res.x))) if return_solution else res.fun


def held_karp_lp(D: np.ndarray, S=None) -> float:
    """Subtour-elimination (Held-Karp) LP value on terminals S of a metric D."""
    D = np.asarray(D, dtype=float)
    if S is None:
        S = list(range(len(D)))
    S = list(S)
    k = len(S)
    if k <= 2:
        return 2 * D[S[0], S[-1]] if k == 2 else 0.0
    E = _pairs(k)
    c = np.array([D[S[i], S[j]] for i, j in E])
    Aeq = np.zeros((k, len(E)))
    for e, (i, j) in enumerate(E):
        Aeq[i, e] = Aeq[j, e] = 1.0
    beq = 2 * np.ones(k)
    rows = []
    for mask in range(1, 2 ** (k - 1)):
        inC = [False] + [bool(mask >> (t - 1) & 1) for t in range(1, k)]
        if sum(inC) in (0, k):
            continue
        rows.append([1.0 if inC[i] != inC[j] else 0.0 for i, j in E])
    res = linprog(c, A_ub=-np.array(rows), b_ub=-2 * np.ones(len(rows)), A_eq=Aeq, b_eq=beq,
                  bounds=(0, 1), method="highs")
    if not res.success:
        raise RuntimeError(res.message)
    return res.fun


# ----------------------------------------------------------------------------- TSP / trees
def tsp_length(D: np.ndarray, S=None) -> float:
    """Exact shortest Hamiltonian cycle on terminals S (Held-Karp dynamic programme)."""
    D = np.asarray(D, dtype=float)
    if S is None:
        S = list(range(len(D)))
    S = list(S)
    k = len(S)
    if k <= 1:
        return 0.0
    if k == 2:
        return 2 * D[S[0], S[1]]
    M = D[np.ix_(S, S)]
    INF = np.inf
    full = 1 << (k - 1)
    dp = np.full((full, k - 1), INF)
    for j in range(k - 1):
        dp[1 << j, j] = M[0, j + 1]
    for mask in range(1, full):
        for j in range(k - 1):
            if not (mask >> j & 1) or dp[mask, j] == INF:
                continue
            base = dp[mask, j]
            for t in range(k - 1):
                if mask >> t & 1:
                    continue
                nm = mask | (1 << t)
                v = base + M[j + 1, t + 1]
                if v < dp[nm, t]:
                    dp[nm, t] = v
    return float(min(dp[full - 1, j] + M[j + 1, 0] for j in range(k - 1)))


def mst_length(D: np.ndarray, S=None) -> float:
    D = np.asarray(D, dtype=float)
    if S is None:
        S = list(range(len(D)))
    M = D[np.ix_(S, S)]
    return float(minimum_spanning_tree(csr_matrix(M)).sum())


def steiner_tree_graph(Dfull: np.ndarray, S) -> float:
    """Exact graph Steiner tree (Dreyfus-Wagner) in the metric closure Dfull (all nodes usable)."""
    D = np.asarray(Dfull, dtype=float)
    n = len(D)
    S = list(S)
    k = len(S)
    if k <= 1:
        return 0.0
    full = 1 << k
    dp = np.full((full, n), np.inf)
    for i, s in enumerate(S):
        dp[1 << i] = D[s]
    for mask in range(1, full):
        if mask & (mask - 1) == 0:
            continue
        sub = (mask - 1) & mask
        best = np.full(n, np.inf)
        while sub:
            if sub < (mask ^ sub):  # each split once
                best = np.minimum(best, dp[sub] + dp[mask ^ sub])
            sub = (sub - 1) & mask
        # relax through metric closure: dp[mask][v] = min_u best[u] + D[u][v]
        dp[mask] = (best[:, None] + D).min(axis=0)
    return float(dp[full - 1].min())


def shared_label_bounds(D: np.ndarray, S, euclid_points=None) -> dict:
    """All bounds on P_net(Delta_S) for a metric D (and optional Euclidean coordinates)."""
    out = {
        "cutLP": cut_lp(D, S),
        "TSP_half": tsp_length(D, S) / 2.0,
        "MST": mst_length(D, S),
    }
    if euclid_points is not None:
        from .meanwidth import mean_width
        out["W"] = mean_width(np.asarray(euclid_points)[list(S)])
    return out
