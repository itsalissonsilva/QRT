"""Regenerate the three control records and the figure in an empty directory."""
import json
from math import isclose
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


ROOT=Path(__file__).resolve().parent
JOBS=(("receiver_check.py","receiver.json"),("transport_check.py","transport.json"),
      ("verify_dynamics.py","dynamics.json"),("figure.py","collective_responses.png"))


def equivalent(x,y):
    if type(x) is not type(y):
        return False
    if isinstance(x,dict):
        return x.keys()==y.keys() and all(equivalent(x[k],y[k]) for k in x)
    if isinstance(x,list):
        return len(x)==len(y) and all(equivalent(a,b) for a,b in zip(x,y))
    if isinstance(x,float):
        return isclose(x,y,abs_tol=3e-13,rel_tol=2e-10)
    return x==y


def main():
    with tempfile.TemporaryDirectory(prefix="qrt_relational_stats_") as tmp:
        stage=Path(tmp)
        env=dict(os.environ,OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MKL_NUM_THREADS="1",
                 PYTHONDONTWRITEBYTECODE="1",MPLCONFIGDIR=str(stage/".mpl"))
        for script,record in JOBS:
            shutil.copy(ROOT/script,stage/script)
            subprocess.run([sys.executable,str(stage/script)],env=env,cwd=stage,check=True)
            if record.endswith(".json"):
                data=[json.loads((p/record).read_text(encoding="utf-8")) for p in (stage,ROOT)]
                assert equivalent(*data),record
            else:
                assert (stage/record).read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
    result=dict(initial_inputs="Four Python sources only; no archived numerical data.",
                numerical_records=[out for _,out in JOBS if out.endswith(".json")],
                figure=JOBS[-1][1],scope="Algebraic selection, receiver tomography and regional dynamics.")
    (ROOT/"verification.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print("All three control records reproduced.")


if __name__=="__main__":
    main()
