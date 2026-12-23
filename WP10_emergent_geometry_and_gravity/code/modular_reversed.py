"""WP10C diagnostic: is the BW deviation beyond an inhomogeneity a lattice cutoff mismatch?

In the forward profile the cut sits in the slow region (lattice band omega <= 2 v_slow = 1) and the fast
region (band up to 3) lies inside A: modes with 1 < omega <= 3 are confined to A, never reach the cut, and
enter rho_A as unentangled (eps -> infinity) modes.  Reversing the profile (cut in the fast region) removes
this: every mode of the slow region also propagates in the fast region and reaches the cut.
Prediction of the cutoff-mismatch hypothesis: the matched (mJ = 1) chain agrees with the BCFT form beyond
the transition in the reversed geometry.
"""
import json
from pathlib import Path
import numpy as np
import modular as md

RES = Path(__file__).resolve().parent / "results"


def run():
    N, xc = 100, 49
    x = np.arange(N) - xc
    v = 1.0 - 0.5 * np.tanh((x - 12) / 4.0)            # fast (1.5) near the cut, slow (0.5) beyond
    out = []
    for name, (m, J) in (("reversed_matched_mJ=1", (1 / v, v)), ("reversed_mismatched_m=1", (np.ones(N), v ** 2))):
        r = md.bw_case(name, m, J, xc, dps=320, beta_max=130.0)
        out.append(r)
        print(name, {k: round(val, 4) for k, val in r.items() if isinstance(val, float)}, flush=True)
        print("  prof op ", np.round(r["rel_dev_profile"], 3).tolist(), flush=True)
        print("  prof ex ", np.round(r["rel_dev_exact_profile"], 3).tolist(), flush=True)
    return out


if __name__ == "__main__":
    out = run()
    data = json.loads((RES / "modular.json").read_text(encoding="utf-8"))
    data["bw_reversed"] = out
    (RES / "modular.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
