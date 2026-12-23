"""Allow virtual doublons in the same six-site trimer prism at finite charging energy."""
from itertools import combinations
from pathlib import Path
import json

import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits

from triangle import EDGES, JF, JR, area, entropy


def build():
    masks = [sum((1 << (2*i)) for i in up)+sum((1 << (2*i+1)) for i in dn)
             for up in combinations(range(6),3) for dn in combinations(range(6),3)]
    idx = {mask:i for i,mask in enumerate(masks)}
    dim = len(masks)
    charge = np.diag([sum(((m >> (2*i)) & 3)==3 for i in range(6)) for m in masks])
    h = np.zeros((dim,dim))
    p_singlet = []
    spin_drive = []
    links = [(i,j,JF) for i,j in EDGES]+[(i+3,j+3,JF) for i,j in EDGES]+[(i,i+3,JR) for i in range(3)]
    for i,j,coupling in links:
        dot = np.zeros_like(h)
        single = np.zeros(dim)
        hop = np.zeros_like(h)
        for col,m in enumerate(masks):
            a,b = (m >> (2*i)) & 3,(m >> (2*j)) & 3
            if a in (1,2) and b in (1,2):
                single[col]=1
                dot[col,col] = .25 if a==b else -.25
                if a!=b:
                    dest = m ^ (3 << (2*i)) ^ (3 << (2*j))
                    dot[idx[dest],col]=.5
            for spin in (0,1):
                x,y = 2*i+spin,2*j+spin
                if m&(1<<x) and not m&(1<<y):
                    rest = m^(1<<x)
                    cnt=(m & ((1<<x)-1)).bit_count()+(rest & ((1<<y)-1)).bit_count()
                    hop[idx[rest | (1<<y)],col] += (-1)**cnt
        h += coupling*dot - (hop+hop.T)
        if (i,j) in EDGES:
            filtered = hop*single
            p = filtered.T @ filtered / 2
            assert np.max(abs(p-(np.diag(single)/4 -dot)))<1e-14
            p_singlet.append(p)
            spin_drive.append(dot)
    return np.array(masks),charge,h,np.array(p_singlet),spin_drive


def partial(psi,masks):
    amplitudes = np.zeros((64,64))
    amplitudes[masks%64,masks//64]=psi
    return amplitudes@amplitudes.T


def main():
    masks,charge,kinetic,ports,spins = build()
    rows = []
    for charging in (12.,24.,48.,96.,192.):
        h = kinetic+charging*charge
        def solve(source,s):
            _,v=eigh(h-s*source,subset_by_index=[0,0])
            psi=v[:,0]
            rates = 2*np.einsum("i,nij,j->n",psi,ports,psi,optimize=True)
            return -entropy(partial(psi,masks)),area(rates),rates,float(psi@charge@psi)
        _,a0,j0,risk = solve(spins[0],0.)
        # Exact spin-sector normalization extrapolated from the measured flat rates.
        w=j0.mean()
        eta=w*np.log((1-w)/w)/a0
        results=[]
        for tag,b in (("spin_exchange",spins[0]),("charge_bias",np.diag((masks%4==3).astype(float)))):
            s=.0004
            a=solve(b,s)
            m=solve(b,-s)
            dc=(a[0]-m[0])/(2*s)
            da=(a[1]-m[1])/(2*s)
            results.append(dict(source=tag,completion=dc,eta_area=eta*da,defect=dc-eta*da))
        rows.append(dict(charging=charging,mean_total_doublons=risk,local_flat_rate_squared=w,eta_spin_formula=eta,
                         tests=results))
    Path(__file__).with_name("charge_check.json").write_text(json.dumps(rows,indent=2)+"\n",encoding="utf-8")
    print([(r["charging"],r["mean_total_doublons"], r["tests"][0]["defect"]) for r in rows])


if __name__=="__main__":
    with threadpool_limits(1):
        main()
