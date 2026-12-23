"""Audit WP-M2 deliverables without modifying any prior workspace file.

Uses only the standard library. Run after run_checks.py and after report edits.
The baseline is never regenerated. Artifact checksums exclude only themselves.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "research-history/audits"))
from historical_inputs import snapshot, archived_bytes
from urllib.parse import unquote

PACKAGE = Path(__file__).resolve().parents[1]
WORKSPACE = snapshot(exclude=('WP-M2_', 'WP-Final_', 'WP-X_', 'WPX2_'))
GENERATED = {
    "WPM2_final_integrity_audit.md",
    "data/final_integrity.json",
    "data/artifact_manifest.json",
}
REQUIRED = [
    "README.md", "WPM2_REQUEST.md", "WPM2_final_synthesis.md",
    "WPM2A_algebra_first_foundations.md",
    "WPM2B_modular_symmetry_group_reconstruction.md",
    "WPM2C_genuine_resource_modular_compatibility.md",
    "WPM2D_translation_cones_and_lorentzian_symmetry.md",
    "WPM2E_spacetime_and_homogeneous_space_reconstruction.md",
    "WPM2F_compatible_spectral_atlases.md",
    "WPM2G_physical_selection_of_modular_configurations.md",
    "WPM2H_general_physical_causal_diamonds.md",
    "WPM2I_substrate_independent_realizations.md",
    "WPM2J_interface_with_WP17.md",
    "WPM2_WPM_technical_audit.md", "WPM2_proofs.md",
    "WPM2_research_log.md", "WPM2_prior_package_preservation_manifest.md",
    "WP17_integration_report.md",
    "ledgers/geometry_input_dependency_ledger.md",
    "ledgers/modular_configuration_ledger.md",
    "ledgers/genuine_resource_symmetry_ledger.md",
    "ledgers/translation_cone_classification.md",
    "ledgers/spectral_atlas_consistency_ledger.md",
    "ledgers/theorem_dependency_graph.md",
    "ledgers/physical_assumption_and_emergence_ledger.md",
    "ledgers/negative_control_ledger.md",
    "ledgers/primary_source_verification_ledger.md",
    "ledgers/modular_sources.md", "ledgers/audit_source_checks.md",
    "ledgers/cone_sources.md", "ledgers/baseline_completion_log.md",
    "ledgers/audit_reading_log.md", "ledgers/modular_reading_log.md",
    "ledgers/cone_reading_log.md", "ledgers/resource_reading_log.md",
    "proofs/audit_proofs.md", "proofs/modular_proofs.md",
    "proofs/resource_proofs.md", "proofs/cone_and_space_proofs.md",
    "proofs/atlas_proofs.md",
    "paper/Asymptotic_Resource_Constraints_on_Modular_Symmetry.md",
    "code/run_checks.py", "code/audit_integrity.py",
    "data/check_results.json", "data/prior_package_manifest.json",
    *sorted(GENERATED),
]


def digest(path: Path) -> str:
    result = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(chunk)
    return result.hexdigest()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def main() -> None:
    baseline_path = PACKAGE / "data/prior_package_manifest.json"
    baseline = json.loads(read(baseline_path))
    missing, changed, invalid = [], [], []
    expected = set()
    for entry in baseline:
        relative = entry["path"].replace("\\", "/")
        path = (WORKSPACE / relative).resolve()
        if not path.is_relative_to(WORKSPACE) or path.is_relative_to(PACKAGE):
            invalid.append(relative)
            continue
        expected.add(relative)
        if not path.is_file():
            missing.append(relative)
        elif path.stat().st_size != entry["bytes"] or digest(path) != entry["sha256"].lower():
            changed.append(relative)
    current_prior = {
        path.relative_to(WORKSPACE).as_posix()
        for path in WORKSPACE.rglob("*")
        if path.is_file() and not path.is_relative_to(PACKAGE)
    }
    additions = sorted(current_prior - expected)
    missing_artifacts = [name for name in REQUIRED
                         if name not in GENERATED and not (PACKAGE / name).is_file()]

    broken_links, encoding_errors = [], []
    checked_links = 0
    markdown_files = sorted(PACKAGE.rglob("*.md"))
    for path in sorted(PACKAGE.rglob("*")):
        if path.is_file() and path.suffix in {".md", ".py", ".json"}:
            try:
                body = read(path)
                if "\ufffd" in body:
                    encoding_errors.append(path.relative_to(PACKAGE).as_posix())
            except UnicodeError:
                encoding_errors.append(path.relative_to(PACKAGE).as_posix())
    for path in markdown_files:
        body = read(path)
        # Check inline file targets, not remote availability or fragment anchors.
        for match in re.finditer(r"\[[^\]\n]+\]\(([^\s)]+)\)", body):
            target = unquote(match.group(1).strip("<>"))
            if re.match(r"^(?:https?://|mailto:|#|codex:|plugin:|app:)", target):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            resolved = (path.parent / target).resolve()
            checked_links += 1
            will_generate = resolved.is_relative_to(PACKAGE) and (
                resolved.relative_to(PACKAGE).as_posix() in GENERATED)
            if not resolved.exists() and not will_generate:
                broken_links.append({"file": path.relative_to(PACKAGE).as_posix(), "target": target})

    synthesis = read(PACKAGE / "WPM2_final_synthesis.md")
    gates = sorted({int(v) for v in re.findall(r"^## Gate (\d+)\b", synthesis, re.M)})
    questions = sorted({int(v) for v in re.findall(r"\*\*Q(\d+)\.", synthesis)})
    negatives = read(PACKAGE / "ledgers/negative_control_ledger.md")
    controls = sorted({int(v) for v in re.findall(r"^\| (\d+) \|", negatives, re.M)})
    results = json.loads(read(PACKAGE / "data/check_results.json"))
    actual_script_hash = digest(PACKAGE / "code/run_checks.py")
    result_consistency = (
        results["script_sha256"] == actual_script_hash
        and results["failed"] == 0
        and results["passed"] == 20
        and len(results["checks"]) == 20
        and all(item["passed"] for item in results["checks"])
    )
    coverage = {
        "gates": gates, "questions": questions, "negative_controls": controls,
        "gates_complete": gates == list(range(1, 11)),
        "questions_complete": questions == list(range(1, 31)),
        "negative_controls_complete": controls == list(range(1, 43)),
    }
    passed = not any([missing, changed, invalid, missing_artifacts, broken_links, encoding_errors])
    passed = passed and result_consistency and all(
        coverage[key] for key in ["gates_complete", "questions_complete", "negative_controls_complete"])
    result = {
        "research_date": "2026-11-28",
        "passed": passed,
        "baseline_file_count": len(baseline),
        "baseline_manifest_sha256": digest(baseline_path),
        "unchanged_prior_files": len(baseline) - len(missing) - len(changed) - len(invalid),
        "missing_prior_files": missing, "changed_prior_files": changed,
        "invalid_baseline_paths": invalid,
        "added_outside_package_since_snapshot": additions,
        "required_artifacts": REQUIRED,
        "missing_required_artifacts": missing_artifacts,
        "local_markdown_file_targets_checked": checked_links,
        "broken_local_file_targets": broken_links,
        "encoding_errors": encoding_errors,
        "coverage": coverage,
        "finite_checks": results["passed"],
        "check_result_script_consistency": result_consistency,
        "check_script_sha256": actual_script_hash,
        "audit_script_sha256": digest(Path(__file__)),
        "artifact_manifest": "data/artifact_manifest.json",
        "scope": "File preservation and structural consistency; not mathematical or remote-source verification.",
    }
    (PACKAGE / "data/final_integrity.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    status = "PASS" if passed else "FAIL"
    addition_note = (
        "No new files appeared outside WP-M2 after the baseline snapshot."
        if not additions else
        f"{len(additions)} added paths outside WP-M2 are listed in the JSON audit; additions are reported separately from changes to baseline files."
    )
    report = f"""# WP-M2 final integrity audit

