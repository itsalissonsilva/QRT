"""Direct finite BCC ball including both matter vacua in the adiabatic sector."""
import json
from itertools import product
from pathlib import Path

import numpy as np
from scipy.linalg import eigh, eigvalsh, cholesky
from scipy.special import entr, spherical_jn, xlogy
from threadpoolctl import threadpool_limits

from paired_gain import CHIRAL,response_to_particle,planar
from response import D,one_edge,COUPLING

HERE=Path(__file__).resolve().parent


def setup(n,radius):
    pts=np.array([p for p in product(range(n),repeat=3) if p[0]%2==p[1]%2==p[2]%2])
    index={tuple(p):i for i,p in enumerate(pts)}
    angles=np.pi*np.array([1.,.7,.45])
    edges=[]
    for i,x in enumerate(pts):
        for d in D:
            y=x+d
            j=index[tuple(y%n)]
            cut=one_edge(d).copy()
            phase=np.exp(1j*angles@(y//n))
            cut[:4,4:]*=phase
            cut[4:,:4]*=np.conj(phase)
            ids=np.r_[4*i:4*i+4,4*j:4*j+4]
            edges.append((np.ix_(ids,ids),cut,i,j))
    z,u=eigh(CHIRAL)
    plus=np.kron(np.eye(len(pts)),u[:,z>0])
    minus=np.kron(np.eye(len(pts)),u[:,z<0])
    region=np.linalg.norm((pts+n//2)%n-n//2,axis=1)<radius
    di=np.flatnonzero(np.repeat(region,4))
    bi=np.flatnonzero(np.repeat(region,2))
    return pts,edges,plus,minus,di,bi


def read(prepared,amp,nu,n):
    pts,edges,plus,minus,di,bi=prepared
    size=len(pts)
    gain=1+COUPLING*np.sin(amp*np.cos(2*np.pi*pts[:,0]/n))
    h=np.zeros((4*size,4*size),complex)
    for ids,base,i,j in edges:
        h[ids]+=(gain[i]+gain[j])*base/2
    e,u=eigh(h)
    fill=2*size
    sites=u[di,:fill]
    vac=sites@sites.conj().T
    extra=u[np.ix_(di,[fill,fill+1])]
    # Equal occupancies in the two lowest positive modes. A Gaussian mixed
    # state with mean nu times the number of sites added above the sea.
    c=vac+(nu*size/2)*(extra@extra.conj().T)
    def fs(cov):
        ev=eigvalsh(cov)
        assert ev.min()>0 and ev.max()<1
        return float((entr(ev)+entr(1-ev)).sum())
    operator=plus.conj().T@h@minus
    s,v=eigh(operator.conj().T@operator)
    om=np.sqrt(s)
    vr=v[bi]
    x=(vr/(2*om))@vr.conj().T
    p=(vr*(om/2))@vr.conj().T
    lower=cholesky(x,lower=True)
    modes=np.sqrt(eigvalsh(lower.conj().T@p@lower))-.5
    assert modes.min()>-2e-12
    modes=np.maximum(modes,0)
    sb=2*np.sum((1+modes)*np.log1p(modes)-xlogy(modes,modes))
    return dict(fermion=fs(c),fermion_vacuum=fs(vac),boson_vacuum=float(sb),
                lowest_positive=float(e[fill]),third_minus_first=float(e[fill+2]-e[fill])),vac,c,x,p


def run(n=8,radius=1.83):
    force=response_to_particle(n)
    prepared=setup(n,radius)
    flat,c0,_,x0,p0=read(prepared,0,0,n)
    e,u=eigh(c0)
    k=(u*(np.log1p(-e)-np.log(e)))@u.conj().T
    q=2*np.pi/n
    amp=force["mean_displacement_per_excess"]
    j=COUPLING*np.cos(q/2)**2*amp
    shape=3*spherical_jn(1,q*radius)/(q*radius)-spherical_jn(0,q*radius)
    area=8*np.pi*radius**2*j*shape
    eta=planar(1,42)
    lower=cholesky(x0,lower=True)
    squares,modes=eigh(lower.conj().T@p0@lower)
    nus=np.sqrt(squares)
    assert nus.min()>.5
    weights=np.log((nus+.5)/(nus-.5))/(2*nus)
    gradient=lower@(modes*weights)@modes.conj().T@np.linalg.inv(lower)
    rows=[]
    for nu in (2e-5,5e-6,1.25e-6,3.125e-7):
        p,vp,cp,xp,pp=read(prepared,amp*nu,nu,n)
        m,vm,cm,xm,pm=read(prepared,-amp*nu,nu,n)
        slopes={key:(p[key]-m[key])/(2*nu) for key in ["fermion","fermion_vacuum","boson_vacuum"]}
        fermion_k=np.trace(k@(cp-cm)).real/(2*nu)
        vacuum_k=np.trace(k@(vp-vm)).real/(2*nu)
        boson_k=np.trace(gradient@((xp-xm)@p0+x0@(pp-pm))).real/nu
        total=slopes["fermion"]+slopes["boson_vacuum"]
        rows.append(dict(occupancy_per_station=nu,plus=p,minus=m,slope=slopes,
                         fermion_reference_modular_slope=fermion_k,
                         fermion_excitation_reference_modular_slope=fermion_k-vacuum_k,
                         companion_reference_modular_slope=boson_k,
                         full_reference_modular_slope=fermion_k+boson_k,
                         reference_modular_balance=fermion_k+boson_k+eta*area,
                         full_matter_slope=total,area_slope=area,calibrated_eta=eta,
                         finite_entropy_balance=total+eta*area))
    assert abs(rows[-1]["slope"]["fermion"]-rows[-1]["fermion_reference_modular_slope"])<3e-4
    np.testing.assert_allclose(rows[-1]["full_matter_slope"],rows[-2]["full_matter_slope"],rtol=8e-5)
    np.testing.assert_allclose(rows[-1]["full_reference_modular_slope"],rows[-1]["full_matter_slope"],atol=2e-4)
    return dict(period=n,radius=radius,stations=len(prepared[4])//4,flat=flat,
                proper_gap=1.,flat_slab_width=1.,calibration=eta,rows=rows)


if __name__=="__main__":
    with threadpool_limits(limits=1):
        data=run()
    (HERE/"paired_ball.json").write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(data["rows"][-1])
