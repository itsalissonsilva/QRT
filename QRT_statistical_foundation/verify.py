"""Reproduce all archived data in a clean directory. Every solver has its own local output."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import math
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile

import numpy as np
import scipy
import threadpoolctl

ROOT=Path(__file__).resolve().parent
OUTPUT={"replica/receiver.py":"slabs.json","gap_certificate.py":"gap_bounds.json"}


def compare(ref,actual,key,record):
    if isinstance(ref,dict):
        if ref.keys()!=actual.keys():
            raise ValueError(f"Different fields at {key}")
        for k in ref:
            compare(ref[k],actual[k],f"{key}.{k}",record)
    elif isinstance(ref,list):
        if len(ref)!=len(actual):
            raise ValueError(f"Different sizes at {key}")
        for i,(r,a) in enumerate(zip(ref,actual)):
            compare(r,a,f"{key}[{i}]",record)
    elif isinstance(ref,float):
        if not math.isfinite(ref) or not math.isfinite(actual):
            raise ValueError(f"Nonfinite result at {key}")
        ratio=abs(ref-actual)/(2e-6+2e-6*abs(ref))
        record["float_values"]+=1
        if ratio>record["max_fraction_of_tolerance"]:
            record.update(max_fraction_of_tolerance=ratio,largest_difference_at=key)
        if ratio>1:
            raise ValueError(f"{key}: archived {ref}, fresh {actual}")
    elif ref!=actual:
        raise ValueError(f"{key}: archived {ref}, fresh {actual}")


def scientific_checks(data):
    load=lambda rel:json.loads((data/rel).read_text(encoding="utf-8"))
    joint=load("cyclic/joint.json")
    assert all(x["ground_residual"]<1e-8 for x in joint)
    defects=[abs(x["rows"][1]["completion_minus_prediction"]) for x in joint[:4]]
    assert all(b<a for a,b in zip(defects,defects[1:])) and defects[-1]<.0005
    for x in joint:
        assert abs(x["rows"][5]["summed_dlog_rms"])<1e-11 and abs(x["rows"][5]["complete_conditional_slope"])>3
        assert abs(x["rows"][1]["summed_dlog_rms"]-x["rows"][6]["summed_dlog_rms"])<1e-11
    r=load("cyclic/geometry.json")
    assert max(abs(x["volume_integral"]) for x in r["balls"])<1e-11
    small=[x for x in r["balls"] if x["R_over_a"]==64 and x["radial_drive"]==4]
    assert abs(small[0]["ratio"]-1)<.001 and small[-1]["ratio"]<.92
    for row in load("cyclic/overlap.json")["rows"]:
        assert abs(row["finite_radius_prediction"]/row["full_completion_leading"]-1)<1e-7
    shear=load("cyclic/shear.json")
    assert abs(shear[-1]["delta_Smax_leading"]+shear[-2]["delta_Smax_leading"])<1e-9
    assert abs(shear[-1]["delta_Smax_leading"])>.1
    for x in load("cyclic/sewing.json"):
        assert abs(x["replica_slope"]-x["replica_slope_predicted_from_ordinary"])<2e-6


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--record",action="store_true")
    args=ap.parse_args()
    scripts=[*ROOT.glob("*/*.py"),ROOT/"gap_certificate.py"]
    experiments=sorted(scripts,key=lambda p:(not p.as_posix().endswith("replica/receiver.py"),str(p)))
    env=os.environ.copy()
    env.update(OPENBLAS_NUM_THREADS="1",MKL_NUM_THREADS="1",OMP_NUM_THREADS="1",
               PYTHONIOENCODING="utf-8",PYTHONDONTWRITEBYTECODE="1")
    with tempfile.TemporaryDirectory() as tmp:
        work=Path(tmp)
        for file in experiments:
            dst=work/file.relative_to(ROOT)
            dst.parent.mkdir(exist_ok=True)
            shutil.copy2(file,dst)
        def rerun(file):
            rel=file.relative_to(ROOT)
            target=OUTPUT.get(rel.as_posix(),file.stem+".json")
            proc=subprocess.run([sys.executable,str(work/rel)],cwd=work,env=env,capture_output=True,encoding="utf-8")
            if proc.returncode:
                raise RuntimeError(f"{rel} failed\n{proc.stderr[-3000:]}")
            out=rel.parent/target
            record=dict(solver=rel.as_posix(),data=out.as_posix(),float_values=0,max_fraction_of_tolerance=0.)
            compare(json.loads((ROOT/out).read_text()),json.loads((work/out).read_text()),out.as_posix(),record)
            print("Reproduced",rel.as_posix(),flush=True)
            return record
        with ThreadPoolExecutor(max_workers=2) as pool:
            checks=[pool.submit(rerun,file) for file in experiments]
            results=sorted((f.result() for f in as_completed(checks)),key=lambda r:r['solver'])
        scientific_checks(work)
    rec=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,threadpoolctl=threadpoolctl.__version__,
             absolute_tolerance=2e-6,relative_tolerance=2e-6,comparisons=results,scientific_checks="passed")
    if args.record:
        (ROOT/"verification.json").write_text(json.dumps(rec,indent=2)+"\n")
    print("Fresh solver runs and scientific checks passed.")


if __name__=="__main__":
    main()

