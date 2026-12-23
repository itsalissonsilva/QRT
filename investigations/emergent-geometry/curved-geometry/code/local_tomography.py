"""Recover local rod tensors from native BCC pulse probabilities and the frozen meter."""
from itertools import product
from pathlib import Path
import json

import numpy as np
from scipy.sparse import bsr_matrix
from scipy.sparse.linalg import expm_multiply
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parents[1]
E = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)])
PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
ALPHA = np.array([np.kron(PAULI[0], s) for s in PAULI])
BETA = np.kron(PAULI[2], np.eye(2))
RW = 0.5
HOP = (1j*np.einsum('ai,ijk->ajk', E, ALPHA) - RW*BETA) / 8


def patch(radius):
    # Sites within `radius` native hops of the source on one connected component.
    points = sorted(p for p in product(range(-radius, radius+1), repeat=3)
                    if p[0] % 2 == p[1] % 2 == p[2] % 2)
    ids = {p: i for i, p in enumerate(points)}
    columns, offsets, rows = [], [0], []
    for i, p in enumerate(points):
        row = [(i, 0, 0, 0)]
        for sign in (-1, 1):
            for port, step in enumerate(E):
                neighbor = tuple(p + sign*step)
                if neighbor in ids:
                    row.append((ids[neighbor], sign, port, sign*step[0]/2))
        for col, sign, port, half_dx in sorted(row):
            columns.append(col)
            rows.append((i, sign, port, half_dx))
        offsets.append(len(columns))
    return np.array(points), ids, np.array(rows), np.array(columns), np.array(offsets)


def pulse_gains(topology, center, a, scale, amplitude):
    points, ids, rows, cols, ptr = topology
    sites = rows[:, 0].astype(int)
    sign = rows[:, 1]
    port = rows[:, 2].astype(int)
    mid = center + a*(points[sites, 0] + rows[:, 3])

    def material(x):
        return 1 + amplitude*np.sin(x/scale)

    # Dimensionless generator a*H. The two directions share each bond amplitude.
    blocks = HOP[port].copy()
    blocks[sign < 0] = blocks[sign < 0].conj().transpose(0, 2, 1)
    blocks *= material(mid)[:, None, None]
    xdiag = center + a*points[:, 0]
    onsite = RW*(material(xdiag+a/2) + material(xdiag-a/2))/2
    blocks[sign == 0] = onsite[:, None, None]*BETA
    n = len(points)*4
    ham = bsr_matrix((blocks, cols, ptr), shape=(n, n)).tocsr()
    assert np.linalg.norm((ham-ham.conj().T).data) < 1e-13
    init = np.zeros((len(points), 4, 4), dtype=complex)
    init[ids[(0, 0, 0)]] = np.eye(4)
    neighbor_ids = [ids[tuple(e)] for e in E]
    gains = []
    for delta in (0.02, 0.01):
        state = expm_multiply(-1j*delta*ham, init.reshape(n, 4), traceA=0).reshape(-1, 4, 4)
        probability = (abs(state[neighbor_ids])**2).sum(axis=(1, 2))/4
        gains.append(8*np.sqrt(probability/(3 + RW**2))/delta)
    return (4*gains[1]-gains[0])/3


def rod_gram(gains):
    # Projected voltage as a linear map on the four spherical readouts. The
    # constant 2 fixes Cartesian units at J=1 and applies at every other site.
    u = 1/gains
    response = np.diag(u) - np.outer(u, u)/u.sum()
    basis = E.T @ response / 2
    return basis @ basis.T


def run():
    radii = (2, 3)
    patches = {r: patch(r) for r in radii}
    primary = patches[3]
    scale, amplitude = 32., 0.30
    flat = pulse_gains(primary, 0., 1/16, scale, 0)
    flat_residual = float(np.max(abs(rod_gram(flat)-np.eye(3))))
    boundary_difference = float(np.max(abs(pulse_gains(patches[2], 6., 1/16, scale, amplitude)
                                           - pulse_gains(primary, 6., 1/16, scale, amplitude))))
    def sample(a, centers):
        gains = np.array([pulse_gains(primary, x, a, scale, amplitude) for x in centers])
        grams = np.array([rod_gram(j) for j in gains])
        true_gains = 1 + amplitude*np.sin((centers[:, None] + a*E[:, 0]/2)/scale)
        target = (1 + amplitude*np.sin(centers/scale))**-2
        residual = grams / target[:, None, None] - np.eye(3)
        err = np.linalg.norm(residual, ord=2, axis=(1, 2))
        return dict(a=a, center_x=centers.tolist(), gains=gains.tolist(), gram=grams.tolist(),
                    worst_relative_operator_error=float(err.max()),
                    max_gain_error=float(np.max(abs(gains-true_gains))))

    runs = [sample(a,np.arange(-128.,129.,2.)) for a in (0.5,0.25,0.125,0.0625)]
    matched = {}
    for n in (1024,2048,4096,8192,16384,32768,65536,131072):
        a = 2*np.pi*scale/n
        # Actual native station layers in the packet's periodic box, away from its seam.
        centers = a*np.rint(np.arange(-96.,97.,2.)/a)
        matched[str(n)] = sample(a, centers)
    result = dict(scale=scale, amplitude=amplitude, delta_t_over_a=[0.02, 0.01],
                  flat_gram_residual=flat_residual, radius_2_vs_3_gain=boundary_difference,
                  runs=runs, matched_packet_runs=matched)
    assert flat_residual < 1e-7 and boundary_difference < 1e-8
    assert runs[-1]['worst_relative_operator_error'] < 0.001
    assert max(r['max_gain_error'] for r in runs) < 1e-7
    assert all(r['max_gain_error'] < 1e-7 for r in matched.values())
    dest = ROOT/'results'/'local_tomography.json'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(result, separators=(',', ':'), allow_nan=False)+'\n', encoding='utf-8')
    for row in runs:
        print(row['a'], row['max_gain_error'], row['worst_relative_operator_error'])


if __name__ == '__main__':
    with threadpool_limits(limits=1):
        run()
