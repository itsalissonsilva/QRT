"""Offset registers, native Wilson transfer and the frozen inverse-amplitude cut meter."""
import json
from pathlib import Path

import numpy as np
from scipy.special import gamma, gammainc
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parents[1]
PORTS = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
AMP = 0.25
WILSON = 0.5
PHASES = 32
LEVELS = 3


def amplitude(label, levels):
    half = levels // 2
    return ((label + half) % levels - half) / half


def gain(label, response, phases, offset=0.0):
    return 1 + AMP * response * np.cos(2 * np.pi * (label + offset) / phases)


def one_edge(port):
    matrices = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    alpha = np.array([np.kron(matrices[0], s) for s in matrices])
    beta = np.kron(matrices[2], np.eye(2))
    forward = (1j * np.einsum("i,ijk->jk", port, alpha) - WILSON * beta) / 8
    # Two endpoints, other ports detached. Both onsite Wilson terms are
    # the pieces assigned to this edge. Summing eight bonds gives r_W beta.
    onsite = WILSON * beta / 8
    return np.block([[onsite, forward], [forward.conj().T, onsite]])


def offsets(phases, levels):
    phase, level = np.indices((phases, levels)).reshape(2, -1)
    return (phase[None, :] - phase[:, None]) % phases, (level[None, :] - level[:, None]) % levels


def endpoint_densities(state):
    left = state.reshape(state.shape[0], -1)
    right = state.transpose(1, 0, 2).reshape(state.shape[1], -1)
    return left @ left.conj().T, right @ right.conj().T


def matter_density(state):
    matter = state.reshape(-1, state.shape[-1]).T
    return matter @ matter.conj().T


