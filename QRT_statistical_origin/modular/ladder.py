"""Virtual ground-state response on a connected four-rung SU(2) ladder."""
from itertools import combinations
import json
from pathlib import Path

import numpy as np
from scipy.linalg import block_diag, eigh
from scipy.special import entr
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
N = 4
SITES = 2*N
KAPPA = 0.18
REGIONS = {"left":[0,1,2], "right":[1,2,3], "meet":[1,2], "union":[0,1,2,3]}


def spin_dot(n,i,j):
    """S_i.S_j is half the swap minus I/4; most significant bit is site 0."""
    labels = np.arange(2**n)
    a,b = n-1-i,n-1-j
    opposite = ((labels >> a) ^ (labels >> b)) & 1
    swapped = labels ^ ((opposite << a) | (opposite << b))
    mat = -.25*np.eye(len(labels))
    mat[swapped,labels] += .5
    return mat


def block_state(psi,sites):
    rest = [i for i in range(SITES) if i not in sites]
    matrix = psi.reshape([2]*SITES).transpose(sites+rest).reshape(2**len(sites),-1)
    return matrix


def schur_sectors(n):
    """One highest-weight frame for each multiplicity, plus its full projector."""
    dim = 2**n
    jsq = (3*n/4)*np.eye(dim)
    for i,j in combinations(range(n),2):
        jsq += 2*spin_dot(n,i,j)
    evals, vecs = eigh(jsq)
    mz = np.array([n/2-i.bit_count() for i in range(dim)])
    result=[]
    for j in np.arange(n%2/2,n/2+1,1):
        select = np.isclose(evals,j*(j+1))
        p = vecs[:,select]@vecs[:,select].T
        support = np.flatnonzero(np.isclose(mz,j))
        vals, vec = eigh(jsq[np.ix_(support,support)])
        w = np.eye(dim)[:,support]@vec[:,np.isclose(vals,j*(j+1))]
        result.append((j,p,w))
    return result


def statistics(rho, sectors):
    blocks=[]
    weights=[]
    edge=0.
    flux=0.
    for j,p,w in sectors:
        d=round(2*j+1)
        part = d*(w.T@rho@w)
        weight=np.trace(part)
        np.testing.assert_allclose(weight,np.trace(rho@p),atol=1e-12)
        blocks.append(part)
        weights.append(float(weight))
        edge+=weight*np.log(d)
        flux+=weight*np.sqrt(j*(j+1))
    return block_diag(*blocks),np.array(weights),edge,flux


def entropy(state):
    return np.sum(entr(np.maximum(eigh(state,eigvals_only=True),0)))


def placed(op,sites):
    rest=[i for i in range(N) if i not in sites]
    perm=np.argsort(sites+rest)
    return np.kron(op,np.eye(2**len(rest))).reshape([2]*(2*N)).transpose(list(perm)+list(perm+N)).reshape(2**N,2**N)


def positive_log(m):
    v,u=eigh(m)
    assert v[0]>0
    return (u*np.log(v))@u.T


