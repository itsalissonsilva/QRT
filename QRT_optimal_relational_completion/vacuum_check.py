"""Finite-dimensional certificate for maximum-entropy selection at a pure reference."""
from pathlib import Path
import json

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import least_squares
from threadpoolctl import threadpool_limits


def matrices():
    p = .68
    ground = np.array([np.sqrt(p), 0, 0, np.sqrt(1-p)])
    excited = np.array([[0,1,0,0], [0,0,1,0], [np.sqrt(1-p),0,0,-np.sqrt(p)]]).T
    mix = np.array([[.2, .48+.23j, -.31j], [.48-.23j, 1.2, .18+.27j],
                    [.31j, .18-.27j, -.3]])
    rotation = eigh(mix)[1]
    states = np.column_stack((ground, excited@rotation))
    h = (states * np.array([0., 1., 1.7, 3.1])) @ states.conj().T
    sx = np.array([[0,1],[1,0]],complex)
    sy = np.array([[0,-1j],[1j,0]])
    sz = np.diag([1,-1])
    records = [np.kron(a, np.eye(2)) for a in (sx,sy,sz)]
    frame = np.kron(np.eye(2),sx)
    return h, ground, records, frame


def tangent(h,ground,records,b):
    e,u = eigh(h)
    inv = (u[:,1:] / (e[1:]-e[0])) @ u[:,1:].conj().T
    q = np.stack([a@ground for a in records],axis=1)
    chi = 2*(q.conj().T@inv@q).real
    coeff = np.linalg.solve(chi,b)
    xi = inv@q@coeff
    energy = np.vdot(xi,h@xi).real
    assert np.linalg.eigvalsh(chi).min()>.01 and abs(energy-.5*b@coeff)<1e-11
    return dict(chi=chi,coeff=coeff,xi=xi,energy=energy)


def solve(h,ground,records,b,eps,budget,minimum):
    records = np.stack(records)
    expected = np.array([np.vdot(ground,a@ground).real for a in records])+eps*b

    def state(x):
        beta = -np.log(eps**2)+x[0]
        energies,vectors = eigh(h-eps*np.einsum("i,ijk->jk",x[1:],records))
        weights = np.exp(-beta*(energies-energies.min()))
        weights /= weights.sum()
        return beta, weights, vectors, (vectors*weights)@vectors.conj().T

    def residual(x):
        _,_,_,r = state(x)
        e = np.trace(h@r).real
        a = np.einsum("ijk,kj->i",records,r).real
        return np.r_[(e-budget*eps**2)/eps**2,(a-expected)/eps]

    start = np.r_[-np.log(budget-minimum["energy"]), minimum["coeff"]]
    optimum = least_squares(residual,start,gtol=2e-11,xtol=1e-13,ftol=1e-13,
                            max_nfev=300,diff_step=2e-5)
    beta,weights,vectors,r = state(optimum.x)
    err = np.max(np.abs(residual(optimum.x)))
    assert beta>0 and err<4e-7, (eps,err)
    lead = vectors[:,0].copy()
    lead *= np.exp(-1j*np.angle(np.vdot(ground,lead)))
    derivative = (lead-ground*np.vdot(ground,lead))/eps
    energy_ref = min(eigh(h,eigvals_only=True))
    entropy = -weights@np.log(weights)
    # This is a dual upper bound on the entropy of every feasible extension.
    effective = h-eps*np.einsum("i,ijk->jk",optimum.x[1:],records)
    spectrum = eigh(effective,eigvals_only=True)
    logz = np.log(np.sum(np.exp(-beta*(spectrum-spectrum.min()))))-beta*spectrum.min()
    bound = logz+beta*(energy_ref+budget*eps**2-eps*optimum.x[1:]@expected)
    assert abs(bound-entropy)<2e-10
    coefficient = budget-minimum["energy"]
    two_terms = coefficient*(abs(np.log(eps**2))+1-np.log(coefficient))
    return dict(eps=eps,beta=beta,scaled_residual=err,
                entropy=entropy,dual_discrepancy=abs(bound-entropy),
                entropy_log_coefficient=entropy/(eps**2*abs(np.log(eps**2))),
                theorem_entropy_over_eps2=two_terms, measured_entropy_over_eps2=entropy/eps**2,
                scaled_mixed_weight=weights[1:].sum()/eps**2,
                tangent_error=np.linalg.norm(derivative-minimum["xi"]),
                frame_slope=np.trace(matrices()[3]@(r-np.outer(ground,ground))).real/eps)


