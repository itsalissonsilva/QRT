"""Measure forbidden quadratic coefficients of the archived oscillator modular kernels."""

import json
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
FIRST_SITE = (0, 0, 0)
SECOND_SITE = (-2, 0, 0)


def spatial_masks(sites):
    # The region lies well inside a period of the 24^3 parent lattice.
    distance = np.abs(sites[:, None, :] - sites).sum(axis=2)
    same_site = distance == 0
    nearest = distance <= 1
    forbidden = np.zeros_like(nearest)
    different_fields = np.block([[forbidden, ~forbidden], [~forbidden, forbidden]])
    separated = np.tile(~nearest, (2, 2))
    native = np.block([[nearest, forbidden], [forbidden, same_site]])
    return {
        "separated_sites": separated,
        "all_xp_and_px": different_fields,
        "separated_xp_and_px": separated & different_fields,
        "separated_xx_and_pp": separated & ~different_fields,
        "outside_native_scalar_support": ~native,
    }


def measure(matrix, masks, sites):
    np.testing.assert_allclose(matrix, matrix.T, rtol=0, atol=2e-13)
    norm = np.linalg.norm(matrix)
    weights = {name: float(np.linalg.norm(matrix[mask]) / norm) for name, mask in masks.items()}
    np.testing.assert_allclose(
        weights["separated_sites"] ** 2,
        weights["separated_xp_and_px"] ** 2 + weights["separated_xx_and_pp"] ** 2,
        atol=1e-14,
    )
    lookup = {tuple(site): i for i, site in enumerate(sites)}
    first, second = lookup[FIRST_SITE], lookup[SECOND_SITE]
    n = len(sites)
    witness = matrix[np.ix_([first, first + n], [second, second + n])]
    return {"frobenius_norm": float(norm), "fraction_of_norm": weights,
            "witness_rows_xp_columns_xp": witness.tolist()}


def main():
    results = {}
    with np.load(ROOT / "results" / "pulse_fields.npz") as pulse:
        sites = pulse["sites"]
        masks = spatial_masks(sites)
        for key, time in (("one", 1.0), ("crossing", np.pi / 2)):
            plus = pulse[f"{key}_plus_gibbs"]
            minus = pulse[f"{key}_minus_gibbs"]
            results[key] = {"time": time}
            for name, matrix in (("plus", plus), ("minus", minus), ("plus_minus_difference", plus - minus)):
                results[key][name] = measure(matrix, masks, sites)
    report = {
        "lattice_period": 24, "region_sites": len(sites), "absolute_q": 0.45,
        "quadrature_order": "all X, then all P, in archived dimensionless oscillator units",
        "first_site": FIRST_SITE, "second_site": SECOND_SITE,
        "snapshots": results,
    }
    (ROOT / "results" / "pulse_lapse_test.json").write_text(
        json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
