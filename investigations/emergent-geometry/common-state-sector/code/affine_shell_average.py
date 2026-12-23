"""Resolved radius-shell average of the signed affine modular response."""

from itertools import product
import json

import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits

from affine_modular_ball import B, rod_distance
from modular_ball import (
    RADIUS,
    ROOT,
    common_probes,
    restricted_hamiltonian,
    thermal_and_vacuum,
)


LO, HI = 0.925 * RADIUS, 1.075 * RADIUS
SINGULAR_CLIP = 1e-12


def radial_distances(spacing, b):
    reach = int(np.ceil((HI + 0.20) / spacing))
    sites = np.array(
        [
            p
            for p in product(range(-reach, reach + 1), repeat=3)
            if p[0] % 2 == p[1] % 2 == p[2] % 2
        ]
    )
    coords = spacing * sites
    if b == 0:
        distance = np.linalg.norm(coords, axis=1)
        return sites[distance < HI], distance[distance < HI]
    j = 1 + b * coords[:, 0]
    smooth = (
        2
        * np.arcsinh(abs(b) * np.linalg.norm(coords, axis=1) / (2 * np.sqrt(j)))
        / abs(b)
    )
    tolerance = abs(b) * spacing / np.exp(-abs(b) * (HI + 0.1)) * HI
    near = (smooth > LO - tolerance) & (smooth < HI + tolerance)
    distances = smooth.copy()
    cache = {}
    for i in np.flatnonzero(near):
        # Reflection of each diagonal transverse coordinate is an isometry
        # of this outgoing-port Gram field, including at finite spacing.
        x, y, z = sites[i]
        key = (x, abs(y + z), abs(y - z))
        if key not in cache:
            cache[key] = rod_distance(coords[i], spacing, b)
        distances[i] = cache[key]
    return sites[distances < HI], distances[distances < HI]


def sector(grid, b):
    spacing = 8 / grid
    sites, distance = radial_distances(spacing, b)
    covariance, _ = thermal_and_vacuum(grid, sites, inverse_temp=1.0)
    Q = common_probes(sites, spacing)
    # Geometric compressed matrices can be evaluated on the largest region:
    # the common probes vanish outside every smaller region.
    ham = (
        restricted_hamiltonian(
            sites, grid, grid, 0.0, hopping=lambda x, p, a: 1 + b * spacing * x
        )
        / spacing
    )
    hq = ham @ Q

    def weighted(radius):
        center = (np.cosh(b * radius) - 1) / b if b else 0.0
        rho = np.sinh(b * radius) / b if b else radius
        delta = spacing * sites - np.array([center, 0, 0])
        w = np.repeat(
            (rho**2 - np.sum(delta**2, axis=1))
            / (2 * rho * (1 + b * spacing * sites[:, 0])),
            4,
        )
        term = Q.conj().T @ (w[:, None] * hq)
        return np.pi * (term + term.conj().T)

    thresholds = np.unique(np.round(distance[(distance > LO) & (distance < HI)], 12))
    bounds = np.r_[LO, thresholds, HI]
    matrix = np.zeros((16, 16), complex)
    raw = None
    largest_clip = 0
    for low, high in zip(bounds[:-1], bounds[1:]):
        keep = np.flatnonzero(np.repeat(distance < (low + high) / 2, 4))
        eig, V = eigh(covariance[np.ix_(keep, keep)], driver="evd", check_finite=False)
        q = V.conj().T @ Q[keep]
        occ = np.clip(eig, SINGULAR_CLIP, 1 - SINGULAR_CLIP)
        modular = q.conj().T @ ((np.log1p(-occ) - np.log(occ))[:, None] * q)
        matrix += (high - low) / (HI - LO) * modular
        largest_clip = max(
            largest_clip, int(sum((eig <= SINGULAR_CLIP) | (eig >= 1 - SINGULAR_CLIP)))
        )
        if low <= RADIUS < high:
            raw = modular
    geom = []
    for n in (3, 6):
        nodes, weights = np.polynomial.legendre.leggauss(n)
        geom.append(
            sum(
                0.5 * w * weighted(0.5 * (HI + LO) + 0.5 * x * (HI - LO))
                for w, x in zip(weights, nodes)
            )
        )
    return (
        matrix,
        geom[1],
        raw,
        weighted(RADIUS),
        dict(
            membership_intervals=len(bounds) - 1,
            total_sites=len(sites),
            max_clipped_modes=largest_clip,
            geometric_quadrature_relative_error=float(
                np.linalg.norm(geom[1] - geom[0]) / np.linalg.norm(geom[1])
            ),
        ),
    )


def comparison(actual, prediction):
    norm = np.linalg.norm(actual)
    return dict(
        measured_norm=float(norm),
        prediction_norm=float(np.linalg.norm(prediction)),
        cosine=float(
            np.vdot(actual, prediction).real / (norm * np.linalg.norm(prediction))
        )
        if norm > 1e-10
        else None,
        relative_error=float(np.linalg.norm(actual - prediction) / norm)
        if norm > 1e-10
        else None,
    )


def main():
    records = []
    matrices = {}
    # pi rotation about z interchanges +b and -b, preserves the BCC graph
    # and chosen torus boundary conditions, and acts on the four envelopes.
    reflection = np.kron(
        np.diag([1.0, -1.0, -1.0, 1.0]), np.kron(np.eye(2), np.diag([1.0, -1.0]))
    )

    def reflected(matrix):
        return reflection @ matrix @ reflection.T

    with threadpool_limits(limits=1):
        for grid in (24, 32, 40, 48):
            k, g, kraw, graw, info = sector(grid, B)
            if grid == 24:
                km, gm, krm, grm, _ = sector(grid, -B)
                error = max(
                    float(np.max(abs(m - reflected(p))))
                    for m, p in ((km, k), (gm, g), (krm, kraw), (grm, graw))
                )
                assert error < 1e-9
                info["independent_opposite_sign_max_matrix_error"] = error
            k0, g0, kraw0, graw0, flat_info = sector(grid, 0.0)
            info.update(
                grid=grid,
                window=comparison(k - reflected(k), g - reflected(g)),
                unaveraged_symmetric=comparison(
                    kraw - reflected(kraw), graw - reflected(graw)
                ),
                even_window=comparison(
                    (k + reflected(k)) / 2 - k0, (g + reflected(g)) / 2 - g0
                ),
                even_unaveraged=comparison(
                    (kraw + reflected(kraw)) / 2 - kraw0,
                    (graw + reflected(graw)) / 2 - graw0,
                ),
                flat_membership_intervals=flat_info["membership_intervals"],
            )
            print(info, flush=True)
            records.append(info)
            for label, data in (
                ("plus", k),
                ("minus", reflected(k)),
                ("zero", k0),
                ("geom_plus", g),
                ("geom_minus", reflected(g)),
                ("geom_zero", g0),
            ):
                matrices[f"P{grid}_{label}"] = data
    dest = ROOT / "results" / "affine_shell_average.json"
    dest.write_text(
        json.dumps(
            dict(
                proper_radius=RADIUS,
                window=[LO, HI],
                b=B,
                cut=SINGULAR_CLIP,
                runs=records,
            ),
            indent=2,
            allow_nan=False,
        )
        + "\n",
        encoding="utf-8",
    )
    np.savez_compressed(ROOT / "results" / "affine_shell_matrices.npz", **matrices)


if __name__ == "__main__":
    main()
