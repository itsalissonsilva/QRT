"""Recompute the numerical records in an isolated copy of the sources."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
DEPS = ("gravitation/boundary-charges/frames/station.py","statistical-mechanics/regional-composition/sewing_check.py")
JOBS = [("vacuum_check.py",(),"vacuum_check.json"),("sequential.py",(),"sequential.json"),
        ("seam/join.py",(),"seam/join.json"),("focusing/selected_cuts.py",(),"focusing/selected_cuts.json"),
        ("focusing/equal_delay.py",(),"focusing/equal_delay.json")]
for d in (3,5,7):
    JOBS += [("rods/optimal_rods.py",("--angles",str(d)),f"rods/rods_d{d}.json"),
             ("rods/bandlimited.py",("--angles",str(d)),f"rods/bandlimited_d{d}.json")]


def compare(x,y,path,stats):
    if isinstance(x,dict):
        if x.keys()!=y.keys():
            raise ValueError(path)
        for k in x:
            compare(x[k],y[k],f"{path}/{k}",stats)
    elif isinstance(x,list):
        if len(x)!=len(y):
            raise ValueError(path)
        for i,(a,b) in enumerate(zip(x,y)):
            compare(a,b,f"{path}/{i}",stats)
    elif isinstance(x,(int,float)):
        delta=abs(x-y)
        if not delta<=5e-8+2e-7*abs(x):
            raise ValueError(f"{path}: {x} versus {y}")
        stats["numeric_fields"]+=1
        stats["max_absolute_difference"]=max(stats["max_absolute_difference"],delta)
    elif x!=y:
        raise ValueError(path)


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--record",type=Path)
    args=cli.parse_args()
    with TemporaryDirectory(prefix="qrt_selected_vacuum_") as temp:
        root=Path(temp)
        folder=root/HERE.relative_to(HERE.parents[1])
        for src in [*HERE.rglob("*.py"),*(HERE.parents[1]/d for d in DEPS)]:
            dest=root/src.relative_to(HERE.parents[1])
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(src,dest)
        def once(job):
            script,flags,output=job
            env=os.environ | {"OPENBLAS_NUM_THREADS":"1","OMP_NUM_THREADS":"1","MKL_NUM_THREADS":"1"}
            result=subprocess.run([sys.executable, str(folder/script),*flags], cwd=folder,env=env,
                                  capture_output=True,text=True)
            if result.returncode:
                raise RuntimeError(f"{script}: {result.stderr[-1500:]}")
            stats=dict(archive=output,numeric_fields=0,max_absolute_difference=0.)
            compare(json.loads((HERE/output).read_text(encoding="utf-8")),
                    json.loads((folder/output).read_text(encoding="utf-8")),output,stats)
            print("Reproduced",output,flush=True)
            return stats
        with ThreadPoolExecutor(max_workers=2) as ex:
            rows=list(ex.map(once,JOBS))
    report=dict(archives=len(rows),numeric_fields=sum(r["numeric_fields"] for r in rows),results=rows)
    if args.record:
        args.record.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(report["archives"],"numerical records verified.")


if __name__=="__main__":
    main()

