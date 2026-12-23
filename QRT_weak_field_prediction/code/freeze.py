"""Write a one-time prediction, or reproduce it into a fresh output directory."""
from datetime import datetime, timezone
from pathlib import Path
import argparse
import hashlib
import json
import numpy as np
from source import density, external_fields

ROOT=Path(__file__).resolve().parents[1]
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=ROOT/"freeze")
    out=parser.parse_args().output
    out.mkdir(parents=True,exist_ok=True)
    if any(out.iterdir()):
        raise SystemExit("Select a fresh directory to reproduce the original freeze.")
    spec=json.loads((ROOT/"protocol.json").read_text())
    prior=spec["entropy_prior"]; p=spec["principal"]
    rho,energy=density(p)
    R,phi=external_fields(rho,p["a"],prior["G_cut"])
    fields=out/"prediction.npz"
    np.savez_compressed(fields,rho=rho,R=R,Phi=phi,Psi=phi,lensing=2*phi)
    peak=np.unravel_index(np.argmax(rho),rho.shape)
    record={"created_utc":datetime.now(timezone.utc).isoformat(),"inputs_sha256":{
        name:digest(ROOT/name) for name in ["protocol.json","docs/specification.md","docs/feasibility.md","code/source.py","code/freeze.py","code/geometry.py","code/entropy.py","results/entropy.json"]},
        "fields_sha256":digest(fields),"principal":p,"prior":prior,"added_energy":float(energy),
        "peak_index":[int(x) for x in peak],"rho_peak":float(rho[peak]),"R_at_peak":float(R[peak]),
        "Phi_at_peak":float(phi[peak]),"peak_abs_Phi":float(np.abs(phi).max()),
        "acceptance":spec["acceptance"],"scope":"Candidate external comparison. Static curvature is primary. Scalar potentials assume negligible stress and a common metric."}
    (out/"record.json").write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(record,indent=2))
if __name__=="__main__": main()