Research date: 28 November 2026. Reproducible structural/preservation result: **{status}**.

## Prior-package preservation check

Compared every one of the **{len(baseline)}** baseline files by byte length and SHA-256. **{result['unchanged_prior_files']} unchanged, {len(changed)} changed, {len(missing)} missing**; invalid baseline paths: {len(invalid)}. {addition_note}

The original [baseline manifest](data/prior_package_manifest.json) was read, never rebuilt. Its SHA-256 is `{result['baseline_manifest_sha256']}`. Historical reports, implementations and negative results remain available in their original locations.

## Deliverable and cross-reference check

Required artifacts: {len(REQUIRED)}; missing: {len(missing_artifacts)}. Checked {checked_links} local inline Markdown file targets; broken: {len(broken_links)}. UTF-8/replacement-character failures in package Markdown, Python and JSON: {len(encoding_errors)}.

Coverage checks found all **{len(gates)} decision-gate headings**, **{len(questions)} scientific answers**, and **{len(controls)} numbered negative controls**. These are presence checks; they do not certify the correctness of the scientific answers. Remote links, Markdown anchor fragments, source-archive typography and typeset page layout are outside this script's checks.

## Reproducible finite-check record

Recorded finite checks: **{results['passed']} passed, {results['failed']} failed**. The saved script hash matches the current implementation: **{result_consistency}**. The execution used Python {results['python']} and NumPy {results['numpy']}. General numerical tolerance: {results['tolerance']}; matrix-rank tolerance: 1e-10. The integrity audit does not rerun the numerical script or broaden its scientific scope.

