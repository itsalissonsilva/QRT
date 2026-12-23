"""Run each independent calculation in a temporary copy and compare the full numerical records."""
import argparse
import json
import math
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


ROOT=Path(__file__).resolve().parent
JOBS=("current","clocks","release","medium/orbital","interferometry/tomography",
      "interferometry/parity","partner/charging","partner/return_transfer","partner/vacuum_cone")


def compare(a,b,path,counts):
    if isinstance(a,dict):
        assert isinstance(b,dict) and set(a)==set(b),path
        for key in a:
            compare(a[key],b[key],path+"/"+key,counts)
    elif isinstance(a,list):
        assert isinstance(b,list) and len(a)==len(b),path
        for i,(left,right) in enumerate(zip(a,b)):
            compare(left,right,path+"/"+str(i),counts)
    elif isinstance(a,(int,float)) and not isinstance(a,bool):
        assert math.isfinite(b) and math.isclose(a,b,abs_tol=1.e-12,rel_tol=1.e-6),(path,a,b)
        counts.append(abs(a-b))
    else:
        assert a==b,path


def run(job,work):
    script=Path(job+".py")
    if not (work/script).is_file():
        raise FileNotFoundError(script)
    env={**os.environ,"OPENBLAS_NUM_THREADS":"1","OMP_NUM_THREADS":"1","MKL_NUM_THREADS":"1"}
    process=subprocess.run([sys.executable,str(work/script)],env=env,cwd=work,capture_output=True,text=True)
    if process.returncode:
        raise RuntimeError(f"{job}\n{process.stderr}")
    output=script.with_suffix(".json")
    counts=[]
    compare(json.loads((ROOT/output).read_text(encoding="utf-8")),
            json.loads((work/output).read_text(encoding="utf-8")),job,counts)
    return dict(job=job,numbers=len(counts),max_absolute_difference=max(counts))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record",action="store_true")
    args=parser.parse_args()
    with TemporaryDirectory() as tmp, ThreadPoolExecutor(max_workers=2) as pool:
        work=Path(tmp)
        for job in JOBS:
            script=Path(job+".py")
            (work/script).parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(ROOT/script,work/script)
        records=list(pool.map(lambda job:run(job,work),JOBS))
    report=dict(numerical_entries=sum(r["numbers"] for r in records),records=records)
    print(json.dumps(report,indent=2))
    if args.record:
        (ROOT/"verification.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