def exact_clock():
    d, levels = PHASES, LEVELS
    phases, labels = offsets(d, levels)
    responses = amplitude(labels, levels)
    rates = gain(phases, responses, d, offset=0.5)
    delta = 2 * np.pi / d
    dimension = d * levels
    eigen, modes = np.linalg.eigh(one_edge(PORTS[0]))
    probe = (modes[:, 0] + modes[:, -1]) / np.sqrt(2)
    multipliers = np.exp(-1j * delta * rates[:, :, None] * eigen)
    reference_end = np.eye(dimension) / dimension
    steps = d // 4
    runs, outputs = {}, {}
    for phase, strength_label in ((0, 1), (d // 4, 1), (d // 2, 1), (0, 0)):
        name = f"phase_{phase}_level_{strength_label}"
        clock = ((phases == phase) & (labels == strength_label)).astype(float) / np.sqrt(dimension)
        psi = clock[:, :, None] * probe
        initial_marginals = endpoint_densities(psi)
        for _ in range(steps):
            # Full endpoint basis. Apply the same controlled native gate and
            # then an unconditional local shift on the right phase register.
            psi = ((psi @ modes.conj()) * multipliers) @ modes.T
            psi = np.roll(psi.reshape(dimension, d, levels, -1), 1, axis=1).reshape(psi.shape)
        evolved_clock = ((phases == ((phase + steps) % d)) & (labels == strength_label)) / np.sqrt(dimension)
        integrated = delta * np.sum(gain(phase + np.arange(steps), amplitude(strength_label, levels), d, 0.5))
        predicted = modes @ (np.exp(-1j * integrated * eigen) * (modes.conj().T @ probe))
        factorized = evolved_clock[:, :, None] * predicted
        native = matter_density(psi)
        outputs[name] = native
        runs[name] = {
            "initial_endpoint_max_error_to_I_over_D": max(float(np.max(abs(r - reference_end))) for r in initial_marginals),
            "final_endpoint_max_error_to_I_over_D": max(float(np.max(abs(r - reference_end))) for r in endpoint_densities(psi)),
            "clock_carrier_factorization_vector_error": float(np.linalg.norm(psi - factorized)),
            "final_carrier_purity": float(np.trace(native @ native).real),
            "integrated_discrete_J": float(integrated),
            "bond_entanglement_nats": float(np.log(dimension)),
        }
    broad = (outputs["phase_0_level_1"] + outputs[f"phase_{d//2}_level_1"]) / 2
    predicted_mean = modes @ (np.exp(-1j * steps * delta * eigen) * (modes.conj().T @ probe))
    mean_state = np.outer(predicted_mean, predicted_mean.conj())
    mixture = {
        "phase_labels": [0, d // 2], "probabilities": [0.5, 0.5], "time": float(steps * delta),
        "carrier_purity": float(np.trace(broad @ broad).real),
        "trace_distance_to_mean_speed_unitary": float(np.linalg.norm(np.linalg.eigvalsh(broad - mean_state), 1) / 2),
        "initial_snapshot_mean_J": 1.0, "initial_snapshot_rms_J": float(np.sqrt(1 + AMP**2)),
        "dynamical_group_delay_variance": float(np.var([runs[f"phase_{n}_level_1"]["integrated_discrete_J"] for n in [0, d//2]])),
    }
    return {"levels": levels, "phase_count": d, "endpoint_dimension": dimension, "evolution_ticks": steps,
            "carrier_input": "equal coherent superposition of the two extreme eigenvectors of one massless native Wilson edge",
            "runs": runs, "mixture": mixture}


def rod_readouts(offset):
    rng = np.random.default_rng(20261202)
    total = 240_000
    z = rng.normal(size=(total, 4))
    z = z[np.sum(z * z, axis=1) <= 9]
    bound = 9.0
    theta = rng.uniform(-bound, bound, size=len(z))
    chart = np.vstack([np.zeros((1, 3)), PORTS])
    c = np.sqrt(2) * gamma(2.5) * gammainc(2.5, 4.5) / gammainc(2, 4.5) * 4 / (3 * np.pi)
    native_eigs = [np.linalg.eigh(one_edge(port)) for port in PORTS]
    runs = {}
    for n, label in ((0, 1), (PHASES // 4, 1), (PHASES // 2, 1), (0, 0)):
        physical_gain = float(gain(n, amplitude(label, LEVELS), PHASES, offset=offset))
        gains = []
        for eigen, modes in native_eigs:
            sampled = []
            for tau in (0.02, 0.01):
                u = (modes * np.exp(-1j * tau * physical_gain * eigen)) @ modes.conj().T
                probability = np.sum(abs(u[4:, :4])**2) / 4
                sampled.append(8 * np.sqrt(probability / (3 + WILSON**2)) / tau)
            gains.append((4 * sampled[1] - sampled[0]) / 3)
        inverse = 1 / np.array(gains)
        feedback = np.diag(inverse) - np.outer(inverse, inverse) / inverse.sum()
        star = PORTS.T @ feedback / 2
        gram = star @ star.T
        heights = z @ star.T @ chart.T
        assert np.max(abs(heights)) < bound
        flags = heights > theta[:, None]
        admitted = np.any(flags, axis=1) & ~np.all(flags, axis=1)
        edge_split = flags[:, 0] != flags[:, 1]
        fraction = float(edge_split.mean())
        standard_error = 2 * bound / c * np.sqrt(fraction*(1 - fraction) / len(z))
        widths = np.abs(heights[:, 1] - heights[:, 0])
        ranges = np.ptp(heights, axis=1)
        runs[f"phase_{n}_level_{label}"] = {
            "microscopic_gain": physical_gain, "spin_averaged_pulse_gains": gains, "price_gram": gram.tolist(),
            "worst_gram_abs_error": float(np.max(abs(gram - np.eye(3) / physical_gain**2))),
            "pair_price_from_threshold_trials": 2 * bound * fraction / c,
            "pair_price_trial_se": float(standard_error),
            "pair_price_prediction": float(np.sqrt(3) / physical_gain),
            "pair_price_from_integrated_thresholds": float(widths.mean() / c),
            "conditional_pair_bill_from_trials": float(edge_split.sum() / admitted.sum()),
            "conditional_pair_bill_from_integrated_thresholds": float(widths.mean() / ranges.mean()),
            "chart_admission_fraction": float(admitted.mean()),
        }
    return {"phase_offset_in_ticks": offset, "drive_attempts": total, "bounded_radial_readouts": len(z), "seed": 20261202, "threshold_half_width": bound,
            "calibrated_projection_constant": float(c), "chart": chart.tolist(), "runs": runs}


def main():
    with threadpool_limits(limits=1):
        clocks = exact_clock()
        rods = rod_readouts(0.0)
        midpoint_rods = rod_readouts(0.5)
    assert max(r["clock_carrier_factorization_vector_error"] for r in clocks["runs"].values()) < 1e-11
    assert clocks["mixture"]["carrier_purity"] < 0.999
    for dataset in (rods, midpoint_rods):
        for r in dataset["runs"].values():
            assert r["worst_gram_abs_error"] < 1e-8
            assert abs(r["pair_price_from_threshold_trials"] - r["pair_price_prediction"]) < 5 * r["pair_price_trial_se"]
    path = ROOT / "results" / "controller.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"clock": clocks, "meter": rods, "actual_tick_meter": midpoint_rods}, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print("Maximum sharp-state factorization error", max(r["clock_carrier_factorization_vector_error"] for r in clocks["runs"].values()))
    print("Broad-state control", clocks["mixture"])
    print("Rod Gram errors", [r["worst_gram_abs_error"] for r in rods["runs"].values()])


if __name__ == "__main__":
    main()