The numerical examples are analytic/finite witnesses. They do not establish a full spectral extension, physical scaling limit, general modular localization or spacetime emergence. Proof review and primary-source scope are recorded in [the research log](WPM2_research_log.md) and [source ledger](ledgers/primary_source_verification_ledger.md).

## Reproduction and artifact integrity

Run `python research-history/working-papers/wp-m2-modular-symmetry/code/run_checks.py`, then `python research-history/working-papers/wp-m2-modular-symmetry/code/audit_integrity.py` from the workspace root. Both scripts write only inside WP-M2. The second writes this report, [the detailed JSON audit](data/final_integrity.json), and [the artifact manifest](data/artifact_manifest.json).

The artifact manifest hashes every WP-M2 file except itself, including this report and the JSON audit. After changing any research file or rerunning the finite checks, rerun the integrity script to refresh the manifest. This is content verification, not a signed archival timestamp or proof of authorship.

## Scientific completeness boundary

The requested research reports, proofs, ledgers, finite implementation, focused manuscript and handoff are present. The synthesis explicitly records unpassed physical emergence gates. Exhaustive verification of all imported primary proofs remains incomplete for the listed source chains. Historical originality, a general physical emergence principle and a new common higher-dimensional realization are not certified by this integrity result.
"""
    (PACKAGE / "WPM2_final_integrity_audit.md").write_text(report, encoding="utf-8")
    manifest_entries = [
        {"path": path.relative_to(PACKAGE).as_posix(), "bytes": path.stat().st_size,
         "sha256": digest(path)}
        for path in sorted(PACKAGE.rglob("*"))
        if path.is_file() and path != PACKAGE / "data/artifact_manifest.json"
    ]
    artifact_manifest = {
        "excluded_self": "data/artifact_manifest.json",
        "file_count": len(manifest_entries), "files": manifest_entries,
    }
    (PACKAGE / "data/artifact_manifest.json").write_text(
        json.dumps(artifact_manifest, indent=2) + "\n", encoding="utf-8")
    print(f"{status}: {result['unchanged_prior_files']}/{len(baseline)} prior files unchanged; "
          f"{len(broken_links)} broken local links; {len(missing_artifacts)} missing artifacts; "
          f"{len(manifest_entries)} artifact checksums.")
    if not passed:
        print(json.dumps({key: result[key] for key in [
            "changed_prior_files", "missing_prior_files", "invalid_baseline_paths",
            "missing_required_artifacts", "broken_local_file_targets", "encoding_errors",
            "check_result_script_consistency"]}, indent=2))
        raise SystemExit(1)


if __name__ == "__main__":
    main()
