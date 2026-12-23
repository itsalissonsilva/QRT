"""Recompute every numerical archive in a fresh directory; leave research inputs intact."""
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
OLD = "statistical-mechanics/statistical-foundation"
INPUTS = (f"{OLD}/native/locked.py", f"{OLD}/cyclic/joint.py", f"{OLD}/cyclic/joint.json")

# Each group is ordered where one verification script requires its predecessor.
GROUPS = (
    (("modular/charges.py", (), "charges.json"), ("modular/confirm.py", (), "confirm.json")),
    (("temporal/normal_charge.py", (), "normal_charge.json"), ("temporal/pulse.py", (), "pulse.json"),
     ("temporal/regions.py", (), "regions.json")),
    (("infrared/frame_response.py", (), "frame_response.json"),),
    (("frames/station.py", (), "station_d3_g0.25.json"),
     ("frames/check_full_basis.py", (), "full_basis_check.json"),
     ("frames/station.py", ("--coupling","0"), "station_d3_g0.json"),
     ("frames/station.py", ("--angles","5"), "station_d5_g0.25.json"),
     ("frames/station.py", ("--angles","7"), "station_d7_g0.25.json"),
     ("frames/station.py", ("--angles","9"), "station_d9_g0.25.json"),
     ("frames/two_spin.py", (), "two_spin_d3.json")),
)


def compare(a, b, path, errors):
    if isinstance(a, dict):
        if not isinstance(b, dict) or a.keys() != b.keys():
            raise ValueError(f"Archive fields differ at {path}")
        for key in a:
            compare(a[key], b[key], f"{path}/{key}", errors)
    elif isinstance(a, list):
        if not isinstance(b, list) or len(a) != len(b):
            raise ValueError(f"Archive rows differ at {path}")
        for i, (x, y) in enumerate(zip(a, b)):
            compare(x, y, f"{path}/{i}", errors)
    elif isinstance(a, (int, float)):
        error = abs(a-b)
        tolerance = 3e-8 + 2e-7*abs(a)
        if not error <= tolerance:
            raise ValueError(f"Numeric difference at {path}: {a} versus {b}")
        errors.append(error)
    elif a != b:
        raise ValueError(f"Value difference at {path}: {a} versus {b}")


def run_group(group, work):
    records = []
    for script, args, filename in group:
        cmd = [sys.executable, str(work/script), *args]
        env = os.environ | {"OPENBLAS_NUM_THREADS":"1","MKL_NUM_THREADS":"1","OMP_NUM_THREADS":"1"}
        result = subprocess.run(cmd, cwd=work, env=env, capture_output=True, text=True)
        if result.returncode:
            raise RuntimeError(f"{script}: {result.stderr[-2000:]}")
        rel = Path(script).parent/filename
        cached = json.loads((HERE/rel).read_text(encoding="utf-8"))
        generated = json.loads((work/rel).read_text(encoding="utf-8"))
        errors = []
        compare(cached, generated, str(rel), errors)
        records.append(dict(archive=rel.as_posix(), numeric_fields=len(errors),
                            largest_absolute_difference=max(errors), status="reproduced"))
        print(f"Reproduced {rel}: {len(errors)} numeric fields", flush=True)
    return records


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--record", type=Path, help="optional destination for the verification record")
    cli.add_argument("--jobs", type=int, choices=(1,2), default=2)
    args = cli.parse_args()
    with TemporaryDirectory(prefix="qrt_charge_reproduction_") as tmp:
        root = Path(tmp)
        work = root/HERE.relative_to(HERE.parents[1])
        for src in [*HERE.glob("*/*.py"), *(HERE.parents[1]/p for p in INPUTS)]:
            dest = root/src.relative_to(HERE.parents[1])
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)
        with ThreadPoolExecutor(max_workers=args.jobs) as executor:
            completed = list(executor.map(lambda group: run_group(group,work), GROUPS))
    rows = [r for group in completed for r in group]
    record = dict(archives=len(rows), numeric_fields=sum(r["numeric_fields"] for r in rows),
                  tolerance="3e-8 absolute + 2e-7 relative; solvers also check analytic identities and finite differences",
                  results=rows)
    print(f"All {len(rows)} archives reproduced.")
    if args.record:
        args.record.write_text(json.dumps(record, indent=2)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()

