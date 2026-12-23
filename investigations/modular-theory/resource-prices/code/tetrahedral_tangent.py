"""Compare the hardware-predicted edge companion with the full regional modular derivative."""
import json

import numpy as np
from scipy.linalg import norm
from threadpoolctl import threadpool_limits

from tetrahedral_prices import PACKAGE, edge_readout, model, modular, projections, reduce_joint_region


def hardware_companion(controllers, matter_dim):
    y = np.array([[0., -1j], [1j, 0.]])
    y_sum = sum(model.kron_all([y if v == terminal else np.eye(2) for v in controllers])
                for terminal in (0, 1))
    costs = [model.XI / np.sin((model.G0 + model.ALPHA*z)*model.TAU)**2 for z in (1, -1)]
    coefficient = 2*model.BETA*model.OMEGA*(costs[0]-costs[1])/2
    return coefficient * np.kron(y_sum, np.eye(matter_dim)), coefficient


def measure_region(sigma, controllers, matter_dim):
    q = edge_readout(controllers, matter_dim)
    center = q - np.eye(len(q))*np.trace(q)/len(q)
    q_scale = norm(center, "fro")
    predicted, coefficient = hardware_companion(controllers, matter_dim)
    K, levels, vectors = modular(sigma)
    slope = 1j*(K @ q-q @ K)
    second = 1j*(K @ slope-slope @ K)
    energy_diff = levels[:, None]-levels[None, :]
    q_basis = vectors.conj().T @ q @ vectors
    # Independent check of both commutators directly in the modular eigenbasis.
    np.testing.assert_allclose(vectors.T.conj()@slope@vectors, 1j*energy_diff*q_basis, atol=1e-11)
    np.testing.assert_allclose(vectors.T.conj()@second@vectors, -energy_diff**2*q_basis, atol=1e-10)
    tangent_scale = norm(slope, "fro")
    control_slope, _ = projections(slope, controllers, matter_dim)
    samples = []
    for s in (.05, .1, .25, .5):
        # expm1 resolves the small change and avoids subtracting a large scalar offset.
        move = vectors @ (np.expm1(1j*s*energy_diff)*q_basis) @ vectors.T.conj()
        estimates = {"stationary": np.zeros_like(move), "hardware": s*predicted,
                     "regional_first": s*slope, "regional_second": s*slope+s*s*second/2}
        errors = {key: norm(move-estimate,"fro") for key, estimate in estimates.items()}
        assert errors["regional_second"] < errors["regional_first"] < errors["stationary"]
        assert errors["hardware"] < errors["stationary"]
        samples.append({"s":s, "error_over_centered_price":{key:e/q_scale for key,e in errors.items()},
                        "error_over_actual_change":{key:e/norm(move,"fro") for key,e in errors.items()}})
    assert all(np.all(np.diff([x["error_over_centered_price"][key] for x in samples])>0)
               for key in estimates)
    return {
        "hardware_companion_coefficient": coefficient,
        "tangent_residual_over_exact_tangent":norm(slope-predicted,"fro")/tangent_scale,
        "tangent_residual_over_centered_price":norm(slope-predicted,"fro")/q_scale,
        "tangent_outside_full_controller_algebra_over_exact_tangent":norm(slope-control_slope,"fro")/tangent_scale,
        "exact_tangent_over_centered_price":tangent_scale/q_scale,
        "exact_second_derivative_over_centered_price":norm(second,"fro")/q_scale,
        "samples":samples,
    }


def main():
    sigma = model.build_model()["sigma"]
    result = {"model_spec_sha256":model.verify_freeze(), "edge":[0,1], "regions":{}}
    result["parent"] = measure_region(sigma,tuple(range(5)),16)
    assert result["parent"]["tangent_residual_over_exact_tangent"] < 1e-10
    for name, data in model.REGIONS.items():
        keep, ports = data["controllers"], data["ports"]
        reduced = reduce_joint_region(sigma,keep,ports)
        row = measure_region(reduced,keep,1+2*len(ports))
        assert row["tangent_residual_over_exact_tangent"] > 1e-4
        result["regions"][name] = row
    out = PACKAGE / "results" / "tetrahedral_tangent.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(out)


if __name__=="__main__":
    with threadpool_limits(limits=1):
        main()
