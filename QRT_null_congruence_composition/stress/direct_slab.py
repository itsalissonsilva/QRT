"""Independent finite-source comparison using all sites of a connected BCC torus."""
from itertools import product
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh, eigvalsh
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

from halfspace import run as transverse_reduction


def bcc_hamiltonian(length):
    ports = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    pauli = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
    alpha = np.stack([np.kron(pauli[0], p) for p in pauli])
    beta = np.kron(pauli[2], np.eye(2))
    points = [p for p in product(range(length), repeat=3) if p[0]%2 == p[1]%2 == p[2]%2]
    index = {p:slice(4*i,4*i+4) for i,p in enumerate(points)}
    h = np.zeros((4*len(points), 4*len(points)), dtype=complex)
    for point in points:
        origin = index[point]
        for port in ports:
            end = np.array(point) + port
            neighbor = index[tuple(end % length)]
            twist = (-1)**int(np.count_nonzero((end < 0) | (end >= length)))
            hop = (1j*np.einsum("d,dij->ij",port,alpha) - 0.5*beta)*twist/8
            h[origin,neighbor] += hop
            h[neighbor,origin] += hop.conj().T
            h[origin,origin] += 0.5*beta/8
            h[neighbor,neighbor] += 0.5*beta/8
    return h, points, index


def negative_slab_entropy(h, slab):
    _, occupied = eigh(h, subset_by_index=(0, len(h)//2-1))
    regional = occupied[slab]
    levels = np.clip(eigvalsh(regional @ regional.conj().T), 0, 1)
    return float(np.sum(xlogy(levels,levels) + xlogy(1-levels,1-levels)))


def main():
    length = 8
    strength = 0.0003
    h, points, index = bcc_hamiltonian(length)
    assert np.allclose(h,h.conj().T)
    slab = np.repeat([p[2] < length//2 for p in points], 4)
    reduced = transverse_reduction(length)["site_source_completion"]
    rows = []
    for point in ((0,0,0), (1,1,1), (0,0,2)):
        site = index[point]
        source = np.zeros_like(h)
        source[site,:] += 0.5*h[site,:]
        source[:,site] += 0.5*h[:,site]
        negative = negative_slab_entropy(h + strength*source,slab)
        positive = negative_slab_entropy(h - strength*source,slab)
        measured = (positive-negative)/(2*strength)
        depth = point[2]
        comparison = reduced[min(depth,length//2-1-depth)]
        rows.append(dict(site=list(point), depth=depth, source_wholly_in_slab=0<depth<length//2-1,
                         minus_entropy_negative_source=negative, minus_entropy_positive_source=positive,
                         direct_slope=measured, reduced_slope=comparison,
                         absolute_discrepancy=abs(measured-comparison)))
    largest = max(r["absolute_discrepancy"] for r in rows)
    assert largest < 2e-9
    result = dict(length=length, connected_bcc_sites=len(points), matrix_dimension=len(h),
                  source_step=strength, max_absolute_discrepancy=largest, rows=rows)
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
    print("Full real-space slab slopes:", [(r["depth"],r["direct_slope"]) for r in rows])
    print("Maximum absolute discrepancy:", largest)


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        main()
