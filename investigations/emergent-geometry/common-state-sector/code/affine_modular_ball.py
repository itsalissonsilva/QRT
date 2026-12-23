"""Direct vacuum restriction to a sphere measured by the affine BCC rods."""

from itertools import product
import json

import numpy as np
from scipy.integrate import solve_bvp
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits

from modular_ball import ROOT, RADIUS, CUTOFFS, common_probes, rod_gram
from modular_ball import restricted_hamiltonian, thermal_and_vacuum
from local_tomography import E


B = 0.12 / RADIUS


def rod_distance(target, spacing, b=B):
    """Geodesic in the physical port meter's interpolated finite-spacing Gram."""
    c = b * spacing / 2
    x, y, z = target
    q = np.array([x, (y + z) / np.sqrt(2), (y - z) / np.sqrt(2)])
    if not np.any(q):
        return 0.0

    def rhs(lam, state):
        j = 1 + b * state[0]
        vx, vu, vv = state[3:]
        acc_x = b * (
            vx**2 / j - vu**2 * j**2 / (j + c) ** 3 - vv**2 * j**2 / (j - c) ** 3
        )
        return np.vstack(
            [vx, vu, vv, acc_x, 2 * b * vx * vu / (j + c), 2 * b * vx * vv / (j - c)]
        )

    t = np.linspace(0, 1, 9)
    initial = np.vstack([q[:, None] * t, np.broadcast_to(q[:, None], (3, len(t)))])
    sol = solve_bvp(rhs, lambda l, r: np.r_[l[:3], r[:3] - q], t, initial, tol=2e-8)
    if not sol.success:
        raise RuntimeError(sol.message)
    speeds = sol.sol(t)
    j = 1 + b * speeds[0]
    norm = np.sqrt(np.sum((speeds[3:] / np.array([j, j + c, j - c])) ** 2, axis=0))
    assert np.ptp(norm) < 8e-8
    return float(norm.mean())


def select(spacing):
    b = B
    center = (np.cosh(b * RADIUS) - 1) / b
    radius = np.sinh(b * RADIUS) / b
    reach = int(np.ceil((center + radius + 0.10) * 1 / spacing))
    sites = np.array(
        [
            p
            for p in product(range(-reach, reach + 1), repeat=3)
            if p[0] % 2 == p[1] % 2 == p[2] % 2
        ]
    )
    coords = sites * spacing
    j = 1 + b * coords[:, 0]
    smooth_dist = (
        2 * np.arcsinh(b * np.linalg.norm(coords, axis=1) / (2 * np.sqrt(j))) / b
    )
    smooth_choice = smooth_dist < RADIUS
    actual = smooth_choice.copy()
    # At proper distance <=R, J>=exp(-bR) since the metric's xx entry is
    # J^-2 in both constructions. This conservative shell also encloses the
    # smooth comparison paths and every candidate finite-meter crossing.
    frac = 2 * b * spacing / (2 * np.exp(-b * (RADIUS + 0.1)))
    ambiguous = np.flatnonzero(np.abs(smooth_dist - RADIUS) <= frac * RADIUS)
    closest = 10.0
    for i in ambiguous:
        distance = rod_distance(coords[i], spacing)
        closest = min(closest, abs(distance - RADIUS))
        actual[i] = distance < RADIUS
    gram_err = 0.0
    rotate = np.array(
        [
            [1.0, 0, 0],
            [0, 1 / np.sqrt(2), 1 / np.sqrt(2)],
            [0, 1 / np.sqrt(2), -1 / np.sqrt(2)],
        ]
    )
    for xx in np.unique(coords[actual, 0]):
        jj = 1 + b * xx
        predicted = (
            rotate.T
            @ np.diag(
                1 / np.array([jj, jj + b * spacing / 2, jj - b * spacing / 2]) ** 2
            )
            @ rotate
        )
        measured = rod_gram(jj + b * spacing * E[:, 0] / 2)
        gram_err = max(gram_err, float(np.max(abs(measured - predicted))))
    assert gram_err < 2e-14
    return (
        sites[actual],
        sites[smooth_choice],
        dict(
            ambiguous_shell_sites=len(ambiguous),
            finite_meter_mask_difference=int(sum(smooth_choice != actual)),
            analytic_gram_max_error=gram_err,
            nearest_integrated_shell_margin=closest if len(ambiguous) else None,
            euclidean_center_x=float(center),
            euclidean_radius=float(radius),
        ),
    )


