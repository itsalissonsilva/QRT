"""WP10C diagnostic 2: is the BW deviation beyond the inhomogeneity a sharp-gradient lattice effect?

The reversed-profile test (modular_reversed.py) ruled out the frequency-band (cutoff) mismatch.  Here the
matched chain is given a smooth profile, v = 1 + 0.5 tanh((x - x_c - 20)/10) (width 10 sites instead of 4).
If the deviation is a lattice non-conformality controlled by the gradient scale, it must shrink.
"""
import json
from pathlib import Path
import numpy as np
import modular as md

RES = Path(__file__).resolve().parent / "results"


def run():
    N, xc = 100, 49
    x = np.arange(N) - xc
    v = 1.0 + 0.5 * np.tanh((x - 20) / 10.0)
    out = []
    for name, (m, J) in (("smooth_matched_mJ=1", (1 / v, v)),):
        r = md.bw_case(name, m, J, xc, dps=320, beta_max=130.0)
        out.append(r)
        print(name, {k: round(val, 4) for k, val in r.items() if isinstance(val, float)}, flush=True)
        print("  prof op ", np.round(r["rel_dev_profile"], 3).tolist(), flush=True)
        print("  prof ex ", np.round(r["rel_dev_exact_profile"], 3).tolist(), flush=True)
    return out


if __name__ == "__main__":
    out = run()
    data = json.loads((RES / "modular.json").read_text(encoding="utf-8"))
    data["bw_smooth"] = out
    (RES / "modular.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
