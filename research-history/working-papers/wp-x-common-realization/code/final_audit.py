"""Read-only predecessor audit; all generated output stays inside WP-X.

This validates the stored reproductions, not a rerun of physical experiments.
The artifact manifest is written last and excludes itself and disposable caches.
"""
from __future__ import annotations

import ast
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "research-history/audits"))
from historical_inputs import snapshot, archived_bytes
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = snapshot(exclude=('WP-X_', 'WPX2_'))
DATA = ROOT / "data"
FREEZE = "68885d10ef1c4ef031b836a8db4a1898e3e41906b8f163c38660d1c97d3a73d5"
CACHE = "f588ba8c6c09c564a15efb456b4a977545ebf0fdfa32b2181385e9ab5258a0b9"
REPORTS = [
    "WPX_01_physical_mechanism_and_model_selection.md",
    "WPX_02_common_spectral_modular_geometry.md",
    "WPX_03_dynamical_curvature_and_fixed_volume.md",
    "WPX_04_physical_statistical_equilibrium.md",
    "WPX_05_common_realization_and_gravitational_test.md",
    "WPX_final_scientific_verdict.md",
]
GENERATED = {DATA / "final_audit.json", DATA / "artifact_manifest.json",
             ROOT / "FINAL_INTEGRITY_AUDIT.md"}


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write_local(path: Path, text: str):
    assert path.resolve().is_relative_to(ROOT)
    path.write_text(text, encoding="utf-8")


