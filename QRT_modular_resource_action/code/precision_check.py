"""Recover the untruncated interval modular generator at 48 sites in high precision."""
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from chiral_delivery import prepare_packet, TIMES


def main():
    sites = 48
    mp.mp.dps = 80

    def correlation(i, j):
        distance = int(i-j)
        if distance == 0:
            return mp.mpf("0.5")
        numerator = (0, 1, 0, -1)[distance % 4]
        return numerator/(mp.pi*distance)

    covariance = mp.matrix(sites, sites)
    for i in range(sites):
        for j in range(sites):
            covariance[i, j] = correlation(i, j)
    values, vectors = mp.eigsy(covariance)
    assert all(0 < v < 1 for v in values)
    energies = np.array([float(mp.log((1-v)/v)) for v in values])
    basis = np.array(vectors.tolist(), dtype=float)
    np.testing.assert_allclose(basis.T @ basis, np.eye(sites), atol=1e-14)
    x = np.arange(sites) + 0.5
    z = np.log(x/(sites-x))
    data = []
    for direction, start, width in ((1, 0.40, 0.09), (-1, 0.55, 0.10)):
        amplitude = prepare_packet(x, start*sites, width*sites, direction)
        coefficients = basis.T @ amplitude
        initial_z = float(np.abs(amplitude)**2 @ z)
        rows = []
        for s in TIMES:
            density = np.abs(basis @ (np.exp(-1j*s*energies)*coefficients))**2
            rows.append(dict(s=s, delta_z=float(density @ z)-initial_z,
                             success=float(density[x > sites/2].sum())))
        data.append(rows)
    output = dict(sites=sites, precision_decimal_digits=mp.mp.dps,
                  minimum_occupation=mp.nstr(values[0], 16),
                  maximum_entanglement_energy=float(np.max(energies)), probes=data)
    out = Path(__file__).resolve().parents[1] / "results/precision_check.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(output, indent=2)+"\n", encoding="utf-8")
    print(output["minimum_occupation"], output["maximum_entanglement_energy"],
          [rows[-1] for rows in data])


if __name__ == "__main__":
    main()
