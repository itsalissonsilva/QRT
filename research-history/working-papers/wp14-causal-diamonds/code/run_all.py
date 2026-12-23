"""Reproduce WP14 calculations, figures and audit without modifying previous packages."""
from pathlib import Path
import importlib.metadata
import json
import platform
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parents[1]
PROGRAMS=["operational_intervals.py","microscopic_modular_scaling.py",
          "modular_compatibility_constraints.py","geometric_rigidity.py",
          "nested_curvature.py","make_figures.py"]


def main():
    (ROOT/"logs").mkdir(exist_ok=True)
    rows=[]
    for name in PROGRAMS:
        start=time.perf_counter()
        proc=subprocess.run([sys.executable,"-X","utf8",str(ROOT/"code"/name)],
                            cwd=ROOT.parent,capture_output=True,text=True,encoding="utf-8")
        (ROOT/"logs"/(name+".log")).write_text(
            proc.stdout+("\nSTDERR:\n"+proc.stderr if proc.stderr else ""),
            encoding="utf-8")
        rows.append(dict(program=name,returncode=proc.returncode,
                         seconds=time.perf_counter()-start))
        print(name, "PASS" if proc.returncode==0 else "FAIL",flush=True)
        if proc.returncode:
            print(proc.stderr)
            raise SystemExit(proc.returncode)
    manifest=dict(python=sys.version,platform=platform.platform(),
                  versions={p:importlib.metadata.version(p) for p in
                            ("numpy","scipy","sympy","mpmath","matplotlib")},
                  programs=rows,all_passed=all(r["returncode"]==0 for r in rows))
    (ROOT/"data/run_manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
    subprocess.run([sys.executable,"-X","utf8",str(ROOT/"code/audit_package.py")],
                   cwd=ROOT.parent,check=True)


if __name__=="__main__":
    main()
