"""Small mathematical controls and read-only WP-X evidence inspection.

No prior-package modules are imported or executed. Writes stay in WPX2/data.
These are normalization/counterexample checks, not a physical 3D model.
"""
from pathlib import Path
import hashlib
import itertools
import json
import math
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OLD = ROOT.parent / 'WP-X_common_physical_realization'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inspect_baseline():
    files = {}
    total_checks = 0
    for path in sorted((OLD / 'data').glob('*.json')):
        value = json.loads(path.read_text(encoding='utf-8'))
        checks = value.get('checks', []) if isinstance(value, dict) else []
        names = [item['name'] for item in checks]
        assert len(names) == len(set(names)), path.name
        assert all(item['passed'] is True for item in checks), path.name
        total_checks += len(checks)
        files[path.name] = {'sha256': sha(path), 'bytes': path.stat().st_size,
                            'named_checks_inspected': len(checks)}
    g = json.loads((OLD / 'data/geometry_reproduction.json').read_text())
    assert len(g['records']) == 32
    assert all(len(r['cells']) == 3 and r['service_gap'] > 0 for r in g['records'])
    assert all(abs(r['geometric_valuation'] - (r['Q'] + r['Q_boundary']) /
                   (2 * math.pi)) < 1e-11 for r in g['records'])
    for name, digest in g['source_sha256'].items():
        assert sha(OLD / 'code' / name) == digest
    frozen = sha(OLD / 'FROZEN_MODEL_v1.md')
    assert frozen == g['frozen_sha256']
    runtime = json.loads((OLD / 'data/model_runtime.json').read_text())
    assert runtime['state_file_sha256'] == sha(OLD / 'data/model_state.npz')
    with np.load(OLD / 'data/model_state.npz', allow_pickle=False) as archive:
        arrays = {key: np.array(archive[key]) for key in archive.files}
    for array in arrays.values():
        if np.issubdtype(array.dtype, np.number):
            assert np.isfinite(array).all()
    rho = arrays['sigma']
    assert rho.shape == arrays['H'].shape == (512, 512)
    assert str(arrays['freeze_hash']) == frozen
    assert np.max(abs(rho - rho.T)) < 1e-13
    assert abs(np.trace(rho) - 1) < 1e-12
    assert np.linalg.eigvalsh(rho)[0] > 0
    assert np.linalg.norm(arrays['H'] @ rho - rho @ arrays['H']) < 1e-11
    return {'scope': 'Read all WP-X data JSON and every saved numerical array; '
                     'validate saved checks and selected invariants without rerunning old programs.',
            'files': files, 'saved_checks_inspected': total_checks,
            'geometry_records': 32, 'geometry_cells': 96,
            'frozen_sha256': frozen, 'model_state_sha256': sha(OLD / 'data/model_state.npz'),
            'array_shapes': {k: list(v.shape) for k, v in arrays.items()},
            'all_inspection_assertions_passed': True}


def directional_mean_width(points, nz=256, nphi=512):
    z, w = np.polynomial.legendre.leggauss(nz)
    phi = (np.arange(nphi) + 0.5) * 2 * math.pi / nphi
    radius = np.sqrt(1 - z[:, None] ** 2)
    directions = np.stack([radius * np.cos(phi), radius * np.sin(phi),
                           np.broadcast_to(z[:, None], (nz, nphi))], axis=-1)
    projections = directions @ np.array(points, dtype=float).T
    widths = projections.max(axis=-1) - projections.min(axis=-1)
    return float(np.dot(w, widths.mean(axis=1)))  # 2 times spherical expectation


def tetra_width(points):
    x = np.array(points, dtype=float)
    result = 0.0
    for i, j in itertools.combinations(range(4), 2):
        k, l = [a for a in range(4) if a not in (i, j)]
        edge = x[j] - x[i]
        normal1 = np.cross(edge, x[k] - x[i])
        normal2 = np.cross(edge, x[l] - x[i])
        # These two normals have the same directed edge convention;
        # their angle is the interior dihedral.
        theta = math.acos(np.clip(np.dot(normal1, normal2) /
                                 np.linalg.norm(normal1) / np.linalg.norm(normal2), -1, 1))
        result += np.linalg.norm(edge) * (math.pi - theta) / (2 * math.pi)
    return float(result)


