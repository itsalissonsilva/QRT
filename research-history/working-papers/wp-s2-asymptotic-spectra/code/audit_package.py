"""Validate the delivered artifacts without rerunning or certifying the mathematics.

Run after run_experiments.py. --snapshot-baseline captures a write-once context
manifest; it does not establish that the context was unchanged before capture.
Writes only sources/BASELINE_MANIFEST.json (on explicit capture) and
results/package_audit.json inside this package.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "research-history/audits"))
from historical_inputs import snapshot as historical_snapshot
import argparse
import hashlib
import json
import re
from urllib.parse import unquote, urlparse
import xml.etree.ElementTree as ET
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
REPO = historical_snapshot('WP-S2_', 'reports/', 'spectral_reconnection/', 'WP8_', 'WP9_', 'WP10_', 'WP11_')
MANIFEST = ROOT / 'sources' / 'BASELINE_MANIFEST.json'
REPORTS = [
    'WPS2A_strassen_obstructions_and_surviving_directions.md',
    'WPS2B_multipartite_quantum_functionals.md',
    'WPS2C_compatible_spectral_extensions.md',
    'WPS2D_geometry_of_the_asymptotic_spectrum.md',
    'WPS2E_local_spectral_geometry_and_curvature.md',
    'WPS2F_graded_spectral_geometry_and_V2.md',
    'WPS2G_spectral_equilibrium_and_gravity.md',
    'WPS2H_holography_hydrodynamics_and_modular_geometry.md',
    'WPS2_final_synthesis.md',
]

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def snapshot():
    if MANIFEST.exists():
        raise SystemExit('Baseline manifest already exists; refusing to replace it.')
    inputs = set()
    for directory in ['reports', 'spectral_reconnection',
                      'WP8_spectral_relational_theory',
                      'WP9_spectral_relational_curvature',
                      'WP10_emergent_geometry_and_gravity',
                      'WP11_constrained_quantum_relational_gravity']:
        inputs.update((REPO / directory).glob('*.md'))
    inputs.update((REPO / 'spectral_reconnection' / 'sources').glob('*.txt'))
    inputs.update((REPO / 'spectral_reconnection' / 'sources').glob('*.pdf'))
    inputs.add(ROOT / 'REQUEST.md')
    records = [{'path': p.relative_to(REPO).as_posix(), 'bytes': p.stat().st_size,
                'sha256': sha256(p)} for p in sorted(inputs)]
    data = {'capture_date': '2026-11-28', 'timezone': 'America/Sao_Paulo',
            'scope': 'Packaging-time context fingerprints. Inclusion does not imply every paragraph was freshly read. Not a pre-task snapshot.',
            'files': records}
    MANIFEST.parent.mkdir(exist_ok=True)
    MANIFEST.write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8')

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--snapshot-baseline', action='store_true')
    args = parser.parse_args()
    if args.snapshot_baseline:
        snapshot()
    issues = []
    required = REPORTS + ['README.md', 'REQUEST.md', 'RESEARCH_LOG.md',
        'LITERATURE_VERIFICATION.md', 'THEOREM_DEPENDENCY_LEDGER.md',
        'BASELINE_AUDIT.md', 'PUBLICATION_DECISION.md', 'REPRODUCING.md',
        'requirements.txt', 'code/run_experiments.py', 'code/audit_package.py',
        'benchmarks/README.md', 'figures/README.md',
        'sources/BASELINE_MANIFEST.json']
    for name in required:
        if not (ROOT / name).is_file():
            issues.append('Missing required file: ' + name)
    local_link_count = 0
    # Only inline links are used in these reports. REQUEST is an exact input copy.
    for path in ROOT.rglob('*.md'):
        if path.name == 'REQUEST.md':
            continue
        body = path.read_text(encoding='utf-8')
        table_columns = None
        for lineno, line in enumerate(body.splitlines(), 1):
            if not line.startswith('|'):
                table_columns = None
                continue
            columns = len(re.findall(r'(?<!\\)\|', line))
            if table_columns is None:
                table_columns = columns
            elif columns != table_columns:
                issues.append(f'Markdown table column mismatch: {path.name}:{lineno}')
        for target in re.findall(r'\[[^\]\n]*\]\(([^)\n]+)\)', body):
            target = target.strip('<>')
            if urlparse(target).scheme or target.startswith('#'):
                continue
            local_link_count += 1
            linked = path.parent / unquote(target.split('#')[0])
            generated_here = linked.resolve() == (ROOT / 'results' / 'package_audit.json').resolve()
            if not linked.exists() and not generated_here:
                issues.append(f'Broken local link: {path.name}: {target}')
    synthesis = (ROOT / REPORTS[-1]).read_text(encoding='utf-8')
    for q in range(1, 23):
        if not re.search(rf'\| Q{q}\.', synthesis):
            issues.append(f'Synthesis missing question Q{q}')
    results = {}
    for path in (ROOT / 'results').glob('*.json'):
        if path.name != 'package_audit.json':
            results[path.stem] = json.loads(path.read_text(encoding='utf-8'))
    expected_results = ['multipartite', 'process_witness', 'spectral_feasibility',
                        'averaging_defect', 'local_curvature', 'symbolic', 'validation']
    for name in expected_results:
        if name not in results:
            issues.append('Missing result: ' + name)
    validation = results.get('validation', {})
    checks = validation.get('checks', {})
    if validation.get('count') != len(checks) or len(checks) != 91:
        issues.append('Scientific check count differs from the documented 91')
    if not checks or not validation.get('all_passed') or not all(c['pass'] and abs(c['residual']) <= c['tolerance'] for c in checks.values()):
        issues.append('Scientific validation contains a failure')
    norms = {}
    rows = results.get('multipartite', [])
    if len(rows) != 13:
        issues.append('Expected 13 benchmark tensors')
    for row in rows:
        path = ROOT / 'benchmarks' / (row['name'] + '.npz')
        with np.load(path, allow_pickle=False) as archive:
            tensor = archive['tensor']
        norm = float(np.linalg.norm(tensor))
        norms[row['name']] = norm
        if not np.isfinite(tensor).all() or abs(norm - 1) > 1e-10:
            issues.append('Nonfinite or unnormalized tensor: ' + row['name'])
        if list(tensor.shape) != row['shape']:
            issues.append('Saved tensor shape differs from JSON: ' + row['name'])
        if len(row['cuts']) != 2 ** (tensor.ndim - 1) - 1:
            issues.append('Incomplete cut list: ' + row['name'])
    with np.load(ROOT / 'benchmarks' / 'direct_sum_counterexample.npz', allow_pickle=False) as archive:
        u, v, total = archive['U'], archive['V'], archive['direct_sum']
        expected = np.zeros(tuple(a+b for a, b in zip(u.shape, v.shape)), dtype=complex)
        expected[tuple(slice(0, a) for a in u.shape)] = u
        expected[tuple(slice(a, a+b) for a, b in zip(u.shape, v.shape))] = v
        if not np.allclose(total, expected, atol=1e-12, rtol=0) or abs(np.linalg.norm(total)**2 - 2) > 1e-10:
            issues.append('Explicit direct-sum artifact is inconsistent')
    image_sizes = {}
    for stem in ['multipartite_separation', 'extension_and_defect', 'local_curvature']:
        with Image.open(ROOT / 'figures' / (stem + '.png')) as im:
            image_sizes[stem] = list(im.size)
            im.verify()
        ET.parse(ROOT / 'figures' / (stem + '.svg'))
    manifest = json.loads(MANIFEST.read_text(encoding='utf-8'))
    for record in manifest['files']:
        path = REPO / record['path']
        if not path.is_file() or sha256(path) != record['sha256']:
            issues.append('Baseline/context fingerprint changed: ' + record['path'])
    inventory = [{'path': p.relative_to(ROOT).as_posix(), 'bytes': p.stat().st_size,
                  'sha256': sha256(p)} for p in sorted(ROOT.rglob('*'))
                 if p.is_file() and '__pycache__' not in p.parts and p.name != 'package_audit.json']
    audit = {'all_passed': not issues, 'issues': issues, 'scientific_checks': len(checks),
             'question_answers': 22, 'local_links_checked': local_link_count,
             'baseline_fingerprints_checked': len(manifest['files']),
             'benchmark_norms': norms, 'figure_pixel_sizes': image_sizes,
             'inventory': inventory}
    (ROOT / 'results' / 'package_audit.json').write_text(json.dumps(audit, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({key: audit[key] for key in ['all_passed', 'issues', 'scientific_checks',
                                                'question_answers', 'local_links_checked',
                                                'baseline_fingerprints_checked']}))
    if issues:
        raise SystemExit(1)

if __name__ == '__main__':
    main()
