"""Coherent transverse modes and the fixed-volume area of a first-order ball."""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss


def finite_plane(speed, side, a):
    """Count positive-normal-velocity channels in the single, monotone valley.

    Lattice period in the two directions tangent to the aperture equals side.
    Energy and hbar are one. Orthogonal internal payload labels are not modes.
    """
    inverse_min_speed = 1 / np.linalg.svd(speed, compute_uv=False)[-1]
    if a * inverse_min_speed >= 1:
        raise ValueError("Energy shell can reach the edge of the selected valley.")
    kmax = np.arcsin(a * inverse_min_speed) / a if a else inverse_min_speed
    index_max = math.ceil(kmax * side / (2 * math.pi))
    k = np.arange(-index_max, index_max + 1) * 2 * math.pi / side
    p = np.sin(a * k) / a if a else k
    px, py = np.meshgrid(p, p, indexing="ij")
    # Minimize |B^T(sin p_x, sin p_y, sin p_z)|^2 over the longitudinal momentum.
    gram = speed @ speed.T
    shift = gram[0, 2] * px + gram[1, 2] * py
    minimum = gram[0, 0] * px**2 + 2 * gram[0, 1] * px * py + gram[1, 1] * py**2 - shift**2 / gram[2, 2]
    in_window = (np.abs(k[:, None]) <= kmax) & (np.abs(k[None, :]) <= kmax)
    return int(np.sum((minimum < 1 - 1e-13) & in_window))


def surface_grid():
    z, weights = leggauss(48)
    phi = np.arange(96) * (2 * np.pi / 96)
    z, phi = np.broadcast_arrays(z[:, None], phi)
    radius = np.sqrt(1 - z**2)
    normals = np.stack([radius * np.cos(phi), radius * np.sin(phi), z], axis=-1).reshape(-1, 3)
    azimuth = np.stack([-np.sin(phi), np.cos(phi), np.zeros_like(z)], axis=-1).reshape(-1, 3)
    weights = np.broadcast_to(weights[:, None], z.shape).ravel() * (2 * np.pi / 96)
    return normals, azimuth, np.cross(normals, azimuth), weights


def projected_disk(diagonal, normals, tangent1, tangent2):
    # Eliminate longitudinal momentum from the dispersion, then integrate
    # the resulting two-dimensional ellipse. Return area / flat disk area.
    gram = diagonal**2
    def pair(u, v):
        return np.sum(gram * u * v, axis=1)
    nn = pair(normals, normals)
    h1, h2 = pair(normals, tangent1), pair(normals, tangent2)
    e11 = pair(tangent1, tangent1) - h1**2 / nn
    e22 = pair(tangent2, tangent2) - h2**2 / nn
    e12 = pair(tangent1, tangent2) - h1 * h2 / nn
    return 1 / np.sqrt(e11 * e22 - e12**2)


def ball(center, radius, source, width, shear):
    n, t1, t2, weights = surface_grid()
    coordinates = center + radius * n
    def gaussian(points):
        return np.exp(-np.sum((points - source)**2, axis=1) / (2 * width**2))
    def capacity(amplitude):
        speed = np.exp(-amplitude * gaussian(coordinates)[:, None] * shear)
        return radius**2 * np.dot(weights, projected_disk(speed, n, t1, t2))
    step = 2e-4
    flux_slope = (capacity(step) - capacity(-step)) / (2 * step)
    # Linearized intrinsic scalar curvature in material coordinates, integrated
    # in the volume. This branch does not evaluate projected momentum disks.
    radial_nodes, wr = leggauss(40)
    radial_nodes = radius * (1 + radial_nodes) / 2
    curvature_integral = 0.0
    for r, w in zip(radial_nodes, wr * radius / 2):
        points = center + r * n
        contracted_hessian = ((points - source)**2 / width**4 - 1 / width**2) @ shear
        scalar = 2 * gaussian(points) * contracted_hessian
        lapse = (radius**2 - r**2) / (2 * radius)
        curvature_integral += w * r**2 * lapse * np.dot(weights, scalar)
    return dict(center=center.tolist(), radius=radius, mode_slope_over_eta=flux_slope,
                minus_half_lapse_curvature=-curvature_integral / 2,
                difference=flux_slope + curvature_integral / 2)


def run():
    speed = np.array([[1.35, 0.16, 0.08], [0.10, 0.83, 0.12], [0.21, -0.14, 1.08]])
    base = np.eye(3)
    continuum_ratio = np.linalg.norm(speed[2]) / abs(np.linalg.det(speed))
    planes = []
    for a in (0.0, 0.3, 0.12, 0.04):
        for side in (56, 224, 896):
            flat, strained = finite_plane(base, side, a), finite_plane(speed, side, a)
            planes.append(dict(a=a, side=side, flat=flat, strained=strained, ratio=strained / flat))
    # Exact type code, independently counted at finite M with Stirling convergence.
    from math import lgamma
    nu = np.array([0.75, 0.25])
    types = []
    for modes in (20, 200, 2000, 20000):
        dimension_log = lgamma(modes + 1) - sum(lgamma(x + 1) for x in modes * nu)
        types.append(dict(modes=modes, nats_per_mode=dimension_log / modes))
    source = np.array([0.20, -0.22, 0.34])
    shear = np.array([1.0, -0.65, -0.35])
    regions = [ball(np.array(c), r, source, 0.51, shear) for c, r in
               [([0., 0., 0.], 1.10), ([0.61, -0.12, 0.], 1.24), ([-0.54, 0.13, 0.22], 0.91)]]
    if max(abs(x["difference"]) for x in regions) > 2e-7:
        raise ValueError("Boundary modes and integrated scalar curvature disagree.")
    if abs(planes[-1]["ratio"] - continuum_ratio) > 0.003:
        raise ValueError("Finite lattice modes disagree with the flat calibration.")
    return dict(plane_speed=speed.tolist(), continuum_ratio=continuum_ratio, plane_counts=planes,
                source=source.tolist(), width=0.51, shear=shear.tolist(), curved_balls=regions,
                type_entropy=-float(nu @ np.log(nu)), type_counts=types)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="Replace the local results JSON.")
    args = parser.parse_args()
    data = run()
    if args.write:
        Path(__file__).with_name("results.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(data, indent=2))
