"""Regenerate the complete transport data from a fresh copy of the source files."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import json
import math
import os
import shutil
import subprocess
import sys

HERE=Path(__file__).resolve().parent
JOBS=("measure/aperture","measure/determinant","partner/exchange_screen","measure/proper_aperture",
      "release/released","partner/trimer_clock","micro/triangle","micro/charge_check","selection/remote",
      "null/weights","partner/angles")


def compare(a,b,where,report):
    if type(a) is dict:
        if a.keys()!=b.keys():
            raise AssertionError(where)
        for key in a:
            compare(a[key],b[key],f"{where}/{key}",report)
    elif type(a) is list:
        if len(a)!=len(b):
            raise AssertionError(where)
        for i,(left,right) in enumerate(zip(a,b)):
            compare(left,right,f"{where}/{i}",report)
    elif type(a) in (float,int):
        if not math.isclose(a,b,rel_tol=2e-7,abs_tol=1e-9):
            raise AssertionError(f"{where}: {a} vs {b}")
        report["numeric_entries"]+=1
        report["max_abs_difference"]=max(report["max_abs_difference"],abs(a-b))
    elif a!=b:
        raise AssertionError(where)


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--record",type=Path)
    args=cli.parse_args()
    with TemporaryDirectory(prefix="qrt_common_transport_") as temp:
        work=Path(temp)
        for source in HERE.rglob("*.py"):
            dest=work/source.relative_to(HERE)
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(source,dest)
        def run(name):
            env=os.environ|{"OPENBLAS_NUM_THREADS":"1","OMP_NUM_THREADS":"1","MKL_NUM_THREADS":"1"}
            proc=subprocess.run([sys.executable,str(work/(name+".py"))],cwd=work,text=True,
                                capture_output=True,env=env)
            if proc.returncode:
                raise RuntimeError(proc.stderr[-3000:])
            path=name+".json"
            def read(folder):
                return json.loads((folder/path).read_text(encoding="utf-8"))
            report=dict(path=path,numeric_entries=0,max_abs_difference=0.)
            compare(read(HERE),read(work),path,report)
            print("Verified",path,flush=True)
            return report
        with ThreadPoolExecutor(max_workers=2) as pool:
            rows=list(pool.map(run,JOBS))
        rows.append(run("measure/audit_remote"))
    result=dict(records=len(rows),numeric_entries=sum(v["numeric_entries"] for v in rows),results=rows)
    if args.record:
        args.record.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print("Reproduced",result["records"],"records.")


if __name__=="__main__":
    main()
