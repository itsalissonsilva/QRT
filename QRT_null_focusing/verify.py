"""Run every solver in a fresh directory and compare its archived observables."""
import argparse
import json
import math
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile

import numpy as np
import scipy
import threadpoolctl


ROOT = Path(__file__).resolve().parent
EXPERIMENTS = {
    "optical/run_optics.py": "optics_data.json",
    "optical/native_kick.py": "native_kick_data.json",
    "optical/native_beams.py": "native_beam_data.json",
    "optical/diamond_trace.py": "diamond_trace_data.json",
    "optical/tilted_diamonds.py": "tilted_data.json",
    "diamond/diamond.py": "diamond.json",
    "diamond/tilt.py": "tilt.json",
    "diamond/exchange.py": "exchange.json",
    "scattering/scatter.py": "results.json",
    "projective/test_orbit.py": "orbit.json",
    "order/collective.py": "order.json",
    "tilted_order/receiver.py": "results.json",
}


def compare(reference, fresh, path, record):
    if isinstance(reference, dict):
        if set(reference) != set(fresh):
            raise ValueError(f"Different keys at {path}")
        for key in reference:
            compare(reference[key], fresh[key], f"{path}.{key}", record)
    elif isinstance(reference, list):
        if len(reference) != len(fresh):
            raise ValueError(f"Different lengths at {path}")
        for i, (first, second) in enumerate(zip(reference, fresh)):
            compare(first, second, f"{path}[{i}]", record)
    elif isinstance(reference, float):
        if not math.isfinite(reference) or not math.isfinite(fresh):
            raise ValueError(f"Nonfinite number at {path}")
        # An absolute tolerance is needed for null signals and small spectrum tails.
        ratio = abs(reference-fresh)/(3e-6 + 2e-7*abs(reference))
        record["floating_values"] += 1
        if ratio > record["max_fraction_of_tolerance"]:
            record.update(max_fraction_of_tolerance=ratio, least_reproducible_value=path)
        if ratio > 1:
            raise ValueError(f"{path}: archived {reference}, rerun {fresh}")
    elif reference != fresh:
        raise ValueError(f"{path}: archived {reference}, rerun {fresh}")


def scientific_checks(directory):
    def load(path):
        return json.loads((directory / path).read_text())
    r=load("projective/orbit.json")
    errors=[x["hill_stress_rms_relative"] for x in r]
    assert all(b<a/3 for a,b in zip(errors,errors[1:]))
    assert abs(r[-1]["flat_entropy_per_log_chord"]-1/3)<3e-6
    assert all(abs(x["entropy_change"]-x["flat_slope_times_measured_log_chord"])<4e-6 for x in r[-1]["intervals"])
    assert abs(r[-1]["phase_mixture_control"]["endpoint_log_chord_derivative"])<1e-12
    assert min(r[-1]["phase_mixture_control"]["mixed_entropy_derivative"])>.7
    first,second=r[-1]["finite_energy_pure_rotation_controls"][-2:]
    assert abs(first["modular_slope"]-2*second["modular_slope"])<3e-5
    assert first["entropy_slope_from_chord"]-2*second["entropy_slope_from_chord"]>2.2
    r=load("order/order.json")
    assert abs(r["shear"][-1]["ricci_over_shear"]/r["ricci_over_shear_continuum"]-1)<.001
    assert abs(r["static"][-1]["ir_residue"]/r["static"][-1]["analytic_limit"]-1)<.001
    assert all(abs(x["predicted_area"]-x["fixed_volume_area"])<1e-8 for x in r["fixed_volume"])
    assert all(abs(x["fraction_of_static"]-x["acoustic_prediction"])<.0001 for x in r["retarded"][-3:])
    assert r["cubic_one_loop"][-1]["one_loop_tilt_stiffness"]<0
    r=load("diamond/diamond.json")
    core=next(x for x in r["rows"] if x["length"]==512 and x["filling"]==.375 and x["kind"]=="stress_tangent"
              and x["center"]==x["x0"]==256 and x["chirality"]==1)
    assert core["correlated_hopping"][0]["delta_two_face_service_area_fixed_volume"]>0
    assert core["delta_S_pure_conditional"]<-1.35
    assert abs(core["J_flux"]-core["J_inside"])<1e-5 and abs(core["J_sum"])<1e-10
    assert max(abs(x["residual"]) for x in load("optical/tilted_data.json") if x["order"]==16)<1e-10
    r=load("scattering/results.json")["full_packet"]
    assert abs(r["slope_area"])<1e-5 and r["entropy_convergence"][-1]["completion_derivative"]<-1
    r=load("tilted_order/results.json")
    assert any(1.004<x["standing_shear_ratio"]<1.007 for x in r)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", action="store_true", help="write verification.json after a successful run")
    args=parser.parse_args()
    env=os.environ.copy()
    env.update(OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", OMP_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1",
               PYTHONIOENCODING="utf-8")
    with tempfile.TemporaryDirectory() as name:
        work=Path(name)
        for script in EXPERIMENTS:
            dst=work/script
            dst.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(ROOT/script,dst)
        def experiment(item):
            script,output=item
            proc=subprocess.run([sys.executable,str(work/script)],cwd=work,env=env,capture_output=True,encoding="utf-8")
            if proc.returncode:
                raise RuntimeError(f"{script} failed\n{proc.stderr}")
            relative=Path(script).parent/output
            record=dict(script=script,archive=relative.as_posix(),floating_values=0,max_fraction_of_tolerance=0.)
            compare(json.loads((ROOT/relative).read_text()),json.loads((work/relative).read_text()),"root",record)
            print(f"passed {script}",flush=True)
            return record
        with ThreadPoolExecutor(max_workers=2) as pool:
            results=list(pool.map(experiment,EXPERIMENTS.items()))
        scientific_checks(work)
    record=dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                threadpoolctl=threadpoolctl.__version__, absolute_tolerance=3e-6, relative_tolerance=2e-7,
                experiments=results, scientific_checks="passed")
    if args.record:
        (ROOT/"verification.json").write_text(json.dumps(record,indent=2)+"\n")
    print(f"{len(results)} freshly reproduced data files. Scientific checks passed.")


if __name__=="__main__":
    main()

