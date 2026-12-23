"""Angular crossing densities and optical responses of scalar-strained link stars."""
from pathlib import Path
import json

import numpy as np
from scipy.integrate import quad
from scipy.special import eval_legendre


def main():
    dirs = np.array([[1,0,0],[1,1,0],[1,1,1],[2,3,5],[3,-7,2]],float)
    dirs /= np.linalg.norm(dirs,axis=1)[:,None]
    ports = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
    projections = abs(dirs@ports.T)
    data = dict(normals=dirs.tolist(),bcc_count_weight=projections.tolist(),
                bcc_optical_weight=((3-projections**2)/2).tolist(),shells=[])
    for radius in (2,4,8,16,32):
        grid = np.arange(-radius,radius+1)
        d=np.stack(np.meshgrid(grid,grid,grid,indexing="ij"),axis=-1).reshape(-1,3)
        d=d[(np.sum(d**2,axis=1)<=radius**2) & np.any(d,axis=1)]
        per_area=np.sum(abs(d@dirs.T),axis=0)/2
        data["shells"].append(dict(radius=radius,count=len(d)//2,lines_per_area=per_area.tolist(),
                                   relative_to_axis=(per_area/per_area[0]).tolist()))
    data["even_harmonics"]=[]
    for ell in (0,2,4,6):
        ent=quad(lambda z:2*z*eval_legendre(ell,z),0,1)[0]
        opt=quad(lambda z:2*(1-z*z)*eval_legendre(ell,z),0,1)[0]
        data["even_harmonics"].append(dict(ell=ell,crossing=ent,screen=opt))
    assert abs(data["even_harmonics"][1]["crossing"]-.25)<1e-12
    assert abs(data["even_harmonics"][1]["screen"]+4/15)<1e-12
    Path(__file__).with_name("angles.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
