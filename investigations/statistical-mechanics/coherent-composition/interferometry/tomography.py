"""Exact tangent ranks and physical loop witnesses for six FCC Clifford links."""

import json
from functools import reduce
from itertools import combinations
from math import gcd
from pathlib import Path

import numpy as np

B = np.array([(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)])
AXIS = B / np.sqrt(2)
PAIRS = list(combinations(range(6), 2))
SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
GAMMA = np.array([np.kron(SIGMA[0], p) for p in SIGMA])
LONG = ((0, -1), (2, 1), (5, 1), (1, -1), (4, -1), (2, 1))
SQUARE_DIFFERENT_EDGES = ((0, 1), (2, -1), (1, 1), (3, -1))
HERE = Path(__file__).resolve().parent


def rank(matrix):
    """Rank over the rationals by elimination of integer rows."""
    rows = [list(map(int, r)) for r in matrix]
    lead = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(lead, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[pivot], rows[lead] = rows[lead], rows[pivot]
        for i in range(lead + 1, len(rows)):
            if not rows[i][col]:
                continue
            a, b = rows[lead][col], rows[i][col]
            reduced = [a * x - b * y for x, y in zip(rows[i], rows[lead])]
            common = reduce(gcd, reduced, 0) or 1
            rows[i] = [n // common for n in reduced]
        lead += 1
        if lead == len(rows):
            break
    return lead


def loops(vectors, word):
    assert np.max(abs(sum(B[i] * sign for i, sign in word))) == 0
    operators = 1j * np.tensordot(vectors, GAMMA, axes=1)
    value = np.eye(4, dtype=complex)
    for i, sign in word:
        op = operators[i]
        value = value @ (op if sign == 1 else op.conj().T)
    return float(np.trace(value).real / 4)


def normalize(rows):
    return rows / np.linalg.norm(rows, axis=1)[:, None]


def derivatives():
    tangents = []
    for i, b in enumerate(B):
        e = np.eye(3, dtype=int)[np.argmin(abs(b))]
        for vector in (e, np.cross(b, e)):
            dx = np.zeros_like(B)
            dx[i] = vector
            tangents.append(dx)
    rhombus, metric, gram = [], [], []
    for x in tangents:
        gram.append([x[i] @ B[j] + B[i] @ x[j] for i, j in PAIRS])
        rhombus.append([(B[i] @ B[j]) * k for (i, j), k in zip(PAIRS, gram[-1])])
        move = x.T @ B + B.T @ x
        metric.append(move[np.triu_indices(3)])
    return np.array(tangents), *(np.array(p).T for p in (rhombus, metric, gram))


def main():
    tangents, r, m, gram = derivatives()
    active = [i for i in range(len(r)) if np.any(r[i])]
    # Every smaller sufficient subset extends to a sufficient seven-row subset.
    seven = list(combinations(active, 7))
    gaps = [rank(np.vstack([r[list(s)], m])) - rank(r[list(s)]) for s in seven]
    selected = [PAIRS.index((i, j)) for i in (0, 1) for j in range(2, 6)]
    assert min(gaps) > 0
    assert rank(r[selected]) == rank(np.vstack((r[selected], m))) == 8
    assert rank(m) == 5 and rank(gram) == 9
    # dx and B are unnormalised integer columns. For d=(B+t x)/sqrt(2),
    # dW_rhombus/dt = r; d[(V/4g)^T(V/4g)]/dt = m/4.
    pooled = (m @ np.linalg.pinv(r[selected])) / 4
    rng = np.random.default_rng(19031)
    t = 1e-5
    largest = 0.0
    for _ in range(18):
        x = np.tensordot(rng.normal(size=len(tangents)), tangents, axes=1) / np.sqrt(2)
        plus, minus = normalize(AXIS + t * x), normalize(AXIS - t * x)
        raw = []
        for index in selected:
            i, j = PAIRS[index]
            w = ((i, 1), (j, 1), (i, -1), (j, -1))
            raw.append((loops(plus, w) - loops(minus, w)) / (2 * t))
        vp, vm = plus.T @ AXIS / 2, minus.T @ AXIS / 2
        predicted = pooled @ raw
        observed = ((vp.T @ vp - vm.T @ vm) / (2 * t))[np.triu_indices(3)]
        largest = max(largest, float(np.max(abs(predicted - observed))))
    assert largest < 2.0e-8

    invisible = AXIS[[1, 0, 3, 2, 5, 4]] * np.array([1, 1, -1, -1, 1, 1])[:, None]
    plus, minus = normalize(AXIS + t * invisible), normalize(AXIS - t * invisible)
    long_slope = (loops(plus, LONG) - loops(minus, LONG)) / (2 * t)
    blind_rhombi = []
    for i, j in PAIRS:
        w = ((i, 1), (j, 1), (i, -1), (j, -1))
        blind_rhombi.append((loops(plus, w) - loops(minus, w)) / (2 * t))
    assert abs(long_slope + 1) < 1e-8 and max(abs(np.array(blind_rhombi))) < 1e-9
    flipped = AXIS.copy()
    flipped[0] *= -1
    pole = np.linalg.svd(flipped.T @ AXIS / 2, compute_uv=False)
    branch_loop = [loops(a, SQUARE_DIFFERENT_EDGES) for a in (AXIS, flipped)]
    assert max(abs(np.array(branch_loop) - [0.5, -0.5])) < 1e-12
    data = {
        "edge_order": B.tolist(),
        "raw_rank": rank(r),
        "signed_gram_rank": rank(gram),
        "pole_rank": rank(m),
        "seven_subsets_checked": len(seven),
        "smallest_seven_row_deficit": min(gaps),
        "selected_rhombi": [PAIRS[i] for i in selected],
        "pooled_weights": pooled.tolist(),
        "maximal_finite_difference_error": largest,
        "blind_tangent": invisible.tolist(),
        "max_blind_rhombus_slope": max(abs(np.array(blind_rhombi))),
        "six_step_word": LONG,
        "six_step_slope": long_slope,
        "sign_flip_pole_singular_values": pole.tolist(),
        "four_link_sign_test": branch_loop,
    }
    (HERE / "tomography.json").write_text(
        json.dumps(data, indent=2) + "\n", encoding="utf-8"
    )
    print("Ranks and heldout error", rank(gram), rank(r), rank(m), largest)


if __name__ == "__main__":
    main()
