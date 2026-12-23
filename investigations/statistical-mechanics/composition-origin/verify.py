"""Rerun each physical solver in a clean directory and compare its numerical archive."""
from __future__ import annotations

import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def compare(actual, expected, where):
    if isinstance(expected, dict):
        if actual.keys() != expected.keys():
            raise ValueError(f"Different record fields at {where}")
        for key, value in expected.items():
            compare(actual[key], value, f"{where}.{key}")
    elif isinstance(expected, list):
        if len(actual) != len(expected):
            raise ValueError(f"Different record lengths at {where}")
        for i, value in enumerate(expected):
            compare(actual[i], value, f"{where}[{i}]")
    elif type(expected) is float:
        if not math.isclose(actual, expected, rel_tol=2e-6, abs_tol=2e-7):
            raise ValueError(f"{where}: computed {actual}, archived {expected}")
    elif actual != expected:
        raise ValueError(f"{where}: computed {actual}, archived {expected}")


def main():
    source = Path(__file__).resolve().parent
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
    with tempfile.TemporaryDirectory(prefix="qrt_composition_replay_") as temp:
        for group in ("fusion", "diamonds", "induced", "transport"):
            original = source / group
            work = Path(temp) / group
            work.mkdir()
            for script in original.glob("*.py"):
                shutil.copy2(script, work / script.name)
            for script in sorted(work.glob("*.py")):
                filename = "results.json" if script.stem in ("experiment", "modes") else script.with_suffix(".json").name
                stored = original / filename
                if not stored.exists():
                    raise FileNotFoundError(f"No archived output for {script.name}")
                args = [] if script.stem == "frames" else ["--write"]
                result = subprocess.run([sys.executable, "-B", str(script), *args], cwd=work,
                                        env=env, capture_output=True, text=True)
                if result.returncode:
                    raise RuntimeError(f"{script.name} failed\n{result.stdout}\n{result.stderr}")
                actual = json.loads((work / filename).read_text(encoding="utf-8"))
                expected = json.loads(stored.read_text(encoding="utf-8"))
                compare(actual, expected, f"{group}/{filename}")
                print(f"Reproduced {group}/{filename}", flush=True)


if __name__ == "__main__":
    main()
