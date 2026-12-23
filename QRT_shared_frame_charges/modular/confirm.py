"""Uncompressed signed charge records and finite normal transformations in the 3+5 bank control."""
import json
from itertools import product

import numpy as np
from scipy.linalg import eigh, expm
from scipy.sparse.linalg import expm_multiply
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

import charges as model


def station_lift(operator):
    answer=np.zeros((16,16),complex)
    for col in range(16):
        for j in range(4):
            if not (col>>j)&1:
                continue
            rem=col^(1<<j)
            for i in range(4):
                if (rem>>i)&1:
                    continue
                sign=-1 if ((col%2**j).bit_count()+(rem%2**i).bit_count())%2 else 1
                answer[rem|(1<<i),col]+=sign*operator[i,j]
    return answer


def records(vector):
    # Literal expansion into all nine signed records. Each right record is the opposite of the left.
    amp=np.zeros((9,16,16),complex)
    states=vector.reshape(4,70)
    for i,s in enumerate(product((0,1,-1),repeat=2)):
        word=int(s[0]!=0)*2+int(s[1]!=0)
        mult=2**sum(int(q!=0) for q in s)
        amp[i,model.IA,model.IB]=states[word]/np.sqrt(mult)
    return amp@amp.conj().swapaxes(1,2)


def entropy_parts(vector):
    rho=records(vector)
    spec=np.linalg.eigvalsh(rho)
    p=np.trace(rho,axis1=1,axis2=2).real
    dm=np.linalg.eigvalsh(sum(rho))
    entropy=lambda d: -np.sum(xlogy(d,d))
    sm,sr,st=entropy(dm),entropy(p),entropy(spec)
    return np.array([sm,sr,st-sm-sr,st])


def flow(rho, obs):
    def move(r):
        d,u=eigh(r)
        k=(u*(-np.log(d)))@u.conj().T
        q=expm(.25j*k)
        return q@obs@q.conj().T
    m=sum(rho)
    marginal=move(m)
    accum=0.
    for r in rho:
        diff=move(r/np.trace(r).real)-marginal
        accum+=np.trace(r@diff.conj().T@diff).real
    return np.sqrt(accum/(np.trace(m@obs@obs).real-np.trace(m@obs).real**2))


def run(g):
    groups=[[0,1,2],[3,4,5,6,7]]
    c=[np.kron(model.C,np.eye(2)),np.kron(np.eye(2),model.C)]
    d=[np.kron(model.D,np.eye(2)),np.kron(np.eye(2),model.D)]
    I=np.eye(4)
    he=[np.kron(I+g*c[j],model.BONDS[e])+g*.3*np.kron(d[j],np.eye(70))/len(group)
        for j,group in enumerate(groups) for e in group]
    h=sum(he)
    E,V=eigh(h,subset_by_index=(0,0))
    psi=V[:,0]
    weights=np.array([-5]*3+[3]*5)/np.sqrt(120.)
    hf=sum(w*op for w,op in zip(weights,he))
    y=h@hf-hf@h
    comm=max(np.linalg.norm(y@o-o@y,ord="fro") for o in [np.kron(z,np.eye(70)) for z in c])
    assert comm<2e-12
    def fd(step):
        return (entropy_parts(expm_multiply(step*y,psi))-entropy_parts(expm_multiply(-step*y,psi)))/(2*step)
    slope=(4*fd(.001)-fd(.002))/3
    main=json.loads((model.HERE/"charges.json").read_text())
    row=next(r for r in main if r["gamma"]==g and r["representation"]=="three_five_banks")
    expected=[sum(w*v[key] for v,w in zip(row["normal_edge_charges"],weights))
              for key in ["matter","endpoints","correlation","full"]]
    err=max(abs(slope-expected))
    assert err<3e-10
    a=np.kron(np.array([[0,1],[1,0]]),np.array([[0,1],[1,0]]))
    return dict(gamma=g,ground_energy=E[0],exact_bank_profile=weights.tolist(),
                commutator_frobenius=comm,finite_unitary_slopes=slope.tolist(),analytic_slopes=expected,
                maximum_slope_disagreement=err,normalized_flow_difference_mass=flow(records(psi),model.LOCAL_M),
                normalized_flow_difference_alpha_x=flow(records(psi),station_lift(a)))


if __name__=="__main__":
    with threadpool_limits(1):
        rows=[run(g) for g in (.25,.08,.025,.008)]
    (model.HERE/"confirm.json").write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n")
    for row in rows:
        print(row["gamma"],row["maximum_slope_disagreement"],row["normalized_flow_difference_alpha_x"])
