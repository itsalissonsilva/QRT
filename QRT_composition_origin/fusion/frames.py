"""Finite-group docking, physical price reconstruction, and static ground-state tests."""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import argparse
import json
import math
import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh, spsolve


GROUP = list(permutations(range(3)))
ORDER = len(GROUP)


def multiply(left, right):
    return tuple(left[r] for r in right)


def group_filter():
    """Build a nonuniform central charge filter from an S3 character table."""
    left_ops = []
    characters = []
    for elem in GROUP:
        op = np.zeros((ORDER, ORDER))
        for i, word in enumerate(GROUP):
            op[GROUP.index(multiply(elem, word)), i] = 1
        left_ops.append(op)
        fixed = sum(i == j for i, j in enumerate(elem))
        chars = [1, -1 if fixed == 1 else 1, fixed - 1]
        characters.append(chars)
    energies = [0.3, 1.1, -0.2]
    dims = [1, 1, 2]
    reports = []
    for n in (1, 2):
        size = ORDER ** n
        ops = left_ops if n == 1 else [np.kron(op, op) for op in left_ops]
        projectors = [
            sum(chars[k] * op for chars, op in zip(characters, ops)) * dim / ORDER
            for k, dim in enumerate(dims)
        ]
        assert np.allclose(sum(projectors), np.eye(size))
        for proj in projectors:
            assert np.allclose(proj @ proj, proj)
        filt = sum(math.exp(-energy) * p for energy, p in zip(energies, projectors))
        tr = np.trace(filt)
        weights = np.linalg.eigvalsh(filt / tr)
        entropy = -float(weights @ np.log(weights))
        reports.append(dict(registers=n, trace=float(tr), entropy=entropy,
                            probabilities=[float(np.trace(p @ filt) / tr) for p in projectors]))
    assert abs(reports[1]['trace'] / reports[0]['trace'] - ORDER) < 1e-12
    assert abs(reports[1]['entropy'] - reports[0]['entropy'] - np.log(ORDER)) < 1e-12
    return reports


def simplex_geometry(edge):
    centers = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) * edge / math.sqrt(8)
    vertices = centers.sum(axis=0) - 3 * centers
    side = np.linalg.norm(vertices[0] - vertices[1])
    area = np.linalg.norm(np.cross(vertices[1] - vertices[0], vertices[2] - vertices[0])) / 2
    volume = abs(np.linalg.det(vertices[1:] - vertices[0])) / 6
    assert np.allclose([side, area, volume],
                       [3 * edge, side**2 * math.sqrt(3) / 4, side**3 / (6 * math.sqrt(2))])
    return float(side), float(area), float(volume)


def mesh(tets, area, volume):
    all_faces = Counter(tuple(sorted(f)) for tet in tets for f in combinations(tet, 3))
    assert max(all_faces.values()) == 2
    surface = [f for f, count in all_faces.items() if count == 1]
    boundary_edges = Counter(e for f in surface for e in combinations(f, 2))
    assert set(boundary_edges.values()) == {2}
    vertices = {v for f in surface for v in f}
    assert len(vertices) - len(boundary_edges) + len(surface) == 2
    edges = Counter(tuple(sorted(e)) for tet in tets for e in combinations(tet, 2))
    interior = {str(edge): float(2 * math.pi - count * math.acos(1/3))
                for edge, count in edges.items() if edge not in boundary_edges}
    return dict(boundary_faces=len(surface), boundary_area=len(surface)*area,
                proper_volume=len(tets)*volume, interior_deficits=interior,
                open_ports=sorted(surface))


def kinetics(translation_rate, docking_rate):
    """Local reversible moves on two newly released relative group elements."""
    n = 1 + ORDER**2
    ham = np.zeros((n, n))

    def connect(i, j, rate):
        ham[i, i] += rate
        ham[j, j] += rate
        ham[i, j] -= rate
        ham[j, i] -= rate

    words = list(product(GROUP, repeat=2))
    for i, word in enumerate(words):
        for position in range(2):
            for generator in ((1, 0, 2), (0, 2, 1)):
                target = list(word)
                target[position] = multiply(word[position], generator)
                j = words.index(tuple(target))
                if j > i:
                    connect(i + 1, j + 1, translation_rate)
    connect(0, 1, docking_rate)
    assert np.allclose(ham.sum(axis=1), 0)
    return ham


