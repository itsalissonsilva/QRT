"""Express all primary tests in one fixed attempt-length calibration."""
import argparse
import json
import math
from pathlib import Path


def run(root):
    def data(name):
        return json.loads((root/name).read_text(encoding="utf-8"))
    thermal=data("balls/regions.json")
    band=data("response/dirac.json")
    p=thermal["monomer"]["ref"]["a"]
    length_thermal=1/(1-p/2)
    density=(1-p)*math.log(2)/length_thermal**2
    length_vacuum=1/(1-sum(band["frames"]["pa"])/4)
    def row(modular,completion,area,curvature):
        return dict(modular=modular,optimized_conditional=completion,
                    area_in_attempt_units=area,minus_half_lapse_curvature_in_attempt_units=curvature,
                    calibrated_area=density*area,signed_defect=modular+density*area,
                    absolute_defect=abs(modular+density*area))
    results=dict(eta_held_fixed=density,calibration_closed_probability=p,
                 length_thermal=length_thermal,length_vacuum=length_vacuum,thermal=[],neutral=[],moving=[])
    for item in thermal["regions"]:
        results["thermal"].append(dict(scale=item["scale"],ball=item["ball"],source=item["source"],
            t=item["t"],**row(item["modular"],item["optimized_conditional"],
            item["fixed_volume_area"]*length_thermal**2,-item["half_lapse_curvature"]*length_thermal**2)))
    matched=data("balls/matched.json")
    results["thermal_same_decoder"]=[]
    for item in matched["results"]:
        original=next(r for r in results["thermal"] if r["t"]==matched["hopping"] and
                      r["scale"]==matched["size_scale"] and r["ball"]==item["ball"] and
                      r["source"]==item["source"])
        results["thermal_same_decoder"].append(dict(ball=item["ball"],source=item["source"],
            **row(item["modular_decoded"],item["completion_decoded"],original["area_in_attempt_units"],
                  original["minus_half_lapse_curvature_in_attempt_units"])))
    for s in band["sources"]:
        for i,r in enumerate(s["regions"]):
            results["neutral"].append(dict(source=s["site"],ball=i+1,
                **row(r["modular"],r["completion_slope"],r["fixed_volume_area"],r["curvature"])))
    for s in data("response/energy.json")["sources"]:
        for i,r in enumerate(s["regions"]):
            results["moving"].append(dict(source=s["source"],ball=i+1,
                **row(r["bounded_modular"],r["bounded_completion"],r["bounded_area"]*length_vacuum**2,
                      r["bounded_curvature"]*length_vacuum**2)))
    ir=max(data("response/infrared.json")["results"],key=lambda x:x["scale"])
    results["exterior"]=[dict(source=source,ball=i+1,scale=ir["scale"],L=ir["L"],
        measured_weighted_energy=r["measured"],continuum_modular=r["continuum"],
        continuum_signed_defect=r["continuum"],calibrated_area=0.0) for source in ("bump_x","bump_mixed")
        for i,r in enumerate(ir[source])]
    return results


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    root=Path(__file__).resolve().parent
    result=run(root)
    if parser.parse_args().write:
        (root/"comparison.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print("Held-out flat density:",result["eta_held_fixed"])
    print("Central moving-rod comparison:",result["moving"][0])
