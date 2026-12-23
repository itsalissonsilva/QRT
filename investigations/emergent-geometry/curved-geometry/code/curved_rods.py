"""Fixed four-port meter on inhomogeneous midpoint bonds. Distances are in units of L."""

from pathlib import Path
import json
from itertools import combinations

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import gamma, gammainc
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parents[1]
PORTS = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)])
AMPLITUDE = 0.30
RADIAL_CUTOFF = 3.0
MEAN_RADIUS = np.sqrt(2) * gamma(2.5) * gammainc(2.5, 4.5) / gammainc(2, 4.5)
HOMOGENEOUS_CALIBRATION = 8 * MEAN_RADIUS / (3 * np.pi)


def hopping(x, amplitude):
    return 1 + amplitude * np.sin(x)


def local_feedback(x, mesh, amplitude):
    # Forward sources supply the four oriented midpoint-hop gains. The drop on
    # a reversed bond is the negative of the stored positive-direction drop.
    conductance = hopping(x + 0.5 * mesh * PORTS[:, 0], amplitude)
    resistance = 1 / conductance
    response = np.diag(resistance) - np.outer(resistance, resistance) / resistance.sum()
    return response, conductance


def path_height(sequence, mesh, amplitude, midpoint_only=False):
    node = np.zeros(3, dtype=int)
    total = np.zeros(4)
    for port, sign in sequence:
        canonical_source = node if sign == 1 else node - PORTS[port]
        local_x = mesh * canonical_source[0]
        if midpoint_only:
            gains = hopping(local_x + 0.5 * mesh * PORTS[port, 0], amplitude)
            drop = (np.eye(4)[port] - 0.25) / gains
        else:
            feedback, _ = local_feedback(local_x, mesh, amplitude)
            drop = feedback[port]
        total += sign * 4 * mesh * drop
        node = node + sign * PORTS[port]
    return total, node


def calibrated_width(coefficient):
    # With the old spherical drive, E|b.Z|/E|q_y| = ||b|| / 2; q=PORTS.T @ Z.
    return float(np.linalg.norm(coefficient) / 2)


def route_checks(n, amplitude):
    mesh = 1 / n
    one = [(0, 1)] * n
    two = [(2, 1)] * n
    plus, endpoint = path_height(one + two, mesh, amplitude)
    minus, other_endpoint = path_height(two + one, mesh, amplitude)
    reference, reference_endpoint = path_height(one, mesh, amplitude)
    np.testing.assert_array_equal(endpoint, other_endpoint)
    np.testing.assert_array_equal(endpoint * mesh, (0, 2, 0))
    np.testing.assert_array_equal(reference_endpoint * mesh, (1, 1, 1))
    open_loop, closed = path_height(one + two + [(0, -1)] * n + [(2, -1)] * n,
                                    mesh, amplitude)
    np.testing.assert_array_equal(closed, 0)
    np.testing.assert_allclose(open_loop, plus - minus, atol=1e-12)
    plus_mid, _ = path_height(one + two, mesh, amplitude, midpoint_only=True)
    minus_mid, _ = path_height(two + one, mesh, amplitude, midpoint_only=True)
    return dict(steps_per_leg=n, mesh_over_L=mesh, plus_raw_coeff=plus.tolist(),
                minus_raw_coeff=minus.tolist(), reference_raw_coeff=reference.tolist(),
                price_plus=calibrated_width(plus), price_minus=calibrated_width(minus),
                closure_width=calibrated_width(plus - minus),
                closure_width_balanced_at_each_edge_midpoint=calibrated_width(plus_mid-minus_mid))


def limit_predictions(amplitude):
    scale = lambda x: 1 / hopping(x, amplitude)
    plus = 2 * quad(scale, 0, 1)[0]
    minus = 2 * quad(scale, -1, 0)[0]
    return dict(price_plus=plus, price_minus=minus, closure_width=abs(minus-plus),
                relative_route_price_gap=minus/plus-1)


