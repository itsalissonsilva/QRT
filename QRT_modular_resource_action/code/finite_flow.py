"""Active modular transport of two pure preparations on fixed two-qubit laboratories."""

import json
from pathlib import Path

import numpy as np


def ket_statistics(ket):
    matrix = ket.reshape(2, 2)
    singular = np.linalg.svd(matrix, compute_uv=False)
    rank = int(np.count_nonzero(singular > 1e-12))
    return {
        "rank": rank,
        "price_bits": float(np.log2(rank)),
        "bell_success_probability": float(2 * singular[-1]**2),
        "concurrence": float(2 * abs(np.linalg.det(matrix))),
    }


def run():
    # A coupling with strength one fixes the unit of dimensionless modular parameter.
    ket_zero, ket_one = np.eye(2)
    minus = (ket_zero - ket_one) / np.sqrt(2)
    projector = np.outer(np.kron(ket_one, minus), np.kron(ket_one, minus))
    identity = np.eye(4)
    gibbs = identity + np.expm1(-1.) * projector
    reference = gibbs / np.trace(gibbs)
    probabilities, basis = np.linalg.eigh(reference)
    modular_energies = -np.log(probabilities)
    bell = (np.kron(ket_zero, ket_zero) + np.kron(ket_one, ket_one)) / np.sqrt(2)
    product = np.kron((ket_zero + ket_one) / np.sqrt(2), ket_zero)
    unchanged = np.kron(ket_zero, ket_zero)
    reference_tensor = reference.reshape(2, 2, 2, 2)
    rho_a = np.trace(reference_tensor, axis1=1, axis2=3)
    rho_b = np.trace(reference_tensor, axis1=0, axis2=2)
    correlated = np.linalg.norm(reference - np.kron(rho_a, rho_b))
    assert probabilities.min() > 0 and correlated > 0.01

    max_gate_error = 0.
    max_probability_error = 0.
    max_invariant_error = 0.
    records = []
    # The exact determinant formulas classify every time, including isolated zeros.
    # The tolerance in ket_statistics is only used to check well-separated sample points.
    for eighth_turn in range(17):
        angle = eighth_turn * np.pi / 4
        unitary = (basis * np.exp(-1j * angle * modular_energies)) @ basis.conj().T
        controlled_gate = identity + np.expm1(-1j * angle) * projector
        global_phase = np.exp(-1j * angle * np.log(np.trace(gibbs)))
        max_gate_error = max(max_gate_error, np.linalg.norm(unitary - global_phase * controlled_gate))
        assert np.linalg.norm(unitary @ reference @ unitary.conj().T - reference) < 1e-12
        bell_out = ket_statistics(unitary @ bell)
        product_out = ket_statistics(unitary @ product)
        assert ket_statistics(unitary @ unchanged)["rank"] == 1
        assert ket_statistics(unitary.conj().T @ (unitary @ bell))["rank"] == 2
        assert bell_out["rank"] == (1 if eighth_turn % 8 == 4 else 2)
        assert product_out["rank"] == (1 if eighth_turn % 8 == 0 else 2)
        expected_bell = 1 - abs(np.sin(angle / 2))
        expected_product = 1 - abs(np.cos(angle / 2))
        max_probability_error = max(max_probability_error,
                                    abs(bell_out["bell_success_probability"] - expected_bell),
                                    abs(product_out["bell_success_probability"] - expected_product))
        invariant = bell_out["concurrence"]**2 + product_out["concurrence"]**2
        max_invariant_error = max(max_invariant_error, abs(invariant - 1))
        records.append({"s_over_pi": eighth_turn / 4, "bell_seed": bell_out, "product_seed": product_out})

    assert max(max_gate_error, max_probability_error, max_invariant_error) < 2e-12
    return {
        "reference_min_eigenvalue": float(probabilities.min()),
        "reference_correlation_frobenius": float(correlated),
        "phase_convention": "active exp(-is K), K = -ln(sigma), dimensionless coupling one",
        "rank_numerical_tolerance": 1e-12,
        "max_gate_error_frobenius": float(max_gate_error),
        "max_success_probability_absolute_error": float(max_probability_error),
        "max_squared_concurrence_sum_error": float(max_invariant_error),
        "samples": records,
    }


if __name__ == "__main__":
    result = run()
    destination = Path(__file__).resolve().parents[1] / "results" / "finite_flow.json"
    destination.parent.mkdir(exist_ok=True, parents=True)
    destination.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(destination)
    print("Largest absolute probability error:", result["max_success_probability_absolute_error"])