def run():
    I=np.eye(2**SITES)
    h = np.zeros_like(I)
    for i in range(N):
        h += .75*I+spin_dot(SITES,i,i+N)
        j=(i+1)%N
        for x in [i,i+N]:
            for y in [j,j+N]:
                h += KAPPA*spin_dot(SITES,x,y)
    rng = np.arange(2**SITES)
    allowed=np.array([x for x in rng if int(x).bit_count()==N])
    pairs = [spin_dot(SITES,i,(i+1)%N) for i in range(N)]
    sources={"leg_exchange":sum(pairs),
             "plaquette_exchange":pairs[0]@pairs[2]+pairs[1]@pairs[3]}
    en,vec=eigh(h); psi=vec[:,0]
    assert abs(en[0])<1e-12 and en[1]>1-2*KAPPA-1e-12
    # A two-layer circuit on the lower leg gives a correlated vacuum of a
    # conjugate local Hamiltonian. Top-leg sources commute with the circuit.
    theta=.63
    layer=np.eye(2**N,dtype=complex)
    for i,j in [(0,1),(2,3),(1,2),(3,0)]:
        swap=2*spin_dot(N,i,j)+.5*np.eye(2**N)
        layer=(np.cos(theta/2)*np.eye(2**N)+1j*np.sin(theta/2)*swap)@layer
    wire=np.kron(np.eye(2**N),layer)
    twisted=wire@psi
    def reduced(v,sites):
        m=block_state(v,sites)
        return m@m.conj().T
    np.testing.assert_allclose(reduced(psi,list(range(N))),reduced(twisted,list(range(N))),atol=2e-14)
    inter_rung_mi=sum(entropy(reduced(twisted,[i,i+N])) for i in (0,1))-entropy(reduced(twisted,[0,N,1,N+1]))
    assert inter_rung_mi>1e-3
    restricted_h=h[np.ix_(allowed,allowed)]
    def vacuum(t,source):
        vals,state=eigh(restricted_h+t*source[np.ix_(allowed,allowed)],subset_by_index=[0,0])
        full=np.zeros_like(psi); full[allowed]=state[:,0]
        return full
    reports={}
    centers={}
    for label,src in sources.items():
        tangent = -vec[:,1:]@((vec[:,1:].T@(src@psi))/(en[1:]-en[0]))
        rows={}
        pert=vacuum(.031,src)
        overlap_ents={}
        for reg,sites in REGIONS.items():
            basis=schur_sectors(len(sites))
            m=block_state(psi,sites)
            dm=block_state(tangent,sites)
            rho=m@m.T
            rho1=dm@m.T+m@dm.T
            flat=np.eye(len(rho))/len(rho)
            np.testing.assert_allclose(rho,flat,atol=1e-13)
            q0,_,_,_=statistics(rho,basis)
            q1,dp,edge,flux=statistics(rho1,basis)
            s1=-np.trace(positive_log(q0)@q1)
            ng=block_state(pert,sites)
            rg=ng@ng.T
            qg,_,eg,_=statistics(rg,basis)
            np.testing.assert_allclose(entropy(rg),entropy(qg)+eg,atol=2e-12)
            dphys=np.trace(rg@(positive_log(rg)-positive_log(rho)))
            dinv=np.trace(qg@(positive_log(qg)-positive_log(q0)))
            np.testing.assert_allclose(dphys,dinv,atol=2e-12)
            _,_,e0,_=statistics(rho,basis)
            np.testing.assert_allclose(entropy(qg)-entropy(q0)+eg-e0,-dinv,atol=2e-12)
            overlap_ents[reg]=entropy(rg)
            finite=[]
            for step in [.0004,.0001]:
                pair=[]
                for sign in [-1,1]:
                    v=block_state(vacuum(sign*step,src),sites)
                    qb,_,eb,fb=statistics(v@v.T,basis)
                    pair.append(np.array([entropy(qb),eb,fb]))
                finite.append(((pair[1]-pair[0])/(2*step)).tolist())
            np.testing.assert_allclose(finite[-1],[s1,edge,flux],atol=1e-7)
            np.testing.assert_allclose(s1+edge,0.,atol=2e-13)
            rows[reg]=dict(sites=sites,sector_probability_slopes=dp.tolist(),invariant_modular_slope=s1,
                           log_dimension_slope=edge,flux_norm_slope=flux,
                           flux_comparator_defect=s1+np.log(3)/np.sqrt(2)*flux,
                           finite_differences=finite,finite_relative_entropy_full=dphys,
                           finite_relative_entropy_invariant=dinv)
            centers[reg]=placed(sum(np.log(2*j+1)*p for j,p,_ in basis),sites)
        cmi=overlap_ents["left"]+overlap_ents["right"]-overlap_ents["meet"]-overlap_ents["union"]
        reports[label]=dict(regions=rows,conditional_information_at_source_0p031=cmi)
    comm=1j*(centers["left"]@centers["right"]-centers["right"]@centers["left"])
    return dict(rungs=N,kappa=KAPPA,ground_energy=en[0],first_gap=en[1]-en[0],
                lower_leg_circuit_angle=theta,correlated_vacuum_neighbor_rung_mutual_information=inter_rung_mi,
                flux_density_calibrated_on_two_spins=np.log(3)/np.sqrt(2),
                overlap_log_dimension_commutator_norm=np.linalg.norm(comm,2),
                valuation_defect_operator_norm=np.linalg.norm(centers["left"]+centers["right"]-centers["meet"]-centers["union"],2),
                sources=reports)


if __name__=="__main__":
    with threadpool_limits(limits=1):
        data=run()
    (HERE/"results.json").write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    for name,measure in data["sources"].items():
        print(name,[(k,round(v["log_dimension_slope"],6),round(v["flux_comparator_defect"],6))
                    for k,v in measure["regions"].items()])
