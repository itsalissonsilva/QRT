"""Run WP17 programs sequentially, preserving old packages and saving exact provenance."""
from __future__ import annotations
import argparse
from datetime import datetime,timezone
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parents[1]


def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--allow-pending",action="store_true")
    parser.add_argument("--changed",action="store_true",help="Reuse matching completed steps; rerun changed dependencies/outputs and preservation")
    args=parser.parse_args()
    logs=ROOT/"logs";logs.mkdir(exist_ok=True)
    programs=["preservation.py","connected_geometry.py","connected_counting.py",
              "connected_equilibrium.py","make_figures.py"]
    inputs=["code/"+p for p in programs]+["code/common_model.py","MODEL_SPEC_v1.md","MODEL_SPEC_v2.md"]
    target=logs/"run_manifest.json"
    previous=json.loads(target.read_text(encoding="utf-8")) if args.changed and target.exists() else {}
    manifest={"started_utc":datetime.now(timezone.utc).isoformat(),"python":sys.version,
              "platform":platform.platform(),
              "dependencies":{p:importlib.metadata.version(p) for p in ("numpy","scipy","matplotlib")},
              "scientific_source_hashes":{p:digest(ROOT/p) for p in inputs},"steps":[],
              "mode":"changed dependencies" if args.changed else "full sequential run",
              "prior_run_started_utc":previous.get("started_utc")}
    outputs_by_program={
      "connected_geometry.py":["data/connected_geometry.json"],
      "connected_counting.py":["data/counting_connected.json","data/counting_validation.json"],
      "connected_equilibrium.py":["data/equilibrium_connected.json","data/equilibrium_validation.json"],
      "make_figures.py":["data/figure_provenance.json","figures/connected_spectral_modular.png","figures/connected_spectral_modular.pdf"]}
    env=os.environ.copy();env["PYTHONIOENCODING"]="utf-8";env["PYTHONDONTWRITEBYTECODE"]="1"
    env["MPLBACKEND"]="Agg"
    for program in programs:
        deps={"code/"+program,*[p for p in inputs if p.startswith("MODEL_")]}
        if program in ("connected_counting.py","connected_equilibrium.py"):
            deps.update({"code/common_model.py","code/connected_geometry.py"})
        if program=="make_figures.py":deps.update(inputs)
        prior_steps=[s for s in previous.get("steps",[]) if s["program"]==program]
        can_reuse=(program!="preservation.py" and len(prior_steps)==1 and prior_steps[0]["returncode"]==0
                   and all(previous.get("scientific_source_hashes",{}).get(p)==manifest["scientific_source_hashes"].get(p) for p in deps)
                   and all((ROOT/p).exists() and previous.get("output_hashes",{}).get(p)==digest(ROOT/p)
                           for p in outputs_by_program[program]))
        if program=="make_figures.py" and any(s.get("executed_this_run") and s["program"]!="preservation.py" for s in manifest["steps"]):can_reuse=False
        if can_reuse:
            step=dict(prior_steps[0]);step["executed_this_run"]=False
            manifest["steps"].append(step)
            print("Reusing verified unchanged "+program,flush=True)
            continue
        print("Running "+program,flush=True)
        start=time.perf_counter();log=logs/(Path(program).stem+".log")
        with log.open("w",encoding="utf-8") as stream:
            completed=subprocess.run([sys.executable,str(ROOT/"code"/program)],cwd=ROOT,env=env,
                                     stdout=stream,stderr=subprocess.STDOUT,check=False)
        manifest["steps"].append({"program":program,"arguments":[],"returncode":completed.returncode,
                                  "seconds":time.perf_counter()-start,"log":log.relative_to(ROOT).as_posix(),
                                  "executed_this_run":True,"completed_utc":datetime.now(timezone.utc).isoformat()})
        target.write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
        print(f"  exit{completed.returncode}; {manifest['steps'][-1]['seconds']:.2f}s",flush=True)
        if completed.returncode:raise SystemExit(completed.returncode)
    outputs=["data/connected_geometry.json","data/counting_connected.json","data/counting_validation.json",
             "data/equilibrium_connected.json","data/equilibrium_validation.json","data/figure_provenance.json",
             "figures/connected_spectral_modular.png","figures/connected_spectral_modular.pdf"]
    manifest["output_hashes"]={p:digest(ROOT/p) for p in outputs}
    manifest["completed_science_utc"]=datetime.now(timezone.utc).isoformat()
    target.write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    command=[sys.executable,str(ROOT/"code/audit_package.py")]
    if args.allow_pending:command.append("--allow-pending")
    result=subprocess.run(command,cwd=ROOT,env=env,check=False)
    raise SystemExit(result.returncode)


if __name__=="__main__":main()
