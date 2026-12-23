"""Finite linear-algebra certificates for the regional entropy identities."""
from itertools import product
import json
from pathlib import Path

import numpy as np


def partial_trace(rho, retained, dims):
    indices = tuple(retained)
    traced = tuple(i for i in range(len(dims)) if i not in indices)
    n = len(dims)
    axes = indices + traced
    a = int(np.prod([dims[i] for i in indices]))
    b = int(np.prod([dims[i] for i in traced]))
    reshaped = rho.reshape(dims+dims).transpose(axes+tuple(i+n for i in axes))
    return np.trace(reshaped.reshape(a,b,a,b),axis1=1,axis2=3)


def modular(rho):
    v, u = np.linalg.eigh(rho)
    return -(u*np.log(v)) @ u.conj().T


def entropy(rho):
    v = np.linalg.eigvalsh(rho)
    p = v[v>1e-12]
    return -np.dot(p,np.log(p))


def outside_support(rho):
    v, u = np.linalg.eigh(rho)
    z = u[:,v<1e-12]
    return z @ z.conj().T


def marginal_certificates():
    rng = np.random.default_rng(20261202)
    states = []
    for _ in range(2):
        a = rng.normal(size=(4,4)) + 1j*rng.normal(size=(4,4))
        a = a@a.conj().T + np.eye(4)
        states.append(a/np.trace(a))
    rho = np.kron(*states)
    d = (2,)*4
    ab = partial_trace(rho,(0,1,2),d)
    bc = partial_trace(rho,(1,2,3),d)
    b = partial_trace(rho,(1,2),d)
    one = np.eye(2)
    kab = np.kron(modular(ab),one)
    kbc = np.kron(one,modular(bc))
    kb = np.kron(one,np.kron(modular(b),one))
    error = np.linalg.norm(kab+kbc-kb-modular(rho))
    comm = np.linalg.norm(kab@kbc-kbc@kab)
    assert error < 1e-12 and comm > 1e-3

    w = np.zeros(8)
    w[[1,2,4]] = 1/np.sqrt(3)
    state = np.outer(w,w)
    d = (2,)*3
    ab = partial_trace(state,(0,1),d)
    bc = partial_trace(state,(1,2),d)
    b = partial_trace(state,(1,),d)
    forbid = np.kron(outside_support(ab),one)+np.kron(one,outside_support(bc))
    eig, u = np.linalg.eigh(forbid)
    allowed = u[:,eig<1e-12]
    quanta = np.diag([i.bit_count() for i in range(8)])
    populations = np.linalg.eigvalsh(allowed.conj().T@quanta@allowed)
    assert allowed.shape[1]==2 and np.allclose(populations,[0,1])
    assert np.isclose(np.trace(state@quanta),1)
    e = entropy(b)
    cmi = entropy(ab)+entropy(bc)-e-entropy(state)
    c_b = entropy(bc)+np.log(2)-e
    c_ab = -entropy(ab)
    slack = entropy(bc)+np.log(2)
    error_nested = abs(c_b-c_ab-(entropy(ab)-e)-slack)
    assert abs(cmi-e)<1e-12 and error_nested<1e-12
    return dict(markov_log_identity_frobenius=float(error),
                embedded_marginal_commutator_frobenius=float(comm),
                w_support_dimension=2,w_restricted_total_number=populations.tolist(),
                minimum_cmi=float(cmi),exterior_c_given_ab=float(c_ab),
                max_ac_given_b_with_bc_measured=float(c_b),
                nested_optimization_slack=float(slack),nested_identity_error=float(error_nested))


def valuations():
    cuts = list(product(range(3),repeat=4))
    zero = (0,)*4
    def test(f):
        return 11+sum((i+2)*x**2+(3*i-2)*x for i,x in enumerate(f))
    for f in cuts:
        singles = [tuple(x if i==j else 0 for i,x in enumerate(f)) for j in range(4)]
        assert test(f) == test(zero)+sum(test(x)-test(zero) for x in singles)
        for g in cuts:
            lo = tuple(map(min, zip(f,g)))
            hi = tuple(map(max, zip(f,g)))
            assert test(f)+test(g)==test(hi)+test(lo)
    return dict(cuts=len(cuts),pairwise_equalities=len(cuts)**2,baseline_and_elementary_cuts=9)


def completion_hessian():
    # Four classical levels ordered (M,R)=00,01,10,11. A fixed physical
    # mean energy makes this Gibbs distribution the unbiased entropy optimum.
    energies = np.array([0.,1.,1.,3.])
    reference = np.exp(-.7*energies)
    reference /= reference.sum()
    constraints = np.array([np.ones(4),energies,[0.,0.,1.,1.]])
    measured = np.array([0.,0.,.2])
    covariance = np.diag(reference)
    best = covariance@constraints.T@np.linalg.solve(constraints@covariance@constraints.T,measured)
    _,_,vh = np.linalg.svd(constraints)
    null = vh[-1]
    actual = best+.15*null
    predicted = np.sum((actual-best)**2/reference)
    def slack(step):
        # Strict concavity makes this stationary point the constrained maximum.
        p = reference+step*best
        for _ in range(10):
            assert min(p)>0
            p -= null*(null@np.log(p))/np.sum(null**2/p)
        q = reference+step*actual
        return -p@np.log(p)+q@np.log(q)
    step = 2e-4
    measured_hessian = (slack(step)+slack(-step))/step**2
    assert abs(predicted-measured_hessian)<1e-6
    return dict(predicted_outside_one_slope=float(best[1]+best[3]),
                actual_outside_one_slope=float(actual[1]+actual[3]),
                metric_slack_second_derivative=float(predicted),
                optimized_slack_second_difference=float(measured_hessian))


if __name__ == "__main__":
    results = dict(marginals=marginal_certificates(),cut_identities=valuations(),
                   completion_hessian=completion_hessian())
    print(json.dumps(results,indent=2))
    Path(__file__).with_name("markov_checks.json").write_text(json.dumps(results,indent=2)+"\n")

