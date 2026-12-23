"""Rebuild every numerical record in an empty directory, then check the archived values."""
from concurrent.futures import ThreadPoolExecutor
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent
STAGES = [
    ("pulses/packets", "calibration/vacuum_collar", "optics/sidebands"),
    ("calibration/boost", "comparison", "optics/packet_spectroscopy"),
    ("results",),
]


def check_values(actual, expected, label):
    if isinstance(expected, dict):
        assert actual.keys()==expected.keys(),label
        for key in expected:
            check_values(actual[key],expected[key],f"{label}.{key}")
    elif isinstance(expected,list):
        assert len(actual)==len(expected),label
        for i,(a,e) in enumerate(zip(actual,expected)):
            check_values(a,e,f"{label}[{i}]")
    elif isinstance(expected,(float,int)) and not isinstance(expected,bool):
        # Allow BLAS roundoff on a different worker. The sign and rank tests are
        # also enforced at the natural scale of each observable by its own solver.
        assert math.isclose(actual,expected,rel_tol=1e-9,abs_tol=1e-14),(label,actual,expected)
    else:
        assert actual==expected,label


def main():
    records = []
    variables = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1",
                     PYTHONDONTWRITEBYTECODE="1", MPLBACKEND="Agg", PYTHONIOENCODING="utf-8")
    with tempfile.TemporaryDirectory(prefix="qrt_wedge_") as temp:
        stage = Path(temp)
        for file in ROOT.rglob("*.py"):
            target = stage/file.relative_to(ROOT)
            target.parent.mkdir(exist_ok=True,parents=True)
            shutil.copyfile(file,target)
        variables["MPLCONFIGDIR"]=str(stage/".mpl")
        def run(name):
            outcome = subprocess.run([sys.executable,str(stage/(name+".py"))],cwd=stage,
                                     env=variables,capture_output=True,text=True,encoding="utf-8")
            if outcome.returncode:
                raise RuntimeError(f"{name}\n{outcome.stdout}\n{outcome.stderr}")
            relative = name+".json"
            actual,expected = [json.loads((folder/relative).read_text(encoding="utf-8"))
                               for folder in (stage,ROOT)]
            check_values(actual,expected,relative)
            print("Reproduced",relative,flush=True)
            return relative
        with ThreadPoolExecutor(max_workers=2) as pool:
            for group in STAGES:
                records.extend(pool.map(run,group))
        assert (stage/"pulse_areas.png").read_bytes()[:8]==b"\x89PNG\r\n\x1a\n"
    report = dict(clean_rebuild=True, initial_files="Python sources only", numerical_records=records,
                  figure_regenerated=True, phase_energy=1.e-4,
                  checks="Source rank, energy, affine moments, boost, optical sign, channel ratios and convergence.")
    (ROOT/"verification.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print("Verified",len(records),"numerical records.")


if __name__=="__main__":
    main()
