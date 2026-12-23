"""Modularly transport a dual-rail qubit. Price its successful payload and its delivery separately."""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parents[1]
TIMES = (-0.12, -0.08, -0.04, 0.0, 0.04, 0.08, 0.12)


def prepare_packet(x, center, width, direction):
    amplitude = np.exp(-((x-center)/width)**2/4 + 1j*direction*np.pi*x/2)
    return amplitude/np.linalg.norm(amplitude)


def trial(n, cutoff):
    # Restriction of the infinite, half-filled, nearest-neighbour Fermi sea.
    x = np.arange(n, dtype=float) + 0.5
    delta = x[:, None] - x[None, :]
    covariance = 0.5*np.sinc(delta/2)
    occupations, basis = eigh(covariance)
    clipped = (occupations < cutoff) | (occupations > 1-cutoff)
    safe = np.clip(occupations, cutoff, 1-cutoff)
    energies = np.log1p(-safe) - np.log(safe)
    z = np.log(x/(n-x))
    receiver = x > n/2
    sources = ((1, 0.40, 0.09), (-1, 0.55, 0.10))
    data = []
    for direction, start, width in sources:
        initial = prepare_packet(x, start*n, width*n, direction)
        coefficients = basis.T @ initial
        initial_z = float(np.abs(initial)**2 @ z)
        clipped_weight = float(np.sum(np.abs(coefficients[clipped])**2))
        rows = []
        for s in TIMES:
            transported = basis @ (np.exp(-1j*s*energies)*coefficients)
            prob = np.abs(transported)**2
            assert np.isclose(prob.sum(), 1, rtol=0, atol=2e-12)
            change = float(prob @ z) - initial_z
            success = float(prob[receiver].sum())
            # For a Bell input, the receiver's reduced spectrum is known independently
            # from the three local number/flavour states. Verify it by partial trace.
            amplitudes = np.zeros((3, 4), dtype=complex)
            amplitudes[0, :2] = np.sqrt((1-success)/2)
            amplitudes[1, 2] = amplitudes[2, 3] = np.sqrt(success/2)
            receiver_spectrum = np.linalg.eigvalsh(amplitudes @ amplitudes.T.conj())
            np.testing.assert_allclose(receiver_spectrum, sorted((1-success, success/2, success/2)))
            assert 0 < success < 1
            rows.append(dict(s=s, delta_mean_log_odds=change, predicted=direction*2*np.pi*s,
                             odds_scale=float(np.exp(change)), success=success,
                             attempts_per_Bell=1/success, receiver_rank=int(np.linalg.matrix_rank(amplitudes)),
                             successful_Bell_rank=2))
        data.append(dict(direction=direction, center_fraction=start, width_fraction=width,
                         clipped_packet_weight=clipped_weight, readings=rows))
    p, m = (item["readings"] for item in data)
    zero = TIMES.index(0)
    products = []
    for forward, backward in zip(p, m):
        products.append(dict(s=forward["s"], odds_product_ratio=forward["odds_scale"]*backward["odds_scale"],
                             yield_product_ratio=forward["success"]*backward["success"]/
                             (p[zero]["success"]*m[zero]["success"])))
    return dict(sites=n, occupation_cutoff=cutoff, probes=data, products=products)


def main():
    with threadpool_limits(limits=1):
        runs = [trial(n, 1e-12) for n in (48, 96, 192)]
        cutoff_control = trial(192, 1e-9)
    output = dict(runs=runs, cutoff_control=cutoff_control)
    dest = ROOT / "results/chiral_delivery.json"
    dest.parent.mkdir(exist_ok=True, parents=True)
    dest.write_text(json.dumps(output, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    for run in runs + [cutoff_control]:
        print(run["sites"], run["occupation_cutoff"],
              [(pr["clipped_packet_weight"], pr["readings"][-1]["delta_mean_log_odds"],
                pr["readings"][-1]["success"]) for pr in run["probes"]], run["products"][-1])


if __name__ == "__main__":
    main()
