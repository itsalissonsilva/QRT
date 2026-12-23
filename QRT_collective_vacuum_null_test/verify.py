"""Re-run the computations from Python source alone under a new temporary root."""
from concurrent.futures import ThreadPoolExecutor
import json
from math import isclose
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parent
PACKETS=Path("QRT_interacting_vacuum_pulse_test/pulses/packets.py")


def compare(a,b,path=""):
    if isinstance(b,dict):
        assert a.keys()==b.keys(),path
        for k in b:
            compare(a[k],b[k],f"{path}.{k}")
    elif isinstance(b,list):
        assert len(a)==len(b),path
        for i,(x,y) in enumerate(zip(a,b)):
            compare(x,y,f"{path}[{i}]")
    elif isinstance(b,(float,int)) and not isinstance(b,bool):
        assert isclose(a,b,rel_tol=5e-10,abs_tol=1e-23) or (
            ("error" in path or "singular" in path) and abs(a-b)<1e-14),(path,a,b)
    else:
        assert a==b,path


def main():
    jobs = [("composite/bubble.py","composite/bubble.json"),("entropy/vacuum.py","entropy/vacuum.json"),
            ("matrix/brane.py","matrix/brane.json"),("pulse_test.py","pulses.json"),("figure.py",None)]
    with tempfile.TemporaryDirectory(prefix="qrt_collective_") as tmp:
        base=Path(tmp)
        experiment=base/ROOT.name
        for src in [*ROOT.rglob("*.py"), ROOT.parent/PACKETS]:
            target=base/src.relative_to(ROOT.parent)
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(src,target)
        env=dict(os.environ,OPENBLAS_NUM_THREADS="1",MKL_NUM_THREADS="1",OMP_NUM_THREADS="1",
                 MPLCONFIGDIR=str(base/".mpl"),MPLBACKEND="Agg",PYTHONDONTWRITEBYTECODE="1",
                 PYTHONIOENCODING="utf-8")
        def run(job):
            script,data=job
            proc=subprocess.run([sys.executable,str(experiment/script)],cwd=experiment,env=env,
                                capture_output=True,text=True,encoding="utf-8")
            if proc.returncode:
                raise RuntimeError(script+"\n"+proc.stdout+"\n"+proc.stderr)
            if data:
                results=[json.loads((p/data).read_text(encoding="utf-8")) for p in (experiment,ROOT)]
                compare(*results)
            print("Verified",script,flush=True)
        with ThreadPoolExecutor(max_workers=2) as pool:
            list(pool.map(run,jobs[:3]))
        for job in jobs[3:]:
            run(job)
        assert (experiment/"pulse_response.png").read_bytes()[:8]==b"\x89PNG\r\n\x1a\n"
    info=dict(initial_files="Source code only",outputs=[data for script,data in jobs if data],
              figure_regenerated=True,tagged_matter_pulse_readouts=1134,matrix_control_readouts=360,
              source_packet_dependency=PACKETS.as_posix())
    (ROOT/"verification.json").write_text(json.dumps(info,indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
