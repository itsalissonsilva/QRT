"""Direct four-orbital charging-island experiment with a matter-only preparation and fixed echo."""
from pathlib import Path
import json

import numpy as np
from scipy.linalg import expm, polar
from scipy.special import xlogy

from return_transfer import fock_modes


def one_body_in_fock(h, modes):
    return sum(h[i, j] * ci.conj().T @ cj
               for i, ci in enumerate(modes) for j, cj in enumerate(modes))


def retarded_car(psi, modes, evolution):
    time_modes = evolution.conj().T @ modes @ evolution
    return np.array([[np.vdot(psi, (ci @ cj.conj().T + cj.conj().T @ ci) @ psi)
                      for cj in modes] for ci in time_modes])


def first_moment(psi, modes, h_many):
    commutators = modes @ h_many - h_many @ modes
    return np.array([[np.vdot(psi, (ci @ cj.conj().T + cj.conj().T @ ci) @ psi)
                      for cj in modes] for ci in commutators])


def covariance(psi, modes):
    removed = modes @ psi
    return removed @ removed.conj().T


def run():
    modes = fock_modes(4)
    h = np.array([[-.9, .17j, -.64, .13+.24j], [-.17j, -.34, -.31j, -.91],
                  [-.64, .31j, .44, -.26], [.13-.24j, -.91, -.26, .8]])
    orbital = one_body_in_fock(h, modes)
    number = one_body_in_fock(np.eye(4), modes)
    filling, u = 2, 1.43
    deviation = number - filling*np.eye(16)
    charge = u/2 * deviation @ deviation
    h_many = orbital + charge
    energies, eigenbasis = np.linalg.eigh(h_many)
    vacuum = eigenbasis[:, 0]
    np.testing.assert_allclose(number@vacuum, filling*vacuum, atol=1e-13)
    hop = modes[2].conj().T @ modes[0] + .6*modes[3].conj().T @ modes[1]
    n0, n1 = (modes[i].conj().T @ modes[i] for i in (0, 1))
    matter_pulse = 1j*(hop-hop.conj().T) + .73*n0@n1
    bank = expm(-.21j*matter_pulse) @ vacuum
    t_star = np.pi/u
    prepare = [vacuum, bank]
    p = [covariance(psi, modes) for psi in prepare]
    x = [v[2:, :2] for v in p]
    polar_parts = [polar(v) for v in x]
    change_x = x[1]-x[0]
    rows = []
    for t in (.17, .91, t_star, 1.42*t_star):
        evolution = expm(-1j*t*h_many)
        physical = [retarded_car(psi, modes, evolution) for psi in prepare]
        expected = [expm(-1j*t*h) @ (np.exp(-.5j*u*t)*(np.eye(4)-v)+np.exp(.5j*u*t)*v)
                    for v in p]
        rows.append(dict(delay=t,
                         full_matrix_error=max(float(np.linalg.norm(a-b)) for a,b in zip(physical,expected)),
                         response_change_norm=float(np.linalg.norm(physical[1]-physical[0]))))
    echo = expm(-.5j*t_star*(charge-orbital)) @ expm(-.5j*t_star*h_many)
    transfer = [retarded_car(psi, modes, echo)[2:, :2] for psi in prepare]
    moment = [first_moment(psi, modes, h_many)[2:, :2] for psi in prepare]
    occupations, reference_basis = np.linalg.eigh(p[0][:2, :2])
    scores = np.log((1-occupations)/occupations)/(1-2*occupations)
    def entropy_and_return(strength):
        psi = expm(-1j*strength*matter_pulse) @ vacuum
        bipartite = psi.reshape(4,4)
        probabilities = np.maximum(np.linalg.eigvalsh(bipartite.T @ bipartite.conj()),0.)
        entropy = -np.sum(xlogy(probabilities, probabilities))
        readout = retarded_car(psi, modes, echo)[2:, :2] @ reference_basis
        normalized = np.real(np.diag(readout.conj().T @ readout))/4
        return float(entropy), normalized
    step = 1.e-5
    plus,minus = (entropy_and_return(s) for s in (step,-step))
    c_ent = -(plus[0]-minus[0])/(2*step)
    c_echo = -scores @ (plus[1]-minus[1])/(2*step)
    # Disjoint native density contacts, without a fixed charge for either pair.
    occupations_fock = modes.conj().transpose(0,2,1) @ modes
    active_pairs = [(0,2),(1,3)]
    pair_h = u*sum(occupations_fock[i] @ occupations_fock[j] for i,j in active_pairs)
    local_unitary = expm(-1j*t_star*pair_h)
    local_errors, inactive_signal = [], []
    for psi, expected in zip(prepare, p):
        measured = retarded_car(psi,modes,local_unitary)
        for i,j in active_pairs:
            local_errors.append(abs(measured[i,j]-2*expected[i,j]))
            local_errors.append(abs(measured[j,i]-2*expected[j,i]))
        inactive_signal.extend(abs(measured[i,j]) for i,j in [(0,1),(0,3),(1,2),(2,3)])
    levels = np.linalg.eigvalsh(h)
    record = dict(U=u, filling=filling, echo_time=t_star,
                  many_body_gap=float(energies[1]-energies[0]),
                  release_frequency_support=sorted([float(v+sgn*u/2) for v in levels for sgn in (-1,1)]),
                  covariance_change=float(np.linalg.norm(change_x)),
                  isometry_change=float(np.linalg.norm(polar_parts[1][0]-polar_parts[0][0])),
                  positive_factor_change=float(np.linalg.norm(polar_parts[1][1]-polar_parts[0][1])),
                  post_pulse_covariance_idempotency_error=float(np.linalg.norm(p[1]@p[1]-p[1])),
                  vacuum_occupations=occupations.tolist(), vacuum_scores=scores.tolist(),
                  tangent_step=step, completion_from_entropy=float(c_ent), completion_from_echo=float(c_echo),
                  local_matched_contact_error=float(max(local_errors)), inactive_signal=float(max(inactive_signal)),
                  echo_error=max(float(np.linalg.norm(a-2j*b)) for a,b in zip(transfer,x)),
                  moment_change_error=float(np.linalg.norm(moment[1]-moment[0]+u*change_x)), delays=rows)
    assert max(v["full_matrix_error"] for v in rows)<1e-13
    assert max(record["echo_error"],record["moment_change_error"])<1e-13
    assert min(record["isometry_change"],record["positive_factor_change"])>.05
    assert record["post_pulse_covariance_idempotency_error"]>1e-7
    assert abs(c_ent)>1.e-2 and abs(c_ent-c_echo)<1e-8
    assert max(max(local_errors),max(inactive_signal))<1e-14
    return record


if __name__ == "__main__":
    result = run()
    print(json.dumps(result,indent=2))
    Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
