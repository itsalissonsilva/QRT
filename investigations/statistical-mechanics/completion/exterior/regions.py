"""Overlap comparisons and independent flat information on the dressed BCC vacuum."""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import cholesky,eigh,eigvalsh
from scipy.special import entr,roots_legendre,xlogy
from threadpoolctl import threadpool_limits

from response import band,blocks,sites


HERE=Path(__file__).resolve().parent


def overlap(period):
    pts=sites(period)
    a=np.linalg.norm(pts,axis=1)<2.3
    b=np.linalg.norm(pts-[0,2,0],axis=1)<2.7
    union=pts[a|b]
    masks=[np.repeat(m[a|b],4) for m in (a,b,a&b,a|b)]
    e,u=band(period)
    symbol=np.concatenate([np.ones_like(e)[None],-u])*.5
    kernel=np.fft.ifftn(symbol,axes=(1,2,3))
    def restrict(points):
        sep=points[:,None,:]-points[None,:,:]
        return blocks(kernel,sep,period).transpose(0,2,1,3).reshape(4*len(points),-1)
    parent=restrict(union)
    entropies=[]
    logs=[]
    flow=[]
    past=[]
    for mask in masks:
        c=parent[np.ix_(mask,mask)]
        direct=restrict(union[mask[::4]])
        np.testing.assert_allclose(c,direct,atol=1e-15)
        ev,v=eigh(c)
        assert ev.min()>0 and ev.max()<1
        log=(v*(np.log1p(-ev)-np.log(ev)))@v.conj().T
        entropies.append((entr(ev)+entr(1-ev)).sum())
        local=np.zeros_like(parent)
        local[np.ix_(mask,mask)]=log
        logs.append(local)
        projector=np.zeros(len(c))
        projector[:4]=1.
        flow.append(np.linalg.norm(log*projector-projector[:,None]*log,ord=2))
        cross=parent[np.ix_(mask,~mask)]
        past.append(float(np.linalg.norm(cross)))
    cmi=entropies[0]+entropies[1]-entropies[2]-entropies[3]
    assert cmi>1e-6
    return dict(period=period,sites_in_A_B_meet_union=[int(m.sum()//4) for m in masks],
                matter_entropies=entropies,conditional_mutual_information=cmi,
                modular_flow_of_a_local_number=flow,cross_covariance_to_rest_of_union=past,
                regional_commutator_norm=np.linalg.norm(logs[0]@logs[1]-logs[1]@logs[0],ord=2),
                modular_inclusion_exclusion_one_body_norm=np.linalg.norm(logs[0]+logs[1]-logs[2]-logs[3],ord=2))


def flat_meter(gap,width,order):
    # The protected model has M=1 and kappa=1/4. Sum over the full
    # transverse BCC zone with the physical transverse area normalization.
    n=96*(width+gap)
    k=2*np.pi*(np.arange(n)+.5)/n
    positions=np.r_[np.arange(width),width+gap+np.arange(width)]
    delta=positions[:,None]-positions
    twist=np.exp(1j*np.pi*delta/n)
    def segment(npts,a,b):
        x,w=roots_legendre(npts)
        return (a+b+(b-a)*x)/2,(b-a)*w/2
    def entropy(x,p):
        l=cholesky(x,lower=True)
        occ=np.maximum(np.sqrt(eigvalsh(l.conj().T@p@l))-.5,0)
        return ((1+occ)*np.log1p(occ)-xlogy(occ,occ)).sum()
    val=0.
    for phi,wp in zip(*segment(10,0,np.pi/4)):
        limit=np.pi/(2*np.cos(phi))
        for kt,wt in zip(*segment(order,0,limit)):
            y,z=kt*np.array([np.cos(phi),np.sin(phi)])
            om=np.sqrt(2*(1-np.cos(k)*np.cos(y)*np.cos(z)))
            x,p=[np.fft.ifft(v)[delta%n]*twist for v in (1/(2*om),om/2)]
            single=entropy(x[:width,:width],p[:width,:width])
            val+=8*wp*wt*kt*(single-entropy(x,p)/2)/(2*np.pi)**2
    return float(val)


def run():
    calibration=[]
    for gap,width in [(2,2),(4,4),(8,8),(4,2),(4,8)]:
        low=flat_meter(gap,width,30)
        high=flat_meter(gap,width,54)
        calibration.append(dict(proper_gap=gap,proper_width=width,half_information_per_proper_area=high,
                                lower_quadrature=low))
        assert high>0
        np.testing.assert_allclose(low,high,rtol=.006)
    return dict(overlaps=[overlap(n) for n in (16,32)],flat_dressed_meter=calibration)


if __name__=="__main__":
    with threadpool_limits(limits=1):
        results=run()
    (HERE/"regions.json").write_text(json.dumps(results,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(results)