def faithful(h,records,frame,ground,b,beta):
    """Fixed mean energy; evaluate the exact Kubo covariances in the H eigenbasis."""
    e,u = eigh(h)
    w=np.exp(-beta*(e-e[0]))
    w/=w.sum()
    obs=[*records,h,frame]
    a=np.array([u.conj().T@o@u for o in obs])
    a-=np.array([v.diagonal()@w for v in a])[:,None,None]*np.eye(4)
    weights=np.zeros((4,4))
    for i in range(4):
        for j in range(4):
            weights[i,j]=beta*w[i] if i==j else (w[i]-w[j])/(e[j]-e[i])
    cov=np.einsum("aij,ij,bji->ab",a,weights,a).real
    n=len(records)
    # Remove the energy response before inverting the matter block.
    cond=cov-np.outer(cov[:,n],cov[n])/cov[n,n]
    field=np.linalg.solve(cond[:n,:n],b)
    dframe=cond[-1,:n]@field
    return dict(beta=beta,frame_slope=dframe,
                BKM_squared_norm_divided_by_2beta=.5*(b@field))


def main():
    h,ground,ops,frame=matrices()
    b=np.array([.19,-.11,.31])
    m=tangent(h,ground,ops,b)
    pred=2*np.vdot(ground,frame@m["xi"]).real
    larger=[*ops,frame]
    target=np.r_[b,pred+.09]
    mr=tangent(h,ground,larger,target)
    budget=.35
    assert budget>mr["energy"]>m["energy"]
    delta=mr["xi"]-m["xi"]
    diff=np.vdot(delta,h@delta).real
    assert abs(diff-(mr["energy"]-m["energy"]))<1e-12
    cases={}
    for name,observables,values,solution in (("matter",ops,b,m),("additional_record",larger,target,mr)):
        rows=[solve(h,ground,observables,values,s,budget,solution)
              for s in (.03,.01,.003,.001,.0003)]
        assert rows[-1]["tangent_error"]<.002
        assert abs(rows[-1]["scaled_mixed_weight"]-(budget-solution["energy"]))<.001
        assert abs(rows[-1]["theorem_entropy_over_eps2"]-rows[-1]["measured_entropy_over_eps2"])<.001
        cases[name]=dict(least_energy=solution["energy"],log_coefficient=budget-solution["energy"],runs=rows)
    regulated=[faithful(h,ops,frame,ground,b,beta) for beta in (2.,5.,10.,20.,40.)]
    assert abs(regulated[-1]["frame_slope"]-pred)<1e-10
    assert abs(regulated[-1]["BKM_squared_norm_divided_by_2beta"]-m["energy"])<1e-10
    rows=zip(cases["matter"]["runs"],cases["additional_record"]["runs"])
    slack=[dict(eps=x["eps"],measured=(x["entropy"]-y["entropy"])/(x["eps"]**2*abs(np.log(x["eps"]**2))))
           for x,y in rows]
    data=dict(budget=budget,matter_tangent=b.tolist(),predicted_frame_slope=pred,
              additional_constraint=target[-1],extra_energy=diff,runs=cases,
              scaled_entropy_slack=slack,faithful_regulator=regulated)
    Path(__file__).with_name("vacuum_check.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(dict(predicted_frame_slope=pred,extra_energy=diff,
                          last={k:v["runs"][-1] for k,v in cases.items()},
                          last_slack=slack[-1],faithful=regulated[-1]),indent=2))


if __name__=="__main__":
    with threadpool_limits(1):
        main()

