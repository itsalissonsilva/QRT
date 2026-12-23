"""Recover simple ideals from one global Heisenberg generator. Run after recover.py."""

import json
from pathlib import Path
import numpy as np
from recover import TOL, comm, embed, planted, random_unitary, space_error, star_basis


def hermitian_basis(d):
    e = np.eye(d*d).reshape(-1,d,d)
    return np.array([e[i*d+i] for i in range(d)] +
                    [(e[i*d+j]+e[j*d+i])/np.sqrt(2) for i in range(d) for j in range(i)] +
                    [1j*(e[i*d+j]-e[j*d+i])/np.sqrt(2) for i in range(d) for j in range(i)])


def recover_slow(L):
    n = len(L)
    d = int(np.sqrt(n))
    basis = hermitian_basis(d).reshape(n,n)
    s = -(L+L.conj().T)/2
    rates, vecs = np.linalg.eigh((basis.conj() @ s @ basis.T).real)
    if np.count_nonzero(abs(rates)<TOL)!=1 or rates[0]<-TOL:
        raise ValueError("Expected a unique stationary identity and positive rates")
    active = abs(rates-rates[1])<TOL
    ops = (vecs[:,active].T @ basis).reshape(-1,d,d)
    m = len(ops)
    # A full traceless slow space supplies only su(d).
    if m==n-1:
        return [star_basis(ops)], m
    adjoints = []
    for a in ops:
        brackets = (1j*comm(a,ops)).reshape(m,n)
        overlap = ops.reshape(m,n).conj() @ brackets.T
        if np.linalg.norm(brackets.T - ops.reshape(m,n).T @ overlap) > TOL:
            return [], m
        adjoints.append(overlap.real)
    # The symmetric commutant of the adjoint action separates simple ideals.
    sym = []
    for i in range(m):
        for j in range(i+1):
            b = np.zeros((m,m))
            b[i,j] = b[j,i] = 1
            sym.append(b)
    sym = np.array(sym)
    constraints = np.concatenate([comm(a,sym).reshape(len(sym),-1).T for a in adjoints])
    _,sv,vh = np.linalg.svd(constraints, full_matrices=False)
    coeffs = vh[sv<TOL]
    w = np.random.default_rng(52).normal(size=len(coeffs)) @ coeffs
    values, axes = np.linalg.eigh((w @ sym.reshape(len(sym),-1)).reshape(m,m))
    cuts = np.flatnonzero(np.diff(values)>TOL)+1
    ideals = np.split(axes.T @ ops.reshape(m,n), cuts)
    if len(ideals)!=len(coeffs):
        raise ValueError("Ideal separation failed")
    algebras = [star_basis(g.reshape(-1,d,d)) for g in ideals]
    if any(np.linalg.norm(comm(a,b))>TOL for j,g in enumerate(algebras)
           for h in algebras[:j] for a in g for b in h) or len(star_basis(ops))!=n:
        return [],m
    return algebras,m


def run():
    rng = np.random.default_rng(801)
    dims = (2,2,2)
    d = 8
    paulis = [np.array([[0.,1.],[1.,0.]]),np.array([[0.,-1j],[1j,0.]]),np.diag([1.,-1.])]
    ident = np.eye(d)
    noise = sum((np.kron(p,p.conj())-np.eye(d*d))/4 for i in range(3)
                for a in paulis for p in [embed(a,i,dims)])
    targets = [planted(dims,[i]) for i in range(3)]
    def drift(h):
        return 1j*(np.kron(h,ident)-np.kron(ident,h.T))
    def jump(a):
        return np.kron(a,a.conj())-(np.kron(a@a,ident)+np.kron(ident,(a@a).T))/2
    def herm():
        a = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        return (a+a.conj().T)/2
    z = [embed(paulis[2],i,dims) for i in range(3)]
    h0 = .4*z[0]@z[1]+.6*z[1]@z[2]
    trials = []
    for i in range(6):
        h = h0 if i==0 else herm()
        u = random_unitary(rng,d)
        rot = np.kron(u,u.conj())
        L = rot@(noise+drift(h))@rot.conj().T
        out,m = recover_slow(L)
        assert m==9 and sorted(len(a) for a in out)==[4,4,4]
        errors = [[space_error(a,u@b@u.conj().T) for b in targets] for a in out]
        assert sorted(np.argmin(errors,axis=1))==[0,1,2]
        trials.append(float(np.max(np.min(errors,axis=1))))
        if i==0:
            pair_response = np.zeros((3,3))
            ordered = [out[j] for j in np.argmin(errors,axis=0)]
            for j,a in enumerate(ordered):
                for k,b in enumerate(ordered):
                    if j!=k:
                        pair_response[j,k] = max(np.linalg.norm(comm(comm(u@h@u.conj().T,x),y))
                                                 for x in a for y in b)
            assert np.array_equal(pair_response>1e-8,[[0,1,0],[1,0,1],[0,1,0]])
    assert max(trials)<TOL
    uniform = np.outer(ident.ravel(),ident.ravel())/d - np.eye(d*d)
    one, dimension = recover_slow(uniform+drift(h0))
    assert dimension==63 and len(one)==1
    extra = jump(herm())
    failed, split = recover_slow(noise+drift(h0)+1e-5*extra)
    assert not failed
    def band(operator):
        rates, columns = np.linalg.eigh(-operator)
        pick = (rates > TOL) & (rates < 1.5 * rates[1])
        vectors = columns[:,pick]
        return int(pick.sum()), vectors @ vectors.conj().T
    _, base = band(noise)
    bands = []
    for eps in (1e-6, 1e-5, 1e-4, 1e-3):
        k, projector = band(noise+eps*extra)
        assert k == 9
        bands.append(dict(epsilon=eps, dimension=k,
                          projector_distance=float(np.linalg.norm(projector-base,2))))
    return dict(seed=801,slow_space_dimension=9,factors=[2,2,2],basis_residuals=trials,
                double_commutator_nonzero=(pair_response>TOL).astype(int).tolist(),
                uniform_noise_slow_dimension=dimension,uniform_noise_factors=[8],
                perturbed_noise_slow_dimension=split,perturbed_noise_factors=None,
                slow_band=bands)


if __name__ == "__main__":
    result = run()
    print(json.dumps(result,indent=2))
    Path(__file__).with_name("relaxation.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf8")
