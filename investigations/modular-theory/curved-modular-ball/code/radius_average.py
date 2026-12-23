"""Exact shell integration for a predeclared uniform average of ball radii."""
import json
import argparse
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits

from compare import pack, probes
from geometry import first_amplitude_response
from rod_ball import ball_details
from vacuum import restrict, restricted_hamiltonian


P,T,R0 = 32,32,4.
LO,HI = 3.7,4.3
WIDTH = .80
ROOT=Path(__file__).resolve().parents[1]


def quadratic_form(probe, h, w):
    # Local one-body modular candidate pi{diag(w),h}.
    u = probe*np.repeat(w,4)[:,None]
    half = np.pi*(u.conj().T @ (h@probe))
    return half+half.conj().T


def geometric(points,n):
    common=probes(points,R0,WIDTH)
    inside=np.any(abs(common.reshape(len(points),4,16))>1e-14,axis=(1,2))
    sites=points[inside]
    spin=(4*np.flatnonzero(inside)[:,None]+np.arange(4)).ravel()
    probe=common[spin]
    h=restricted_hamiltonian(sites,P,T,0.,1)
    dh=restricted_hamiltonian(sites,P,T,1.,1)-h
    r2=np.sum((sites/1.3)**2,axis=1)
    nodes,weights=leggauss(n)
    total=np.zeros((16,16),complex)
    fix=total.copy()
    norm=total.copy()
    for t,weight in zip(nodes,weights/2):
        radius = (LO+HI)/2 + (HI-LO)*t/2
        w0=(radius**2-r2)/(2*radius)
        geom=first_amplitude_response(P,radius,sites)
        base=quadratic_form(probe,h,w0)
        operator=quadratic_form(probe,dh,w0)
        total+=weight*base
        fix+=weight*(quadratic_form(probe,h,geom['dw_dA'])+operator)
        norm+=weight*(quadratic_form(probe,h,geom['dnormalized_w_dA'])+operator)
    return total,fix,norm


def modular_average(amp):
    info=ball_details(P,amp,HI)
    sites=info['points']
    dist=info['distances']
    cov,h=restrict(sites,P,T,amp)
    U=probes(sites,R0,WIDTH)
    assert np.max(abs(U.reshape(len(sites),4,16)[dist>=LO]),initial=0)<1e-13
    # Equal-distance stations enter together. Rounding moves endpoints by at most 5e-13.
    breaks=np.r_[LO,np.unique(np.round(dist[(LO<dist)&(dist<HI)],12)),HI]
    cuts=[1e-10,1e-12,1e-14]
    total={c:np.zeros((16,16),complex) for c in cuts}
    intervals=[]
    for lower,upper in zip(breaks[:-1],breaks[1:]):
        subset=np.flatnonzero(dist<(lower+upper)/2)
        spin=(4*subset[:,None]+np.arange(4)).ravel()
        e,v=eigh(cov[np.ix_(spin,spin)],driver='evd',check_finite=False)
        co=v.conj().T@U[spin]
        weight=(upper-lower)/(HI-LO)
        for cut in cuts:
            s=np.clip(e,cut,1.-cut)
            total[cut]+=weight*(co.conj().T@((np.log1p(-s)-np.log(s))[:,None]*co))
        intervals.append(dict(lower=float(lower),upper=float(upper),count=len(subset)))
    return total,intervals,{k:info[k] for k in ['max_inside_distance_error','integrator_doubling_delta','regge_distance_ratio_bounds']},sites


def compare(d,reference):
    obs=np.linalg.norm(d)
    geom=np.linalg.norm(reference)
    return dict(observed_norm=float(obs),predicted_norm=float(geom),
                relative_difference=float(np.linalg.norm(d-reference)/geom),
                cosine=float(np.vdot(d,reference).real/(obs*geom)))


def main(period):
    global P,T,R0,LO,HI
    P=T=period
    R0=period/8
    LO,HI=3.7*period/32,4.3*period/32
    steps=(.01,.02,.04) if period==32 else (.01,.02)
    amps=(0.,*[-a for a in reversed(steps)],*steps)
    obs={}
    records={}
    for a in amps:
        print('radius average at amplitude',a,flush=True)
        k,cuts,rod,points=modular_average(a)
        obs[a]=k
        records[str(a)]=dict(shell_intervals=cuts,rod=rod,
                             compression={str(c):pack(m) for c,m in k.items()})
        if a==0:
            g,f,n=geometric(points,12)
            gg,ff,nn=geometric(points,20)
            qcheck=max(np.linalg.norm(x-y)/np.linalg.norm(y) for x,y in [(g,gg),(f,ff),(n,nn)])
            assert qcheck<5e-10
    slopes={}
    for a in steps:
        reported={}
        for cut in (1e-10,1e-12,1e-14):
            plus=(obs[a][cut]-obs[0.][cut])/a
            minus=(obs[0.][cut]-obs[-a][cut])/a
            central=(plus+minus)/2
            reported[str(cut)]={name:dict(fixed_lambda=compare(d,f),unit_slope=compare(d,n),
                                          compression=pack(d)) for name,d in [('positive',plus),('negative',minus),('symmetric',central)]}
            reported[str(cut)]['one_sided_disagreement_over_central']=float(np.linalg.norm(plus-minus)/np.linalg.norm(central))
        slopes[str(a)]=reported
    out=dict(P=P,T=T,radius_window=[LO,HI],R0=R0,width=WIDTH,amps=amps,flat_relative_error=compare(obs[0.][1e-12],g),
             geometric_flat=pack(g),geometric_fixed_lambda_derivative=pack(f),geometric_unit_slope_derivative=pack(n),
             gauss_12_to_20_relative_difference=float(qcheck),cases=records,slopes=slopes)
    path='radius_average.json' if period==32 else f'radius_average_P{period}.json'
    (ROOT/'results'/path).write_text(json.dumps(out,allow_nan=False,separators=(',',':')),encoding='utf8')
    print('flat',out['flat_relative_error'])
    for a in steps:
        entry=slopes[str(a)]['1e-12']
        print(a,entry['symmetric']['fixed_lambda'],entry['symmetric']['unit_slope'],entry['one_sided_disagreement_over_central'])


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--period',type=int,choices=(32,40),default=32)
    args=parser.parse_args()
    with threadpool_limits(limits=1):
        main(args.period)
