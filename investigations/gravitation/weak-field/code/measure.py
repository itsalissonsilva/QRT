"""Execute the principal readout after confirming the original frozen specification."""
from pathlib import Path
from datetime import datetime,timezone
import json
import numpy as np
from source import position_weights
from dynamics import run_native
from freeze import digest

ROOT=Path(__file__).resolve().parents[1]
def require_freeze():
    rec=json.loads((ROOT/"freeze/record.json").read_text())
    for name,sha in rec["inputs_sha256"].items():
        if digest(ROOT/name)!=sha: raise ValueError("Frozen input changed: "+name)
    if digest(ROOT/"freeze/prediction.npz")!=rec["fields_sha256"]: raise ValueError("Frozen fields changed")
    return rec

def main():
    rec=require_freeze()
    p=rec["principal"]
    spec=json.loads((ROOT/"protocol.json").read_text())
    t0=datetime.now(timezone.utc)
    obs=run_native(position_weights(p),p["a"],p["probability"],p["coupling"],spec["nu"])
    out=ROOT/"results"
    out.mkdir(exist_ok=True)
    with np.load(ROOT/"freeze/prediction.npz") as target:
        np.savez_compressed(out/"principal_fields.npz",rho=target["rho"],R_pred=target["R"],
             phi_pred=target["Phi"],R=obs["R"],Phi=obs["Phi"],Psi=obs["Psi"],s=obs["s"],volume=obs["volume"])
    manifest={"started_utc":t0.isoformat(),"completed_utc":datetime.now(timezone.utc).isoformat(),
              "freeze_utc":rec["created_utc"],"frozen_record_sha256":digest(ROOT/"freeze/record.json"),
              "variance":obs["variance"],"uniform_gap":obs["uniform_gap"],"s_uniform":obs["s_uniform"],
              "fields_sha256":digest(out/"principal_fields.npz")}
    log=out/"first_measurement.json"
    if not log.exists(): log.write_text(json.dumps(manifest,indent=2)+"\n")
    print(json.dumps(manifest,indent=2))
    ix=tuple(rec["peak_index"]);print("Principal R, Phi, Psi",*[obs[key][ix] for key in ("R","Phi","Psi")])
if __name__=="__main__":main()
