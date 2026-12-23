"""Measured-record Gram geometry for the frozen WP-X incidence complex.

Importing this module has no side effects.  These are wire-Gram diagnostics:
the complete physical shared-label service is not the Euclidean V1 fiber.
Controller record order is computational-basis order, with vertex 0 the MSB.
"""
from itertools import combinations
import numpy as np

TETRAHEDRA = ((0, 1, 2, 3), (0, 1, 3, 4), (0, 1, 4, 2))
XI = 1.0
TAU = 1.0
ANGLE_OFFSET = 0.05


def record_z(index):
    """Five Pauli-Z values for a computational-basis index in [0,31]."""
    if not isinstance(index, (int, np.integer)) or not 0 <= index < 32:
        raise ValueError("record index must be an integer in [0,31]")
    return np.array([1 - 2 * ((index >> (4 - v)) & 1) for v in range(5)])


def arm_costs(z):
    z = np.asarray(z, dtype=float)
    if z.shape != (5,) or not np.all(np.isin(z, (-1, 1))):
        raise ValueError("a frozen record has five entries, each +1 or -1")
    return 1.0 / np.sin(np.pi / 4 + ANGLE_OFFSET * z) ** 2


def _face_area_from_lengths(a, b, c):
    s = (a + b + c) / 2
    return float(np.sqrt(s * (s - a) * (s - b) * (s - c)))


def simplex_geometry(r, vertices=(0, 1, 2, 3), xi=XI):
    """Reconstruct one nondegenerate tetrahedron from positive arm prices.

    This mathematical helper also supports analytic-control price tuples.
    It does not make those controls new physical controller records.
    """
    r = np.asarray(r, dtype=float)
    vertices = tuple(vertices)
    if len(vertices) != 4 or len(set(vertices)) != 4:
        raise ValueError("four distinct vertex identifiers required")
    if r.ndim != 1 or min(vertices) < 0 or max(vertices) >= len(r):
        raise ValueError("arm array must contain all four vertex entries")
    if not np.all(np.isfinite(r)) or np.any(r <= 0) or xi <= 0:
        raise ValueError("finite positive costs and positive calibration required")
    lengths = {tuple(sorted((i, j))): float(xi * (r[i] + r[j]))
               for i, j in combinations(vertices, 2)}
    length = lambda i, j: lengths[tuple(sorted((i, j)))]
    base = vertices[0]
    gram = np.array([[(length(base, i) ** 2 + length(base, j) ** 2
                     - (0.0 if i == j else length(i, j) ** 2)) / 2
                    for j in vertices[1:]] for i in vertices[1:]])
    eigenvalues = np.linalg.eigvalsh(gram)
    if eigenvalues[0] <= 0:
        raise ValueError("pair prices have no nondegenerate Euclidean tetrahedron")
    rows = np.vstack((np.zeros(3), np.linalg.cholesky(gram)))
    coords = {v: rows[k] for k, v in enumerate(vertices)}
    normals = {}
    face_areas = {}
    face_heron_areas = {}
    for face in combinations(sorted(vertices), 3):
        a, b, c = (coords[v] for v in face)
        raw = np.cross(b - a, c - a)
        face_areas[face] = float(np.linalg.norm(raw) / 2)
        face_heron_areas[face] = _face_area_from_lengths(
            length(face[0], face[1]), length(face[0], face[2]),
            length(face[1], face[2]))
        other = next(v for v in vertices if v not in face)
        if np.dot(raw, coords[other] - a) > 0:
            raw = -raw
        normals[face] = raw / np.linalg.norm(raw)
    dihedrals = {}
    for edge in lengths:
        faces = [f for f in normals if set(edge).issubset(f)]
        dihedrals[edge] = float(np.arccos(np.clip(
            -np.dot(normals[faces[0]], normals[faces[1]]), -1, 1)))
    solid_angles = {}
    solid_angles_from_dihedrals = {}
    for v in vertices:
        a, b, c = [coords[w] - coords[v] for w in vertices if w != v]
        na, nb, nc = map(np.linalg.norm, (a, b, c))
        denominator = (na * nb * nc + np.dot(a, b) * nc
                       + np.dot(a, c) * nb + np.dot(b, c) * na)
        solid_angles[v] = float(2 * np.arctan2(
            abs(np.linalg.det(np.stack((a, b, c)))), denominator))
        solid_angles_from_dihedrals[v] = float(
            sum(theta for edge, theta in dihedrals.items() if v in edge) - np.pi)
    v1 = float(sum(lengths[e] * (np.pi - dihedrals[e]) for e in lengths)
               / (2 * np.pi))
    service = float(xi * sum(r[v] for v in vertices))
    gap_solid_angles = float(xi * sum(r[v] * solid_angles[v] for v in vertices)
                            / (2 * np.pi))
    determinant = float(np.linalg.det(gram))
    return {
        "vertices": vertices, "gram": gram, "gram_eigenvalues": eigenvalues,
        "gram_determinant": determinant, "coordinates": coords,
        "lengths": lengths, "face_areas": face_areas,
        "face_heron_areas": face_heron_areas, "dihedrals": dihedrals,
        "solid_angles": solid_angles,
        "solid_angles_from_dihedrals": solid_angles_from_dihedrals,
        "V": float(np.sqrt(determinant) / 6), "V1": v1,
        "service_full": service, "service_gap": service - v1,
        "gap_solid_angles": gap_solid_angles,
    }


