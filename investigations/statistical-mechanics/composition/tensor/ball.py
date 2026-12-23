"""Restricted-covariance test on an actual finite ball in the tetrahedral Wilson sea."""
from itertools import product
from pathlib import Path
import json

import numpy as np
from scipy.linalg import expm
from scipy.special import xlogy

from dirac import ALPHA, BETA, TETRA


def experiment(period):
    q=2*np.pi*np.moveaxis(np.indices((period,)*3),0,-1)/period
    q[...,0]+=np.pi/period
    phase=np.concatenate([q,-np.sum(q,axis=-1,keepdims=True)],axis=-1)
    coeff=np.sin(phase)@TETRA/4
    wilson=np.sum(1-np.cos(phase),axis=-1)/8
    h=coeff@ALPHA.reshape(3,16)
    h=h.reshape((*q.shape[:-1],4,4))+wilson[...,None,None]*BETA
    energy=np.sqrt(np.sum(coeff**2,axis=-1)+wilson**2)
    projector=(np.eye(4)-h/energy[...,None,None])/2
    kernel=np.fft.ifftn(projector,axes=(0,1,2))
    # The primitive integer station labels determine equal-time positions by three measured ports.
    stations=[tuple(n) for n in product(range(-3,4),repeat=3) if np.linalg.norm(n@TETRA[:3])<2.05]
    cut_count=len(stations)
    inside=(1,0,0)
    outside=(2,0,0)
    assert inside in stations and outside not in stations
    stations.append(outside)
    sites=np.array(stations)
    diff=sites[:,None,:]-sites[None,:,:]
    corr=kernel[tuple(np.moveaxis(diff,-1,0)%period)]*np.exp(1j*np.pi*diff[...,0]/period)[...,None,None]
    corr=corr.transpose(0,2,1,3).reshape(4*len(sites),-1)
    cut=np.arange(4*cut_count)
    a=4*stations.index(inside)
    b=4*stations.index(outside)
    endpoints=np.r_[a:a+4,b:b+4]
    # h(k) = (alpha.v_b) sin(q_b)/4 + beta(1-cos(q_b))/8 for each primitive bond.
    hop=-1j*np.tensordot(TETRA[0],ALPHA,axes=1)/8-BETA/16
    generator=np.zeros((8,8),complex)
    generator[:4,4:]=hop
    generator[4:,:4]=hop.conj().T
    full_gen=np.zeros_like(corr)
    full_gen[np.ix_(endpoints,endpoints)]=generator
    tangent=full_gen@corr+corr@full_gen-2*corr@full_gen@corr
    cov=corr[np.ix_(cut,cut)]
    lam,vecs=np.linalg.eigh(cov)
    assert lam[0]>1e-10 and lam[-1]<1-1e-10
    logodds=np.log1p(-lam)-np.log(lam)
    modular=(vecs*logodds)@vecs.conj().T
    delta_k=np.trace(modular@tangent[np.ix_(cut,cut)]).real

    def entropy(s):
        v=expm(2*s*generator)-np.eye(8)
        sub=corr[np.ix_(endpoints,endpoints)]
        c0=corr-corr[:,endpoints]@np.linalg.solve(np.eye(8)+v@sub,v@corr[endpoints,:])
        d=expm(s*full_gen)
        filtered=(d@c0@d)[np.ix_(cut,cut)]
        f=np.linalg.eigvalsh(filtered)
        return float(-np.sum(xlogy(f,f)+xlogy(1-f,1-f)))
    step=2e-4
    delta_s=(entropy(step)-entropy(-step))/(2*step)
    assert abs(delta_k)>1e-4 and abs(delta_k-delta_s)<2e-7
    return dict(period=period,number_of_stations=cut_count,smallest_cut_eigenvalue=lam[0],
                largest_cut_eigenvalue=lam[-1],delta_modular=delta_k,delta_entropy=delta_s,
                finite_difference_step=step,area_variation=0.)


if __name__=="__main__":
    results=[experiment(length) for length in (10,14,18)]
    (Path(__file__).resolve().parent/"ball.json").write_text(json.dumps(results,indent=2)+"\n",encoding="utf-8")
    print([(r["period"],r["delta_modular"],r["delta_entropy"]) for r in results])
