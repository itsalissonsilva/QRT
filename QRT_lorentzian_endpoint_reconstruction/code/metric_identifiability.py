"""Reconstruct a metric candidate from rods and arrivals and test additional directions."""
import json
from pathlib import Path

import numpy as np


def infer_metric(gram, arrivals):
    """An arrival v supplies g00+2 b.v+v.h.v=0 for w=(1,v)."""
    arrivals = np.asarray(arrivals)
    constraints = np.column_stack((np.ones(len(arrivals)), 2 * arrivals))
    spatial_square = np.einsum("ai,ij,aj->a", arrivals, gram, arrivals)
    coefficients = np.linalg.solve(constraints, -spatial_square)
    matrix = np.empty((len(gram) + 1, len(gram) + 1))
    matrix[0] = coefficients
    matrix[:, 0] = coefficients
    matrix[1:, 1:] = gram
    return matrix


def interval(matrix, velocity):
    vector = np.r_[1., velocity]
    return float(vector @ matrix @ vector)


def band_energy(k):
    # Positive eigenvalue of the two-component matrix sum_i sin(k_i) sigma_i.
    hx, hy, hz = np.sin(k)
    matrix = np.array([[hz, hx - 1j * hy], [hx + 1j * hy, -hz]])
    return np.linalg.eigvalsh(matrix)[1]


def group_velocity(k):
    directions = np.eye(3) * 1e-6
    return np.array([(band_energy(k + step) - band_energy(k - step)) / (2e-6)
                     for step in directions])


def main():
    train = np.array([[1., 0., 0.], [-1., 0., 0.], [0., 1., 0.], [0., 0., 1.]])
    test = np.array([[0., -1., 0.], [0., 0., -1.], [1., 1., 0.],
                     [1., 1., 1.], [-2., 1., 3.]])
    test /= np.linalg.norm(test, axis=1)[:, None]
    gram = np.eye(3)
    band = []
    for momentum in (0.20, 0.10, 0.05):
        training_velocities = [group_velocity(momentum * direction) for direction in train]
        g = infer_metric(gram, training_velocities)
        velocities = np.array([group_velocity(momentum * direction) for direction in test])
        residuals = [interval(g, v) / abs(g[0, 0]) for v in velocities]
        theoretical = (np.cos(momentum / np.sqrt(3)) / np.cos(momentum))**2 - 1
        assert abs(residuals[3] - theoretical) < 1e-8
        band.append(dict(momentum=momentum, metric=g.tolist(), test_velocities=velocities.tolist(),
                         scaled_null_residuals=residuals))

    # The axial relay can advance along one coordinate per tick. Long-distance
    # convex combinations of axial moves have unit 1-norm on the causal boundary.
    octahedron = infer_metric(gram, train)
    octahedral_residuals = [interval(octahedron, n / np.linalg.norm(n, ord=1)) for n in test]
    np.testing.assert_allclose(octahedral_residuals[:4], [0, 0, -0.5, -2/3], atol=1e-14)

    # Change simultaneity t'=t+epsilon*x, re-evaluating the induced rod Gram.
    epsilon = 0.25
    v_right = 1/(1+epsilon)
    v_left = -1/(1-epsilon)
    transformed = infer_metric(np.array([[1-epsilon**2]]), [[v_right], [v_left]])
    np.testing.assert_allclose(transformed, [[-1, epsilon], [epsilon, 1-epsilon**2]])

    # Equal-time covariance and modular generator of the half-filled vacuum
    # are unchanged on scaling each species' positive hopping energy scale.
    k = np.linspace(-np.pi, np.pi, 256, endpoint=False) + np.pi/256
    coefficients = [1., 1.7]
    occupancies = [(-b*np.cos(k) < 0).astype(float) for b in coefficients]
    np.testing.assert_array_equal(*occupancies)
    output = dict(
        spatial_rod_gram_assumed=gram.tolist(), training_directions=train.tolist(),
        withheld_directions=test.tolist(), cubic_two_component_band=band,
        axial_relay_control=dict(metric_from_axes=octahedron.tolist(), withheld_residuals=octahedral_residuals),
        synchronization_control=dict(epsilon=epsilon, speeds=[v_right, v_left], metric=transformed.tolist()),
        two_flavour_control=dict(hopping_scales=coefficients, maximum_ground_projector_difference=float(
            np.max(abs(occupancies[0]-occupancies[1]))), fermi_velocities=coefficients))
    path = Path(__file__).resolve().parents[1]/"results"/"metric_identifiability.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(output, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    print("Cubic band at the body diagonal:", [(b["momentum"], b["scaled_null_residuals"][3]) for b in band])
    print("Axial relay at face and body diagonals:", octahedral_residuals[2:4])
    print("Resynchronization:", transformed.tolist())


if __name__ == "__main__":
    main()
