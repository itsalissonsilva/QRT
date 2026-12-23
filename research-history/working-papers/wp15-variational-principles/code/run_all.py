"""Run the current WP15 programs sequentially, record evidence, then audit.

Usage: python code/run_all.py [--allow-incomplete]
Each child uses an in-memory AST insertion immediately AFTER each Python assert
to count successful assertion executions. Scientific source files are unchanged.
Named check() cases are separately interpreted by audit_package.py. Repeated
assertions in loops are counted as executions, not independent scientific tests.
"""
from pathlib import Path
import argparse
import ast
from collections import Counter
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import json
import os
import platform
import subprocess
import sys
import time
import traceback

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
LOGS = ROOT / "logs"
PROGRAM_OUTPUTS = {
    "universal_modular_equilibrium.py": ["modular_universal_controls.json", "equilibrium_information_controls.json"],
    "dynamical_relational_equilibrium.py": ["relational_joint_equilibrium.json", "relational_exchange_trajectories.json", "relational_local_transfer.json"],
    "replica_variational_bridge.py": ["replica_mechanical.json", "replica_noncommuting.json", "replica_charge_ring.json", "replica_fock_trace.json", "replica_validation.json"],
    "foundations_and_gravity_controls.py": ["foundations_gravity_controls.json"],
}


def now():
    return datetime.now(timezone.utc).isoformat()


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, data):
    Path(path).write_text(json.dumps(data, indent=2, allow_nan=False) + "\n", encoding="utf-8")


class CountPassedAssertions(ast.NodeTransformer):
    def visit_Assert(self, node):
        self.generic_visit(node)
        counter = ast.Expr(value=ast.Call(func=ast.Name(id="__wp15_record_passed_assert__", ctx=ast.Load()),
                                         args=[ast.Constant(node.lineno)], keywords=[]))
        return [node, ast.copy_location(counter, node)]


def execute_child(program, result_path):
    """Internal child entry: original __file__/__main__, fresh Python process."""
    path = (ROOT / "code" / program).resolve()
    if path.parent != (ROOT / "code").resolve() or not path.is_file():
        raise ValueError("Only a current code-directory program is allowed")
    if sys.flags.optimize:
        raise RuntimeError("Python optimization disables asserts; run without -O")
    source = path.read_text(encoding="utf-8-sig")
    tree = ast.parse(source, filename=str(path))
    sites = sorted(n.lineno for n in ast.walk(tree) if isinstance(n, ast.Assert))
    counts = Counter()
    transformed = ast.fix_missing_locations(CountPassedAssertions().visit(tree))
    compiled = compile(transformed, str(path), "exec", dont_inherit=True, optimize=0)
    start = time.perf_counter()
    record = {"program": program, "source_sha256": sha(path), "started_utc": now(),
              "python_assert_source_sites": sites, "instrumentation": "counter inserted after each successful Python assert; no source file changed"}
    def passed(line):
        counts[line] += 1
    scope = {"__name__": "__main__", "__file__": str(path), "__package__": None,
             "__builtins__": __builtins__, "__wp15_record_passed_assert__": passed}
    sys.argv = [str(path)]
    sys.path.insert(0, str(path.parent))
    code = 0
    try:
        exec(compiled, scope)
        record["status"] = "success"
    except SystemExit as error:
        code = error.code if isinstance(error.code, int) else (0 if error.code is None else 1)
        record["status"] = "success" if code == 0 else "failure"
        if code:
            traceback.print_exc()
    except BaseException as error:
        code = 1
        record.update(status="failure", exception_type=type(error).__name__, exception=str(error))
        traceback.print_exc()
    finally:
        record.update(finished_utc=now(), elapsed_seconds=time.perf_counter()-start,
                      successful_python_assert_executions=sum(counts.values()),
                      assertion_executions_by_line={str(k): v for k, v in sorted(counts.items())},
                      counting_note="Repeated successful Python assert executions are counted; named check() cases are separate and must not be added as independent-theorem counts.")
        write_json(result_path, record)
    return code