def response(ham, theta, gate):
    perturbed = ham - theta * gate
    energies, states = np.linalg.eigh(perturbed)
    state = states[:, 0]
    return energies, states, float(state @ gate @ state)


def susceptibility(ham, gate, step=1e-5):
    energies, vecs, probability = response(ham, 0, gate)
    elements = vecs[:, 1:].T @ gate @ vecs[:, 0]
    spectral_sum = float(2 * (elements ** 2 / (energies[1:] - energies[0])).sum())
    slope = (response(ham, step, gate)[2] - response(ham, -step, gate)[2]) / (2 * step)
    assert abs(spectral_sum - slope) < 3e-8
    return probability, spectral_sum, float(energies[1] - energies[0])


def three_locations():
    """Binary frame carrier, three shape volumes, two material source directions."""
    _, area, volume = simplex_geometry(2.0)
    core = [(0, 1, 2, 4), (0, 1, 3, 4), (0, 2, 3, 4), (1, 2, 4, 5)]
    guests = [(0, 1, 2, 3), (0, 1, 2, 5), (1, 4, 5, 6)]
    geometries = [mesh(core + [guest], area, volume) for guest in guests]
    counts = np.array([g['boundary_faces'] for g in geometries])
    assert list(counts) == [6, 8, 10]
    assert len({g['proper_volume'] for g in geometries}) == 1
    words = [(x, w) for x in range(3) for w in range(4**x)]
    n = len(words)
    ham = np.zeros((n, n))

    def connect(left, right, rate):
        i, j = words.index(left), words.index(right)
        ham[i, i] += rate
        ham[j, j] += rate
        ham[i, j] -= rate
        ham[j, i] -= rate

    for x, w in words:
        for bit in range(2*x):
            other = w ^ (1 << bit)
            if other > w:
                connect((x, w), (x, other), 0.47)
        if x < 2:
            connect((x, w), (x+1, w), 0.91)
    shape = np.array([x for x, _ in words])
    gates = [np.diag((shape == j).astype(float)) for j in range(3)]
    def probs(delta):
        psi = np.linalg.eigh(ham - delta)[1][:, 0]
        return np.array([psi @ gate @ psi for gate in gates])
    p0 = probs(np.zeros_like(ham))
    assert np.allclose(p0, np.array([1, 4, 16])/21)
    step = 1e-5
    response_matrix = np.array([(probs(step*gate)-probs(-step*gate))/(2*step)
                                for gate in gates[1:]]).T
    assert np.allclose(response_matrix[1:], response_matrix[1:].T)
    assert np.linalg.det(response_matrix[1:]) > 0.01
    modular = -np.log(p0) @ response_matrix
    geometry = np.log(2)*counts @ response_matrix
    assert np.allclose(modular + geometry, 0, atol=1e-9)
    return dict(group="Z2", boundary_faces=counts.tolist(), equal_volume=5*volume,
                flat_eta=math.log(2)/area, shape_probabilities=p0.tolist(),
                shape_response_to_two_sources=response_matrix.tolist(),
                modular=modular.tolist(), eta_d_area=geometry.tolist())


def same_group_holdout():
    """Retain the original group, all service prices and the same kinetic rates."""
    branches = [list(product(range(ORDER), repeat=2*x)) for x in range(3)]
    words = [(x, w) for x, branch in enumerate(branches) for w in branch]
    labels = {entry: i for i, entry in enumerate(words)}
    rows, cols, entries = [], [], []
    def connect(i, j, rate):
        rows.extend((i, j, i, j))
        cols.extend((i, j, j, i))
        entries.extend((rate, rate, -rate, -rate))
    generators = ((1, 0, 2), (0, 2, 1))
    moves = {i: [GROUP.index(multiply(g, elem)) for g in generators]
             for i, elem in enumerate(GROUP)}
    for i, (x, word) in enumerate(words):
        for pos, value in enumerate(word):
            for new in moves[value]:
                j = labels[x, word[:pos] + (new,) + word[pos+1:]]
                if j > i:
                    connect(i,j,0.37)
        if x < 2:
            connect(i, labels[x+1, word+(0,0)], 0.81)
    size = len(words)
    ham = coo_matrix((entries, (rows, cols)), shape=(size,size)).tocsr()
    shape = np.array([x for x, _ in words])
    gates = np.array([shape == x for x in range(3)], dtype=float)
    p0 = gates.mean(axis=1)
    forces = (gates - p0[:, None]) / math.sqrt(size)
    pred = 2 * forces[:, 1:] @ spsolve(ham[1:,1:], forces[1:,1:].T)
    def probabilities(bias):
        _, state = eigsh(ham-diags(bias), k=1, which='SA', tol=2e-13,
                         v0=np.ones(size)/math.sqrt(size))
        return gates @ (state[:, 0]**2)
    step = 3e-5
    finite = np.array([(probabilities(step*g)-probabilities(-step*g))/(2*step)
                        for g in gates[1:]]).T
    assert np.max(np.abs(finite-pred)) < 3e-8
    assert np.linalg.det(pred[1:]) > 0
    modular = -np.log(p0) @ pred
    geometry = np.log(ORDER)*np.array([6,8,10]) @ pred
    assert np.allclose(modular + geometry, 0, atol=1e-12)
    return dict(group="S3", factored_words=size, shape_probabilities=p0.tolist(),
                virtual_susceptibility=pred.tolist(), finite_differences=finite.tolist(),
                modular=modular.tolist(), eta_d_area=geometry.tolist())


