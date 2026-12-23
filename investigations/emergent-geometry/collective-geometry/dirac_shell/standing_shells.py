"""First variation on the stationary flavor textures, with flat plane calibration."""
import json
from pathlib import Path

from threadpoolctl import threadpool_limits
from radial import sample


ROOT=Path(__file__).resolve().parent
with threadpool_limits(limits=1):
    flat=json.loads((ROOT/"results.json").read_text(encoding="utf-8"))["planar_scaled_eta"]
    rows=[]
    for b,n,z in [(3,12,.0125),(4,12,.0125),(6,12,.0125),(8,12,.0125),
                  (4,16,.0125),(4,16,.00625)]:
        r=sample(b,n,z,flat[str(n)],profile="standing")
        rows.append(r)
        print(b,n,z,r["over_planar_prediction"],flush=True)
    (ROOT/"standing_shells.json").write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n",encoding="utf-8")
