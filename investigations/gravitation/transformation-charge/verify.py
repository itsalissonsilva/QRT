"""Rerun the transformation, price, vacuum and equilibrium experiments on fresh outputs."""
import argparse
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


DEPENDENCIES = (
    "statistical-mechanics/refinement/deformation/bracket.py",
    "statistical-mechanics/refinement/finitegap/finitegap.py",
    "statistical-mechanics/refinement/nativeward/nativeward.py",
)


def compare(a, b, key):
    if isinstance(a, dict):
        if not isinstance(b, dict) or a.keys() != b.keys():
            raise ValueError(f"Fields differ at {key}")
        return sum(compare(a[k], b[k], f"{key}.{k}") for k in a)
    if isinstance(a, list):
        if not isinstance(b,list) or len(a) != len(b):
            raise ValueError(f"Length differs at {key}")
        return sum(compare(x, y, f"{key}[{i}]") for i, (x, y) in enumerate(zip(a, b)))
    if isinstance(a,float):
        if not isinstance(b, (float, int)) or not math.isclose(a,b,abs_tol=1e-8,rel_tol=4e-7):
            raise ValueError(f"{key}: {a} versus {b}")
    elif type(a) is not type(b) or a != b:
        raise ValueError(f"{key}: {a!r} versus {b!r}")
    return 1


def main():
    root=Path(__file__).resolve().parent
    parser=argparse.ArgumentParser()
    parser.add_argument("names",nargs="*",help="optional subset of solver stems")
    args=parser.parse_args()
    scripts=sorted(root.glob("*/*.py"))
    chosen=[s for s in scripts if not args.names or s.stem in args.names]
    if not chosen or set(args.names)-{s.stem for s in chosen}:
        parser.error("unknown or empty solver selection")
    env=os.environ.copy()
    for var in ("OMP_NUM_THREADS","MKL_NUM_THREADS","OPENBLAS_NUM_THREADS"):
        env[var]="1"
    with tempfile.TemporaryDirectory() as tmp:
        workspace=Path(tmp)
        for path in [*scripts,*(root.parents[1]/dep for dep in DEPENDENCIES)]:
            out=workspace/path.relative_to(root.parents[1])
            out.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(path,out)
        for path in chosen:
            runnable=workspace/path.relative_to(root.parents[1])
            subprocess.run([sys.executable,"-B",str(runnable),"--write"],check=True,
                           cwd=workspace,env=env,stdout=subprocess.DEVNULL)
            archived=json.loads(path.with_suffix(".json").read_text(encoding="utf-8"))
            actual=json.loads(runnable.with_suffix(".json").read_text(encoding="utf-8"))
            count=compare(archived,actual,path.stem)
            print(f"{path.stem}: {count} archived fields reproduced",flush=True)


if __name__=="__main__":
    main()
