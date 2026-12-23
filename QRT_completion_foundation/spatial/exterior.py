"""Reconstruct the regional vacuum by eliminating the actual exterior hopping graph."""
import json
from itertools import product

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits

from packets import Ball,Torus,HERE,GAMMA,CHIRAL
from static_source import apply_regional


def solve(period=8):
    box=Torus(period)
    ball=Ball(box,2.5)
    region=len(ball.sites)
    all_sites=[tuple(i) for i in np.argwhere(box.native)]
    inside=[tuple(p%period) for p in ball.sites]
    sites=inside+sorted(set(all_sites)-set(inside))
    lookup={x:i for i,x in enumerate(sites)}
    h=np.kron(np.eye(len(sites)),.5*GAMMA[-1])
    for i,x in enumerate(sites):
        for d in product([-1,1],repeat=3):
            y=np.array(x)+d
            j=lookup[tuple(y%period)]
            twist=np.exp(1j*np.pi*(y//period).sum())
            h[4*i:4*i+4,4*j:4*j+4]+=twist*(1j*np.einsum("a,aij->ij",d,GAMMA[:3])-.5*GAMMA[-1])/8
    np.testing.assert_allclose(h,h.conj().T,atol=1e-14)
    cut=4*region
    ha,he,hab=h[:cut,:cut],h[cut:,cut:],h[:cut,cut:]
    e,vec=eigh(he)
    hb=hab@vec
    gauge=np.repeat(np.exp(1j*np.pi*(ball.sites-ball.sites%period).sum(axis=1)/period),4)
    w,t=leggauss(40)
    freq=(1+w)/(1-w)
    weights=2*t/(1-w)**2
    q=np.zeros_like(ha)
    for om,weight in zip(freq,weights):
        sigma=(hb/(1j*om-e))@hb.conj().T
        resolvent=np.linalg.inv(1j*om*np.eye(cut)-ha-sigma)
        q-=weight*(resolvent+resolvent.conj().T)/np.pi
    c=(np.eye(cut)-q)/2
    c*=gauge[:,None]*gauge.conj()
    eig,u=eigh(c)
    assert eig.min()>0 and eig.max()<1
    k=(u*(np.log1p(-eig)-np.log(eig)))@u.conj().T
    pg,_=box.orbital(1.35,[.35,0,0])
    packet=box.position(pg/np.linalg.norm(pg))
    ix=ball.ind([0,0,0])
    a=packet[ix].ravel()
    b=(packet[ix]@CHIRAL.T).ravel()
    eband=np.sort(ball.c)
    np.testing.assert_allclose(eig,eband,atol=1e-12)
    left=np.vdot(a,k@a)-np.vdot(b,k@b)
    right=np.sum(ball.logs*(abs(ball.modes(packet[ix]))**2-abs(ball.modes(packet[ix]@CHIRAL.T))**2))
    np.testing.assert_allclose(left,right,atol=2e-11)
    exc=c+np.outer(a,a.conj())-np.outer(b,b.conj())
    identity=np.eye(cut)
    l0=np.linalg.slogdet((identity-c)@(identity-c)+c@c)[1]
    l1=np.linalg.slogdet((identity-c)@(identity-exc)+c@exc)[1]
    # Replicate without assuming the two covariance matrices commute.
    basis=np.column_stack([ball.modes(packet[ix]),ball.modes(packet[ix]@CHIRAL.T)])
    occ=ball.c
    contrast=(2*occ-1)/((1-occ)**2+occ**2)
    ratio=np.linalg.det(np.eye(2)+(basis.conj().T@(contrast[:,None]*basis))@np.diag([1.,-1.])).real
    np.testing.assert_allclose(np.exp(l1-l0),ratio,atol=1e-12)
    return dict(period=period,stations=region,exterior_stations=len(sites)-region,
                frequency_order=len(freq),max_occupation_difference=np.max(abs(eig-eband)),
                cost_from_exterior_contraction=left.real,cost_from_filled_band=right,
                normalized_swap_full_determinant=np.exp(l1-l0),normalized_swap_rank_two=ratio,
                noncommuting_covariances=np.linalg.norm(c@exc-exc@c))


if __name__=="__main__":
    with threadpool_limits(limits=1):
        answer=solve()
    print(answer)
    (HERE/"exterior.json").write_text(json.dumps(answer,indent=2)+"\n",encoding="utf-8")
