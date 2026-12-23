"""Measure lengths from erasure successes and reconstruct the periodic Freudenthal mesh.

Arrays have axes x, y, z. An edge field indexed by (v, step) is based at v and
ends at v+step. The reconstruction consumes only these geometric service data.
"""
from itertools import combinations, permutations, product

import numpy as np


AXES = (0, 1, 2)
UNITS = tuple(tuple(int(i == j) for i in AXES) for j in AXES)
STEPS = tuple(d for d in product((0, 1), repeat=3) if any(d))
EDGES = tuple(combinations(range(4), 2))


def ahead(array, step):
    """At site v, return array[v+step] on the torus."""
    return np.roll(array, tuple(-i for i in step), axis=AXES)


def scatter(array, step):
    """At site v+step, store the contribution evaluated at v."""
    return np.roll(array, tuple(step), axis=AXES)


def edge_lengths(s, a=1.0, nu=0.25, protocol="single"):
    """Convert the measured site means <sin X> into the seven edge services."""
    s = np.asarray(s, dtype=float)
    if s.ndim != 3 or min(s.shape) < 3 or a <= 0 or not np.all(np.isfinite(s)):
        raise ValueError("Use finite three-dimensional torus data, side lengths >=3, and a>0.")
    out = {}
    for step in STEPS:
        scale = np.sqrt(sum(step))
        p = (1 + nu*(s + ahead(s, step))/2)/(2*scale)
        if np.any((p <= 0) | (p > 1)):
            raise ValueError("Heralded probabilities must lie in (0,1].")
        if protocol == "single":
            out[step] = a/(2*p)
        elif protocol == "double":
            out[step] = 0.75*a/(p*(2-p))
        else:
            raise ValueError("protocol must be 'single' or 'double'")
    return out


def tetrahedra():
    for order in permutations(AXES):
        step = [0, 0, 0]
        offsets = [tuple(step)]
        for direction in order:
            step[direction] = 1
            offsets.append(tuple(step))
        yield tuple(offsets)


def norm_and_volume(squared):
    x, y, z = (squared[0, i] for i in (1, 2, 3))
    xy = (x + y - squared[1, 2])/2
    yz = (y + z - squared[2, 3])/2
    zx = (z + x - squared[1, 3])/2
    det = x*y*z + 2*xy*yz*zx - x*yz**2 - y*zx**2 - z*xy**2
    if np.any(det <= 0):
        raise ValueError("A tetrahedron has a non-positive edge Gram determinant.")
    return np.sqrt(det)/6


def angle(squared, i, j):
    k, l = (v for v in range(4) if v not in (i, j))

    def d(v, w):
        return squared[min(v, w), max(v, w)]

    ij = d(i, j)
    ik, il = d(i, k), d(i, l)
    kp = (ij+ik-d(j, k))/2
    lp = (ij+il-d(j, l))/2
    dot = (ik+il-d(k, l))/2 - kp*lp/ij
    norm_k, norm_l = ik-kp**2/ij, il-lp**2/ij
    if np.any(norm_k <= 0) or np.any(norm_l <= 0):
        raise ValueError("Degenerate triangular face.")
    return np.arccos(np.clip(dot/np.sqrt(norm_k*norm_l), -1., 1.))


def reconstruct(lengths, a=1.0):
    """Nonlinear scalar Regge curvature and positive barycentric vertex volumes.

    Sum(R_i V_i) = 2 sum_e length_e deficit_e. No response kernel or continuum
    derivative enters this routine. psi uses the six incident axial rods.
    """
    template = lengths[UNITS[0]]
    volume = np.zeros_like(template)
    deficits = {step: np.full_like(template, 2*np.pi) for step in STEPS}
    for offsets in tetrahedra():
        squared = {}
        steps = {}
        for i, j in EDGES:
            d = tuple(b-a0 for a0, b in zip(offsets[i], offsets[j]))
            steps[i, j] = d
            squared[i, j] = ahead(lengths[d], offsets[i])**2
        tet_volume = norm_and_volume(squared)
        for v in offsets:
            volume += scatter(tet_volume/4, v)
        for i, j in EDGES:
            deficits[steps[i, j]] -= scatter(angle(squared, i, j), offsets[i])
    integrated = np.zeros_like(template)
    for step in STEPS:
        contribution = lengths[step]*deficits[step]
        integrated += contribution + scatter(contribution, step)
    scale2 = np.zeros_like(template)
    for unit in UNITS:
        length2 = (lengths[unit]/a)**2
        scale2 += length2 + scatter(length2, unit)
    return {"R": integrated/volume, "volume": volume, "psi": (1-scale2/6)/2}


def geometry(s, a=1.0, nu=0.25, protocol="single"):
    return reconstruct(edge_lengths(s, a, nu, protocol), a)


def curvature_only(s, a=1.0, nu=0.25, protocol="single"):
    return geometry(s, a, nu, protocol)["R"]


def face_area(s, axis, cut, a=1.0, nu=0.25, protocol="single"):
    """Area of a transverse constant-coordinate section, as a sum over triangles."""
    lengths = edge_lengths(s, a, nu, protocol)
    return face_areas(lengths, axis).take(cut, axis=axis).sum()


def face_areas(lengths, axis):
    """Area per elementary square face in the plane perpendicular to axis."""
    first, second = [UNITS[i] for i in AXES if i != axis]
    diagonal = tuple(i+j for i, j in zip(first, second))
    diag = lengths[diagonal]
    area = np.zeros_like(diag)
    for side, other in ((first, second), (second, first)):
        b, c = lengths[side], ahead(lengths[other], side)
        # Heron's formula expressed through one included angle.
        radicand = 4*(b*c)**2 - (b*b+c*c-diag*diag)**2
        if np.any(radicand <= 0):
            raise ValueError("Triangle fails its strict inequalities.")
        area += np.sqrt(radicand)/4
    return area


def laplacian(field, a=1.0):
    """Six-neighbour lattice Laplacian, for analytic controls only."""
    return sum(ahead(field, u)+scatter(field, u)-2*field for u in UNITS)/a**2


def ramsey_potential(s, reference=0.0, nu=0.25):
    """Fractional shift of the clock's positive-frequency first spectral moment."""
    factor = 1+nu*np.asarray(reference)
    if np.any(factor <= 0):
        raise ValueError("Reference clock gap must be positive.")
    return nu*(np.asarray(s)-reference)/factor