def main():
    now = datetime.now(timezone.utc).isoformat()
    baseline = read_json(DATA / "prior_research_manifest.json")
    excluded = set(baseline["excluded_directory_names"])
    assert 'WP-X_common_physical_realization' in excluded
    missing, changed = [], []
    for relative, expected in baseline["files"].items():
        path = WORKSPACE / relative
        assert path.resolve().is_relative_to(WORKSPACE)
        if not path.is_file():
            missing.append(relative)
        elif (path.stat().st_size != expected["size_bytes"]
              or digest(path) != expected["sha256"]):
            changed.append(relative)

    current_outside, symlinks = set(), []
    for directory, dirs, files in os.walk(WORKSPACE):
        dirs[:] = sorted(d for d in dirs if d not in excluded
                         and not (Path(directory) / d).is_symlink())
        for name in files:
            path = Path(directory) / name
            relative = path.relative_to(WORKSPACE).as_posix()
            if path.is_symlink():
                symlinks.append(relative)
            else:
                current_outside.add(relative)
    added = sorted(current_outside - set(baseline["files"]))
    preserved = not missing and not changed

    freeze = read_json(DATA / "model_freeze.json")
    runtime = read_json(DATA / "model_runtime.json")
    request = read_json(DATA / "request_provenance.json")
    freeze_ok = digest(ROOT / "FROZEN_MODEL_v1.md") == freeze["sha256"] == FREEZE
    cache_ok = digest(DATA / "model_state.npz") == runtime["state_file_sha256"] == CACHE
    request_ok = (digest(ROOT / "WPX_REQUEST.md") == request["sha256"]
                  )

    reproduction = {}
    for filename, expected_count in [
        ("geometry_reproduction.json", 553),
        ("modular_validation.json", 95),
        ("statistics_diagnostics.json", 95),
        ("flat_ball_benchmark.json", 33),
        ("protocol_control.json", 8),
    ]:
        record = read_json(DATA / filename)
        checks = record["checks"]
        names = [entry["name"] for entry in checks]
        count_ok = len(checks) == expected_count == len(set(names))
        all_passed = all(entry["passed"] is True for entry in checks)
        reproduction[filename] = {
            "count": len(checks), "distinct_names": len(set(names)),
            "all_passed": all_passed, "expected_count_matches": count_ok,
            "data_sha256": digest(DATA / filename),
        }
    geometry = read_json(DATA / "geometry_reproduction.json")
    geometry_kinds = dict(Counter(c["kind"] for c in geometry["checks"]))
    source_checks = {}
    for filename, expected_hash in geometry["source_sha256"].items():
        source_checks[filename] = digest(ROOT / "code" / filename) == expected_hash
    for output, source in [
        ("statistics_diagnostics.json", "reproduce_statistics.py"),
        ("flat_ball_benchmark.json", "reproduce_flat_ball.py"),
    ]:
        source_checks[source] = (digest(ROOT / "code" / source)
                                 == read_json(DATA / output)["source_sha256"])
    frozen_data_ok = all([
        geometry["frozen_sha256"] == FREEZE,
        read_json(DATA / "statistics_diagnostics.json")["freeze_sha256"] == FREEZE,
        read_json(DATA / "modular_diagnostics.json")["frozen_model_sha256"] == FREEZE,
        read_json(DATA / "protocol_control.json")["frozen_model_sha256"] == FREEZE,
    ])

    syntax_errors, python_files = [], []
    for path in sorted((ROOT / "code").glob("*.py")):
        python_files.append(path.relative_to(ROOT).as_posix())
        try:
            ast.parse(path.read_text(encoding="utf-8-sig"), filename=str(path))
        except SyntaxError as error:
            syntax_errors.append({"file": str(path), "error": str(error)})
    links, broken_links, bad_characters = 0, [], []
    link_pattern = re.compile(r"(?<!!)\[[^\]\n]*\]\(([^)\n]+)\)")
    for path in sorted(ROOT.rglob("*.md")):
        if path in GENERATED:
            continue
        content = path.read_text(encoding="utf-8-sig")
        if any(ord(c) < 32 and c not in "\n\r\t" for c in content):
            bad_characters.append(path.relative_to(ROOT).as_posix())
        for match in link_pattern.finditer(content):
            target = match.group(1).strip().strip("<>")
            if target.startswith(("http:", "https:", "mailto:", "#")):
                continue
            target = unquote(target.split("#", 1)[0])
            resolved = (path.parent / target).resolve()
            links += 1
            if not resolved.exists() and resolved not in GENERATED:
                broken_links.append({"file": path.relative_to(ROOT).as_posix(),
                                     "target": target})
    reports_ok = all((ROOT / name).is_file() for name in REPORTS)
    verdict = (ROOT / REPORTS[-1]).read_text(encoding="utf-8")
    questions = [int(x) for x in re.findall(r"^## Q(\d+)\.", verdict, re.M)]
    controls = [int(x) for x in re.findall(
        r"^## (\d+)\.", (ROOT / "mandatory_control_ledger.md").read_text(encoding="utf-8"), re.M)]
    success = all([
        preserved, not added, freeze_ok, cache_ok, request_ok,
        all(r["all_passed"] and r["expected_count_matches"] for r in reproduction.values()),
        all(source_checks.values()), frozen_data_ok,
        not syntax_errors, not broken_links, not bad_characters, reports_ok,
        questions == list(range(1, 16)), controls == list(range(1, 19)),
        freeze["substantive_revision_count"] == 0,
    ])
    audit = {
        "audited_utc": now, "all_audit_checks_passed": success,
        "scope": "Archival and stored-reproduction audit; not a rerun or positive realization claim",
        "prior_baseline_sha256": digest(DATA / "prior_research_manifest.json"),
        "prior_file_count": baseline["file_count"],
        "prior_total_bytes": baseline["total_bytes"],
        "prior_unchanged": preserved, "missing_prior_files": missing,
        "modified_prior_files": changed, "new_files_outside_WPX_under_same_exclusions": added,
        "baseline_excluded_directory_names": sorted(excluded),
        "current_file_symlinks": symlinks,
        "frozen_model_unchanged": freeze_ok, "reference_cache_unchanged": cache_ok,
        "request_matches_attachment": request_ok, "data_use_frozen_model": frozen_data_ok,
        "substantive_model_revisions": freeze["substantive_revision_count"],
        "reproductions": reproduction,
        "total_recorded_assertions": sum(r["count"] for r in reproduction.values()),
        "geometry_assertion_kinds": geometry_kinds,
        "recorded_source_hashes_match": source_checks,
        "python_files_parsed": python_files, "python_syntax_errors": syntax_errors,
        "local_markdown_links_checked": links, "broken_local_links": broken_links,
        "unexpected_control_characters": bad_characters,
        "six_principal_reports_exist": reports_ok,
        "final_question_numbers": questions, "mandatory_control_numbers": controls,
    }
    write_local(DATA / "final_audit.json", json.dumps(audit, indent=2) + "\n")
    status = "PASS" if success else "FAIL — inspect the machine-readable details"
    report = f"""# WP-X — Final integrity audit

**Audit result: {status}.** Recorded at {now}.

## Preservation check

The immutable pre-investigation manifest contains **{baseline['file_count']:,} files**, totaling **{baseline['total_bytes']:,} bytes**. Every listed file was checked by size and SHA256. Unchanged: **{preserved}**. Missing files: **{len(missing)}**. Modified files: **{len(changed)}**. New files outside WP-X under the same exclusion rules: **{len(added)}**.

The comparison includes WP-Final. It does not claim coverage of excluded tool, environment, version-control or disposable-cache directories; the exact exclusions are retained in the [machine-readable audit](data/final_audit.json) and [original manifest](data/prior_research_manifest.json). The baseline was not recaptured or rewritten.

## Frozen model and reference check

Frozen specification bytes unchanged: **{freeze_ok}**. Actual reference cache bytes unchanged: **{cache_ok}**. Copied request matches its original attachment: **{request_ok}**. All model-tagged reproduction records identify the frozen v1 hash: **{frozen_data_ok}**. Substantive model revisions: **{freeze['substantive_revision_count']}**.

## Reproduction-record check

All five stored assertion sets were inspected for successful outcomes, distinct names and expected counts: geometry 553, modular 95, statistics 95, analytic ball 33 and service-convention control 8; **784 total**. Recorded source hashes for geometry, statistics and the analytic benchmark match the final sources. The artifact manifest additionally records every retained implementation and output. The final audit does not relabel recorded assertions as new experiments or positive gravitational gates.

## Deliverable and static check

All six requested principal reports exist; the verdict has Q1–Q15, and the control ledger has entries 1–18. Python sources parsed: **{len(python_files)}**; syntax errors: **{len(syntax_errors)}**. Local Markdown links checked: **{links}**; unresolved links: **{len(broken_links)}**. Files with unexpected control characters: **{len(bad_characters)}**. Links to the three audit-generated artifacts are validated after writing.

The [WP-X artifact manifest](data/artifact_manifest.json) is generated last. It hashes all retained package files except itself and disposable `__pycache__`, `.pytest_cache`, `tmp` and `temp` directories. Its generated timestamp may differ on reproduction. It is an integrity record, not a scientific proof or an independent timestamp authority.

## Scientific boundary

The archived outcome is **X0 only**. The exact service/geometry and statistical failures remain explicit. Full preparation access is supplied, native synthesis unproved, and the analytic flat-ball control is not a substitute physical model. No earlier conclusion has been rewritten to make this attempt appear successful.
"""
    write_local(ROOT / "FINAL_INTEGRITY_AUDIT.md", report)
    artifact_files = {}
    omitted_names = {"__pycache__", ".pytest_cache", "tmp", "temp"}
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path == DATA / "artifact_manifest.json":
            continue
        if any(part in omitted_names for part in path.relative_to(ROOT).parts):
            continue
        artifact_files[path.relative_to(ROOT).as_posix()] = {
            "size_bytes": path.stat().st_size, "sha256": digest(path)}
    manifest = {"generated_utc": now, "excluded_directory_names": sorted(omitted_names),
                "excluded_file": "data/artifact_manifest.json", "files": artifact_files,
                "file_count": len(artifact_files),
                "total_bytes": sum(v["size_bytes"] for v in artifact_files.values())}
    write_local(DATA / "artifact_manifest.json", json.dumps(manifest, indent=2) + "\n")
    assert all(path.is_file() for path in GENERATED)
    print(json.dumps({"audit_passed": success, "prior_files": baseline["file_count"],
                      "prior_modified": len(changed), "prior_missing": len(missing),
                      "new_files_outside": len(added), "recorded_assertions": 784,
                      "python_files": len(python_files), "local_links": links,
                      "artifact_files": len(artifact_files), "broken_links": broken_links,
                      "source_hashes_match": source_checks}, indent=2))
    if not success:
        raise AssertionError("Final audit failed; see data/final_audit.json")


if __name__ == "__main__":
    main()
