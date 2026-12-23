"""Recompute numerical records in a separate directory and compare every entry."""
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


ROOT = Path(__file__).resolve().parent
JOBS = ("surface", "optimization/frontier", "statistics/conditional", "transport/contact", "transport/interference")


def compare(reference, measured, address, deviations):
    if isinstance(reference, dict):
        if not isinstance(measured, dict) or measured.keys() != reference.keys():
            raise ValueError(address)
        for key in reference:
            compare(reference[key], measured[key], f"{address}/{key}", deviations)
    elif isinstance(reference, list):
        if not isinstance(measured, list) or len(measured) != len(reference):
            raise ValueError(address)
        for i, (a, b) in enumerate(zip(reference, measured)):
            compare(a, b, f"{address}/{i}", deviations)
    elif isinstance(reference, (int, float)) and not isinstance(reference, bool):
        if not math.isclose(reference, measured, rel_tol=1e-7, abs_tol=2e-8):
            raise ArithmeticError(f"{address}: expected {reference}, got {measured}")
        deviations.append(abs(reference - measured))
    elif reference != measured:
        raise ValueError(address)


def reproduce(job, work):
    relative = Path(job + ".py")
    script = work/relative
    env = {**os.environ, "OPENBLAS_NUM_THREADS":"1", "OMP_NUM_THREADS":"1", "MKL_NUM_THREADS":"1"}
    subprocess.run([sys.executable, str(script)], check=True, cwd=work, env=env,
                   stdout=subprocess.DEVNULL)
    output = relative.with_suffix(".json")
    reference = json.loads((ROOT/output).read_text(encoding="utf-8"))
    measured = json.loads((work/output).read_text(encoding="utf-8"))
    deviations = []
    compare(reference, measured, str(output), deviations)
    return dict(file=output.as_posix(), numbers=len(deviations), max_absolute_difference=max(deviations))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", action="store_true")
    args = parser.parse_args()
    with TemporaryDirectory() as temp, ThreadPoolExecutor(max_workers=2) as pool:
        work = Path(temp)
        for job in JOBS:
            source = Path(job + ".py")
            (work/source).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT/source, work/source)
        records = list(pool.map(lambda job: reproduce(job, work), JOBS))
    result = dict(numerical_entries=sum(row["numbers"] for row in records), records=records)
    print(json.dumps(result, indent=2))
    if args.record:
        (ROOT/"verification.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