def geodesic_to_common_station():
    # The direct y line bounds the cost by 2, confining any minimizer to
    # |x| <= 2A/(1-A^2). Inside that slab J' > 0 and J increases with x.
    confinement = 2*AMPLITUDE/(1-AMPLITUDE**2)

    def halves(turning_x):
        top = hopping(turning_x, AMPLITUDE)
        limit = np.sqrt(top**2-1)

        def integrands(w):
            j2 = top**2-w*w
            sine = (np.sqrt(j2)-1)/AMPLITUDE
            inverse_gradient = 1/(AMPLITUDE*np.sqrt(1-sine**2))
            return inverse_gradient, (top/j2)*inverse_gradient

        return [quad(lambda w:integrands(w)[i], 0, limit, epsabs=1e-12)[0] for i in (0,1)]

    turning_x = brentq(lambda s:halves(s)[0]-1,0,confinement,xtol=1e-14)
    y_span, length = halves(turning_x)
    assert abs(2*y_span-2) < 2e-13
    return dict(absolute_x_confinement_over_L=confinement, turning_x_over_L=turning_x,
                y_span_over_L=2*y_span, geodesic_distance_over_L=2*length)


def local_checks(mesh):
    records = []
    for x in (-np.pi/2, -1, 0, 1, np.pi/2):
        response, conductance = local_feedback(x, mesh, AMPLITUDE)
        covectors = PORTS.T @ response
        price_gram = covectors @ covectors.T / 4
        current = PORTS.T @ np.diag(conductance) @ PORTS / 4
        matter_gram = np.linalg.inv(current.T @ current)
        np.testing.assert_allclose(price_gram, matter_gram, rtol=1e-13, atol=1e-13)
        tangent_target = np.eye(3) / hopping(x, AMPLITUDE)**2
        records.append(dict(x_over_L=x, local_J=hopping(x, AMPLITUDE),
                            price_gram=price_gram.tolist(), matter_frozen_gram=matter_gram.tolist(),
                            relative_matrix_error=np.linalg.norm(price_gram-tangent_target,2)
                                                      / np.linalg.norm(tangent_target,2),
                            equal_gain_to_true_rod_ratio=hopping(x, AMPLITUDE)))
    return dict(mesh_over_L=mesh, probes=records,
                worst_tangent_error=max(r["relative_matrix_error"] for r in records))


def threshold_trials(route, seed, count=2_000_000):
    # Shared O,R,T chart. O and R have one route in both constructions.
    # Two assignments of the same T alone change. No putative global cut is assumed.
    coeffs = np.array([route[k] for k in ("reference_raw_coeff","plus_raw_coeff","minus_raw_coeff")])
    # <= 2 legs · 4 × cutoff × sqrt(2) / minimum J (convex floating reference).
    bound = 49.0
    assert RADIAL_CUTOFF*np.linalg.norm(coeffs,axis=1).max() < bound
    rng = np.random.default_rng(seed)
    pair = np.zeros(2, dtype=int)
    chart = np.zeros(2, dtype=int)
    flags_differ = accepted = 0
    paired_signed_square_sum = 0
    for first in range(0, count, 20000):
        draws = rng.normal(size=(min(20000, count-first), 4))
        z = draws[(draws*draws).sum(axis=1) <= RADIAL_CUTOFF**2]
        heights = z @ coeffs.T
        threshold = rng.uniform(-bound,bound,len(z))
        origin = 0 > threshold
        flags = heights > threshold[:,None]
        pair_split = flags[:,1:] != origin[:,None]
        chart_split = pair_split | (flags[:,0] != origin)[:,None]
        pair += pair_split.sum(axis=0)
        chart += chart_split.sum(axis=0)
        disagreements = np.count_nonzero(flags[:,1] != flags[:,2])
        flags_differ += disagreements
        paired_signed_square_sum += np.count_nonzero(pair_split[:,0] != pair_split[:,1])
        accepted += len(z)
    scale = 2*bound / HOMOGENEOUS_CALIBRATION
    estimates = scale*pair / accepted
    err = scale*np.sqrt((pair / accepted)*(1-pair / accepted)/accepted)
    predicted = np.array([route["price_plus"], route["price_minus"]])
    assert np.all(abs(estimates-predicted) < 6*err)
    mismatch = flags_differ / accepted
    predicted_mismatch = route["closure_width"] / scale
    mismatch_se = np.sqrt(mismatch*(1-mismatch)/accepted)
    assert abs(mismatch-predicted_mismatch) <= 6*mismatch_se
    difference_mean = (pair[1]-pair[0])/accepted
    paired_se = scale*np.sqrt((paired_signed_square_sum/accepted-difference_mean**2)/accepted)
    return dict(attempted=count, radial_accepts=accepted, seed=seed, threshold_bound=bound,
                pair_split_counts=pair.tolist(), chart_split_counts=chart.tolist(),
                conditional_pair_bills=(pair/chart).tolist(), calibrated_widths=estimates.tolist(),
                single_standard_errors=err.tolist(), paired_se_of_width_difference=paired_se,
                flags_disagree_count=int(flags_differ), measured_disagreement_fraction=mismatch,
                predicted_disagreement_fraction=predicted_mismatch,
                disagreement_fraction_standard_error=mismatch_se)


