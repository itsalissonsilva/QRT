"""Mean-energy constrained conditional completion in a thermal hopping chain."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.special import expit, entr
from threadpoolctl import threadpool_limits

from experiment import point, position_basis, setup


def test(size):
    beta = size / 12
    profile, energies, _, phase = setup(size, 0.46, 0.22)
    k = np.arange(size)
    filling = expit(-beta * energies)
    diff = energies[:, None] - energies[None, :]
    separated = np.abs(diff) > 1e-11
    quotient = np.broadcast_to((-beta * filling * (1 - filling))[:, None], diff.shape).copy()
    np.divide(filling[:, None] - filling[None, :], diff, where=separated, out=quotient)
    source = ((energies[:, None] + energies[None, :]) / 2
              * (np.fft.fft(profile) / size)[k[:, None] - k[None, :]])
    derivative = source * quotient
    beta_slope = -beta * np.mean(profile)
    derivative[k, k] += -beta_slope * energies * filling * (1 - filling)
    d = position_basis(derivative, phase)
    c0 = position_basis(np.diag(filling), phase)
    intervals = []
    for fractions in [(0.37, 0.49), (0.44, 0.56), (0.405, 0.535)]:
        l, r = point(size, fractions)
        a, b = l - 0.5, r - 0.5
        p, v = eigh(c0[l:r, l:r])
        p = p.clip(1e-13, 1 - 1e-13)
        modular = np.dot(np.log1p(-p) - np.log(p), np.diag(v.T @ d[l:r, l:r] @ v))
        log_volume = np.mean([2 * d[l - shift, r - shift] / c0[l - shift, r - shift]
                              for shift in (0, 1)])
        j = np.arange(l, r - 1)
        x = j + 0.5
        lapse = (beta / np.pi * np.sinh(np.pi * (x - a) / beta)
                 * np.sinh(np.pi * (b - x) / beta) / np.sinh(np.pi * (b - a) / beta))
        weighted = -2 * np.pi * np.dot(lapse, d[j, j + 1])
        intervals.append(dict(endpoints=[a, b], modular=float(modular),
                              conditional_completion=float(-modular),
                              volume_over_six=float(log_volume / 6), stress_lapse=float(weighted)))
    return dict(size=size, beta=beta, beta_slope=beta_slope,
                energy_derivative=float(np.dot(energies, derivative.diagonal().real)), intervals=intervals)


def constrained_lift(size=96):
    beta = size / 12
    profile, _, _, _ = setup(size, 0.46, 0.22)
    h = np.diag(np.full(size - 1, -0.5), 1)
    h += h.T.copy()
    h[0, -1] = h[-1, 0] = 0.5
    source = h * (profile[:, None] + profile[None, :]) / 2
    ref = eigh(h, eigvals_only=True)
    filling0 = expit(-beta * ref)
    energy = np.dot(filling0, ref)
    s0 = np.sum(entr(filling0) + entr(1 - filling0))
    trials = []
    for s in (0.001, 0.002, 0.004):
        levels, modes = eigh(h + s * source)
        original_energy = np.sum(modes * (h @ modes), axis=0)
        t = brentq(lambda b: np.dot(original_energy, expit(-b * levels)) - energy,
                   beta / 2, 2 * beta, xtol=1e-13)
        f = expit(-t * levels)
        gap = s0 - np.sum(entr(f) + entr(1 - f))
        trials.append(dict(amplitude=s, beta=t, mean_energy_error=float(np.dot(original_energy, f) - energy),
                           upper_minus_lower_entropy=float(gap), gap_over_s_squared=float(gap / s**2)))
    return trials


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    with threadpool_limits(limits=1):
        raw = dict(ensemble="Gibbs reference with physical mean energy fixed",
                   data=[test(n) for n in (192, 384, 768)], finite_energy_lifts=constrained_lift())
    content = json.dumps(raw, indent=2, allow_nan=False) + "\n"
    if args.write:
        Path(__file__).with_name("thermal.json").write_text(content, encoding="utf-8")
    else:
        print(content, end="")
