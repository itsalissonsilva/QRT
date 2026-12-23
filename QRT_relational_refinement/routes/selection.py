"""Vacuum selection of equal parallel transports and statistical cost of splitting a route."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigvalsh
from threadpoolctl import threadpool_limits


def group():
    # The faithful real plane representation of the symmetries of a triangle.
    rotation=np.array([[-.5,-np.sqrt(3)/2],[np.sqrt(3)/2,-.5]])
    reflection=np.diag([1.,-1.])
    return [np.linalg.matrix_power(rotation,k)@op for op in (np.eye(2),reflection) for k in range(3)]


def assembly(labels=(0,0), split=None, omega=1., rule="port", source=0.):
    mats=group()
    nodes=4 if split is None else 5
    pin=[.50,.70,.45,.65]+([0.] if split is not None else [])
    stiffness=np.diag(np.repeat(pin,2))
    mass=np.ones(2*nodes)
    def connect(i,j,coupling,transport):
        left=slice(2*i,2*i+2)
        right=slice(2*j,2*j+2)
        stiffness[left,left]+=coupling*np.eye(2)
        stiffness[right,right]+=coupling*np.eye(2)
        stiffness[right,left]-=coupling*transport
        stiffness[left,right]-=coupling*transport.T
    connect(0,1,1.05+source,mats[0])
    connect(1,2,.85,mats[labels[0]])
    connect(0,3,1.30,mats[0])
    connect(3,2,.64,mats[labels[1]])
    if split is None:
        connect(0,2,1.,mats[0])
    else:
        ka,kc=1/split,1/(1-split)
        connect(0,4,ka,mats[0])
        connect(4,2,kc,mats[0])
        mass[-2:]=(ka+kc if rule=="port" else 4.)/omega**2
    return stiffness,mass


def oscillator(K,m):
    inv=1/np.sqrt(m)
    ev,u=np.linalg.eigh(inv[:,None]*K*inv)
    w=np.sqrt(ev)
    x=(inv[:,None]*u*(.5/w))@(inv[:,None]*u).T
    p=(u/inv[:,None]*(.5*w))@(u/inv[:,None]).T
    return w,x,p


def regional(x,p,indices):
    idx=np.ix_(indices,indices)
    l=np.linalg.cholesky(x[idx])
    occupation=np.maximum(0,np.sqrt(eigvalsh(l.T@p[idx]@l))-.5)
    positives=occupation[occupation>0]
    entropy=np.sum(np.log1p(occupation))+positives@np.log1p(1/positives)
    return float(entropy),float(np.prod(1/(1+2*occupation)))


def read(split=None,omega=1.,rule="port",bias=0.):
    k,m=assembly(split=split,omega=omega,rule=rule,source=bias)
    w,x,p=oscillator(k,m)
    sa,purity=regional(x,p,[0,1])
    sh=regional(x,p,[8,9])[0] if split is not None else 0.
    # Physical work slope of a stiffness perturbation of the already present 0--1 port.
    work=.5*np.trace(x[:2,:2]+x[2:4,2:4]-x[:2,2:4]-x[2:4,:2])
    return dict(ground=w.sum()/2,terminal_entropy=sa,terminal_purity=purity,
                whole_conditional=-sa,hidden_entropy=sh,physical_work=work)


def experiment(split,omega,rule):
    raw=read(split,omega,rule)
    step=1e-4
    plus,minus=[read(split,omega,rule,b) for b in (step,-step)]
    raw["conditional_source_slope"]=(plus["whole_conditional"]-minus["whole_conditional"])/(2*step)
    raw["ordinary_static_susceptibility"]=(plus["physical_work"]-minus["physical_work"])/(2*step)
    raw["ground_derivative_check"]=(plus["ground"]-minus["ground"])/(2*step)-raw["physical_work"]
    if split is None:
        return raw
    k,m=assembly(split=split,omega=omega,rule=rule)
    kd,_=assembly()
    def boundary(z):
        full=k+np.diag(m*z**2)
        return full[:8,:8]-full[:8,8:]@np.linalg.solve(full[8:,8:],full[8:,:8])
    raw["zero_frequency_error"]=float(np.linalg.norm(boundary(0)-kd))
    raw["inverse_response_error_at_unit_frequency"]=float(np.linalg.norm(boundary(1)-kd-np.eye(8),ord=2))
    raw["hidden_frequency"]=np.sqrt(k[-1,-1]/m[-1])
    return raw


def interferometer(omega):
    """Ground-state overlap with raw junction coordinates or calibrated quadratures."""
    raw,calibrated=[],[]
    for split in (.25,.5):
        k,m=assembly(split=split,omega=omega)
        inv=1/np.sqrt(m)
        ev,u=np.linalg.eigh(inv[:,None]*k*inv)
        precision=(u*np.sqrt(ev))@u.T
        calibrated.append(precision)
        raw.append(precision/inv[:,None]/inv)
    def overlap(a,b):
        logdet=lambda x: np.linalg.slogdet(x)[1]
        return float(np.exp(.25*(logdet(a)+logdet(b))-.5*logdet((a+b)/2)))
    return dict(omega=omega,raw_amplitude=overlap(*raw),calibrated_amplitude=overlap(*calibrated))


def run():
    sectors=[]
    for a in range(6):
        for b in range(6):
            k,m=assembly((a,b))
            w,x,p=oscillator(k,m)
            sectors.append(dict(a=a,b=b,E=w.sum()/2,
                           logZ={str(beta):float(np.sum(-beta*w/2-np.log(-np.expm1(-beta*w)))) for beta in (1,4,16)}))
    direct=experiment(None,1,"port")
    nearest=min(s["E"] for s in sectors[1:])-sectors[0]["E"]
    if nearest<=0:
        raise ValueError("Ground-state minimum is not unique modulo frame convention.")
    flat_weights=[]
    for beta in (1,4,16):
        dz=np.array([s["logZ"][str(beta)]-sectors[0]["logZ"][str(beta)] for s in sectors])
        for species in (1,8,64):
            flat_weights.append(dict(beta=beta,species=species,probability=1/sum(np.exp(species*dz))))
    rows=[]
    for omega in (4,16,64,256):
        for rule in ("port","fixed"):
            for split in (.25,1/3,.5):
                r=experiment(split,omega,rule)
                fast=r["hidden_frequency"]
                excess=r["ground"]-fast-direct["ground"]  # two real components, hbar=1
                ka,kc=1/split,1/(1-split)
                # rank two, two identical Cartesian components
                bound=2*(ka**2+kc**2)/(ka+kc)/(4*fast)
                if not -1e-9<=excess<=bound+1e-8:
                    raise ValueError("Native determinant violates the analytic bound.")
                rows.append(dict(omega=omega,rule=rule,split=split,work_excess_over_calibrated_fast_mode=excess,
                                 upper_bound=bound,**r))
    return dict(ground_selection_gap=nearest,absolute_flat=sectors[0]["E"],flat_weights=flat_weights,
                sectors=sectors,coarse=direct,refinements=rows,
                junction_interference=[interferometer(o) for o in (4,16,64,256,1024,4096)])


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--write",action="store_true")
    with threadpool_limits(limits=1):
        result=run()
    data=json.dumps(result,indent=2,allow_nan=False)
    if cli.parse_args().write:
        Path(__file__).with_suffix(".json").write_text(data+"\n",encoding="utf-8")
    print("Ground selection gap",result["ground_selection_gap"])
    print("Coarse vacuum",result["coarse"])
