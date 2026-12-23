"""Static filled-sea response to a real, shift-invariant change of bond magnitude."""
import json
from pathlib import Path
from itertools import product
import sys

import numpy as np
from scipy.optimize import brentq
from threadpoolctl import threadpool_limits


ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parents[1]/"QRT_common_state_sector"/"code"))
from controller import one_edge

D=np.array([[1,1,1],[1,1,-1],[1,-1,1],[1,-1,-1]])
SPRING=.25
COUPLING=.25
INERTIA=1.


def momenta(n):
    x=2*np.pi*((np.arange(n)+.5)/n-.5)
    y=np.pi*((np.arange(n//2)+.5)/(n//2)-.5)
    return np.array(np.meshgrid(x,y,y,indexing="ij")).reshape(3,-1).T


def band(k):
    p=k@D.T
    return np.column_stack((-np.sin(p)@D/4,.5*np.mean(1-np.cos(p),axis=1)))


def hessian(k,q,s,edge_mean):
    gain=1+COUPLING*np.sin(s)
    gprime=COUPLING*np.cos(s)
    ds=2*np.sin(q@D.T/2)
    grad=ds[:,None]*D/3
    mech=SPRING*(ds@ds)*np.eye(3)
    direct=-COUPLING*np.sin(s)*edge_mean*(grad.T@grad)
    a,b=band(k),band(k+q)
    ea,eb=np.linalg.norm(a,axis=1),np.linalg.norm(b,axis=1)
    a,b=a/ea[:,None],b/eb[:,None]
    phase=(k+q/2)@D.T
    h=np.concatenate((-np.sin(phase)[:,:,None]*D/4,
                      (.125*(np.cos(q@D.T/2)-np.cos(phase)))[:,:,None]),axis=2)
    v=np.einsum("ij,kia->kja",grad,h)
    av=np.einsum("ka,kia->ki",a,v)
    bv=np.einsum("ka,kia->ki",b,v)
    tr=(1+np.sum(a*b,axis=1))[:,None,None]*np.einsum("kia,kja->kij",v,v)
    tr-=av[:,:,None]*bv[:,None,:]+bv[:,:,None]*av[:,None,:]
    virtual=-2*gprime**2/gain*np.mean(tr/(ea+eb)[:,None,None],axis=0)
    return mech+direct+virtual


def direct_energy(L,s,amplitude,polarization):
    sites=np.array([x for x in product(range(L),repeat=3) if x[0]%2==x[1]%2==x[2]%2])
    idx={tuple(x):i for i,x in enumerate(sites)}
    wave=2*np.pi/L
    size=len(sites)
    field=np.cos(wave*sites[:,0])[:,None]*polarization
    H=np.zeros((4*size,4*size),complex)
    elastic=0.
    for i,x in enumerate(sites):
        for d in D:
            j=idx[tuple((x+d)%L)]
            shift=(x+d)//L
            twist=(-1.)**int(shift.sum())
            T=one_edge(d).copy()
            T[:4,4:]*=twist
            T[4:,:4]*=twist
            du=s*d+amplitude*(field[j]-field[i])
            g=1+COUPLING*np.sin(du@d/3)
            ids=np.r_[4*i:4*i+4,4*j:4*j+4]
            H[np.ix_(ids,ids)] += g*T
            elastic+=SPRING*(du@du)/2
    return (elastic+np.linalg.eigvalsh(H)[:2*size].sum())/size


def main():
    with threadpool_limits(limits=1):
        rows=[]
        for n in (24,48):
            k=momenta(n)
            mean=-np.mean(np.linalg.norm(band(k),axis=1))/2
            eq=brentq(lambda s:3*SPRING*s+COUPLING*mean*np.cos(s),0,.5)
            for s in (0.,eq,.35):
                for orient in (np.array([1.,0,0]),np.ones(3)/np.sqrt(3)):
                    for p in (.15,.075,.0375):
                        mat=hessian(k,p*orient,s,mean)
                        rows.append(dict(grid=n,mean_strain=s,momentum=p,direction=orient.tolist(),
                                         harmonic_speeds=np.sqrt(np.linalg.eigvalsh(mat)/INERTIA).tolist(),
                                         clamped_fermion_speed=1+COUPLING*np.sin(s)))
                        rows[-1]["harmonic_speeds"]=[v/p for v in rows[-1]["harmonic_speeds"]]
            np.testing.assert_allclose(hessian(k,np.zeros(3),eq,mean),np.zeros((3,3)),atol=0)
        checks=[]
        # Use twist pi in every cubic direction, as in the real-space specimen.
        k=momenta(4)
        mean=-np.mean(np.linalg.norm(band(k),axis=1))/2
        q=np.array([np.pi/2,0.,0.])
        H=hessian(k,q,.18,mean)
        for pol in np.eye(3)[:2]:
            z=.001
            energies=[direct_energy(4,.18,h*z,pol) for h in (-1,0,1)]
            observed=(energies[0]+energies[2]-2*energies[1])/z**2
            predicted=pol@H@pol/2
            assert abs(observed-predicted)<3e-7,(observed,predicted)
            checks.append(dict(finite_difference=observed,analytic=predicted))
    out=dict(spring=SPRING,coupling=COUPLING,inertia=INERTIA,sea_energy_per_bond=
             -np.mean(np.linalg.norm(band(momenta(48)),axis=1))/2,checks=checks,scans=rows)
    (ROOT/"results.json").write_text(json.dumps(out,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    for row in rows:
        if row["grid"]==48 and row["momentum"]==.0375:
            print(row)


if __name__=="__main__":
    main()
