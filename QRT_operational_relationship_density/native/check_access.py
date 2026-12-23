"""Native controller multiplicity, four-edge rotor Schmidt readout, and recoil dynamics."""
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'QRT_common_state_sector' / 'code'))
from controller import AMP, PORTS, one_edge


def entropy(probabilities):
    p = np.asarray(probabilities)
    p = p[p > 0]
    return float(-p @ np.log(p))


def sharp_channel():
    dimension = 8
    labels = np.arange(dimension)
    differences = (labels[None, :] - labels[:, None]) % dimension
    offset = 3
    edge = one_edge(PORTS[0])
    energies, vectors = np.linalg.eigh(edge)
    inputs = (np.eye(8)[:, 0] + 1j*np.eye(8)[:, 4]) / np.sqrt(2)
    results = []
    reference = None
    for probabilities in (np.ones(dimension) / dimension, np.array([.5, .3, .2, 0, 0, 0, 0, 0]), np.eye(dimension)[0]):
        clock = np.zeros((dimension, dimension), complex)
        clock[labels, (labels + offset) % dimension] = np.sqrt(probabilities)
        state = clock[:, :, None] * inputs
        dt = 2*np.pi / dimension
        gain = 1 + AMP*np.cos(dt*(differences + .5))
        step = np.exp(-1j*dt*gain[:, :, None]*energies)
        for _ in range(3):
            state = np.roll(((state @ vectors.conj())*step) @ vectors.T, 1, axis=1)
        matrix = state.reshape(-1, 8).T
        matter = matrix @ matrix.conj().T
        if reference is None:
            reference = matter
        left = state.reshape(dimension, -1)
        cut_entropy = entropy(np.linalg.eigvalsh(left @ left.conj().T))
        trace_distance = float(abs(np.linalg.eigvalsh(matter - reference)).sum()/2)
        assert trace_distance < 1e-12 and abs(cut_entropy-entropy(probabilities)) < 1e-12
        results.append(dict(left_entropy=cut_entropy, matter_distance_from_bell=trace_distance))
    return results


SINGLE_K = np.arange(-2, 3)
PACKET = np.exp(-SINGLE_K**2 / 3 - .6j*SINGLE_K)
PACKET /= np.linalg.norm(PACKET)
BOOST = 5
INERTIA = 4


def four_bond_schmidt(equal_prob):
    # For each nonzero computational amplitude retain the full physical labels
    # on both sides. Verify one-to-one Schmidt matching before taking entropy.
    left_records, right_records = {}, set()
    sign_marginals = np.zeros((4, 2))
    edge_spectra = np.zeros((4, 2, len(SINGLE_K)))
    for a, b in product((-1, 1), repeat=2):
        signs = np.array([a, -a, b, -b])
        branch = (equal_prob if a == b else 1 - equal_prob) / 2
        assert 2 * BOOST * signs.sum() == 0
        for e, sign in enumerate(signs):
            sign_marginals[e, (sign+1)//2] += branch
        for indices in product(range(len(SINGLE_K)), repeat=4):
            k = SINGLE_K[list(indices)]
            left = tuple(-k + BOOST*signs)
            right = tuple(k + BOOST*signs)
            assert left not in left_records and right not in right_records
            probability = float(branch*np.prod(np.abs(PACKET[list(indices)])**2))
            left_records[left] = probability
            right_records.add(right)
            for e, sign in enumerate(signs):
                edge_spectra[e, (sign+1)//2, indices[e]] += probability
    assert np.max(abs(sign_marginals-.5)) < 1e-13
    np.testing.assert_allclose(edge_spectra, np.broadcast_to(.5*abs(PACKET)**2,edge_spectra.shape), atol=1e-13)
    values = list(left_records.values())
    assert abs(sum(values)-1) < 1e-13
    result = entropy(values)
    prediction = 4*entropy(abs(PACKET)**2) + np.log(2) + entropy([equal_prob,1-equal_prob])
    assert abs(result-prediction) < 1e-13
    return dict(probability_signs_equal=equal_prob, regional_controller_entropy=result,
                left_schmidt_rank=len(values), largest_one_end_probability_error=float(np.max(abs(edge_spectra-.5*abs(PACKET)**2))))


def recoil_channels(radius):
    # Use the two *physical* momenta to construct each kinetic term directly.
    k = np.arange(-radius, radius+1)
    amp = np.zeros(len(k), complex)
    amp[np.isin(k,SINGLE_K)] = PACKET
    edge = one_edge(PORTS[0])
    rest = .95*np.kron(np.eye(2),np.diag([1,1,-1,-1]))
    relative_cos = sparse.diags([.5,.5],[-1,1],shape=(len(k),len(k)))
    interaction = sparse.kron(sparse.eye(len(k)),rest+edge) + AMP*sparse.kron(relative_cos,edge)
    spin = (np.eye(8)[0]+1j*np.eye(8)[5])/np.sqrt(2)
    input_state = np.kron(amp,spin)
    reference = None
    results = []
    time = np.pi / 2
    for sign in (0,1,-1):
        left, right = -k+sign*BOOST,k+sign*BOOST
        kinetic = (left**2 + right**2)/(4*INERTIA)
        ham = (interaction + sparse.kron(sparse.diags(kinetic),np.eye(8))).tocsr()
        state = expm_multiply((-1j*time)*ham, input_state)
        state = state.reshape(len(k),8)
        if sign == 0:
            reference = state
        unboosted = state*np.exp(1j*time*(sign*BOOST)**2/(2*INERTIA))
        err = np.linalg.norm(unboosted-reference)
        rho = state.T @ state.conj()
        ref_rho = reference.T @ reference.conj()
        distance = abs(np.linalg.eigvalsh(rho-ref_rho)).sum()/2
        # Conditional on both the angular-momentum label and the outgoing port.
        boundary_prob = np.sum(abs(state[[0,-1]])**2)
        relative_momentum_change = np.sum(k[:,None]*abs(state)**2)-k@(abs(amp)**2)
        assert max(err,distance) < 1e-11 and boundary_prob < 1e-15
        results.append(dict(sign=sign, predicted_common_energy_shift=(sign*BOOST)**2/(2*INERTIA),
                            joint_vector_error_after_common_phase=float(err), matter_trace_distance=float(distance),
                            relative_momentum_change=float(relative_momentum_change), cutoff_endpoint_probability=float(boundary_prob)))
    return results


def main():
    samples = [four_bond_schmidt(p) for p in (.125,.25,.375)]
    step = 1e-5
    slope = (four_bond_schmidt(.25+step)['regional_controller_entropy']-four_bond_schmidt(.25-step)['regional_controller_entropy'])/(2*step)
    assert abs(slope-np.log(3)) < 2e-8
    recoil = {str(radius):recoil_channels(radius) for radius in (12,16)}
    assert abs(recoil['12'][0]['relative_momentum_change']-recoil['16'][0]['relative_momentum_change']) < 1e-11
    result = dict(sharp_records=sharp_channel(), rotor_four_bond=samples, entropy_slope_at_quarter=slope,
                  predicted_slope_at_quarter=float(np.log(3)), rotor_one_edge_by_cutoff=recoil,
                  parameters=dict(initial_relative_k=SINGLE_K.tolist(),boost=BOOST,inertia=INERTIA,coupling=AMP,time=float(np.pi/2)))
    path = HERE/'access_results.json'
    path.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print(f'Conditional entropy slope {slope:.10f}; predicted {np.log(3):.10f}')
    print('Native one-edge recoil:',recoil['16'][0]['relative_momentum_change'])


if __name__ == '__main__':
    main()
