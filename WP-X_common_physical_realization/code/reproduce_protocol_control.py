"""One negative resource-convention control on the unchanged frozen hardware."""
from pathlib import Path
import json,hashlib
import numpy as np
from common_model import ROOT,verify_freeze,G0,ALPHA,build_model
CHECKS=[]
def check(name,condition,evidence=None):
    CHECKS.append(dict(name=name,passed=bool(condition),evidence=evidence))
    if not condition:raise AssertionError(name)

def main():
    frozen=verify_freeze()
    spec_before=hashlib.sha256((ROOT/"FROZEN_MODEL_v1.md").read_bytes()).hexdigest()
    cache_before=hashlib.sha256((ROOT/"data"/"model_state.npz").read_bytes()).hexdigest()
    g=np.array([G0+ALPHA,G0-ALPHA])
    reference_tau=1.
    comparison_tau=.8
    p0=np.sin(g*reference_tau)**2
    p1=np.sin(g*comparison_tau)**2
    r0=1/p0;r1=1/p1
    ratios=[float(r0[1]/r0[0]),float(r1[1]/r1[0])]
    calibration=r0[0]/r1[0]
    mismatch=float(calibration*r1[1]-r0[1])
    check("unchanged frozen Hamiltonian parameters",frozen==spec_before)
    check("both conventions have valid strictly interior success probabilities",bool(np.all((p0>0)&(p0<1)&(p1>0)&(p1<1))))
    check("timing convention changes relative arm price",abs(ratios[0]-ratios[1])>1e-5,ratios)
    check("one scalar calibration cannot preserve both arm prices",abs(mismatch)>1e-5,mismatch)
    time_ratios=[float((reference_tau*r0)[1]/(reference_tau*r0)[0]),float((comparison_tau*r1)[1]/(comparison_tau*r1)[0])]
    check("charging physical attempt time retains the relative-price discrepancy",np.allclose(ratios,time_ratios,atol=1e-14),time_ratios)
    # The change is a service interrogation, not a new Hamiltonian/state.
    model=build_model()
    check("actual Gibbs reference remains normalized",abs(np.trace(model["sigma"])-1)<1e-12)
    check("frozen specification bytes unchanged",hashlib.sha256((ROOT/"FROZEN_MODEL_v1.md").read_bytes()).hexdigest()==spec_before)
    check("actual reference cache bytes unchanged",hashlib.sha256((ROOT/"data"/"model_state.npz").read_bytes()).hexdigest()==cache_before)
    output=dict(frozen_model_sha256=frozen,comparison="tau=.8 versus native tau=1 on same hardware; no model revision",
        controller_couplings=g.tolist(),native_success=p0.tolist(),comparison_success=p1.tolist(),
        native_attempt_prices=r0.tolist(),comparison_attempt_prices=r1.tolist(),
        relative_arm_price_ratios=ratios,post_scalar_calibration_mismatch=mismatch,
        interpretation="Service convention is not uniquely selected by autonomous propagation; this does not prove that no other physical principle can select one.",
        check_count=len(CHECKS),checks=CHECKS)
    (ROOT/"data"/"protocol_control.json").write_text(json.dumps(output,indent=2),encoding="utf-8")
    print(json.dumps({k:output[k] for k in ("relative_arm_price_ratios","post_scalar_calibration_mismatch","check_count")},indent=2))
if __name__=="__main__":main()

