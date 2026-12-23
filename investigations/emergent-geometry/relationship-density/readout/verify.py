"""Exact small-sheet test of recovering stored bond information (natural logs)."""

import json
from itertools import product
from math import comb
from pathlib import Path

import numpy as np


def binary_entropy(probabilities):
    p = np.clip(np.asarray(probabilities), 0, 1)
    nonzero = p[p > 0]
    below_one = p[p < 1]
    return -np.sum(nonzero * np.log(nonzero)) - np.sum((1 - below_one) * np.log1p(-below_one))


def entropy(rho):
    weights = np.linalg.eigvalsh(rho)
    assert weights.min() > -1e-11
    weights = weights[weights > 1e-14]
    return float(-weights @ np.log(weights))


def fourier_matrix(length):
    sites = np.arange(length)
    return np.exp(-2j * np.pi * np.outer(sites, sites) / length) / np.sqrt(length)


def lift_to_occupations(matrix, configurations):
    occupied = [np.flatnonzero(bits) for bits in configurations]
    lifted = np.zeros((len(occupied), len(occupied)), dtype=complex)
    for target, rows in enumerate(occupied):
        for source, cols in enumerate(occupied):
            if len(rows) == len(cols):
                lifted[target, source] = np.linalg.det(matrix[np.ix_(rows, cols)])
    return lifted


def read_state(lifted, configurations, rank, overlap):
    # Indices are inside, outside, pointer. Opposite sorters are complex conjugates.
    total_dim = len(configurations)
    tagged = configurations[:, 0].astype(bool)
    pointer_zero = np.where(tagged, overlap, 1.)
    pointer_one = tagged * np.sqrt(1 - overlap**2)
    vectors = np.stack([(lifted * amplitudes) @ lifted.conj().T
                        for amplitudes in (pointer_zero, pointer_one)], axis=-1)
    selected_dim = 2**rank
    discarded_dim = total_dim // selected_dim
    psi = vectors.reshape(selected_dim, discarded_dim,
                          selected_dim, discarded_dim, 2) / np.sqrt(total_dim)
    dm_matrix = psi.transpose(0, 4, 1, 2, 3).reshape(selected_dim * 2, -1)
    rho_dm = dm_matrix @ dm_matrix.conj().T
    rho_d = np.trace(rho_dm.reshape(selected_dim, 2, selected_dim, 2), axis1=1, axis2=3)
    rho_m = np.trace(rho_dm.reshape(selected_dim, 2, selected_dim, 2), axis1=0, axis2=2)
    # Contract with the normalized maximally entangled ket of the two outputs.
    projected = np.einsum('abadm->bdm', psi) / np.sqrt(selected_dim)
    return {'output_entropy': entropy(rho_d), 'pointer_entropy': entropy(rho_m),
            'output_given_pointer': entropy(rho_dm) - entropy(rho_m),
            'matched_output_bell_fidelity': float(np.vdot(projected, projected).real)}


def complete_site_record(lifted, configurations, aperture, rank):
    # Each record labels a known input basis ket. The two sides remain separable
    # after the pointer is ignored. Check the resulting mixture from both sorts.
    dim = 2**rank
    site_dim = len(configurations)
    rho_pair = np.zeros((dim * dim, dim * dim), complex)
    conditional_entropy = 0.
    prediction = 0.
    for index, bits in enumerate(configurations):
        psi = lifted[:, index].reshape(dim, -1)
        marginal = psi @ psi.conj().T
        rho_pair += np.kron(marginal, marginal.conj()) / site_dim
        conditional_entropy += entropy(marginal) / site_dim
        occupations = np.linalg.eigvalsh((aperture * bits) @ aperture.conj().T)
        prediction += binary_entropy(occupations) / site_dim
    partial_transpose = rho_pair.reshape(dim, dim, dim, dim).transpose(0, 3, 2, 1)
    eigenvalues = np.linalg.eigvalsh(partial_transpose.reshape(dim * dim, dim * dim))
    assert abs(conditional_entropy - prediction) < 2e-12
    assert eigenvalues.min() > -1e-13
    lower_bound = rank * np.log(2) * (1 - rank / aperture.shape[1])
    upper_bound = rank * np.log(2) - rank**2 / (2 * aperture.shape[1])
    assert lower_bound - 1e-12 <= conditional_entropy <= upper_bound + 1e-12
    return {'output_given_all_site_labels': conditional_entropy,
            'independent_slater_calculation': prediction,
            'analytic_lower_bound': lower_bound, 'analytic_upper_bound': upper_bound,
            'output_pair_negativity': float(-sum(eigenvalues[eigenvalues < 0]))}


def main():
    # The first three rows are the zero transverse momentum and the lowest pair
    # of opposite transverse momenta on a square-mesh 2 x 3 periodic sheet.
    surface_shape = (2, 3)
    sorter = np.kron(fourier_matrix(2), fourier_matrix(3))
    sites = len(sorter)
    configurations = np.array(list(product((0, 1), repeat=sites)))
    lifted = lift_to_occupations(sorter, configurations)
    unitarity_error = float(np.linalg.norm(lifted @ lifted.conj().T - np.eye(2**sites)))
    assert unitarity_error < 1e-12
    checks = []
    for rank in (1, 3, 4, 6):
        aperture = sorter[:rank]
        f = np.linalg.norm(aperture[:, 0])**2
        for overlap in (1., .6, 0.):
            values = read_state(lifted, configurations, rank, overlap)
            mu = np.sqrt(overlap**2 + (1 - overlap**2) * f**2)
            predicted = (rank * np.log(2) - binary_entropy((1 + overlap) / 2)
                         + binary_entropy((1 + mu) / 2))
            assert abs(values['output_given_pointer'] - predicted) < 2e-12
            assert abs(values['output_entropy'] - rank * np.log(2)) < 2e-12
            if overlap == 1.:
                assert abs(values['matched_output_bell_fidelity'] - 1) < 2e-12
            checks.append(dict(rank=rank, overlap=overlap, recorded_mode_weight=f,
                               predicted_conditional_entropy=predicted, **values))
    data = {'units': 'nats', 'sheet_shape': surface_shape,
            'fock_sorter_unitarity_frobenius_error': unitarity_error, 'rows': checks,
            'rank_three_complete_site_record': complete_site_record(
                lifted, configurations, sorter[:3], 3)}
    # With one open Fourier mode its conditional occupation is K/N for a known
    # site pattern of weight K. This permits exact binomial averaging on large sheets.
    data['rank_one_complete_site_record'] = []
    for sheet_size in (4, 16, 64, 256):
        expectation = sum(comb(sheet_size, k) / 2**sheet_size * binary_entropy(k / sheet_size)
                          for k in range(sheet_size + 1))
        assert np.log(2) * (1 - 1 / sheet_size) <= expectation <= np.log(2) - 1 / (2 * sheet_size)
        data['rank_one_complete_site_record'].append({'sites': sheet_size,
            'output_given_all_site_labels': expectation, 'fraction_of_bell_value': expectation / np.log(2)})
    target = Path(__file__).with_name('results.json')
    target.write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'rank_three': [r for r in checks if r['rank'] == 3],
                      'all_sites_recorded': data['rank_three_complete_site_record']}, indent=2))


if __name__ == '__main__':
    main()
