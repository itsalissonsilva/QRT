"""Recompute every archived measurement without modifying the source directory."""
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def check(actual, stored, path, atol):
    if isinstance(stored, dict):
        if stored.keys() != actual.keys():
            raise AssertionError(f"Different fields at {path}")
        for key, expected in stored.items():
            check(actual[key], expected, f"{path}.{key}", atol)
    elif isinstance(stored, list):
        if len(stored) != len(actual):
            raise AssertionError(f"Different lengths at {path}")
        for i, expected in enumerate(stored):
            check(actual[i], expected, f"{path}[{i}]", atol)
    elif isinstance(stored, float):
        if not math.isclose(actual, stored, rel_tol=1e-6, abs_tol=atol):
            raise AssertionError(f"{path}: {actual} versus {stored}")
    elif actual != stored:
        raise AssertionError(f"{path}: {actual} versus {stored}")


def main():
    origin=Path(__file__).resolve().parent
    env=dict(os.environ,OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MKL_NUM_THREADS="1")
    with tempfile.TemporaryDirectory(prefix="qrt_native_partition_") as temp:
        for folder in ("balls","normal","sewing","response"):
            leaf=origin/folder
            work=Path(temp)/folder
            work.mkdir()
            for script in leaf.glob("*.py"):
                shutil.copy2(script,work/script.name)
            for script in sorted(work.glob("*.py")):
                filename="results.json" if script.stem=="normal" else script.with_suffix(".json").name
                result=subprocess.run([sys.executable,"-B",str(script),"--write"],cwd=work,env=env,
                                      capture_output=True,text=True)
                if result.returncode:
                    raise RuntimeError(f"{script.name}\n{result.stdout}\n{result.stderr}")
                expected=json.loads((leaf/filename).read_text(encoding="utf-8"))
                actual=json.loads((work/filename).read_text(encoding="utf-8"))
                atol=5e-11 if script.stem in ("infrared","polarization") else 2e-7
                check(actual,expected,f"{folder}/{filename}",atol)
                print(f"Reproduced {folder}/{filename}",flush=True)
        from comparison import run
        expected=json.loads((origin/"comparison.json").read_text(encoding="utf-8"))
        check(run(Path(temp)),expected,"single calibration",2e-7)
        print("Reproduced every comparison with the held-out flat density.",flush=True)


if __name__=="__main__":
    main()
