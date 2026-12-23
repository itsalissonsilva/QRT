"""Combine the independent four-port geodesic and physical evolution measurements."""
import json
from pathlib import Path

import numpy as np


HERE=Path(__file__).resolve().parent


def read(name):
    return json.loads((HERE/name).read_text(encoding="utf-8"))


def combined():
    geo=read("four_ports.json")
    ticks=read("history.json")
    currents=read("current.json")
    native=[]
    for row in ticks:
        g=next(g for g in geo if g["angular_order"]==16 and np.isclose(g["phase_step"],row["step"]))
        assert all(g["fixed_native_masks"]) and all(m["symmetric_difference"]==0
                    for r in g["readings"] for m in r["masks"])
        # Compare both actual native register normalizations. Also report
        # fixed 384 clock dimensional normalization for temporal refinement.
        area=g["area_term"]*np.log(2001*row["clock_period"])/np.log(2001*384)
        J=row["J_centered_entropy_slope"]
        loss=row["half_L_centered_entropy_slope"]
        budget=J-loss+area
        np.testing.assert_allclose(budget,row["central_matter_slope"]+area)
        native.append(dict(period=row["period"],clock_period=row["clock_period"],ticks_from_flat=row["central_tick"],
                           spacing=row["spacing"],J=J,half_L=loss,R=-area,balance=budget,
                           balance_at_384_entropy_normalization=J-loss+g["area_term"],
                           central_reference_modular_slope=row["central_reference_modular_slope"],
                           four_port_proper_area_slope=g["area_rate"]))
    g=geo[-1]
    kd,ky=[x["rate"] for x in currents["central_and_outer_complement"]]
    direct=dict(period=currents["period"],clock_period=currents["clock_period"],phase_step_for_area=g["phase_step"],
                central_reference_modular_slope=kd,exterior_supported_modular_tangent=ky,
                J=kd+ky,half_L=ky,R=-g["area_term"],balance=kd+g["area_term"])
    return dict(native_tick_centered_rates=native,evolved_instantaneous_Wilson_flux=direct)


if __name__=="__main__":
    out=combined()
    (HERE/"native_balance.json").write_text(json.dumps(out,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(out)
