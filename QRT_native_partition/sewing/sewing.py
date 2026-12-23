"""Equilibrium conditional replicas of the spatial and temporal quantum latches."""
import argparse
from itertools import product
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq, root
from scipy.special import entr, logsumexp
from threadpoolctl import threadpool_limits


def matrices(sites, hopping):
    # At each site use states (fermion occupation, spatial latch, clock latch).
    # A latch is enumerated as bright open, dark open, and closed.
    basis = list(product(*([range(2), range(3), range(3)] * sites)))
    index = {row: j for j, row in enumerate(basis)}
    size = len(basis)
    ham = np.zeros((size, size))
    readouts = {name: np.zeros(size) for name in ["matter", "energy", "closed", "dark"]}
    labels = []
    for i, row in enumerate(basis):
        row = list(row)
        gains = []
        for site in range(sites):
            m, a, b = row[3 * site:3 * site + 3]
            spatial, clock = int(a == 2), int(b == 2)
            energy = (1 + 0.30 * clock) * (0.70 + 0.40 * spatial) * m
            gains.append((1 + 0.30 * clock) * (1 + 0.40 * spatial))
            ham[i, i] += 0.35 * spatial + 0.55 * clock + energy
            if site == 0:
                for name, value in zip(readouts, [m, energy, spatial, int(a == 1)]):
                    readouts[name][i] = value
            for leg, amplitude in [(1, -0.4), (2, -0.3)]:
                pos = 3 * site + leg
                if row[pos] != 1:
                    target = row.copy()
                    target[pos] = 2 - row[pos]
                    ham[i, index[tuple(target)]] = amplitude
        if sites == 2 and row[0] != row[3]:
            target = row.copy()
            target[0], target[3] = row[3], row[0]
            ham[i, index[tuple(target)]] = -hopping * sum(gains) / 2
        labels.append(tuple([sum(row[::3])] + [int(value == 1) for k, value in enumerate(row) if k % 3]))
    records = sorted(set(labels))
    indices = [np.array([i for i, label in enumerate(labels) if label == key]) for key in records]
    return ham, readouts, indices


def equilibrium(ham, readouts, indices, beta, source="matter", coupling=0.0, record_weights=None):
    """Physical preparation exp[-beta (H + coupling * O)], optionally at fixed records."""
    blocks = []
    for ids in indices:
        h = ham[np.ix_(ids, ids)]
        values, vec = eigh(h + coupling * np.diag(readouts[source][ids]), check_finite=False)
        log_z = logsumexp(-beta * values)
        probs = np.exp(-beta * values - log_z)
        density = (vec * probs) @ vec.T
        blocks.append((ids, h, log_z, probs, density))
    logs = np.array([block[2] for block in blocks])
    weights = np.exp(logs - logsumexp(logs)) if record_weights is None else record_weights
    energy = sum(w * np.sum(h * d) for w, (_, h, _, _, d) in zip(weights, blocks))
    spectral = np.concatenate([w * block[3] for w, block in zip(weights, blocks)])
    density = np.zeros_like(ham)
    for w, (ids, _, _, _, block) in zip(weights, blocks):
        density[np.ix_(ids, ids)] = w * block
    diagonal = np.diag(density)
    observed = {name: diagonal @ value for name, value in readouts.items()}
    matter = np.array([1 - observed["matter"], observed["matter"]])
    s_joint = np.sum(entr(spectral))
    q2 = np.sum(density**2) / np.sum(matter**2)
    def log_q(n):
        return logsumexp(n * np.log(spectral)) - logsumexp(n * np.log(matter))
    n_step = 1e-5
    derivative = -(log_q(1+n_step) - log_q(1-n_step)) / (2*n_step)
    assert abs(derivative - (s_joint - np.sum(entr(matter)))) < 1e-8
    assert abs(np.exp(log_q(2)) - q2) < 1e-12
    return dict(weights=weights, energy=float(energy), observed=observed, joint_entropy=float(s_joint),
                matter_entropy=float(np.sum(entr(matter))), conditional=float(derivative),
                log_q2=float(np.log(q2)), record_entropy=float(np.sum(entr(weights))),
                within_record_entropy=float(s_joint-np.sum(entr(weights))), density=density)


