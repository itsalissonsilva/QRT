"""k-cycle of wires  >=  shared label of size ~ n^{2-o(1)}  (explicit restriction).

Cycle tensor C_k(n): parties v_1..v_k, edge e_j joins v_j and v_{j+1} (v_{k+1}=v_1) and
carries an n-valued label i_j; party v_j holds the pair (i_{j-1}, i_j) with i_0 := i_k.

Lemma (generalising the triangle restriction used in the paper, Sec. 5.1).
Let B be a set of positive integers with no non-trivial solution of
    b_2 + ... + b_k = (k-1) b         (b_j, b in B),
(Behrend's sphere construction gives |B| = m^{1-o(1)} inside [1, m]).  Restrict
    party v_j (j>=2): keep local pairs with i_j - i_{j-1} in B
    party v_1       : keep local pairs with i_k - i_1 in (k-1) B.
Then the restricted tensor is a unit (shared-label) tensor on the set of arithmetic
progressions (a, a+b, ..., a+(k-1)b), b in B.  Taking m = n/k gives size >= (n/k)|B|
= n^{2-o(1)}.  Since the flattening rank across a single vertex is n^2, the shared-label
yield of a k-cycle is n^{2-o(1)}, i.e. per shared bit the cycle spends half its length.

This module verifies the lemma by brute force for small n, k.
"""
from __future__ import annotations

import itertools

import numpy as np


def greedy_convex_free_set(m: int, k: int) -> list[int]:
    """Greedy B in [1, m] with no non-trivial solution of b_2+...+b_k = (k-1) b."""
    B: list[int] = []
    for x in range(1, m + 1):
        cand = B + [x]
        s = set(cand)
        ok = True
        for combo in itertools.combinations_with_replacement(cand, k - 1):
            tot = sum(combo)
            if tot % (k - 1):
                continue
            b = tot // (k - 1)
            if (x in combo or b == x) and b in s and any(c != b for c in combo):
                ok = False
                break
        if ok:
            B.append(x)
    return B


def verify_cycle_restriction(n: int, k: int, B: list[int] | None = None) -> dict:
    """Brute-force check of the lemma; returns sizes and verification flags."""
    if B is None:
        B = greedy_convex_free_set(max(1, (n - 1) // (k - 1)), k)
    Bset = set(B)
    kB = {(k - 1) * b for b in B}

    def keep(j, pair):
        prev, cur = pair
        if j == 0:  # party v_1 holds (i_k, i_1)
            return (prev - cur) in kB
        return (cur - prev) in Bset

    support = []
    for tup in itertools.product(range(n), repeat=k):
        ok = True
        for j in range(k):
            if not keep(j, (tup[j - 1], tup[j])):
                ok = False
                break
        if ok:
            support.append(tup)
    # expected: arithmetic progressions with common difference in B
    expected = {tuple(a + j * b for j in range(k)) for b in B for a in range(n)
                if a + (k - 1) * b < n}
    is_ap = set(support) == expected
    injective = all(len({(t[j - 1], t[j]) for t in support}) == len(support) for j in range(k))
    size = len(support)
    return {"n": n, "k": k, "|B|": len(B), "B": B, "diagonal_size": size,
            "support_is_APs": is_ap, "locally_injective": injective,
            "log_n_size": float(np.log(size) / np.log(n)) if size > 1 else 0.0,
            "flattening_bound_log_n": 2.0}
