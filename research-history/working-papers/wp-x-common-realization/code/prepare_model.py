from pathlib import Path
import json,datetime,hashlib,platform,sys
import numpy as np
import scipy
from common_model import build_model,ROOT,FREEZE_HASH
model=build_model(use_cache=False)
assert np.allclose(model["H"],model["H"].T)
assert abs(np.trace(model["sigma"])-1)<1e-12
assert np.linalg.eigvalsh(model["sigma"])[0]>0
np.savez_compressed(ROOT/"data"/"model_state.npz",H=model["H"],HG=model["HG"],sigma=model["sigma"],eigenvalues=model["eigenvalues"],freeze_hash=FREEZE_HASH)
meta=dict(created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),freeze_hash=FREEZE_HASH,dimension=512,python=sys.version,executable=sys.executable,numpy=np.__version__,scipy=scipy.__version__,state_file_sha256=hashlib.sha256((ROOT/"data"/"model_state.npz").read_bytes()).hexdigest(),trace=float(np.trace(model["sigma"])),minimum_state_eigenvalue=float(np.linalg.eigvalsh(model["sigma"])[0]))
(ROOT/"data"/"model_runtime.json").write_text(json.dumps(meta,indent=2),encoding="utf-8")
print(json.dumps(meta,indent=2))

