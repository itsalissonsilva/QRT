"""Independent reference entropy calibrations. No source or response data are read."""

from itertools import product
from pathlib import Path
import json

import numpy as np
from scipy.linalg import cholesky, eigvalsh
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

PACKAGE = Path(__file__).resolve().parents[1]


def covariances(length, inertia=1., onsite=1., spring=.25):
    """Periodic ground-state kernels for H = P²/(2M) + K X²/2 + κ Σ(dX)²/2."""
    lap = 4*np.sin(np.pi*np.arange(length)/length)**2
    stiffness = onsite + spring*(lap[:, None, None]+lap[None, :, None]+lap[None, None, :])
    omega = np.sqrt(stiffness/inertia)
    return np.fft.ifftn(.5/(inertia*omega)).real, np.fft.ifftn(.5*inertia*omega).real


def oscillator_entropy(q, p):
    """Entropy from symplectic eigenvalues of a block-diagonal (Q,P) covariance."""
    chol = cholesky(q, lower=True, check_finite=False)
    eigen = eigvalsh(chol.T @ p @ chol, check_finite=False)
    occupations = np.sqrt(eigen)-.5
    if occupations.min() < -1e-10:
        raise ValueError("Restricted covariance violates the uncertainty bound")
    occupations = np.maximum(occupations, 0.)
    return float(np.sum((occupations+1)*np.log1p(occupations)-xlogy(occupations, occupations)))


def region_sites(sides):
    return np.indices(sides).reshape(3, -1).T


def dense_entropy(kernels, sites):
    difference = sites[:, None, :]-sites[None, :, :]
    index = tuple(difference.transpose(2, 0, 1))
    return oscillator_entropy(*(kernel[index] for kernel in kernels))


def count_cut_bonds(sites, length):
    inside = np.zeros((length,)*3, dtype=bool)
    inside[tuple(sites.T)] = True
    return int(sum(np.count_nonzero(inside != np.roll(inside, 1, axis=axis)) for axis in range(3)))


def even_box_entropy(kernels, sides):
    """Split each covariance into exact sectors of the three box reflections."""
    extent = np.asarray(sides)
    if np.any(extent % 2):
        raise ValueError("Parity implementation requires even side lengths")
    reps = region_sites(extent//2)
    reflections = list(product((0, 1), repeat=3))
    blocks = []
    for flip in reflections:
        reflected = np.where(flip, extent-1-reps, reps)
        diff = reps[:, None, :]-reflected[None, :, :]
        index = tuple(diff.transpose(2, 0, 1))
        blocks.append([kernel[index] for kernel in kernels])
    total = 0.
    for parity in reflections:
        q, p = np.zeros_like(blocks[0])
        for flip, (q_block, p_block) in zip(reflections, blocks):
            character = (-1)**sum(i*j for i, j in zip(parity, flip))
            q += character*q_block
            p += character*p_block
        total += oscillator_entropy(q, p)
    return total


def region_record(sites, kernels, spacing=1., sides=None):
    length = len(kernels[0])
    cuts = count_cut_bonds(sites, length)
    area = spacing**2*cuts
    s_osc = even_box_entropy(kernels, sides) if sides is not None else dense_entropy(kernels, sites)
    s_bell = float(cuts*np.log(2.))
    total = s_osc+s_bell
    return {"sites": len(sites), "cut_bonds": cuts, "area": area, "oscillator_entropy": s_osc,
            "bell_entropy": s_bell, "total_entropy": total, "eta_cut": total/area,
            "eta_oscillator_only": s_osc/area, "candidate_G_cut": area/(4*total)}


def compute():
    kernels = covariances(24)
    boxes = {}
    for sides in ((2, 2, 2), (4, 4, 4), (6, 6, 6), (2, 4, 8), (2, 8, 4)):
        boxes["x".join(map(str, sides))] = region_record(region_sites(sides), kernels, sides=sides)
    centered = region_sites((7, 7, 7))-3
    ball = centered[np.sum(centered**2, axis=1) <= 9]+4
    boxes["digitized_radius3"] = region_record(ball, kernels)
    reference = boxes["4x4x4"]
    cube = region_sites((4, 4, 4))
    dense_check = dense_entropy(kernels, cube)
    assert abs(dense_check-reference["oscillator_entropy"]) < 1e-10
    assert reference["cut_bonds"] == 96

    # Check pure-state complement equality by diagonalizing the two subsystems separately.
    small = covariances(4)
    sites = region_sites((4, 4, 4))
    mask = np.all(sites < 2, axis=1)
    complement_error = abs(dense_entropy(small, sites[mask])-dense_entropy(small, sites[~mask]))
    assert complement_error < 1e-10

    # A change of M at fixed K and κ is a product of on-site canonical squeezes.
    inertia_s = dense_entropy(covariances(24, inertia=4.), cube)
    assert abs(inertia_s-dense_check) < 1e-10
    no_springs = dense_entropy(covariances(24, spring=0.), cube)
    assert no_springs < 1e-10

    refinements = []
    for length, spacing, side in ((24, 1., 4), (48, .5, 8), (96, .25, 16)):
        c = covariances(length, inertia=spacing**3, onsite=spacing**3, spring=.25*spacing)
        region = region_record(region_sites((side,)*3), c, spacing, (side,)*3)
        refinements.append({"L": length, "spacing": spacing, "side_sites": side,
                            "variance_X": float(c[0][0, 0, 0]), **region})

    # Uniform coherent displacement is a calibration intervention. It does not use any principal source.
    nu = .25
    variance = float(kernels[0][0, 0, 0])
    def operational_area(displacement):
        expectation = np.exp(-.5*variance)*np.sin(displacement)
        return float(reference["area"]/(1+nu*expectation)**2)
    step = 1e-5
    analytic = -2*reference["area"]*nu*np.exp(-.5*variance)
    numerical = (operational_area(step)-operational_area(-step))/(2*step)
    assert abs(numerical-analytic) < 1e-7
    return {"units": "hbar=c=a_ref=1, entropy in nats", "reference_L": 24,
            "gap_singlet": 1., "reference_shape": "4x4x4 dual cells",
            "reference_variance_X": variance, "reference": reference, "regions": boxes,
            "regulator_refinement_fixed_physical_side4_box24": refinements,
            "uniform_coherent_displacement": {"nu": nu, "dA_dd": float(analytic),
                "dA_dd_finite_difference": numerical, "dS_dd": 0., "dS_dA": 0.},
            "checks": {"dense_vs_parity_entropy_abs_error": abs(dense_check-reference["oscillator_entropy"]),
                "purity_complement_entropy_abs_error": complement_error,
                "inertia4_entropy_difference": inertia_s-dense_check,
                "zero_spring_oscillator_entropy": no_springs}}


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        output = compute()
    target = PACKAGE / "results" / "entropy.json"
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(output, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    print(json.dumps({"reference": output["reference"], "refinements":
                      output["regulator_refinement_fixed_physical_side4_box24"]}, indent=2))