def main():
    checks = []

    def check(name, passed, evidence=None):
        assert name not in [item['name'] for item in checks]
        checks.append({'name': name, 'passed': bool(passed), 'evidence': evidence})
        assert passed, name

    # Independently enumerate cut incidences and the interval route.
    weights = [2, 3, 4]
    coordinates = [0, 2, 5, 9]
    path_rows = []
    for size in range(1, 5):
        for selected in itertools.combinations(range(4), size):
            cut_sum = sum(w for k, w in enumerate(weights, 1)
                          if any(v < k for v in selected) and any(v >= k for v in selected))
            route = sum(weights[min(selected):max(selected)])
            span = max(coordinates[v] for v in selected) - min(coordinates[v] for v in selected)
            check('ordered cut-route-span ' + ','.join(map(str, selected)), cut_sum == route == span)
            path_rows.append({'selected': selected, 'cut_bound': cut_sum, 'route_cost': route, 'span': span})
    gram = np.array([[1, -1, 2], [-1, 1, 2], [2, 2, 4]], dtype=np.int64)
    a, b, c = gram
    determinant = int(a[0] * (b[1]*c[2]-b[2]*c[1]) - a[1] *
                      (b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0]))
    witness = np.array([1, 1, -1], dtype=np.int64)
    check('L1 square negative Gram determinant exactly -16', determinant == -16)
    check('L1 square negative Gram witness exactly -4', int(witness @ gram @ witness) == -4)
    check('L1 square fails parallelogram exactly 8 versus 4', 2**2 + 2**2 != 2*(1**2+1**2))
    check('raw spectral geometric mean fails additivity exactly 9 versus 8', 3**2 != 4*2)
    triangle = [[0, 0, 0], [2, 0, 0], [0.5, 1.2, 0]]
    regular = [[0, 0, 0], [1, 0, 0], [.5, math.sqrt(3)/2, 0],
               [.5, math.sqrt(3)/6, math.sqrt(2/3)]]
    irregular = [[0, 0, 0], [1.3, 0, 0], [.2, .9, 0], [.1, .3, 1.1]]
    perimeter = sum(np.linalg.norm(np.array(triangle[i])-triangle[j])
                    for i, j in itertools.combinations(range(3), 2))
    targets = [('segment', [[0, 0, 0], [0, 0, 2]], 2.0),
               ('triangle', triangle, perimeter/2),
               ('regular tetrahedron', regular, 3*(math.pi-math.acos(1/3))/math.pi),
               ('irregular tetrahedron', irregular, tetra_width(irregular))]
    quadrature = []
    for name, points, exact in targets:
        coarse = directional_mean_width(points, 128, 256)
        fine = directional_mean_width(points)
        error = abs(fine-exact)
        check(name + ' spherical normalization', error < 6e-5, error)
        quadrature.append({'name': name, 'analytic_value': exact, 'coarse': coarse,
                           'fine': fine, 'absolute_error': error})
    check('regular tetrahedral dihedral formula agrees with closed form',
          abs(tetra_width(regular)-targets[2][2]) < 1e-13)
    out = ROOT / 'data'
    out.mkdir(exist_ok=True)
    baseline = inspect_baseline()
    (out / 'directional_baseline_inspection.json').write_text(json.dumps(baseline, indent=2)+'\n')
    result = {'scope': 'Mathematical controls only; no physical 3D realization or old computation rerun.',
              'source_sha256': sha(Path(__file__)), 'checks': checks, 'check_count': len(checks),
              'all_passed': all(x['passed'] for x in checks), 'path': path_rows,
              'L1_gram': gram.tolist(), 'quadrature': quadrature,
              'quadrature_is_not_a_rigorous_error_certificate': True}
    (out / 'directional_geometry_checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'new_named_mathematical_checks': len(checks),
                      'archived_checks_inspected_not_rerun': baseline['saved_checks_inspected'],
                      'all_passed': result['all_passed']}))


if __name__ == '__main__':
    main()
