"""Regenerate the numerical records in a fresh source-only workspace."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
SOLVERS = ("stress/wilson_stress", "matter/patches", "stress/halfspace", "events/null_tails",
           "bcc/pencil", "bcc/branch_optics", "bcc/rotor_corners", "partner_capture", "matter/screen_cuts",
           "stress/direct_slab")
DEPS = ("gravitation/null-focusing/optical/run_optics.py", "gravitation/null-focusing/optical/native_beams.py",
        "gravitation/null-focusing/optical/native_kick.py", "modular-theory/curved-modular-ball/code/vacuum.py",
        "emergent-geometry/curved-geometry/code/curved_packet.py")


def compare(old,new,location,stats):
    if isinstance(old,dict):
        if old.keys()!=new.keys():
            raise AssertionError(f"Fields differ in {location}")
        for key in old:
            compare(old[key],new[key],f"{location}/{key}",stats)
    elif isinstance(old,list):
        if len(old)!=len(new):
            raise AssertionError(f"Lengths differ in {location}")
        for i,(a,b) in enumerate(zip(old,new)):
            compare(a,b,f"{location}/{i}",stats)
    elif type(old) in (int,float):
        if not math.isclose(old,new,rel_tol=1e-7,abs_tol=5e-11):
            raise AssertionError(f"{location}: {old} vs {new}")
        stats["numbers"]+=1
        stats["max_abs_difference"]=max(stats["max_abs_difference"],abs(old-new))
    elif old!=new:
        raise AssertionError(location)


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--record",type=Path)
    cli.add_argument("--only",choices=SOLVERS,help="Regenerate one numerical record.")
    args=cli.parse_args()
    with TemporaryDirectory(prefix="qrt_congruence_") as tmp:
        root=Path(tmp)
        for src in [*HERE.rglob("*.py"),*(HERE.parents[1]/name for name in DEPS)]:
            dest=root/src.relative_to(HERE.parents[1])
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(src,dest)
        work=root/HERE.relative_to(HERE.parents[1])
        def run(stem):
            script=work/(stem+".py")
            env=os.environ | {"OPENBLAS_NUM_THREADS":"1", "OMP_NUM_THREADS":"1","MKL_NUM_THREADS":"1"}
            result=subprocess.run([sys.executable,str(script)],cwd=work,env=env,text=True,capture_output=True)
            if result.returncode:
                raise RuntimeError(f"{script.name}: {result.stderr[-2000:]}")
            rel=stem+".json"
            stats=dict(archive=rel,numbers=0,max_abs_difference=0.)
            compare(json.loads((HERE/rel).read_text(encoding="utf-8")),
                    json.loads((work/rel).read_text(encoding="utf-8")),rel,stats)
            print("Verified",rel,flush=True)
            return stats
        with ThreadPoolExecutor(max_workers=2) as pool:
            rows=list(pool.map(run,[args.only] if args.only else SOLVERS))
    record=dict(archives=len(rows),numeric_fields=sum(r["numbers"] for r in rows),results=rows)
    if args.record:
        args.record.write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")
    print("Recomputed",record["archives"],"records.")


if __name__=="__main__":
    main()
