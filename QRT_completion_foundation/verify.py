"""Rerun independent checks of the completion, spatial, and normalization results."""
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
from threadpoolctl import threadpool_limits


HERE=Path(__file__).resolve().parent
for folder in ("operator","normalization","exterior","spatial"):
    sys.path.insert(0,str(HERE/folder))

import completion
import energy
import exterior as spatial_exterior
import fusion
import regions
import response
import stress
import virtual


def read(name):
    return json.loads((HERE/name).read_text(encoding="utf-8"))


def compare(actual,stored,atol=1e-8):
    if isinstance(stored,dict):
        assert set(actual)==set(stored)
        for key in stored:
            compare(actual[key],stored[key],atol)
    elif isinstance(stored,list):
        for a,b in zip(actual,stored,strict=True):
            compare(a,b,atol)
    elif isinstance(stored,(int,float)):
        np.testing.assert_allclose(actual,stored,atol=atol,rtol=1e-7)
    else:
        assert actual==stored


def outside_source():
    saved=read("exterior/results.json")
    now=response.run(quick=True)
    compare(now["direct"],saved["direct"],atol=8e-10)
    compare(now["continuum"],saved["continuum"],atol=1e-12)
    compare(now["scans"],saved["scans"][:1],atol=2e-10)
    compare(regions.run(),read("exterior/regions.json"),atol=2e-9)
    data=read("exterior/stress.json")
    separations=[row["separation"] for row in data[0]["rows"]]
    compare(stress.measure(data[0]["period"],data[0]["order"],separations),data[0],atol=1e-6)
    for run in data:
        for row in run["rows"]:
            np.testing.assert_allclose(row["ratio"],row["cell_energy_susceptibility"]*row["separation"]**7
                                       *np.pi**3/4,atol=1e-10)
    print("Verified an ordinary exterior source, two thermal-time integrals, overlaps and flat apertures.",flush=True)


def normalizations():
    v=read("normalization/virtual.json")
    compare(virtual.run(),v,atol=2e-8)
    prior=read("normalization/energy.json")
    compare(energy.physical_vacuum(),prior["vacuum_site_energy_checks"])
    for plane in prior["flat_planes"]:
        np.testing.assert_allclose(energy.plane(plane["width"],plane["gap"]),plane["eta"],atol=1e-10)
    for row in prior["orientations"]:
        measured=energy.measure(row["period"],np.array(row["direction"]),brute=row["period"]==8)
        compare(measured,{k:row[k] for k in measured},atol=2e-7)
        for model in row["models"]:
            transfer=measured["curvature_ratio_per_vertices"]*np.mean(model["vertices"])*model["vertices"][model["species"]]/model["spring"]
            np.testing.assert_allclose(transfer,model["curvature_over_energy"],atol=1e-10)
            np.testing.assert_allclose(model["eta_Z"],prior["flat_planes"][1]["eta"]*transfer/4)
    print("Verified native source susceptibilities, physical energy, rods and angular normalization tests.",flush=True)


if __name__=="__main__":
    with threadpool_limits(limits=1):
        compare(completion.run(),read("operator/results.json"))
        compare(fusion.ring(),read("operator/fusion.json"))
        compare(spatial_exterior.solve(),read("spatial/exterior.json"),atol=2e-10)
        print("Verified quantum completion, spin exchange, AKLT fusion and the exterior Schur contraction.",flush=True)
        outside_source()
        normalizations()
    for script in ("packets.py","static_source.py"):
        subprocess.run([sys.executable,"-B",str(HERE/"spatial"/script),"--quick"],check=True)
    print("All verification groups passed.",flush=True)