def geometry_for_record(z):
    """Return the whole three-cell diagnostic geometry for one frozen record."""
    z = np.asarray(z)
    r = arm_costs(z)
    cells = [simplex_geometry(r, vertices) for vertices in TETRAHEDRA]
    face_cells = {}
    edge_cells = {}
    for k, cell in enumerate(cells):
        for f in cell["face_areas"]:
            face_cells.setdefault(f, []).append(k)
        for e in cell["lengths"]:
            edge_cells.setdefault(e, []).append(k)
    boundary_faces = tuple(f for f, ks in face_cells.items() if len(ks) == 1)
    interior_faces = tuple(f for f, ks in face_cells.items() if len(ks) == 2)
    boundary_edges = tuple(e for e in edge_cells
                           if any(set(e).issubset(f) for f in boundary_faces))
    interior_edges = tuple(e for e in edge_cells if e not in boundary_edges)
    edge_lengths = {e: cells[ks[0]]["lengths"][e] for e, ks in edge_cells.items()}
    angle_sums = {e: sum(cells[k]["dihedrals"][e] for k in ks)
                  for e, ks in edge_cells.items()}
    deficits = {e: float(2 * np.pi - angle_sums[e]) for e in interior_edges}
    bending = {e: float(np.pi - angle_sums[e]) for e in boundary_edges}
    q_bulk = float(sum(edge_lengths[e] * deficits[e] for e in interior_edges))
    q_boundary = float(sum(edge_lengths[e] * bending[e] for e in boundary_edges))
    face_v1 = {f: float(sum(edge_lengths[e] for e in combinations(f, 2)) / 2)
               for f in face_cells}
    face_service = {f: float(XI * sum(r[v] for v in f)) for f in face_cells}
    lower_terms = sum(edge_lengths.values()) - sum(face_v1.values())
    geometric_valuation = float(sum(c["V1"] for c in cells) + lower_terms)
    service_valuation = float(sum(c["service_full"] for c in cells)
                              - sum(face_service.values()) + sum(edge_lengths.values()))
    return {
        "z": z.copy(), "g": np.pi / 4 + ANGLE_OFFSET * z,
        "p": 1 / r, "r": r, "cells": cells,
        "face_cells": face_cells, "edge_cells": edge_cells,
        "boundary_faces": boundary_faces, "interior_faces": interior_faces,
        "boundary_edges": boundary_edges, "interior_edges": interior_edges,
        "edge_lengths": edge_lengths, "face_V1": face_v1,
        "face_service": face_service, "deficits": deficits,
        "boundary_bending": bending,
        "V": float(sum(c["V"] for c in cells)),
        "A": float(sum(cells[face_cells[f][0]]["face_areas"][f]
                       for f in boundary_faces)),
        "Q": q_bulk, "Q_boundary": q_boundary,
        "geometric_valuation": geometric_valuation,
        "service_valuation": service_valuation,
        "service_gap": float(sum(c["service_gap"] for c in cells)),
        "service_after_boundary_subtraction": float(
            service_valuation - q_boundary / (2 * np.pi)),
        "regge_after_boundary_subtraction": q_bulk / (2 * np.pi),
    }


def geometry_table():
    """Return branch-observable arrays in the frozen 32-record basis order."""
    records = [geometry_for_record(record_z(k)) for k in range(32)]
    table = {name: np.array([record[name] for record in records])
             for name in ("V", "A", "Q", "service_gap")}
    table["z"] = np.array([record_z(k) for k in range(32)])
    table["metadata"] = {
        "basis": "index bits MSB vertex0; z=1-2bit",
        "tetrahedra": TETRAHEDRA, "xi": XI, "tau": TAU,
        "scope": "recorded wire-Gram observables; full Euclidean spectral fiber fails",
    }
    return table