def run(allow_incomplete=False):
    if sys.flags.optimize:
        raise RuntimeError("Run without Python -O: assertions are required")
    DATA.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    if not (DATA / "prior_package_manifest.json").exists():
        raise RuntimeError("Prior-package preservation snapshot is missing; do not silently replace its baseline")
    programs = list(PROGRAM_OUTPUTS)
    if (ROOT / "code" / "make_figures.py").is_file():
        programs.append("make_figures.py")
    manifest = {"started_utc": now(), "python": sys.version, "platform": platform.platform(),
                "versions": {name: importlib.metadata.version(name) for name in ["numpy", "scipy", "sympy", "matplotlib"]},
                "execution_order": programs, "programs": [], "audit_status": "not_started",
                "prior_snapshot_sha256": sha(DATA / "prior_package_manifest.json")}
    manifest_path = DATA / "run_manifest.json"
    write_json(manifest_path, manifest)
    env = os.environ.copy()
    env["PYTHONHASHSEED"] = "0"
    env["MPLBACKEND"] = "Agg"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    any_failed = False
    for program in programs:
        stem = Path(program).stem
        log = LOGS / f"{stem}.log"
        result = DATA / f"execution_{stem}.json"
        print(f"Running {program} ...", flush=True)
        with log.open("w", encoding="utf-8") as stream:
            proc = subprocess.run([sys.executable, "-X", "utf8", str(Path(__file__).resolve()),
                                   "--_execute", program, "--_result", str(result)],
                                  cwd=ROOT.parent, env=env, stdout=stream, stderr=subprocess.STDOUT)
        row = {"program": program, "returncode": proc.returncode,
               "source_sha256": sha(ROOT / "code" / program), "log": log.relative_to(ROOT).as_posix(),
               "log_sha256": sha(log), "execution_record": result.relative_to(ROOT).as_posix()}
        if result.exists():
            execution = json.loads(result.read_text(encoding="utf-8"))
            row.update(execution_record_sha256=sha(result),
                       successful_python_assert_executions=execution["successful_python_assert_executions"],
                       elapsed_seconds=execution["elapsed_seconds"])
        expected = [DATA / name for name in PROGRAM_OUTPUTS.get(program, [])]
        if program == "make_figures.py":
            expected = sorted(f for f in (ROOT / "figures").rglob("*") if f.is_file())
        row["outputs"] = [{"path": p.relative_to(ROOT).as_posix(), "sha256": sha(p), "size_bytes": p.stat().st_size}
                          for p in expected if p.is_file()]
        row["missing_outputs"] = [p.relative_to(ROOT).as_posix() for p in expected if not p.is_file()]
        manifest["programs"].append(row)
        write_json(manifest_path, manifest)
        print(f"  exit={proc.returncode}; log={row['log']}", flush=True)
        if proc.returncode or row["missing_outputs"]:
            any_failed = True
            break
    manifest.update(programs_finished_utc=now(), all_programs_succeeded=not any_failed and len(manifest["programs"])==len(programs),
                    audit_status="running")
    write_json(manifest_path, manifest)
    audit_cmd = [sys.executable, "-X", "utf8", str(ROOT / "code" / "audit_package.py")]
    if allow_incomplete:
        audit_cmd.append("--allow-incomplete")
    audit = subprocess.run(audit_cmd, cwd=ROOT.parent, env=env, text=True, capture_output=True, encoding="utf-8")
    (LOGS / "package_audit.log").write_text(audit.stdout + audit.stderr, encoding="utf-8")
    print(audit.stdout, end="", flush=True)
    if audit.stderr:
        print(audit.stderr, file=sys.stderr, end="")
    manifest.update(audit_status="completed", audit_returncode=audit.returncode, finished_utc=now(),
                    all_passed=manifest["all_programs_succeeded"] and audit.returncode==0)
    if (DATA / "package_audit.json").exists():
        final_audit = json.loads((DATA / "package_audit.json").read_text(encoding="utf-8"))
        manifest["package_complete"] = final_audit["complete"]
        manifest["all_passed"] = manifest["all_passed"] and final_audit["complete"]
    write_json(manifest_path, manifest)
    return 1 if any_failed or audit.returncode else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--allow-incomplete", action="store_true", help="Report missing authoring deliverables as pending; never waive numerical/integrity errors")
    parser.add_argument("--_execute", help=argparse.SUPPRESS)
    parser.add_argument("--_result", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args._execute:
        return execute_child(args._execute, Path(args._result))
    return run(args.allow_incomplete)


if __name__ == "__main__":
    raise SystemExit(main())
