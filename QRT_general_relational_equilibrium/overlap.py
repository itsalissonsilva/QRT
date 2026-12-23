"""Check the finite relative-entropy and first-moment criteria on overlapping receivers."""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import expm


def logarithm(state):
    p,u=np.linalg.eigh(state)
    return (u*np.log(p))@u.conj().T


def probabilities(effects,state):
    return np.array([np.trace(e@state).real for e in effects])


def divergence(r,q):
    return float(np.sum(r*np.log(r/q)))


def entropy(state):
    return -np.trace(state@logarithm(state)).real


def marginal(state,region):
    t=state.reshape(2,2,2,2,2,2)
    return (np.trace(t,axis1=2,axis2=5) if region==0 else np.trace(t,axis1=0,axis2=3)).reshape(4,4)


def main():
    i=np.eye(2)
    z=np.diag([1.,-1.])
    x=np.array([[0.,1.],[1.,0.]])
    P=np.kron(np.kron(z,z),i)
    Q=np.kron(i,np.kron(x,x))
    I=np.eye(8)
    vacuum=(I+.43*P+.57*Q)/8
    local=[marginal(vacuum,j) for j in range(2)]
    scores=[np.kron(logarithm(local[0]),i),np.kron(i,logarithm(local[1]))]
    h=np.arctanh([.43,.57])
    epsilon=.4
    baseline=I/8
    targets=[expm(np.arctanh(epsilon)*k/coeff) for k,coeff in zip(scores,h)]
    targets=[state/np.trace(state) for state in targets]
    labels=[(s,t) for s in [-1,1] for t in [-1,1]]
    joint=[(I+(s*P+t*Q)/np.sqrt(2))/4 for s,t in labels]
    meters={"sharp_first":[(I+s*P)/2 for s in [-1,1]],
            "sharp_second":[(I+s*Q)/2 for s in [-1,1]],
            "joint_unsharp":joint}
    quantum=[float(np.trace(r@(logarithm(r)-logarithm(baseline))).real) for r in targets]
    rows=[]
    lower=epsilon**2/(2*(1+epsilon))
    for name,eff in meters.items():
        w=probabilities(eff,baseline)
        classical=[divergence(probabilities(eff,r),w) for r in targets]
        losses=np.array(quantum)-classical
        rows.append(dict(meter=name,losses=losses.tolist(),total=float(sum(losses))))
        assert sum(losses)>lower-1e-12
    rng=np.random.default_rng(1429)
    checks=[]
    for _ in range(8):
        A=rng.normal(size=(8,8))+1j*rng.normal(size=(8,8))
        A=(A+A.conj().T)/2
        A-=np.trace(A)*I/8
        A/=np.linalg.norm(A)
        dp=probabilities(joint,A)
        gain=np.sqrt(2)*np.array(labels).T@dp
        step=1e-5
        observed=[]
        for j in range(2):
            sp=entropy(marginal(vacuum+step*A,j))
            sm=entropy(marginal(vacuum-step*A,j))
            observed.append(-(sp-sm)/(2*step))
        prediction=gain*h
        checks.append(dict(entropy_slope=observed,unsharp_first_moment=prediction.tolist()))
    worst=max(np.max(np.abs(np.array(v["entropy_slope"])-v["unsharp_first_moment"])) for v in checks)
    report=dict(vacuum_eigenvalues=np.linalg.eigvalsh(vacuum).tolist(),
                commutator_operator_norm=float(np.linalg.norm(scores[0]@scores[1]-scores[1]@scores[0],2)),
                tilt_polarization=epsilon,relative_entropy_full=quantum,
                universal_loss_sum_lower_bound=lower,measurements=rows,
                random_tangent_checks=checks,max_moment_error=float(worst))
    assert worst<1e-8
    Path(__file__).with_suffix(".json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print("minimum allowed loss sum",lower,"joint loss sum",rows[-1]["total"],"moment error",worst)


if __name__=="__main__":
    main()
