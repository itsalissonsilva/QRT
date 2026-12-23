"""Energetic selection of a docking-port sign holonomy in the native Hilbert space."""
import argparse
import json
from itertools import product
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from threadpoolctl import threadpool_limits

from dirac import frames


def quantum_square(hopping, flux):
    occupations=[mask for mask in range(16) if mask.bit_count()==2]
    dim=256*len(occupations)
    rows,cols,values=[],[],[]
    site_closure=np.empty(dim)
    def put(i,j,v):
        rows.append(i)
        cols.append(j)
        values.append(v)
    for sector,m in enumerate(occupations):
        for latch in range(256):
            idx=sector*256+latch
            spatial=[(latch>>(2*i))&1 for i in range(4)]
            clock=[(latch>>(2*i+1))&1 for i in range(4)]
            gains=[(1+.4*a)*(1+.3*b) for a,b in zip(spatial,clock)]
            onsite=sum(.35*a+.55*b+(1+.30*b)*(.70+.40*a)*((m>>i)&1)
                       for i,(a,b) in enumerate(zip(spatial,clock)))
            put(idx,idx,onsite)
            site_closure[idx]=sum(spatial)/4
            for i in range(4):
                put(idx,sector*256+(latch^(1<<(2*i))),-.4)
                put(idx,sector*256+(latch^(1<<(2*i+1))),-.3)
                j=(i+1)%4
                if ((m>>i)^(m>>j))&1:
                    intermediate=sum((m>>r)&1 for r in range(min(i,j)+1,max(i,j)))
                    sign=(-1)**intermediate*(flux if j==0 else 1)
                    moved=m^((1<<i)|(1<<j))
                    put(idx,occupations.index(moved)*256+latch,-hopping*sign*(gains[i]+gains[j])/2)
    h=coo_matrix((values,(rows,cols)),shape=(dim,dim)).tocsr()
    ev,vec=eigsh(h,k=1,which="SA",v0=np.random.default_rng(7132).normal(size=dim),tol=1e-12)
    return dict(energy=float(ev[0]),mean_spatial_closure=float(site_closure @ (vec[:,0]**2)))


def all_cube_fluxes():
    sites=list(product(range(2),repeat=3))
    edges=[(i,j) for i,x in enumerate(sites) for j,y in enumerate(sites)
           if j>i and sum(abs(a-b) for a,b in zip(x,y))==1]
    tree={tuple(sorted((i,sites.index(tuple(np.array(p)-np.eye(3,dtype=int)[p.index(1)])))))
          for i,p in enumerate(sites) if any(p)}
    rest=[e for e in edges if e not in tree]
    loops=[]
    for axis in range(3):
        for side in (0,1):
            loops.append([e for e in edges if all(sites[v][axis]==side for v in e)])
    rows=[]
    for weights in product((-1,1),repeat=len(rest)):
        h=np.zeros((8,8))
        signs={e:1 for e in edges}
        signs.update(zip(rest,weights))
        for (i,j),w in signs.items():
            h[i,j]=h[j,i]=-w
        fluxes=[int(np.prod([signs[e] for e in loop])) for loop in loops]
        rows.append(dict(fluxes=fluxes,energy=float(np.linalg.eigvalsh(h)[:4].sum())))
    rows.sort(key=lambda row: row["energy"])
    if rows[0]["fluxes"]!=[-1]*6:
        raise ValueError("Wrong minimizing flux.")
    return rows


def run():
    gain=frames()["gain"]
    rows=[]
    for t in (.001,.025,.05):
        pi,zero=quantum_square(t,-1),quantum_square(t,1)
        diff=zero["energy"]-pi["energy"]
        if diff<=0:
            raise ValueError("Unexpected flux order.")
        rows.append(dict(t=t,pi=pi,zero=zero,splitting=diff,
                         projected_splitting=t*gain*(2*np.sqrt(2)-2)))
    return dict(half_filled_native_square=rows,all_projected_cube_fluxes=all_cube_fluxes())


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    with threadpool_limits(limits=1):
        model=run()
    out=json.dumps(model,indent=2)
    if args.write:
        Path(__file__).with_suffix(".json").write_text(out+"\n",encoding="utf-8")
    print(out)
