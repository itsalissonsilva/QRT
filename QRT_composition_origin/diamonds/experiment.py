"""Static local energy source, interval covariance, endpoint return and energy readouts.

The default output is JSON on stdout. --write updates the accompanying raw measurements.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits


def setup(size, center, width):
    x = np.arange(size)
    profile = np.exp((np.cos(2 * np.pi * (x / size - center)) - 1) / width**2)
    k = (2 * np.pi / size) * (x + 0.5)
    energy = -np.cos(k)
    occupied = (energy < 0).astype(float)
    phase = np.exp(1j * np.pi * x / size)
    return profile, energy, occupied, phase


def position_basis(matrix, phase):
    transformed = np.fft.fft(np.fft.ifft(matrix, axis=0), axis=1)
    return (phase[:, None] * transformed * phase.conj()[None, :]).real


def susceptibilities(profile, energy, occupied, phase):
    size = len(profile)
    ix = np.arange(size)
    vhat = np.fft.fft(profile) / size
    source = 0.5 * (energy[:, None] + energy[None, :]) * vhat[ix[:, None] - ix[None, :]]
    different = occupied[:, None] != occupied[None, :]
    quotient = np.zeros((size, size))
    np.divide(occupied[:, None] - occupied[None, :], energy[:, None] - energy[None, :],
              where=different, out=quotient)
    reference = position_basis(np.diag(occupied), phase)
    slope = position_basis(quotient * source, phase)
    return reference, slope


def continuum_endpoint_slope(a, b, center, width):
    # The coordinates here are fractions of the period.
    def v(x):
        return np.exp((np.cos(2 * np.pi * (x - center)) - 1) / width**2)
    v_mean = quad(v, 0, 1, epsabs=1e-13)[0]
    q_b_minus_a = (b - a) * v_mean - quad(v, a, b, epsabs=1e-13)[0]
    log_jacobi = (np.pi / np.tan(np.pi * (b - a)) * q_b_minus_a
                  - v_mean + 0.5 * (v(a) + v(b)))
    return log_jacobi / 3


def point(size, requested_interval):
    l, r = (round(size * fraction) for fraction in requested_interval)
    if (r - l) % 2 == 0:
        r += 1
    return l, r


def collect(size, source_center=0.46, width=0.44):
    profile, energy, occupied, phase = setup(size, source_center, width)
    ref, slope = susceptibilities(profile, energy, occupied, phase)
    regions = []
    for limits in [(0.12, 0.49), (0.35, 0.68), (0.22, 0.75), (0.55, 0.85)]:
        l, r = point(size, limits)
        a, b = l - 0.5, r - 0.5
        eigenvalues, v = eigh(ref[l:r, l:r])
        mode_slopes = np.diag(v.T @ slope[l:r, l:r] @ v)

        def modular_at_cutoff(cutoff):
            p = np.clip(eigenvalues, cutoff, 1 - cutoff)
            return np.dot(np.log1p(-p) - np.log(p), mode_slopes)

        log_p_slope = np.mean([2 * slope[l - shift, r - shift] / ref[l - shift, r - shift]
                               for shift in (0, 1)])
        bonds = np.arange(l, r - 1)
        midpoints = bonds + 0.5
        lapse = size / np.pi * (np.sin(np.pi * (midpoints - a) / size)
                                * np.sin(np.pi * (b - midpoints) / size)
                                / np.sin(np.pi * (b - a) / size))
        de = -slope[bonds, bonds + 1]
        regions.append(dict(
            cut_endpoints=[a, b], sites=[l, r - 1],
            reference_endpoint_return=float((2 * ref[l, r])**2),
            modular_slope=float(modular_at_cutoff(1e-13)),
            log_return_slope=float(log_p_slope),
            minus_log_return_over_six=float(-log_p_slope / 6),
            weighted_physical_energy=float(2 * np.pi * np.dot(lapse, de)),
            analytic_cft_slope=float(continuum_endpoint_slope(a / size, b / size,
                                                               source_center, width)),
            log_eigenvalue_floor_change=float(modular_at_cutoff(1e-10) - modular_at_cutoff(1e-13))))
    return dict(size=size, source_center_fraction=source_center, width_radians=width,
                scaled_energy_profile=(size**2 * -np.diag(slope, 1))[::max(1, size // 32)].tolist(),
                intervals=regions)


def finite_difference(size=96, step=0.0003):
    profile, energy, occupied, phase = setup(size, 0.46, 0.44)
    h = np.diag(np.full(size - 1, -0.5), 1)
    h += h.T.copy()
    h[0, -1] = h[-1, 0] = 0.5
    source = 0.5 * (profile[:, None] + profile[None, :]) * h

    def projector(s, perturbation=source):
        levels, modes = eigh(h + s * perturbation)
        full = modes[:, levels < 0]
        return full @ full.T

    ref, derivative = susceptibilities(profile, energy, occupied, phase)
    direct = (projector(step) - projector(-step)) / (2 * step)
    reciprocal = []
    for limits in [(0.12, 0.49), (0.35, 0.68)]:
        l, r = point(size, limits)
        endpoint_hop = np.zeros_like(h)
        endpoint_hop[l, r] = endpoint_hop[r, l] = 1
        reverse = (projector(step, endpoint_hop) - projector(-step, endpoint_hop)) / (2 * step)
        reciprocal.append(dict(endpoints=[l, r], forward=float(2 * derivative[l, r]),
                               reverse=float(np.sum(source * reverse))))
    return dict(size=size, step=step, reference_max_error=float(np.max(np.abs(ref - projector(0)))),
                reciprocal=reciprocal,
                response_max_error=float(np.max(np.abs(derivative - direct))))


def run():
    return dict(model="half-filled antiperiodic hopping chain; h=-cos(k), v_F=1, c=1, hbar=1",
                source="h(s)=h+s{diag(v),h}/2; v=exp[(cos(2pi(x/N-0.46))-1)/0.44^2]",
                regulator="central geometric mean of adjacent endpoint returns; physical cuts at half sites",
                finite_difference=finite_difference(), sequence=[collect(n) for n in (96, 192, 384, 768)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    with threadpool_limits(limits=1):
        content = json.dumps(run(), indent=2, allow_nan=False) + "\n"
    if args.write:
        Path(__file__).with_name("results.json").write_text(content, encoding="utf-8")
    else:
        print(content, end="")