def measure(sites, period, spacing, b):
    cov, _ = thermal_and_vacuum(period, sites, inverse_temp=1.0)
    eig, V = eigh(cov, driver="evd", check_finite=False)
    coords = sites * spacing
    if b:
        center = (np.cosh(b * RADIUS) - 1) / b
        rho = np.sinh(b * RADIUS) / b
    else:
        center, rho = 0.0, RADIUS
    j = 1 + b * coords[:, 0]
    r = coords - np.array([center, 0, 0])
    w = np.repeat((rho**2 - (r * r).sum(axis=1)) / (2 * rho * j), 4)
    ham = (
        restricted_hamiltonian(
            sites, period, period, 0.0, hopping=lambda x, p, a: 1 + b * spacing * x
        )
        / spacing
    )
    Q = common_probes(sites, spacing)
    pred = Q.T @ (np.pi * (w[:, None] + w[None, :]) * ham) @ Q
    coeff = V.conj().T @ Q
    matrices = []
    clipped = []
    for cut in CUTOFFS:
        n = np.clip(eig, cut, 1 - cut)
        matrices.append(coeff.conj().T @ ((np.log1p(-n) - np.log(n))[:, None] * coeff))
        clipped.append(int(sum((eig <= cut) | (eig >= 1 - cut))))
    return (
        matrices,
        pred,
        dict(
            sites=len(sites),
            clipped=clipped,
            min_occupation=float(eig[0]),
            projected_relative_errors=[
                float(np.linalg.norm(m - pred) / np.linalg.norm(m)) for m in matrices
            ],
        ),
    )


def case(grid):
    spacing = 8 / grid
    actual, smooth, info = select(spacing)
    p = np.arange(-int(np.ceil(RADIUS / spacing)), int(np.ceil(RADIUS / spacing)) + 1)
    flat = np.array(
        [
            z
            for z in product(p, repeat=3)
            if z[0] % 2 == z[1] % 2 == z[2] % 2 and np.linalg.norm(z) * spacing < RADIUS
        ]
    )
    cm, cg, cd = measure(actual, grid, spacing, B)
    fm, fg, fd = measure(flat, grid, spacing, 0.0)
    delta = cm[1] - fm[1]
    pred = cg - fg
    measured_norm = float(np.linalg.norm(delta))
    nonzero = measured_norm > 1e-10
    result = dict(
        period=grid,
        spacing=spacing,
        selection=info,
        flat=fd,
        curved=cd,
        delta_measured_norm=measured_norm,
        delta_predicted_norm=float(np.linalg.norm(pred)),
        delta_relative_error=float(np.linalg.norm(delta - pred) / measured_norm)
        if nonzero
        else None,
        delta_cosine=float(
            np.vdot(delta, pred).real / np.linalg.norm(pred) / measured_norm
        )
        if nonzero
        else None,
    )
    if info["finite_meter_mask_difference"]:
        _, _, result["smooth_mask_curved"] = measure(smooth, grid, spacing, B)
    print(grid, result, flush=True)
    return result


def main():
    with threadpool_limits(limits=1):
        record = dict(
            proper_radius=RADIUS,
            b=B,
            box_size=8.0,
            runs=[case(g) for g in (24, 32, 40, 48)],
        )
    (ROOT / "results").mkdir(exist_ok=True, parents=True)
    (ROOT / "results" / "affine_modular_ball.json").write_text(
        json.dumps(record, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