def run():
    half_log = math.log(2)/(2*math.log(ORDER))
    center_edge = 4 * half_log
    side, area, volume = simplex_geometry(center_edge)
    core = [(0, 1, 2, 3), (0, 1, 3, 4), (0, 1, 4, 5)]
    ring = mesh(core + [(0, 1, 5, 2)], area, volume)
    arm = mesh(core + [(0, 2, 3, 6)], area, volume)
    assert (ring['boundary_faces'], arm['boundary_faces']) == (8, 10)
    assert len(ring['interior_deficits']) == 1 and not arm['interior_deficits']
    old, new = set(ring['open_ports']), set(arm['open_ports'])
    carried = {(0, 2, 3): (2, 3, 6), (1, 2, 5): (0, 1, 5), (0, 2, 5): (0, 2, 6)}
    assert set(carried) == old - new
    assert new - old - set(carried.values()) == {(0, 3, 6), (0, 1, 2)}
    assert all(len(set(a) & set(b)) == 2 for a, b in carried.items())
    gate = np.diag([0.0] + [1.0] * ORDER**2)
    expected = ORDER**2 / (1 + ORDER**2)
    eta = math.log(ORDER)/area
    tests = []
    for hop, dock in [(0.37, 0.81), (0.74, 0.81), (0.37, 1.62)]:
        ham = kinetics(hop, dock)
        p, chi, gap = susceptibility(ham, gate)
        assert abs(p - expected) < 2e-13 and chi > 0
        area_slope = (arm['boundary_area'] - ring['boundary_area']) * chi
        modular_slope = math.log((1-p)/p) * chi
        assert abs(modular_slope + eta * area_slope) < 1e-12
        tests.append(dict(frame_rate=hop, docking_rate=dock, p_arm=p, gap=gap,
                          d_p_d_source=chi, d_area=area_slope, d_modular=modular_slope,
                          eta_d_area=eta*area_slope))
    ham = kinetics(0.37, 0.81)
    detuned = []
    for bias in [0.05, 0.15]:
        p, chi, _ = susceptibility(ham - bias*gate, gate)
        defect = (math.log((1-p)/p) + 2*math.log(ORDER)) * chi
        assert abs(defect) > 1e-4
        detuned.append(dict(material_bias=bias, p=p, defect=defect))
    return dict(group="S3", fixed_probe="binary Bell", xi=1, price_per_center_edge=center_edge,
                outer_edge=side, face_area=area, tetra_volume=volume, flat_eta=eta,
                clusters={"ring":ring, "arm":arm}, nonuniform_global_charge=group_filter(),
                quantum_static_sources=tests, biased_ground_control=detuned,
                three_location_holdout=three_locations(), same_group_holdout=same_group_holdout())


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    path = Path(__file__).with_name('frames.json')
    data = run()
    if args.check:
        saved = json.loads(path.read_text(encoding='utf-8'))
        for i, row in enumerate(data['quantum_static_sources']):
            assert abs(row['d_modular'] - saved['quantum_static_sources'][i]['d_modular']) < 1e-10
        print('Passed frame group, price geometry, mesh, vacuum, response and detuning checks.')
    else:
        path.write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8')