def star_threshold_trials(seed, count=800_000):
    """Sample direct native increments at five origins, with the same fixed Gaussian meter."""
    mesh = 1 / 256
    centers = (-np.pi/2, -1, 0, 1, np.pi/2)
    pairs = list(combinations(range(5), 2))
    first, second = map(np.array, zip(*pairs))
    responses = []
    expected = []
    for x in centers:
        feedback, _ = local_feedback(x, mesh, AMPLITUDE)
        # The factor mesh is restored in the dimensionless output convention.
        rows = np.vstack((np.zeros(4), 4*feedback))
        responses.append(rows)
        expected.append([calibrated_width(row) for row in rows[first]-rows[second]])
    responses = np.array(responses)
    bound = 26.0
    assert RADIAL_CUTOFF*np.linalg.norm(responses,axis=-1).max() < bound
    rng = np.random.default_rng(seed)
    accepted = 0
    splits = np.zeros((len(centers),len(pairs)),dtype=int)
    admitted = np.zeros(len(centers),dtype=int)
    for start in range(0, count, 10000):
        raw = rng.normal(size=(min(10000,count-start),4))
        z = raw[np.sum(raw*raw,axis=1)<=RADIAL_CUTOFF**2]
        threshold = rng.uniform(-bound,bound,len(z))
        flags = (z @ responses.transpose(0,2,1)) > threshold[None,:,None]
        admitted += (flags.any(axis=2) & ~flags.all(axis=2)).sum(axis=1)
        splits += (flags[:,:,first] != flags[:,:,second]).sum(axis=1)
        accepted += len(z)
    probability = splits / accepted
    scale = 2*bound / HOMOGENEOUS_CALIBRATION
    widths = probability * scale
    errors = scale*np.sqrt(probability*(1-probability)/accepted)
    standardized = (widths-expected)/errors
    assert np.max(abs(standardized)) < 6
    return dict(mesh_over_L=mesh, attempted=count, radial_accepts=accepted, threshold_bound_in_mesh_units=bound,
                centers_over_L=centers, pairs=pairs, chart_split_counts=admitted.tolist(),
                pair_split_counts=splits.tolist(), analytic_widths_in_mesh_units=expected,
                sampled_widths_in_mesh_units=widths.tolist(), standard_errors=errors.tolist(),
                max_standardized_discrepancy=float(np.max(abs(standardized))),seed=seed)


def main():
    curved = [route_checks(n, AMPLITUDE) for n in (4,8,16,32,64,128,256)]
    flat = route_checks(256, 0.)
    expected = limit_predictions(AMPLITUDE)
    geodesic_bounds = [float(2/np.sqrt(1+AMPLITUDE**2)), 2.0]
    assert expected["price_plus"] < geodesic_bounds[0] <= geodesic_bounds[1] < expected["price_minus"]
    assert abs(curved[-1]["closure_width"]-expected["closure_width"]) < 5e-5
    assert flat["closure_width"] == 0.
    local = [local_checks(1/n) for n in (4,16,64,256)]
    output = dict(profile="J=1+0.30 sin(x/L), c0=1, coordinates divided by L",
                  mean_drive_calibration=HOMOGENEOUS_CALIBRATION,
                  continuum=expected, geodesic_lower_upper_bounds=geodesic_bounds,
                  endpoint_geodesic=geodesic_to_common_station(),
                  refinements=curved, tangent_rods=local, flat_control=flat,
                  local_star_threshold_trials=star_threshold_trials(316403),
                  curved_threshold_trials=threshold_trials(curved[-1], 316402),
                  flat_threshold_trials=threshold_trials(flat, 316402))
    destination = ROOT/"results"/"curved_rods.json"
    destination.parent.mkdir(parents=True,exist_ok=True)
    destination.write_text(json.dumps(output,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(json.dumps({key:output[key] for key in ("continuum","curved_threshold_trials","flat_threshold_trials")}, indent=2))
    print([(row["steps_per_leg"],row["price_plus"],row["price_minus"],row["closure_width"]) for row in curved])
    print([row["worst_tangent_error"] for row in local])


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        main()
