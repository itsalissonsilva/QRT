"""Disjoint interior matrix elements and remote-only changes of the vacuum."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits

from compare import probes
from rod_ball import ball_points
from vacuum import covariance_derivative, profile, restrict
from vacuum_checks import logit_derivative


OUT=Path(__file__).resolve().parents[1]/"results"


def disjoint(points,R,axis):
    x=points/(1.3*R)
    center=np.eye(3)[axis]*.52
    bumps=[]
    for u in (-center,center):
        f=np.maximum(1-((x-u)**2).sum(axis=1)/.35**2,0)**2
        f/=np.linalg.norm(f)
        bumps.append(f)
    left,right=bumps
    dist=np.max(abs(points[left>0,None,:]-points[None,right>0,:]),axis=2)
    assert dist.min()>1
    return (np.kron(left[:,None],np.eye(4)),np.kron(right[:,None],np.eye(4)),
            dict(left_sites=int((left>0).sum()),right_sites=int((right>0).sum()),
                 minimum_cartesian_infinity_separation=int(dist.min())))


def kernels(points,R,C,H):
    eig,U=eigh(C,driver="evd",check_finite=False)
    nu=np.clip(eig,1e-12,1-1e-12)
    logit=np.log1p(-nu)-np.log(nu)
    def sub(A,B):
        # Return exact spectral compressions of both the generator and its bounded phase.
        left=A.conj().T@U
        right=U.conj().T@B
        return ((left*logit)@right,(left*np.exp(-.05j*logit))@right)
    obs={}
    b=probes(points,R,.93)
    obs['interior_K'],obs['interior_U']=sub(b,b)
    pairinfo={}
    for label,axis in [('x',0),('y',1),('z',2)]:
        left,right,pairinfo[label]=disjoint(points,R,axis)
        assert np.max(abs(left.conj().T@H@right))==0.
        obs[label+'_K'],obs[label+'_U']=sub(left,right)
        obs[label+'_C']=left.conj().T@C@right
    return obs,pairinfo


def magnitudes(obs):
    return {key:float(np.linalg.norm(val)) for key,val in obs.items()}


def difference(plus,minus,denom=1.):
    return magnitudes({key:(plus[key]-minus[key])/denom for key in plus})


def signed_probes(P):
    R=P/8
    by_amp={}
    res={}
    for amp in (0.,.30,-.30):
        points=ball_points(P,amp,R=R)
        C,H=restrict(points,P,P,amp)
        obs,info=kernels(points,R,C,H)
        by_amp[amp]=obs
        res[str(amp)]=dict(sites=len(points),support=info,frob=magnitudes(obs))
    res['curved_minus_flat']=difference(by_amp[.30],by_amp[0.])
    res['signed_reselected_secant']=difference(by_amp[.30],by_amp[-.30],.6)
    if P==32:
        arch=np.load(OUT/'vacuum_linear_response_P32.npz')
        dK,dC=arch['dK'],arch['dC']
        res['fixed_mask_exact_derivative']={}
        for label,axis in [('x',0),('y',1),('z',2)]:
            left,right,_=disjoint(arch['points'],R,axis)
            res['fixed_mask_exact_derivative'][label]=dict(dK_norm=float(np.linalg.norm(left.conj().T@dK@right)),
                                          dC_norm=float(np.linalg.norm(left.conj().T@dC@right)))
    return res


def exterior_hopping(x,P,B):
    # B varies only remote layers; J and all its derivatives in the inner slab
    # coincide with the original positive-curvature-amplitude run (A=+.30).
    return profile(x,P,.30)+B*np.maximum(0.,-np.cos(2*np.pi*np.asarray(x)/P))**4


def remote(P,T,xperiods,differentiate):
    R=P/8
    points=ball_points(P,.30,R=R)
    results={}
    archives={}
    for b in (0.,.30,-.30):
        C,H,info=restrict(points,P,T,b,periods_x=xperiods,hopping=exterior_hopping,return_info=True)
        obs,pair=kernels(points,R,C,H)
        archives[b]=(C,H,obs)
        results[str(b)]=dict(frob=magnitudes(obs),gap=info['one_particle_gap'])
    C0,H0,zero=archives[0.]
    Cp,Hp,plus=archives[.3]
    Cm,Hm,minus=archives[-.3]
    assert np.array_equal(H0,Hp) and np.array_equal(H0,Hm)
    arc=points[:,0]
    lower_bound=P/(4*1.3)  # any path into the exterior crosses |x|=P/4 where the slab metrics agree
    assert max(abs(arc))+.5 < P/4 and lower_bound>R
    out=dict(P=P,T=T,x_periods=xperiods,sites=len(points),R=R,unchanged_slab_half_width=P/4,
             furthest_ball_x_plus_half=float(max(abs(arc))+.5),
             proper_distance_to_exterior_lower_bound=lower_bound,
             restricted_H_difference=float(np.max(abs(Hp-H0))),runs=results,smear_support=pair,
             plus_minus_original_observables=difference(plus,zero),
             minus_minus_original_observables=difference(minus,zero),
             signed_exterior_secant=difference(plus,minus,.6),
             Cplus_minus_C0_norm=float(np.linalg.norm(Cp-C0)),
             Cminus_minus_C0_norm=float(np.linalg.norm(Cm-C0)),
             C0_norm=float(np.linalg.norm(C0)))
    if differentiate:
        C,dC=covariance_derivative(points,P,T,0.,periods_x=xperiods,hopping=exterior_hopping)
        dK,_=logit_derivative(C,dC,1e-12)
        B=probes(points,R,.93)
        deriv=dict(dC_norm=float(np.linalg.norm(dC)),dK_norm=float(np.linalg.norm(dK)),
                   interior_K=float(np.linalg.norm(B.conj().T@dK@B)))
        for label,axis in [('x',0),('y',1),('z',2)]:
            left,right,_=disjoint(points,R,axis)
            deriv[label+'_K']=float(np.linalg.norm(left.conj().T@dK@right))
        out['exact_exterior_derivative']=deriv
    return out


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['separated','exterior'])
    p.add_argument('--P',type=int,required=True)
    p.add_argument('--T',type=int)
    p.add_argument('--x-periods',type=int,default=1)
    p.add_argument('--derivative',action='store_true')
    args=p.parse_args()
    with threadpool_limits(limits=1):
        if args.mode=='separated':
            out=signed_probes(args.P)
        else:
            out=remote(args.P,args.T or args.P,args.x_periods,args.derivative)
    file=OUT/f'{args.mode}_P{args.P}_T{args.T or args.P}_Nx{args.x_periods}.json'
    file.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n',encoding='utf8')
    print(file,flush=True)
