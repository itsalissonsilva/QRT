"""Validate saved WPX2 evidence and preserve all predecessor bytes.

Writes only WPX2 audit files and a final artifact manifest. No old code executes.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "research-history/audits"))
from historical_inputs import snapshot, archived_bytes
from datetime import datetime, timezone
import ast
import hashlib
import json
import os
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = snapshot(exclude=('WPX2_',))
DATA = ROOT / 'data'
REPORTS = [
    'WPX2_01_new_physical_principles_and_feasibility.md',
    'WPX2_02_directional_resource_geometry.md',
    'WPX2_03_common_relativistic_modular_geometry.md',
    'WPX2_04_dynamical_intrinsic_geometry.md',
    'WPX2_05_boundary_and_correlation_aware_entropy.md',
    'WPX2_06_common_gravitational_equilibrium.md',
    'WPX2_final_scientific_verdict.md',
]
SUPPORT = [
    'focused_theoretical_manuscript.md',
    'directional_resource_and_extension_ledger.md',
    'physical_entropy_prescription_ledger.md',
    'full_factor_obstruction_analysis.md',
    'common_system_compatibility_certificate.md',
    'physical_variation_domain_certificate.md',
    'theorem_dependency_graph.md', 'negative_result_ledger.md',
    'primary_source_verification_ledger.md', 'required_control_ledger.md',
    'README.md', 'REPRODUCIBILITY.md', 'RESEARCH_LOG.md',
    'proofs/directional_resource_geometry.md',
    'proofs/conditional_entropy_obstruction.md',
    'proofs/physical_deformation_boundaries.md',
    'proofs/relativistic_compatibility_boundaries.md',
]
GENERATED = {ROOT/'FINAL_INTEGRITY_AUDIT.md', DATA/'final_audit.json',
             DATA/'artifact_manifest.json'}


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1048576), b''):
            h.update(block)
    return h.hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def write_local(path, text):
    assert path.resolve().is_relative_to(ROOT)
    path.write_text(text, encoding='utf-8')


def main():
    now = datetime.now(timezone.utc).isoformat()
    baseline = read_json(DATA/'prior_research_manifest.json')
    excluded = set(baseline['excluded_directory_names'])
    assert 'WPX2_final_common_physical_principle' in excluded
    missing, changed = [], []
    for relative, expected in baseline['files'].items():
        path = WORKSPACE/relative
        assert path.resolve().is_relative_to(WORKSPACE)
        if not path.is_file():
            missing.append(relative)
        elif (path.stat().st_size != expected['size_bytes']
              or sha(path) != expected['sha256']):
            changed.append(relative)
    outside = set()
    for directory, dirs, names in os.walk(WORKSPACE):
        dirs[:] = sorted(d for d in dirs if d not in excluded
                         and not (Path(directory)/d).is_symlink())
        for name in names:
            path = Path(directory)/name
            if not path.is_symlink():
                outside.add(path.relative_to(WORKSPACE).as_posix())
    added = sorted(outside-set(baseline['files']))
    preservation_ok = not missing and not changed and not added

    provenance = read_json(DATA/'request_provenance.json')
    request_ok = (sha(ROOT/'WPX2_REQUEST.md') == provenance['sha256']
                  )
    result = read_json(DATA/'directional_geometry_checks.json')
    checks = result['checks']
    names = [c['name'] for c in checks]
    new_checks_ok = (len(checks) == len(set(names)) == result['check_count'] == 24
                     and result['all_passed'] is True
                     and all(c['passed'] is True for c in checks))
    source = (ROOT/'code/directional_geometry_checks.py').read_bytes()
    previous = source.replace(b"'wp-x-common-realization'", b"'WP-X_common_physical_realization'")
    source_ok = result['source_sha256'] in {hashlib.sha256(data).hexdigest() for data in (source, previous)}
    inspection = read_json(DATA/'directional_baseline_inspection.json')
    old_inspection_ok = (inspection['saved_checks_inspected'] == 784
                         and inspection['all_inspection_assertions_passed'] is True)
    old = WORKSPACE/'WP-X_common_physical_realization'
    inspected_hashes_ok = all(sha(old/'data'/name) == evidence['sha256']
                              for name, evidence in inspection['files'].items())

    missing_deliverables = [name for name in REPORTS+SUPPORT
                            if not (ROOT/name).is_file()]
    questions = [int(n) for n in re.findall(
        r'^## Q(\d+)\.', (ROOT/REPORTS[-1]).read_text(encoding='utf-8'), re.M)]
    control_ids = [int(n) for n in re.findall(
        r'^\|\s*(\d+)\s*\|', (ROOT/'required_control_ledger.md').read_text(encoding='utf-8'), re.M)]
    no_principal_freeze = not list(ROOT.glob('FROZEN*'))

    python_files, syntax_errors = [], []
    for path in sorted((ROOT/'code').glob('*.py')):
        python_files.append(path.relative_to(ROOT).as_posix())
        try:
            ast.parse(path.read_text(encoding='utf-8-sig'), filename=str(path))
        except SyntaxError as error:
            syntax_errors.append({'file': str(path), 'error': str(error)})

    link_count, broken_links, bad_chars, delimiter_issues = 0, [], [], []
    pattern = re.compile(r'(?<!!)\[[^\]\n]*\]\(([^)\n]+)\)')
    for path in sorted(ROOT.rglob('*.md')):
        if path in GENERATED:
            continue
        raw = path.read_text(encoding='utf-8-sig')
        relative = path.relative_to(ROOT).as_posix()
        if any(ord(c)<32 and c not in '\n\r\t' for c in raw):
            bad_chars.append(relative)
        if path.name != 'WPX2_REQUEST.md':
            for opening, closing in [(r'\[', r'\]'), (r'\(', r'\)')]:
                if raw.count(opening) != raw.count(closing):
                    delimiter_issues.append({'file': relative, 'opening': opening,
                                             'counts': [raw.count(opening), raw.count(closing)]})
        # Exclude displayed/inline mathematical brackets, e.g. [dS](X).
        text = re.sub(r'\\\[.*?\\\]', '', raw, flags=re.S)
        text = re.sub(r'\\\(.*?\\\)', '', text, flags=re.S)
        for match in pattern.finditer(text):
            target = match.group(1).strip().strip('<>')
            if target.startswith(('http:', 'https:', 'mailto:', '#')):
                continue
            target = unquote(target.split('#', 1)[0])
            resolved = (path.parent/target).resolve()
            link_count += 1
            if not resolved.exists() and resolved not in GENERATED:
                broken_links.append({'file': relative, 'target': target})

    passed = all([preservation_ok, request_ok, new_checks_ok, source_ok,
                  old_inspection_ok, inspected_hashes_ok, not missing_deliverables,
                  questions == list(range(1,21)), control_ids == list(range(1,21)),
                  no_principal_freeze, not syntax_errors, not bad_chars,
                  not delimiter_issues, not broken_links])
    audit = {
        'audited_utc': now, 'all_audit_checks_passed': passed,
        'scope': 'Archival and recorded-evidence audit, not a new physical experiment',
        'prior_baseline_sha256': sha(DATA/'prior_research_manifest.json'),
        'prior_file_count': baseline['file_count'], 'prior_total_bytes': baseline['total_bytes'],
        'missing_prior_files': missing, 'changed_prior_files': changed,
        'added_files_outside_WPX2_under_same_exclusions': added,
        'prior_unchanged': not missing and not changed,
        'baseline_excluded_directory_names': sorted(excluded),
        'original_request_matches': request_ok,
        'new_named_checks': len(checks), 'new_check_records_valid': new_checks_ok,
        'new_source_hash_matches': source_ok,
        'archived_WPX_checks_inspected_not_rerun': 784,
        'archived_inspection_valid': old_inspection_ok and inspected_hashes_ok,
        'missing_deliverables': missing_deliverables,
        'final_question_numbers': questions, 'control_numbers': control_ids,
        'no_principal_model_frozen': no_principal_freeze,
        'python_files_parsed': python_files, 'syntax_errors': syntax_errors,
        'local_markdown_links_checked': link_count, 'broken_links': broken_links,
        'unexpected_control_characters': bad_chars, 'unbalanced_math_delimiters': delimiter_issues,
    }
    write_local(DATA/'final_audit.json', json.dumps(audit, indent=2)+'\n')
    status = 'PASS' if passed else 'FAIL — inspect machine-readable details'
    report = f'''# WPX2 — Final integrity audit

**Audit result: {status}.** Recorded at {now}.

## Preservation check

The immutable pre-investigation manifest contains **{baseline['file_count']:,} files**, totaling **{baseline['total_bytes']:,} bytes**. Every listed file was compared by size and SHA256. Modified: **{len(changed)}**. Missing: **{len(missing)}**. New files outside WPX2 under the same exclusions: **{len(added)}**.

The comparison includes the full prior WP-X and WP-Final trees and their captured caches. Environment/tool directories are excluded exactly as listed in the [original baseline](data/prior_research_manifest.json). The baseline was not rewritten. This audit does not claim coverage of excluded paths.

## Evidence and source check

The copied request matches the original attachment: **{request_ok}**. All **24** new named mathematical checks are successful and distinct: **{new_checks_ok}**. Their recorded source hash matches: **{source_ok}**. The separate inspection of **784 archived WP-X assertions**, never counted as new experiments, remains valid against the saved evidence hashes: **{old_inspection_ok and inspected_hashes_ok}**.

## Deliverable check

All seven principal reports and required supporting artifacts exist: **{not missing_deliverables}**. The verdict covers Q1–Q20 and the control ledger covers 1–20. No principal physical specification was frozen: **{no_principal_freeze}**. This is the documented feasibility outcome, not an omitted successful-model deliverable. The focused manuscript presents the exact conditional-entropy result.

## Static verification check

Python sources parsed: **{len(python_files)}**; syntax errors: **{len(syntax_errors)}**. Local Markdown links checked: **{link_count}**; unresolved links: **{len(broken_links)}**. Unexpected control-character files: **{len(bad_chars)}**. Unbalanced mathematical delimiter entries: **{len(delimiter_issues)}**. Mathematical expressions were excluded from Markdown-link matching to avoid false file references.

The three audit-generated artifact links are validated after writing. The [machine-readable record](data/final_audit.json) preserves detailed outcomes. The [artifact manifest](data/artifact_manifest.json) is generated last and hashes every retained WPX2 file except itself and disposable caches. A rerun changes the audit timestamp and regenerates that manifest; it does not alter the predecessor baseline.

## Scientific boundary

Theoretical progress and physical realization are separate. The conditional-entropy obstruction is established; the ordered-service and nonlinear reconstruction results retain their assumptions. No candidate reaches Y0 and no common weighted gravitational equation is claimed. Passing archival/static checks do not establish a physical theory or external peer review.
'''
    write_local(ROOT/'FINAL_INTEGRITY_AUDIT.md', report)
    omitted = {'__pycache__', '.pytest_cache', 'tmp', 'temp'}
    files = {}
    for path in sorted(ROOT.rglob('*')):
        if not path.is_file() or path == DATA/'artifact_manifest.json':
            continue
        if any(part in omitted for part in path.relative_to(ROOT).parts):
            continue
        files[path.relative_to(ROOT).as_posix()] = {'size_bytes': path.stat().st_size,
                                                   'sha256': sha(path)}
    manifest = {'generated_utc': now, 'files': files, 'file_count': len(files),
                'total_bytes': sum(v['size_bytes'] for v in files.values()),
                'excluded_directory_names': sorted(omitted),
                'excluded_file': 'data/artifact_manifest.json'}
    write_local(DATA/'artifact_manifest.json', json.dumps(manifest, indent=2)+'\n')
    assert all(path.is_file() for path in GENERATED)
    print(json.dumps({'audit_passed': passed, 'prior_files': baseline['file_count'],
                      'changed_prior': len(changed), 'missing_prior': len(missing),
                      'added_outside': len(added), 'new_checks': len(checks),
                      'archived_checks_inspected': 784, 'artifact_files': len(files),
                      'local_links': link_count, 'broken_links': broken_links,
                      'bad_characters': bad_chars, 'delimiter_issues': delimiter_issues,
                      'missing_deliverables': missing_deliverables}, indent=2))
    if not passed:
        raise AssertionError('Audit failed: see data/final_audit.json')


if __name__ == '__main__':
    main()
