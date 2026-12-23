"""Modular transport of an actual edge-price readout in the frozen tetrahedral model."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh, norm
from threadpoolctl import threadpool_limits

PACKAGE = Path(__file__).resolve().parents[1]
MODEL = PACKAGE.parent / "../../research-history/working-papers/wp-x-common-realization"
sys.path.insert(0, str(MODEL / "code"))
import common_model as model
from reproduce_modular import pullback_joint_region, reduce_joint_region


def edge_readout(controllers, matter_dim):
    """The branch cost of distributing one shared binary label to terminals 0 and 1."""
    count = 2 ** len(controllers)
    index = np.arange(count)
    price = np.zeros(count)
    for terminal in (0, 1):
        bit = len(controllers) - 1 - controllers.index(terminal)
        z = 1 - 2 * ((index >> bit) & 1)
        price += model.XI / np.sin((model.G0 + model.ALPHA * z) * model.TAU) ** 2
    return np.diag(np.repeat(price, matter_dim))


def witness(sign):
    """Physical one-particle state; only Y polarization of controller 0 changes."""
    y_vector = np.array([1, sign * 1j]) / np.sqrt(2)
    y_state = np.outer(y_vector, y_vector.conj())
    plus_z = np.diag([1., 0.])
    matter = np.diag([1.] + [0.]*15)  # rail 0 at physical port 0
    return model.kron_all([y_state, plus_z] + [np.eye(2)/2]*3 + [matter])


def expect(rho, observable):
    return float(np.einsum("ij,ji->", rho, observable).real)


def modular(sigma):
    eigenvalues, vectors = eigh(sigma)
    assert eigenvalues[0] > 0
    levels = -np.log(eigenvalues)
    return (vectors * levels) @ vectors.T.conj(), levels, vectors


def projections(observable, controllers, matter_dim):
    """HS projections to all controller operators and to the smaller Z-record algebra."""
    d = 2 ** len(controllers)
    control = np.einsum("ambm->ab", observable.reshape(d, matter_dim, d, matter_dim)) / matter_dim
    all_control = np.kron(control, np.eye(matter_dim))
    all_records = np.diag(np.repeat(control.diagonal(), matter_dim))
    return all_control, all_records


def diagnostics(sigma, rho_plus, rho_minus, controllers, matter_dim):
    q = edge_readout(controllers, matter_dim)
    center = q - np.eye(len(q)) * np.trace(q) / len(q)
    scale = norm(center, "fro")
    K, levels, vectors = modular(sigma)
    generator = 1j * (K @ q - q @ K)
    generator_control, generator_records = projections(generator, controllers, matter_dim)
    reference_mean = expect(sigma, q)
    q_basis = vectors.conj().T @ q @ vectors
    table = []
    half_time = None
    for s in (-1., -.5, -.25, 0., .125, .25, .5, 1.):
        phases = np.exp(1j*s*levels)
        transported = vectors @ (phases[:, None]*q_basis*phases.conj()[None, :]) @ vectors.T.conj()
        all_control, all_records = projections(transported, controllers, matter_dim)
        table.append({
            "s": s, "equilibrium_mean": expect(sigma, transported),
            "plus_Y_mean": expect(rho_plus, transported), "minus_Y_mean": expect(rho_minus, transported),
            "outside_record_algebra_over_centered_price": norm(transported-all_records, "fro")/scale,
            "outside_controller_algebra_over_centered_price": norm(transported-all_control, "fro")/scale,
            "operator_change_over_centered_price": norm(transported-q, "fro")/scale,
        })
        if s == .5:
            half_time = transported
    return {
        "dimension": len(q), "branch_eigenvalues": np.unique(np.diag(q)).tolist(),
        "reference_mean": reference_mean,
        "max_reference_mean_drift": max(abs(x["equilibrium_mean"]-reference_mean) for x in table),
        "modular_slopes": {"plus_Y": expect(rho_plus, generator), "minus_Y": expect(rho_minus, generator)},
        "generator_outside_records_over_centered_price": norm(generator-generator_records, "fro")/scale,
        "generator_outside_controllers_over_centered_price": norm(generator-generator_control, "fro")/scale,
        "times": table,
    }, half_time


def compute():
    data = model.build_model()
    sigma, H = data["sigma"], data["H"]
    plus, minus = witness(1), witness(-1)
    model_hash = hashlib.sha256((MODEL/"data/model_state.npz").read_bytes()).hexdigest()
    assert np.allclose(plus.diagonal(), minus.diagonal())
    assert abs(expect(plus,H)-expect(minus,H)) < 1e-13
    parent_q = edge_readout(tuple(range(5)), 16)
    scale = norm(parent_q-np.trace(parent_q)*np.eye(512)/512, "fro")
    result = {"model_spec_sha256": model.verify_freeze(), "cached_state_sha256": model_hash,
              "edge": [0, 1], "witness_energy": [expect(plus,H), expect(minus,H)],
              "witness_charge": 1, "optimal_or_unrestricted_cost_assumed": False, "regions": {}}
    # Both signs are also admissible as faithful perturbations of the actual Gibbs state,
    # at the baseline energy, volume and full price-record distribution of that state.
    direction = plus - minus
    epsilon = .4 * eigh(sigma, eigvals_only=True)[0] / np.max(np.abs(eigh(direction, eigvals_only=True)))
    nearby = [sigma + epsilon * direction, sigma - epsilon * direction]
    result["nearby_fixed_energy"] = {
        "epsilon": epsilon, "baseline_energy": expect(sigma,H),
        "energies": [expect(rho,H) for rho in nearby],
        "minimum_eigenvalues": [eigh(rho, eigvals_only=True)[0] for rho in nearby],
        "max_diagonal_change": max(float(np.max(np.abs((rho-sigma).diagonal()))) for rho in nearby),
        "half_time_means": {},
    }
    assert result["nearby_fixed_energy"]["max_diagonal_change"] == 0
    assert min(result["nearby_fixed_energy"]["minimum_eigenvalues"]) > 0
    assert all(abs(expect(rho,H)-expect(sigma,H))<1e-13 for rho in nearby)
    lifted = {}
    for name, region in model.REGIONS.items():
        keep, ports = region["controllers"], region["ports"]
        reduced = [reduce_joint_region(r, keep, ports) for r in (sigma, plus, minus)]
        report, moved = diagnostics(*reduced, keep, 1+2*len(ports))
        result["regions"][name] = report
        lifted[name] = pullback_joint_region(moved, keep, ports)
        result["nearby_fixed_energy"]["half_time_means"][name] = [
            expect(rho, lifted[name]) for rho in nearby
        ]
        assert np.max(np.abs(pullback_joint_region(edge_readout(keep,1+2*len(ports)),keep,ports)-parent_q)) < 1e-14
        assert report["max_reference_mean_drift"] < 1e-11
        assert abs(report["times"][3]["plus_Y_mean"]-report["times"][3]["minus_Y_mean"]) < 1e-12
        assert abs(report["times"][-2]["plus_Y_mean"]-report["times"][-2]["minus_Y_mean"]) > 1e-4
        assert report["times"][-2]["outside_record_algebra_over_centered_price"] > .001
    parent, moved_parent = diagnostics(sigma, plus, minus, tuple(range(5)), 16)
    result["parent"] = parent
    result["nearby_fixed_energy"]["half_time_means"]["parent"] = [expect(rho, moved_parent) for rho in nearby]
    for values in result["nearby_fixed_energy"]["half_time_means"].values():
        assert values[0] < result["parent"]["reference_mean"] < values[1]
    r_z = .5 * (np.sin(model.G0+model.ALPHA)**-2 - np.sin(model.G0-model.ALPHA)**-2)
    expected_slope = 2*model.BETA*model.OMEGA*model.XI*r_z
    result["parent_plus_Y_slope_from_hardware"] = expected_slope
    assert abs(parent["modular_slopes"]["plus_Y"]-expected_slope) < 1e-12
    energy, basis = eigh(H)
    physical = (basis * np.exp(1j*.5*model.BETA*energy)) @ basis.T
    result["parent_half_time_vs_physical_evolution_over_centered_price"] = norm(
        moved_parent - physical @ parent_q @ physical.conj().T, "fro")/scale
    assert result["parent_half_time_vs_physical_evolution_over_centered_price"] < 1e-10
    result["half_time_regional_overlap_error_over_centered_parent_price"] = norm(lifted["R0"]-lifted["R1"],"fro")/scale
    result["half_time_parent_vs_region_over_centered_parent_price"] = {
        name: norm(moved_parent-moved,"fro")/scale for name,moved in lifted.items()
    }
    assert result["half_time_regional_overlap_error_over_centered_parent_price"] > 1e-6
    return result


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        results = compute()
    destination = PACKAGE / "results" / "tetrahedral_prices.json"
    destination.parent.mkdir(exist_ok=True)
    destination.write_text(json.dumps(results, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    print(destination)
