"""Rod-defined, fixed-proper-radius balls of a synchronous massless BCC sector."""

from itertools import product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh
from scipy.special import xlogy
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "QRT_state_dependent_geometry" / "code"))
from bcc_states import thermal_and_vacuum
from vacuum import BONDS, RW, restricted_hamiltonian
from local_tomography import rod_gram


RADIUS = 1.03
J_VALUES = (0.75, 1.0, 1.25)
CUTOFFS = (1e-10, 1e-12, 1e-14)


def measured_gram(j):
    # Spin-averaged one-bond probability / dt², in dimensionless H units.
    probs = np.sum(np.abs(j * BONDS) ** 2, axis=(1, 2)) / 4
    gains = 8 * np.sqrt(probs / (3 + RW**2))
    return rod_gram(gains)


def stations(spacing, gram):
    lower_eig = np.linalg.eigvalsh(gram)[0]
    reach = int(np.ceil(RADIUS / (spacing * np.sqrt(lower_eig))))
    sites = np.array(
        [
            p
            for p in product(range(-reach, reach + 1), repeat=3)
            if p[0] % 2 == p[1] % 2 == p[2] % 2
        ]
    )
    sq = np.einsum("pi,ij,pj->p", sites, gram, sites) * spacing**2
    return sites[sq < RADIUS**2], sq[sq < RADIUS**2]


def common_probes(sites, spacing):
    # The support is the same physical material coordinates for all three balls.
    x = sites * spacing / RADIUS
    envelope = np.maximum(1 - np.sum(x * x, axis=1) / 0.70**2, 0) ** 3
    columns = np.column_stack([envelope, x * envelope[:, None]])
    # Orthogonal columns by parity on the symmetric BCC domain. This yields
    # identical zero extensions into the common ambient CAR one-particle space.
    normalized = columns / np.linalg.norm(columns, axis=0)
    basis = np.kron(normalized, np.eye(4))
    np.testing.assert_allclose(basis.T @ basis, np.eye(16), rtol=0, atol=2e-14)
    return basis


def contractions(period, spacing, strength):
    gram = measured_gram(strength)
    sites, distance_squared = stations(spacing, gram)
    # Positive J multiplies every massless Bloch matrix. Its normalized symbol
    # and negative-energy projector are independent of this multiplier.
    covariance, _ = thermal_and_vacuum(period, sites, inverse_temp=1.0)
    native = (
        restricted_hamiltonian(
            sites, period, period, 0.0, hopping=lambda x, p, a: strength
        )
        / spacing
    )
    values, vectors = eigh(covariance, driver="evd", check_finite=False)
    weights = np.repeat((RADIUS**2 - distance_squared) / (2 * RADIUS), 4)
    basis = common_probes(sites, spacing)
    local = np.pi * (weights[:, None] + weights[None, :]) * native
    predicted = basis.conj().T @ local @ basis
    coeff = vectors.conj().T @ basis
    comparisons = []
    matrices = {}
    for cutoff in CUTOFFS:
        occ = np.clip(values, cutoff, 1 - cutoff)
        ek = np.log1p(-occ) - np.log(occ)
        matrix = coeff.conj().T @ (ek[:, None] * coeff)
        err = np.linalg.norm(matrix - predicted) / np.linalg.norm(matrix)
        clipped = (values <= cutoff) | (values >= 1 - cutoff)
        comparisons.append(
            dict(
                cutoff=cutoff,
                clipped=int(clipped.sum()),
                clipped_probe_weight=float(np.linalg.norm(coeff[clipped]) ** 2 / 16),
                projected_relative_error=float(err),
            )
        )
        matrices[cutoff] = matrix
    occ = np.clip(values, 0, 1)
    entropy = -np.sum(xlogy(occ, occ) + xlogy(1 - occ, 1 - occ))
    return (
        dict(
            J=strength,
            scale_factor=1 / strength,
            sites=len(sites),
            dimension=len(values),
            comoving_radius=RADIUS * strength,
            entropy=float(entropy),
            cutoffs=comparisons,
            smallest_occupation=float(values[0]),
            rod_gram=gram.tolist(),
            measured_norm=float(np.linalg.norm(matrices[1e-12])),
            predicted_norm=float(np.linalg.norm(predicted)),
        ),
        matrices,
        predicted,
    )


def resolution(grid, box_multiplier=1):
    spacing = 8 / grid
    raw = [contractions(grid * box_multiplier, spacing, j) for j in J_VALUES]
    base = raw[1]
    pairs = []
    for first, last in ((0, 1), (1, 2), (0, 2)):
        initial, final = raw[first], raw[last]
        pred = final[2] - initial[2]
        dk = final[1][1e-12] - initial[1][1e-12]
        cutoff_errors = []
        for cut in CUTOFFS:
            measured = final[1][cut] - initial[1][cut]
            cutoff_errors.append(
                float(np.linalg.norm(measured - pred) / np.linalg.norm(measured))
            )
        pairs.append(
            dict(
                J_from=J_VALUES[first],
                J_to=J_VALUES[last],
                norm_delta_k=float(np.linalg.norm(dk)),
                norm_delta_prediction=float(np.linalg.norm(pred)),
                cosine=float(
                    np.vdot(dk, pred).real / (np.linalg.norm(dk) * np.linalg.norm(pred))
                ),
                relative_error_by_cutoff=cutoff_errors,
            )
        )
    # Keep a fixed comoving mask and compare both independently defined weights
    # and physical local Hamiltonians when J changes. The covariance and mask
    # then coincide entrywise even before any continuum approximation.
    fixed_sites, _ = stations(spacing, measured_gram(1.0))
    x2 = spacing**2 * np.sum(fixed_sites * fixed_sites, axis=1)
    h_unit = (
        restricted_hamiltonian(
            fixed_sites,
            grid * box_multiplier,
            grid * box_multiplier,
            0.0,
            hopping=lambda x, p, a: 1.0,
        )
        / spacing
    )
    control = []
    for j in J_VALUES:
        R = RADIUS / j
        w = np.repeat((R**2 - x2 / j**2) / (2 * R), 4)
        control.append(np.pi * (w[:, None] + w[None, :]) * (j * h_unit))
    control_error = max(float(np.max(abs(k - control[1]))) for k in control)
    assert control_error < 1e-13 and all(np.isfinite(r[0]["entropy"]) for r in raw)
    return dict(
        grid=grid,
        period=grid * box_multiplier,
        coordinate_box=8 * box_multiplier,
        coordinate_spacing=spacing,
        fixed_proper_radius=RADIUS,
        probe_comoving_support_radius=0.70 * RADIUS,
        rows=[r[0] for r in raw],
        pairs=pairs,
        fixed_comoving_native_weighted_max_difference=control_error,
        fixed_comoving_reference_entropy=base[0]["entropy"],
    )


def main():
    with threadpool_limits(limits=1):
        cases = []
        for grid, multiplier in ((24, 1), (32, 1), (40, 1), (48, 1), (32, 2)):
            run = resolution(grid, multiplier)
            cases.append(run)
            print(
                grid,
                multiplier,
                [
                    (r["sites"], round(r["cutoffs"][1]["projected_relative_error"], 4))
                    for r in run["rows"]
                ],
                run["pairs"][2],
                flush=True,
            )
    path = ROOT / "results" / "modular_ball.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(cases, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
