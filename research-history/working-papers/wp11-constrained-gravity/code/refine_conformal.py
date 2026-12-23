"""WP11F refinement: conformal sector at smaller k/Lambda (Nz = 192), to test the xi-slope of a2_conf."""
import json
from pathlib import Path
import numpy as np
import covariant_regulator as cr

RES = Path(__file__).resolve().parent / "results"

if __name__ == "__main__":
    out = {}
    for xi in (0.0, 1 / 6, 1 / 3):
        for sector in ("conformal", "TT"):
            f = cr.e2_curves(sector, xi, L=48, Nz=192, js=(0, 1, 2, 3, 4))
            out[f"{sector}_xi={xi:.4f}"] = {k: v for k, v in f.items() if k in ("gauss_L0.4", "gauss_L0.6", "power3_L0.6")}
            print(sector, round(xi, 4), {k: round(v["a2"], 7) for k, v in out[f"{sector}_xi={xi:.4f}"].items()}, flush=True)
    (RES / "covariant_regulator_refined.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
