"""Regenerate each numerical archive in a temporary copy of the solvers."""
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def compare(reference, result, path):
    if isinstance(reference, dict):
        if not isinstance(result, dict) or reference.keys() != result.keys():
            raise ValueError(f"{path}: different fields")
        return sum(compare(value, result[key], f"{path}.{key}") for key, value in reference.items())
    if isinstance(reference, list):
        if not isinstance(result, list) or len(reference) != len(result):
            raise ValueError(f"{path}: different list lengths")
        return sum(compare(a, b, f"{path}[{i}]") for i, (a, b) in enumerate(zip(reference, result)))
    if isinstance(reference, float):
        if not isinstance(result, (int, float)) or not math.isfinite(result):
            raise ValueError(f"{path}: nonfinite or nonnumeric value")
        # Several entries differentiate a small entropy or a large zero-point sum.
        if not math.isclose(reference, result, rel_tol=1e-7, abs_tol=2e-9):
            raise ValueError(f"{path}: archived {reference}, regenerated {result}")
    elif type(reference) is not type(result) or reference != result:
        raise ValueError(f"{path}: archived {reference!r}, regenerated {result!r}")
    return 1


def main():
    root = Path(__file__).resolve().parent
    env = os.environ.copy()
    for variable in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
        env[variable] = "1"
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / root.name
        scripts = sorted(root.glob("*/*.py"))
        for script in scripts:
            target = copy / script.relative_to(root)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(script, target)
        for script in scripts:
            archive = script.with_suffix(".json")
            target = copy / script.relative_to(root)
            subprocess.run([sys.executable, "-B", str(target), "--write"],
                           stdout=subprocess.DEVNULL, check=True, env=env, cwd=copy)
            with archive.open(encoding="utf-8") as source, target.with_suffix(".json").open(encoding="utf-8") as output:
                count = compare(json.load(source), json.load(output), str(archive.relative_to(root)))
            print(f"{script.parent.name}: {count} archived values reproduced", flush=True)


if __name__ == "__main__":
    main()
