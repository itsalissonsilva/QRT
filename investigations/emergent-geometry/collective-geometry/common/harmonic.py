"""Curvature from four postselected BCC gains in a boundary-selected occupied state."""
import json
from itertools import product
from pathlib import Path

import numpy as np
from numpy.polynomial.hermite import hermgauss


DIRS = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
STRAIN = np.pi / 4
GAMMA, MASS, SPRING = 0.5, 1.0, 0.25


def finite_variance(side):
    # Full cubic Fourier array covers the primitive BZ four times equally.
    c = np.cos(2 * np.pi * np.arange(side) / side)
    yz = np.outer(c, c)
    return sum(np.sqrt(np.maximum(0, 1 - x * yz)).sum() for x in c) / (
        side**3 * np.sqrt(8 * SPRING * MASS))


def harmonic_q(point, b):
    x, y = np.asarray(point)[..., :2].T
    return STRAIN * x + b * x * y


def mean_drops(point, b, star):
    x, y, _ = point
    gradient = np.array([STRAIN + b * y, b * x, 0])
    delta = DIRS @ gradient
    if star:
        delta += b * DIRS[:, 0] * DIRS[:, 1]
        np.testing.assert_allclose(delta, harmonic_q(point + DIRS, b) - harmonic_q(point, b),
                                   rtol=1e-12, atol=1e-12)
    return delta


def probability(drops, variance):
    return (1 + np.exp(-2 * GAMMA**2 * variance) * np.cos(2 * GAMMA * drops)) / 2


def gain(drops, variance):
    return np.sqrt(probability(drops, variance) / probability(0, variance))


def gram(point, b, variance, star):
    j = gain(mean_drops(point, b, star), variance)
    r = 1 / j
    meter = np.diag(r) - np.outer(r, r) / r.sum()
    return DIRS.T @ meter @ meter @ DIRS / 4


def curvature(metric, step):
    """Levi-Civita scalar at the origin, fourth-order axial and mixed differences."""
    basis = np.eye(3) * step
    zero = np.zeros(3)
    g = metric(zero)
    inv = np.linalg.inv(g)
    offsets = (-2, -1, 1, 2)
    weights = np.array([1, -8, 8, -1]) / (12 * step)
    first = np.empty((3, 3, 3))
    second = np.empty((3, 3, 3, 3))
    for i in range(3):
        first[i] = sum(w * metric(k * basis[i]) for w, k in zip(weights, offsets))
        second[i, i] = (-metric(-2*basis[i]) + 16*metric(-basis[i]) - 30*g
                        + 16*metric(basis[i]) - metric(2*basis[i])) / (12 * step**2)
        for j in range(i):
            second[i, j] = second[j, i] = sum(
                wi * wj * metric(ki * basis[i] + kj * basis[j])
                for wi, ki in zip(weights, offsets) for wj, kj in zip(weights, offsets))
    def lower(first_derivative):
        return np.array([[[(first_derivative[j, i, k] + first_derivative[k, i, j]
                            - first_derivative[i, j, k]) / 2
                           for k in range(3)] for j in range(3)] for i in range(3)])
    connection = np.einsum("il,ljk->ijk", inv, lower(first))
    d_connection = []
    for i in range(3):
        d_connection.append(np.einsum("il,ljk->ijk", -inv @ first[i], connection)
                            + np.einsum("il,ljk->ijk", inv, lower(second[i])))
    ricci = np.zeros((3, 3))
    for j, n in product(range(3), repeat=2):
        ricci[j, n] = sum(d_connection[k][k, j, n] - d_connection[n][k, j, k]
                          for k in range(3))
        ricci[j, n] += sum(connection[k, k, m] * connection[m, j, n]
                           - connection[k, n, m] * connection[m, j, k]
                           for k, m in product(range(3), repeat=2))
    np.testing.assert_allclose(ricci, ricci.T, atol=1e-12)
    return float(np.sum(inv * ricci))


def analytic_coefficient(variance):
    visibility = np.exp(-2 * GAMMA**2 * variance)
    z = 2 * GAMMA * STRAIN
    # 4 J J'', where primes refer to the material link displacement.
    return -(2 * GAMMA)**2 * (2 * visibility * np.cos(z) / (1 + visibility)
        + visibility**2 * np.sin(z)**2 / ((1 + visibility) * (1 + visibility * np.cos(z))))


def main():
    variances = {n: finite_variance(n) for n in (32, 64, 128)}
    variance = variances[128]
    coefficient = analytic_coefficient(variance)
    rows = []
    for b in (0., .1, .05, .025, .0125):
        row = dict(b=b, midpoint_exact=coefficient * b**2)
        for name, star in (("outgoing", True), ("midpoint", False)):
            def metric(point):
                return gram(point, b, variance, star)
            row[name] = {step: curvature(metric, step) for step in (4, 2, .25)}
        if b:
            assert abs(row["midpoint"][.25] / row["midpoint_exact"] - 1) < 1e-5
            assert row["outgoing"][2] < 0
        else:
            assert abs(row["outgoing"][2]) < 1e-13
        rows.append(row)

    # Two material ray directions in the same occupied state, with the fixed rest time.
    point = np.array([4., 2., 0.])
    b = .05
    deltas = mean_drops(point, b, True)
    p = probability(deltas, variance)
    nodes, weights = hermgauss(64)
    p2 = np.cos(GAMMA * (deltas[:, None] + np.sqrt(2 * variance) * nodes))**2 @ weights / np.sqrt(np.pi)
    np.testing.assert_allclose(p2, p, atol=1e-14, rtol=0)
    metric = gram(point, b, variance, True)
    speeds = []
    for u in ([1., 1., 0.], [1., -1., 0.]):
        n = np.array(u) / np.linalg.norm(u)
        norm2 = float(n @ metric @ n)
        speeds.append(dict(direction=u, exclusive_light_speed=1/np.sqrt(norm2),
                           exclusive_moving_clock=np.sqrt(1-.6**2*norm2),
                           inclusive_and_neutral_light_speed=1., neutral_clock=.8))
    neighbors = np.vstack([DIRS, -DIRS])
    residual = max(abs(np.sum(harmonic_q(x + neighbors, b) - harmonic_q(x, b)))
                   for x in np.array(list(product(range(-8, 9, 2), repeat=3))))
    assert residual < 2e-13
    output = dict(strain=STRAIN, gamma=GAMMA, mass=MASS, spring=SPRING, periodic_bond_variance=variances,
                  native_cartesian_step=1, finite_period=128, midpoint_scalar_over_b_squared=coefficient,
                  scalar_at_origin=rows, sampled_bulk_laplacian_max=residual,
                  point_probe=dict(point=point.tolist(), b=b, directions=DIRS.tolist(), mean_differences=deltas.tolist(),
                                  retained_probabilities=p.tolist(), gaussian_quadrature=p2.tolist(),
                                  relative_retained_gains=gain(deltas, variance).tolist(), exclusive_gram=metric.tolist(),
                                  inclusive_gram=np.eye(3).tolist(), null_and_clock_predictions=speeds))
    Path(__file__).with_name("harmonic.json").write_text(json.dumps(output, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
