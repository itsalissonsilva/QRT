"""Reconstruct the balances from regional measurements and remeasure a small torus."""
import json
from pathlib import Path

import numpy as np
from threadpoolctl import threadpool_limits

from phase_memory import fibre_response
from smooth_limit import fourier, real_response


HERE=Path(__file__).resolve().parent


def main():
    data=json.loads((HERE/"results.json").read_text(encoding="utf-8"))
    for row in data["phase_histories"]:
        d,x,y,xy=(row["derivatives"][r]["derivative"] for r in ("D","X","Y","XY"))
        l_half=((x+y-xy)+(y+xy-x))/2
        np.testing.assert_allclose([row["J"],row["half_L"],row["R"],row["defect"]],
                                   [d+y,l_half,0.,d],atol=1e-13)
    first=data["phase_histories"][0]
    with threadpool_limits(limits=1):
        rerun=fibre_response(first["period_x"],first["period_transverse"],first["spacing"],
                             first["ticks"],first["source"])
    np.testing.assert_allclose(first["defect"],rerun["defect"],atol=3e-12)
    check=data["direct_finite_angle"][-1]
    for key in ("D","X","Y","XY"):
        a,_,b=check["states"]
        diff=(b[key]-a[key])/(2*check["angle"])
        np.testing.assert_allclose(diff,rerun["derivatives"][key]["derivative"],atol=3e-8)
    smooth=json.loads((HERE/"smooth_limit.json").read_text(encoding="utf-8"))
    for row in smooth["spheres"]:
        np.testing.assert_allclose(real_response(row["radius"]),row["slope"],atol=1e-14)
        np.testing.assert_allclose(fourier(row["radius"],1024),row["slope"],atol=3e-9)
    print("Small-torus phase-memory defect",rerun["defect"],
          "and independently integrated smooth-source defect",smooth["defect"])


if __name__=="__main__":
    main()
