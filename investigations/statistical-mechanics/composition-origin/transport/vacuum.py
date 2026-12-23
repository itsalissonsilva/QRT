"""Two disjoint slabs in the actual ground state of an anisotropic scalar lattice."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import cholesky, eigvalsh
from numpy.polynomial.legendre import leggauss
from threadpoolctl import threadpool_limits


def entropy(x, p, differences):
    position = x[differences]
    momentum = p[differences]
    factor = cholesky(position, lower=True, check_finite=False)
    nu = np.sqrt(eigvalsh(factor.T @ momentum @ factor, check_finite=False))
    occupation = np.maximum(nu - 0.5, 0)
    active = occupation > 1e-14
    return np.log1p(occupation).sum() + occupation[active] @ np.log1p(1 / occupation[active])


def density(a, speeds, order, material_window=False):
    vx, vy, vz = speeds
    window_speed = 1 if material_window else vz
    width = int(round(window_speed / a))
    gap = int(round(window_speed / a))
    if not np.isclose(width * a, window_speed):
        raise ValueError("Both proper windows require an integer number of sites.")
    first = np.arange(width)
    both = np.r_[first, first + width + gap]
    def differences(sites):
        return sites[:, None] - sites
    indices = [differences(first), differences(both)]
    count_z = int(np.ceil(72 * vz / a))
    zterm = (2 * vz / a * np.sin(np.pi * np.fft.rfftfreq(count_z)))**2
    roots, weights = leggauss(order)
    k = (roots + 1) * np.pi / (2 * a)
    # Symmetry extends the kx,ky first quadrant to the entire Brillouin zone.
    weights = weights / (2 * a)
    lattice_k = 2 * np.sin(a * k / 2) / a
    answer = 0.0
    for px, wx in zip(lattice_k, weights):
        for py, wy in zip(lattice_k, weights):
            omega = np.sqrt(0.55**2 + (vx * px)**2 + (vy * py)**2 + zterm)
            x = np.fft.irfft(0.5 / omega, n=count_z)
            p = np.fft.irfft(0.5 * omega, n=count_z)
            answer += wx * wy * (entropy(x, p, indices[0]) - 0.5 * entropy(x, p, indices[1]))
    return float(answer)


def run():
    settings = [(1., 1., 1.), (1., 1., 1.5), (1.4, 0.85, 1.5)]
    rows = []
    with threadpool_limits(limits=1):
        for a, order in [(0.5, 20), (0.25, 24), (0.125, 28), (0.0625, 34)]:
            calibration = density(a, settings[0], order)
            for speed in settings:
                observed = calibration if speed == settings[0] else density(a, speed, order)
                rows.append(dict(a=a, order=order, speed=speed, flat=calibration,
                                 half_mi_per_material_area=observed, ratio=observed / calibration,
                                 area_ratio=1 / (speed[0] * speed[1])))
        finite_check = density(0.125, settings[2], 36)
        material = density(0.125, settings[2], 28, material_window=True)
    if abs(rows[-1]["ratio"] - rows[-1]["area_ratio"]) > 0.01:
        raise ValueError("Proper-area scaling check failed.")
    return dict(mass=0.55, proper_gap=1., proper_width=1., rows=rows, finer_quadrature_at_a_0125=finite_check,
                material_windows_at_a_0125=material)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    data = run()
    if args.write:
        Path(__file__).with_name("vacuum.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(data, indent=2))
