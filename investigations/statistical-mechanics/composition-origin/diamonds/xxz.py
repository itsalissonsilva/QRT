"""Independent interacting-spin check of conformal interval-space response."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from threadpoolctl import threadpool_limits

from experiment import continuum_endpoint_slope


def bonds(size, delta):
    full = np.arange(1 << size, dtype=np.int32)
    ids = full[np.fromiter((int(i).bit_count() == size // 2 for i in full), dtype=bool)]
    rows, cols, values, source_values = [], [], [], []
    diagonal = np.zeros(len(ids))
    diag_source = diagonal.copy()
    for j in range(size):
        k = (j + 1) % size
        v = np.exp((np.cos(2 * np.pi * ((j + 0.5) / size - 0.46)) - 1) / 0.44**2)
        flips = ((ids >> j) ^ (ids >> k)) & 1
        diag = delta * (0.25 - 0.5 * flips)
        diagonal += diag
        diag_source += v * diag
        row = np.flatnonzero(flips)
        col = np.searchsorted(ids, ids[row] ^ ((1 << j) | (1 << k)))
        rows.append(row)
        cols.append(col)
        values.append(np.full(len(row), 0.5))
        source_values.append(np.full(len(row), 0.5 * v))
    rows.append(np.arange(len(ids)))
    cols.append(np.arange(len(ids)))
    indices = (np.concatenate(rows), np.concatenate(cols))

    def matrix(vals, diag):
        return coo_matrix((np.concatenate([*vals, diag]), indices),
                          shape=(len(ids), len(ids))).tocsr()

    return ids, matrix(values, diagonal), matrix(source_values, diag_source)


def regional_density(full, n, l, r):
    middle = full.reshape(1 << (n - r), 1 << (r - l), 1 << l)
    amplitudes = middle.transpose(1, 0, 2).reshape(1 << (r - l), -1)
    return amplitudes @ amplitudes.T


def calculate(n, step=0.00025, delta=0.5):
    ids, h, v = bonds(n, delta)
    rng = np.random.default_rng(1729)

    def solve(s, guess):
        levels, states = eigsh(h + s * v, k=1, which="SA", v0=guess, tol=2e-13)
        state = states[:, 0]
        full = np.zeros(1 << n)
        full[ids] = state
        return levels[0], state, full

    e0, reference, base = solve(0, rng.normal(size=len(ids)))
    ep, _, plus = solve(step, reference)
    em, _, minus = solve(-step, reference)
    regions = []
    all_ids = np.arange(1 << n)
    dim = (1 - np.arccos(delta) / np.pi) / 2
    for left, right in [(0.12, 0.49), (0.35, 0.68), (0.55, 0.85)]:
        l, r = round(left * n), round(right * n)
        a, b = l - 0.5, r - 0.5
        p, vec = eigh(regional_density(base, n, l, r))
        dp = (regional_density(plus, n, l, r) - regional_density(minus, n, l, r)) / (2 * step)
        cost = np.dot(-np.log(np.maximum(p, 1e-14)), np.diag(vec.T @ dp @ vec))
        slopes = []
        for shift in (0, 1):
            flip = all_ids ^ ((1 << (l - shift)) | (1 << (r - shift)))
            c0 = np.dot(base, base[flip])
            dc = (np.dot(plus, plus[flip]) - np.dot(minus, minus[flip])) / (2 * step)
            slopes.append(2 * dc / c0)
        regions.append(dict(cuts=[a, b], modular_slope=float(cost),
                            minus_log_return_over_12dim=float(-np.mean(slopes) / (12 * dim)),
                            continuum_prediction=float(continuum_endpoint_slope(a / n, b / n, 0.46, 0.44))))
    return dict(size=n, hilbert_dimension=len(ids), anisotropy=delta, primary_dimension=dim,
                source_step=step, energies=[em, e0, ep], intervals=regions)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    with threadpool_limits(limits=1):
        raw = dict(model="periodic antiferromagnetic spin-half XXZ, zero magnetization",
                   calculations=[calculate(n) for n in (12, 16, 20)],
                   finite_difference_half_step=calculate(12, step=0.000125))
    content = json.dumps(raw, indent=2, allow_nan=False) + "\n"
    if args.write:
        Path(__file__).with_name("xxz.json").write_text(content, encoding="utf-8")
    else:
        print(content, end="")