def sector_summary(state, sites):
    # Native basis is a tensor of dimensions (2,3,3) per site. Read the spatial latch.
    reduced = state["density"].reshape(2, 3, -1, 2, 3, state["density"].shape[0]//6)
    latch = np.einsum("iaribr->ab", reduced)
    p_closed = latch[2, 2]
    open_eigen = np.maximum(0, np.linalg.eigvalsh(latch[:2, :2] / (1-p_closed)))
    latch_entropy = np.sum(entr(np.maximum(0, np.linalg.eigvalsh(latch))))
    conditional_open = (1-p_closed) * np.sum(entr(open_eigen))
    flag_entropy = np.sum(entr([p_closed, 1-p_closed]))
    material_joint = np.zeros((2, 2))
    raw = np.diag(state["density"]).reshape((2, 3, -1)).sum(axis=2)
    material_joint[:, 0] = raw[:, :2].sum(axis=1)
    material_joint[:, 1] = raw[:, 2]
    mutual = state["matter_entropy"] + flag_entropy - np.sum(entr(material_joint))
    return dict(sites=sites, joint_dimension=3**(2*sites) * 2**sites,
                p_closed=p_closed, p_m=state["observed"]["matter"], p_dark=state["observed"]["dark"],
                dark_and_number_record_entropy=state["record_entropy"],
                entropy_within_record=state["within_record_entropy"],
                latch_entropy=latch_entropy,
                flag_entropy=flag_entropy, conditional_open_latch_entropy=conditional_open,
                coherence_lost_by_measuring_flag=conditional_open+flag_entropy-latch_entropy,
                flag_matter_mutual_information=mutual,
                available_open_payload=(1-p_closed)*np.log(2), joint_entropy=state["joint_entropy"],
                conditional=state["conditional"], log_q2=state["log_q2"])


def fixed_energy_source(ham, obs, indices, reference, source, coupling, fixed):
    kwargs = dict(source=source, coupling=coupling, record_weights=reference["weights"] if fixed else None)
    def measure(beta):
        return equilibrium(ham, obs, indices, beta, **kwargs)
    beta = brentq(lambda x: measure(x)["energy"]-reference["energy"], 0.25, 2, xtol=1e-13)
    return beta, measure(beta)


def compare_lifts(ham, obs, indices, ref, source, coupling, fixed):
    beta_trial, trial = fixed_energy_source(ham, obs, indices, ref, source, coupling, fixed)
    weights = ref["weights"] if fixed else None
    def matched(params, state=False):
        beta, bias = params
        estimate = equilibrium(ham, obs, indices, beta, "matter", bias, weights)
        if state:
            return estimate
        return [estimate["energy"]-ref["energy"], estimate["observed"]["matter"]-trial["observed"]["matter"]]
    fit = root(matched, [beta_trial, coupling], tol=3e-12)
    assert np.linalg.norm(matched(fit.x)) < 1e-11
    optimum = matched(fit.x, True)
    gap = optimum["joint_entropy"]-trial["joint_entropy"]
    assert gap > -1e-11
    return dict(source=source, s=coupling, fixed_conserved_record=fixed,
                prepared_beta=beta_trial, matter_probability=trial["observed"]["matter"],
                prepared_conditional=trial["conditional"], optimized_conditional=optimum["conditional"],
                conditional_entropy_gap=gap, prepared_log_q2=trial["log_q2"],
                optimizer_log_q2=optimum["log_q2"], optimizer_beta=fit.x[0], optimizer_bias=fit.x[1],
                total_energy_error=trial["energy"]-ref["energy"],
                recording_entropy_change=trial["record_entropy"]-ref["record_entropy"])


def half_filled_bond():
    """Even/odd one-fermion eigenstates of a native bond and the projected rod vertex."""
    eye = np.eye(3)
    closed = np.diag([0, 0, 1.])
    flip = np.zeros((3, 3))
    flip[0, 2] = flip[2, 0] = 1.
    spatial, clock = np.kron(closed, eye), np.kron(eye, closed)
    identity = np.eye(9)
    empty = .35*spatial + .55*clock -.4*np.kron(flip,eye) -.3*np.kron(eye,flip)
    occupied = empty + (identity+.30*clock) @ (.70*identity+.40*spatial)
    gain = (identity+.30*clock) @ (identity+.40*spatial)
    def clamped(detuning):
        v0 = eigh(empty+detuning*spatial, check_finite=False)[1][:,0]
        v1 = eigh(occupied+detuning*spatial, check_finite=False)[1][:,0]
        overlap = v0 @ v1
        return (v0 @ spatial @ v0, v1 @ spatial @ v1, overlap**2, overlap*(v0 @ gain @ v1))
    p0, p1, overlap2, vertex = clamped(0)
    du = 1e-5
    vertex_slope = (clamped(du)[-1]-clamped(-du)[-1]) / (2*du)
    swap = np.eye(81).reshape(9,9,9,9).transpose(0,1,3,2).reshape(81,81)
    h0 = np.kron(occupied,identity) + np.kron(identity,empty)
    h1 = ((np.kron(gain,identity)+np.kron(identity,gain))/2) @ swap
    readout = (np.kron(spatial,identity)+np.kron(identity,spatial))/2
    e_zero, zero_vec = eigh(h0, check_finite=False)
    transition = zero_vec[:,1:].T @ h1 @ zero_vec[:,0]
    virtual_sum = np.sum(abs(transition)**2 / (e_zero[1:]-e_zero[0]))
    runs = []
    for hopping in (.05,.025,.0125,.00625,.003125):
        measured = []
        for parity in (1,-1):
            eig, vec = eigh(h0-parity*hopping*h1, check_finite=False)
            schmidt = np.linalg.svd(vec[:,0].reshape(9,9), compute_uv=False)**2
            # The complete one-site state has two equiprobable number blocks of
            # identical spectrum. Tracing both latches leaves the number bit.
            measured.append((eig[0],vec[:,0] @ readout @ vec[:,0],
                             np.sum(entr(schmidt)),np.sum(schmidt**2)))
        energy_per_site = (measured[1][0]-measured[0][0])/2
        rod_closed_shift = measured[1][1]-measured[0][1]
        runs.append(dict(t=hopping, odd_minus_even_energy_density=energy_per_site,
                         odd_minus_even_closed_probability=rod_closed_shift,
                         ratio=rod_closed_shift/energy_per_site,
                         virtual_shift_coefficient=(e_zero[0]-(measured[0][0]+measured[1][0])/2)/hopping**2,
                         onsite_full_minus_matter_entropy_even=measured[0][2],
                         onsite_full_minus_matter_entropy_odd=measured[1][2],
                         onsite_full_to_matter_purity_ratio_even=measured[0][3],
                         onsite_full_to_matter_purity_ratio_odd=measured[1][3]))
    assert abs(runs[-1]["ratio"] - vertex_slope/vertex) < 1e-4
    assert abs(runs[-1]["virtual_shift_coefficient"] - virtual_sum) < 1e-4
    return dict(conditional_closed_empty=p0, conditional_closed_occupied=p1, bare_coherence_factor=overlap2,
                bond_vertex=vertex, uniform_spatial_detuning_derivative=vertex_slope,
                ratio_predicted=vertex_slope/vertex, native_virtual_coefficient=virtual_sum,
                induced_bond_repulsion_over_t_squared=2*virtual_sum, runs=runs,
                reference_open_capacity=(1-(p0+p1)/2)*np.log(2))


def main():
    output = {}
    for sites, hopping in [(1, 0), (2, 0.025), (2, 0.05)]:
        ham, obs, indices = matrices(sites, hopping)
        reference = equilibrium(ham, obs, indices, 1)
        summary = sector_summary(reference, sites)
        summary["hopping"] = hopping
        summary["finite_sources"] = [compare_lifts(ham, obs, indices, reference, name, bias, fixed)
                                     for fixed in [False, True] if sites > 1 or not fixed
                                     for name, bias in [("matter", .12), ("energy", .12), ("energy", .06)]]
        output[f"sites_{sites}_hopping_{hopping}"] = summary
    ham, obs, indices = matrices(1, 0)
    output["one_site_cooling"] = [dict(beta=x, **sector_summary(equilibrium(ham, obs, indices, x), 1))
                                  for x in [1, 4, 10, 25, 50]]
    p = 0.5 * (1 - 0.35 / np.hypot(.35, .8))
    output["vacuum"] = dict(p_closed=p, open_capacity=(1-p)*np.log(2),
                            uniform_hopping_bound=.70/(6*1.82))
    output["half_filled_bond"] = half_filled_bond()
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    with threadpool_limits(limits=1):
        data = main()
    serial = json.dumps(data, indent=2, allow_nan=False) + "\n"
    if args.write:
        Path(__file__).with_name("sewing.json").write_text(serial, encoding="utf-8")
    else:
        print(serial, end="")
