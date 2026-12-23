"""Independently price FCC links and count the distinct herald registers on planar patches."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import json
import math
import numpy as np


ROOT = Path(__file__).resolve().parent
P = 0.25
LENGTH = 1 / P
PROBE_STEP = 1.0e-5
BONDS = np.array([(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1),
                  (0, 1, 1), (0, 1, -1)])
DIRECTIONS = BONDS / np.sqrt(2)
ORIENTATIONS = {tuple(v): i for i, v in enumerate(BONDS)}


def edge_id(a, b):
    return tuple(sorted((tuple(a), tuple(b))))


def orientation(edge):
    diff = np.array(edge[1]) - edge[0]
    return ORIENTATIONS.get(tuple(diff), ORIENTATIONS.get(tuple(-diff)))


def entropy(probability):
    return -probability*np.log(probability) - (1-probability)*np.log1p(-probability)


def price_gram(success):
    # FCC primitive tetrahedron. The first three primitive vectors and their
    # differences are precisely the six independently operated nearest links.
    prim = BONDS[[0, 2, 4]]
    origin = np.zeros(3, dtype=int)
    vertices = np.vstack([origin, prim])
    squared = np.zeros((4, 4))
    for i, j in combinations(range(4), 2):
        k = orientation(edge_id(vertices[i], vertices[j]))
        squared[i, j] = squared[j, i] = (1 / success[k])**2
    gram = (squared[0, 1:, None] + squared[0, None, 1:] - squared[1:, 1:])/2
    inv_basis = np.linalg.inv(prim * (LENGTH/np.sqrt(2)))
    return inv_basis @ gram @ inv_basis.T


def faces(v, w, size, triangular):
    count = Counter()
    for i, j in product(range(size), repeat=2):
        a = i*v + j*w
        b, c, d = a+v, a+w, a+v+w
        loops = [(a, b, c), (b, d, c)] if triangular else [(a, b, d, c)]
        for face in loops:
            for left, right in zip(face, (*face[1:], face[0])):
                count[edge_id(left, right)] += 1
    return count


def region(v, w, size, triangular):
    counts = faces(v, w, size, triangular)
    bonds = np.bincount([orientation(edge) for edge in counts], minlength=6)
    boundary = np.bincount([orientation(edge) for edge, n in counts.items() if n == 1],
                           minlength=6)
    assert set(counts.values()) <= {1, 2}
    frame = np.array([v, w]) * (LENGTH/np.sqrt(2))
    def read(success):
        metric = price_gram(success)
        area = size**2 * np.sqrt(np.linalg.det(frame @ metric @ frame.T))
        completion = -float(bonds @ entropy(success))
        return area, completion
    return read, bonds, boundary


def materials():
    # Every plane uses ALL nearest-neighbor bonds lying in it.
    return [(BONDS[i], BONDS[j], False) for i, j in [(0,1),(2,3),(4,5)]] + [
        (v, w, True) for v in BONDS[:2] for w in BONDS[2:4]]


def main():
    slope = math.log((1-P)/P)
    eta_square = P*slope/LENGTH**2
    eta_triangle = np.sqrt(3)*eta_square
    ref = np.full(6, P)
    sources = [*np.eye(6), np.array([0.,0.,1.,-1.,0.,0.]),
               np.array([.55,-.14,.91,.23,-.3,.48])]
    shear = sources[6]
    def gram_slope(source):
        return (price_gram(ref + PROBE_STEP*source) -
                price_gram(ref - PROBE_STEP*source))/(2*PROBE_STEP)
    def components(mat):
        return [mat[0,0], mat[1,1], mat[2,2], np.sqrt(2)*mat[0,1],
                np.sqrt(2)*mat[0,2], np.sqrt(2)*mat[1,2]]
    matrix = np.array([components(gram_slope(s)) for s in sources[:6]])
    singular = np.linalg.svd(matrix, compute_uv=False)
    records = []
    for v, w, triangular in materials():
        normal = np.cross(v,w)
        normal = normal/np.linalg.norm(normal)
        family = "triangle" if triangular else "square"
        eta = eta_triangle if triangular else eta_square
        for size in (1, 4, 12):
            read, bonds, boundary = region(v, w, size, triangular)
            a0, _ = read(ref)
            entries = []
            for source in sources:
                ap, cp = read(ref + PROBE_STEP*source)
                am, cm = read(ref - PROBE_STEP*source)
                da = (ap-am)/(2*PROBE_STEP*a0)
                dc = (cp-cm)/(2*PROBE_STEP*a0)
                edge = -slope*float(boundary @ source)/(2*a0)
                entries.append(dict(area_slope_density=da, completion_density=dc,
                                    boundary_density=edge,
                                    interior_completion_density=dc-edge,
                                    own_prediction=eta*da,
                                    square_calibration_prediction=eta_square*da))
                assert abs(dc-edge-eta*da) < 2e-8
            records.append(dict(family=family, normal=normal.tolist(), size=size,
                                reference_area=float(a0), edges=bonds.tolist(),
                                boundary=boundary.tolist(), responses=entries))

    # Change the overlap of the physical path tags of a single erasure shutter.
    # The switch reads only pass/fail, including its public orthogonal herald.
    def direct_entropy(overlap):
        off = np.sqrt(P*(1-P))*overlap
        rho = np.array([[1-P, off], [off, P]])
        eig = np.linalg.eigvalsh(rho)
        return -float(eig @ np.log(eig))
    coherence = []
    for overlap in (0., .2, .6, .8):
        measured = (direct_entropy(overlap-PROBE_STEP)-direct_entropy(overlap+PROBE_STEP))/(2*PROBE_STEP)
        gap = np.sqrt((1-2*P)**2 + 4*P*(1-P)*overlap**2)
        predicted = 2*P*(1-P)*overlap/gap * np.log((1+gap)/(1-gap))
        assert abs(measured-predicted) < 1e-8
        coherence.append(dict(overlap=overlap, completion_slope=measured,
                              analytic=float(predicted), port_price_slope=0.))
    assert np.linalg.matrix_rank(matrix) == 6
    result = dict(success=P, reference_length=LENGTH, eta_square=eta_square,
                  eta_triangle=float(eta_triangle), ratio=float(eta_triangle/eta_square),
                  source_bond_vectors=BONDS.tolist(), controls=[s.tolist() for s in sources],
                  singular_values=singular.tolist(), pure_shear_gram=gram_slope(shear).tolist(),
                  regions=records, path_records=coherence)
    (ROOT/"planar_ports.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
    print("Planar coefficients", eta_square, eta_triangle, "ratio", result["ratio"])
    print("Six price singular values", singular)
    print("Pure shear", np.round(gram_slope(shear), 8).tolist())
    print("Tag-overlap test", coherence[2])


if __name__ == "__main__":
    main()
