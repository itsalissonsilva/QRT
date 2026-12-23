"""Planar split-vacuum coefficient at a fixed proper collar width, per real scalar."""

import json
import os
from pathlib import Path

for thread_variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[thread_variable] = "1"

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import cholesky, eigvalsh, toeplitz
from scipy.special import ellipk, kv, kve, xlogy


def half_entropy(lattice_mass):
    k = (2 / (np.hypot(lattice_mass, 2) + lattice_mass)) ** 2
    spacing = np.pi * ellipk(1 - k * k) / ellipk(k * k)
    levels = np.arange(1, 2 + 55 / spacing, 2) * spacing
    return np.sum(levels / np.expm1(levels) - np.log1p(-np.exp(-levels)))


def interval_entropy(t, cells):
    # t = physical one-dimensional mass times the interval width.
    lattice_mass = t / cells
    fft_length = 1 << int(np.ceil(np.log2(max(8 * cells, 32 / lattice_mass))))
    angles = np.arange(fft_length // 2 + 1) * np.pi / fft_length
    frequency = np.hypot(lattice_mass, 2 * np.sin(angles))
    x = toeplitz(np.fft.irfft(0.5 / frequency)[:cells])
    p = toeplitz(np.fft.irfft(0.5 * frequency)[:cells])
    lower = cholesky(x, lower=True, check_finite=False)
    occupations = np.maximum(np.sqrt(eigvalsh(lower.T @ p @ lower)) - 0.5, 0)
    return np.sum((1 + occupations) * np.log1p(occupations) - xlogy(occupations, occupations))


def scalar_information(t, cells):
    return 2 * half_entropy(t / cells) - interval_entropy(t, cells)


def bessel_tail(t):
    # I_1D(t) = K_0(2t)/8 + ... , giving eta integrated from t upwards.
    return t * kv(1, 2 * t) / (64 * np.pi)


def light_density(cells, order, split):
    edges = [1., 2., 4., 6., split]
    nodes, weights = leggauss(order)
    result = 0.0
    for a, b in zip(edges, edges[1:]):
        quadrature_t = (a + b) / 2 + nodes * (b - a) / 2
        integrand = [t * scalar_information(t, cells) for t in quadrature_t]
        result += (b - a) * np.dot(weights, integrand) / (8 * np.pi)
    return float(result + bessel_tail(split))


def main():
    densities = []
    for cells, order, split in [(16, 8, 8), (32, 8, 8), (64, 8, 8), (128, 8, 8), (256, 8, 8), (128, 12, 8), (128, 8, 7)]:
        row = {"cells": cells, "quadrature_order": order, "bessel_join": split}
        row["light_density"] = light_density(cells, order, split)
        densities.append(row)
        print(row, flush=True)
    extrap = [(4 * fine['light_density'] - coarse['light_density']) / 3
              for coarse, fine in zip(densities[:4], densities[1:5])]
    checks = []
    for t in (1., 4., 6., 7., 8.):
        intensity = scalar_information(t, 128)
        checks.append({"t": t, "direct_information_128_cells": intensity,
                       "leading_continuum_tail": float(kv(0, 2 * t) / 8)})
    output = {"units": "hbar=c=epsilon=1; natural logarithms; eta=I/(2 proper area)",
              "light_species_convergence": densities, "light_a_squared_extrapolations": extrap,
              "check_longitudinal_information": checks,
              "continuum_asymptotic_eta_mass_24": float(bessel_tail(24)),
              "log10_continuum_asymptotic_eta_mass_512":
                  float((np.log(512 * kve(1, 1024) / (64 * np.pi)) - 1024) / np.log(10)),
              "eta_vacuum_leading": extrap[-1] + bessel_tail(24)}
    destination = Path(__file__).with_name("vacuum_collar.json")
    destination.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
