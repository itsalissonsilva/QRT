"""Audit WP15 deliverables, execution evidence, strict JSON and preservation.

--allow-incomplete permits pending authoring deliverables, never integrity errors.
--snapshot-prior creates the preservation baseline once; it refuses replacement.
The package inventory excludes generated logs/manifests to avoid recursive hashes.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "research-history/audits"))
from historical_inputs import snapshot, archived_bytes
import argparse
import ast
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
import math
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REPO = snapshot('WP12_', 'WP13_', 'WP14_')
DATA = ROOT / "data"
REQUEST_SHA256 = "8687a315d34f8f19cdc29e734df4fc46dc2ffcb4fd19f3094c0f1c37535ad550"
DEFAULT_ATTACHMENT = ROOT / "original-request.txt"
PRIOR_PACKAGES = ["WP12_spectral_symplectic_regge_entanglement_equilibrium", "WP13_spectral_modular_gravitational_equilibrium", "WP14_emergent_causal_diamonds_and_gravitational_equilibrium"]
REQUIRED = [
    "WP15_REQUEST.md", "README.md", "requirements.txt", "testbed_realization_dictionary.md",
    "WP15A_model_independent_qrt_foundations.md", "WP15B_universal_spectral_modular_geometry.md",
    "WP15C_fundamental_quantum_equilibrium.md", "WP15D_relational_geometry_statistical_mechanics.md",
    "WP15E_relational_partition_functions_and_effective_actions.md", "WP15F_physical_constraints_and_modular_charges.md",
    "WP15G_spectral_modular_gravitational_equilibrium.md", "WP15H_substrate_independent_realizations.md",
    "WP15I_unified_quantum_relational_theory.md", "WP15_final_synthesis.md",
    "Quantum_Relational_Theory_Foundations_and_Gravitational_Equilibrium.md", "logs/research_log.md",
    "ledgers/foundational_axioms.md", "ledgers/historical_development.md", "ledgers/negative_results.md",
    "ledgers/physical_postulates_and_conjectures.md", "ledgers/variational_principle_comparison.md",
    "ledgers/theorem_dependencies.md", "ledgers/literature_verification.md", "ledgers/foundational_baseline.md",
    "ledgers/action_realization_sources.md", "ledgers/action_realization_baseline.md",
    "ledgers/modular_equilibrium_sources.md", "ledgers/modular_equilibrium_baseline.md",
    "ledgers/statistical_sources.md", "ledgers/statistical_baseline.md",
    "code/run_all.py", "code/audit_package.py", "code/universal_modular_equilibrium.py",
    "code/dynamical_relational_equilibrium.py", "code/replica_variational_bridge.py",
    "code/foundations_and_gravity_controls.py",
]
SCIENTIFIC_OUTPUTS = ["modular_universal_controls.json", "equilibrium_information_controls.json",
    "relational_joint_equilibrium.json", "relational_exchange_trajectories.json", "relational_local_transfer.json",
    "replica_mechanical.json", "replica_noncommuting.json", "replica_charge_ring.json", "replica_fock_trace.json",
    "replica_validation.json", "foundations_gravity_controls.json"]


def now():
    return datetime.now(timezone.utc).isoformat()


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def strict_json(path):
    def bad_constant(value):
        raise ValueError(f"Nonfinite JSON literal: {value}")
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError(f"Duplicate JSON key: {key}")
            result[key] = value
        return result
    def finite_float(value):
        number = float(value)
        if not math.isfinite(number):
            raise ValueError(f"Nonfinite JSON number: {value}")
        return number
    return json.loads(Path(path).read_text(encoding="utf-8-sig"), parse_constant=bad_constant,
                      parse_float=finite_float, object_pairs_hook=pairs)


def write_json(path, payload):
    Path(path).write_text(json.dumps(payload, indent=2, allow_nan=False)+"\n", encoding="utf-8")


def prior_files():
    rows = []
    for package in PRIOR_PACKAGES:
        base = REPO / package
        if not base.is_dir():
            raise FileNotFoundError(base)
        for path in sorted(base.rglob("*")):
            if path.is_file():
                rows.append({"path": path.relative_to(REPO).as_posix(), "size_bytes": path.stat().st_size, "sha256": sha(path)})
    return rows


def snapshot_prior(attachment):
    DATA.mkdir(parents=True, exist_ok=True)
    dest = DATA / "prior_package_manifest.json"
    if dest.exists():
        raise FileExistsError("Refusing to replace the existing prior-package baseline")
    if sha(attachment) != REQUEST_SHA256 or sha(ROOT / "WP15_REQUEST.md") != REQUEST_SHA256:
        raise ValueError("Request attachment/copy is not byte-identical to the verified original")
    rows = prior_files()
    write_json(dest, {"snapshot_created_utc": now(), "scope": "All regular files in WP12/WP13/WP14, including existing outputs and caches",
        "preservation_claim": "Byte preservation from this packaging snapshot onward; not a retroactive pre-WP15 snapshot",
        "packages": PRIOR_PACKAGES, "file_count": len(rows), "files": rows,
        "request": {"attachment_path": str(attachment), "attachment_sha256": REQUEST_SHA256,
                    "copy_path": "WP15_REQUEST.md", "copy_sha256": REQUEST_SHA256, "size_bytes": attachment.stat().st_size}})
    print(json.dumps({"snapshot": str(dest), "files": len(rows), "request_sha256": REQUEST_SHA256}))


def strip_nonmarkdown(text):
    """Blank fenced/inline code and TeX math before finding Markdown links."""
    lines = text.splitlines(keepends=True)
    output, fence = [], None
    for line in lines:
        found = re.match(r"^\s*(`{3,}|~{3,})", line)
        if found:
            mark = found.group(1)[0]
            if fence is None:
                fence = mark
            elif mark == fence:
                fence = None
            output.append("\n")
        else:
            output.append("\n" if fence else line)
    text = "".join(output)
    text = re.sub(r"\\\[.*?\\\]", " ", text, flags=re.S)
    text = re.sub(r"\\\(.*?\\\)", " ", text, flags=re.S)
    text = re.sub(r"\$\$.*?\$\$", " ", text, flags=re.S)
    text = re.sub(r"(?<!\\)\$[^\n$]*?(?<!\\)\$", " ", text)
    text = re.sub(r"(`+).*?\1", " ", text)
    return text


def markdown_targets(text):
    clean = strip_nonmarkdown(text)
    targets = []
    # Unescaped brackets only. A tiny balanced-parenthesis scan handles filenames
    # containing parentheses and deliberately ignores TeX \[...\]/\(...\).
    for match in re.finditer(r"(?<!\\)!?\[(?:[^\]\\]|\\.)*\]\(", clean):
        start = match.end()
        pos, depth = start, 1
        while pos < len(clean) and depth:
            if clean[pos] == "\\":
                pos += 2
                continue
            if clean[pos] == "(":
                depth += 1
            elif clean[pos] == ")":
                depth -= 1
            pos += 1
        if not depth:
            raw = clean[start:pos-1].strip()
            if raw.startswith("<") and ">" in raw:
                raw = raw[1:raw.index(">")]
            else:
                raw = re.split(r'\s+[\"\']', raw, maxsplit=1)[0].strip()
            targets.append(raw)
    # Reference-definition targets are checked too, including unused definitions.
    for match in re.finditer(r"^\s{0,3}\[[^\]]+\]:\s*(<[^>]+>|\S+)", clean, re.M):
        targets.append(match.group(1).strip("<>"))
    return targets


def audit(allow_incomplete=False):
    errors, pending, warnings = [], [], []
    checked = []
    for name in REQUIRED:
        path = ROOT / name
        if not path.is_file() or path.stat().st_size == 0:
            pending.append(f"Missing/empty required deliverable: {name}")
    for name in SCIENTIFIC_OUTPUTS:
        if not (DATA / name).is_file():
            errors.append(f"Missing scientific output: data/{name}")
    json_data = {}
    for path in sorted(ROOT.rglob("*.json")):
        try:
            json_data[path.relative_to(ROOT).as_posix()] = strict_json(path)
        except (ValueError, OSError) as error:
            errors.append(f"Invalid JSON {path.relative_to(ROOT)}: {error}")
    checked.append({"name": "strict_json", "files": len(json_data), "finite_numbers_and_unique_keys": True})
    syntax = []
    for path in sorted((ROOT / "code").rglob("*.py")):
        try:
            tree = ast.parse(path.read_text(encoding="utf-8-sig"), filename=str(path))
            compile(tree, str(path), "exec", dont_inherit=True, optimize=0)
            syntax.append({"path": path.relative_to(ROOT).as_posix(), "python_assert_source_sites": sum(isinstance(n, ast.Assert) for n in ast.walk(tree))})
        except (SyntaxError, OSError, ValueError) as error:
            errors.append(f"Python compile failure {path.name}: {error}")
    checked.append({"name": "python_AST_compile", "files": syntax, "execution": False})
    broken = []
    local_links = 0
    for path in sorted(ROOT.rglob("*.md")):
        if path.name == "WP15_REQUEST.md":
            continue  # Verbatim research request is not authored navigational Markdown.
        for raw in markdown_targets(path.read_text(encoding="utf-8-sig")):
            if not raw or raw.startswith("#"):
                continue
            split = urlsplit(raw)
            if split.scheme or raw.startswith("//"):
                continue
            target = unquote(split.path)
            if not target:
                continue
            local_links += 1
            resolved = (path.parent / target).resolve()
            generated_here = {(DATA/name).resolve() for name in ["package_audit.json", "package_validation.json", "package_file_manifest.json"]}
            if not resolved.exists() and resolved not in generated_here:
                broken.append({"source": path.relative_to(ROOT).as_posix(), "target": raw})
    for item in broken:
        resolved = ((ROOT / item["source"]).parent / unquote(urlsplit(item["target"]).path)).resolve()
        is_pending = any(resolved == (ROOT / name).resolve() for name in REQUIRED)
        (pending if is_pending else errors).append(f"Broken local link: {item['source']} -> {item['target']}")
    checked.append({"name": "local_markdown_links", "checked": local_links, "broken": broken,
                    "scope": "File targets checked; anchors, remote URLs, code and TeX math excluded"})
    # Guard the link parser against the known LaTeX false-positive pattern.
    parser_sample = r"\[x\]\(y\) and [actual](target.md) and ` [code](missing.md) `"
    if markdown_targets(parser_sample) != ["target.md"]:
        errors.append("Markdown parser self-check failed")
    synthesis = ROOT / "WP15_final_synthesis.md"
    qs = []
    if synthesis.is_file():
        qs = [int(n) for n in re.findall(r"^#{1,6}\s+Q(\d{1,2})\s*[.\u2014:\-]", synthesis.read_text(encoding="utf-8-sig"), re.M)]
        if Counter(qs) != Counter(range(1,31)):
            pending.append(f"Synthesis must have exactly one Q1–Q30 heading each; found {qs}")
    checked.append({"name": "thirty_question_headings", "found": qs})
    neg = ROOT / "ledgers" / "negative_results.md"
    ncs = []
    if neg.is_file():
        ncs = [int(n) for n in re.findall(r"^\s*\|\s*NC0?(\d{1,2})\s*\|", neg.read_text(encoding="utf-8-sig"), re.M)]
        if Counter(ncs) != Counter(range(1,23)):
            pending.append(f"Negative ledger must contain exactly NC01–NC22 rows; found {ncs}")
    checked.append({"name": "twenty_two_negative_controls", "found": ncs})
    snapshot = json_data.get("data/prior_package_manifest.json")
    preservation = {}
    if not snapshot:
        errors.append("Prior-package preservation snapshot missing or invalid")
    else:
        expected = {row["path"]: row for row in snapshot["files"]}
        actual = {row["path"]: row for row in prior_files()}
        changed = [name for name in expected.keys() & actual.keys() if expected[name] != actual[name]]
        added, removed = sorted(actual.keys()-expected.keys()), sorted(expected.keys()-actual.keys())
        preservation = {"files": len(expected), "changed": sorted(changed), "added": added, "removed": removed,
                        "baseline_created_utc": snapshot["snapshot_created_utc"]}
        if changed or added or removed or snapshot["file_count"] != len(expected):
            errors.append("WP12/WP13/WP14 preservation check failed")
        request = ROOT / "WP15_REQUEST.md"
        if not request.exists() or sha(request) != REQUEST_SHA256:
            errors.append("WP15 request copy differs from the exact original attachment")
        attachment = Path(snapshot["request"]["attachment_path"])
        if attachment.is_file():
            if sha(attachment) != REQUEST_SHA256:
                errors.append("Original WP15 attachment hash changed")
        else:
            warnings.append("Original external attachment unavailable; request copy checked against recorded verified SHA-256")
        if snapshot["request"]["attachment_sha256"] != REQUEST_SHA256 or snapshot["request"]["copy_sha256"] != REQUEST_SHA256:
            errors.append("Recorded request hash differs from verified constant")
        preservation["request_sha256"] = REQUEST_SHA256
        preservation["original_attachment_available"] = attachment.is_file()
    checked.append({"name": "prior_files_and_exact_request", **preservation})
    # Named check registries, not invented counts for assert-only implementations.
    named = {}
    for key in ["data/replica_validation.json", "data/foundations_gravity_controls.json"]:
        obj = json_data.get(key)
        if obj is None:
            continue
        rows = obj.get("checks", [])
        passed = isinstance(rows, list) and bool(rows) and all(row.get("passed") is True for row in rows)
        if not passed or ("count" in obj and obj["count"] != len(rows)) or obj.get("all_passed", True) is not True:
            errors.append(f"Failed/inconsistent named check registry: {key}")
        for row in rows:
            if "error" in row and "tolerance" in row and row["error"] > row["tolerance"]:
                errors.append(f"Numerical check exceeds tolerance: {key}: {row['name']}")
        named[key] = {"recorded_cases": len(rows), "all_passed": passed}
    for key, expected in [("data/modular_universal_controls.json",6),("data/equilibrium_information_controls.json",9)]:
        obj=json_data.get(key)
        if obj is not None:
            if obj.get("checks") != expected:
                errors.append(f"Unexpected declared control count: {key}")
            named[key] = {"declared_control_count":obj.get("checks"),"per_case_registry":False,"pass_evidence":"successful unoptimized program run with Python assertions; see run manifest"}
    checked.append({"name":"schema_specific_scientific_checks","records":named})
    run = json_data.get("data/run_manifest.json")
    runtime = []
    if run is None:
        pending.append("No sequential run_manifest.json yet")
    else:
        expected_programs = ["universal_modular_equilibrium.py","dynamical_relational_equilibrium.py","replica_variational_bridge.py","foundations_and_gravity_controls.py"]
        if (ROOT/"code"/"make_figures.py").exists():
            expected_programs.append("make_figures.py")
        executed=[row["program"] for row in run.get("programs",[])]
        if executed != expected_programs or run.get("all_programs_succeeded") is not True:
            errors.append(f"Incomplete/failed sequential execution: expected {expected_programs}, got {executed}")
        if snapshot and run.get("prior_snapshot_sha256") != sha(DATA/"prior_package_manifest.json"):
            errors.append("Preservation snapshot changed since program execution")
        for row in run.get("programs",[]):
            if row["returncode"] != 0 or row.get("missing_outputs"):
                errors.append(f"Program failure: {row['program']}")
            if sha(ROOT/"code"/row["program"]) != row["source_sha256"]:
                errors.append(f"Program source changed since run: {row['program']}")
            for kind in ["log", "execution_record"]:
                path=ROOT/row[kind]
                if not path.exists() or sha(path) != row.get(kind+"_sha256"):
                    errors.append(f"Missing/changed {kind}: {row['program']}")
            record=json_data.get(row.get("execution_record"))
            if record:
                if record["status"] != "success" or record["source_sha256"] != row["source_sha256"]:
                    errors.append(f"Invalid execution evidence: {row['program']}")
                total=sum(record["assertion_executions_by_line"].values())
                if total != record["successful_python_assert_executions"]:
                    errors.append(f"Inconsistent runtime assertion count: {row['program']}")
                runtime.append({"program":row["program"],"successful_python_assert_executions":total,
                                "distinct_assert_source_sites":len(record["python_assert_source_sites"])})
            for output in row.get("outputs",[]):
                path=ROOT/output["path"]
                if not path.is_file() or sha(path) != output["sha256"]:
                    errors.append(f"Scientific/figure output changed since run: {output['path']}")
        if (ROOT/"code"/"make_figures.py").exists():
            for suffix,magic in [(".png",b"\x89PNG\r\n\x1a\n"),(".pdf",b"%PDF-")]:
                figures=list((ROOT/"figures").glob("*"+suffix))
                if not figures:
                    errors.append(f"Figure program exists but no {suffix} artifact was produced")
                for figure in figures:
                    if not figure.read_bytes().startswith(magic):
                        errors.append(f"Invalid figure signature: {figure.name}")
    checked.append({"name":"actual_program_execution","runtime_assertions":runtime,
                    "counting_note":"Runtime assert executions and named check cases are distinct evidence; no combined independent-test total is claimed."})
    # Content inventory deliberately omits audit/run metadata and generated logs.
    inventory=[]
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts or path.suffix==".pyc":
            continue
        relative=path.relative_to(ROOT).as_posix()
        if path.suffix==".log" or "manifest" in path.name or path.name in ["package_audit.json", "package_validation.json"] or path.name.startswith("execution_"):
            continue
        inventory.append({"path":relative,"size_bytes":path.stat().st_size,"sha256":sha(path)})
    DATA.mkdir(parents=True,exist_ok=True)
    write_json(DATA/"package_file_manifest.json",{"created_utc":now(),"exclusions":"*.log, *manifest*, package_audit.json, package_validation.json, execution_*, __pycache__, *.pyc", "files":inventory,"file_count":len(inventory)})
    result={"audited_utc":now(),"errors":errors,"pending":pending,"warnings":warnings,
            "complete":not errors and not pending,"integrity_and_numerics_passed":not errors,
            "preliminary_mode":allow_incomplete,"checks":checked,"inventory_file_count":len(inventory)}
    write_json(DATA/"package_audit.json",result)
    write_json(DATA/"package_validation.json",result)
    print(json.dumps({"complete":result["complete"],"errors":errors,"pending":pending,"warnings":warnings,
                      "prior_files":preservation.get("files"),"runtime_assertions":runtime,"named_checks":named},indent=2))
    return 1 if errors or (pending and not allow_incomplete) else 0


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--allow-incomplete",action="store_true")
    parser.add_argument("--snapshot-prior",action="store_true",help="Create preservation baseline only once; never overwrite")
    parser.add_argument("--attachment",type=Path,default=DEFAULT_ATTACHMENT)
    args=parser.parse_args()
    if args.snapshot_prior:
        snapshot_prior(args.attachment)
        return 0
    return audit(args.allow_incomplete)


if __name__=="__main__":
    raise SystemExit(main())
