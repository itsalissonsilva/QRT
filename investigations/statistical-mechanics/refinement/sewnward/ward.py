"""Spatial and temporal sewing in a non-Abelian frame ring and a three-ball."""
import argparse
from itertools import combinations, permutations, product
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh, expm
from scipy.sparse import coo_matrix, diags, eye
from scipy.sparse.linalg import expm_multiply
from threadpoolctl import threadpool_limits


GROUP = tuple(permutations(range(3)))
MULT = np.array([[GROUP.index(tuple(a[b[i]] for i in range(3))) for b in GROUP] for a in GROUP])
SWAPS = [i for i,p in enumerate(GROUP) if sum(j==x for j,x in enumerate(p))==1]
CHAR = np.array([[1., -1. if g in SWAPS else 1., sum(j==x for j,x in enumerate(p))-1.]
                 for g,p in enumerate(GROUP)])
DIMS = np.array([1.,1.,2.])


def word_basis(m):
    words=np.array(list(product(range(6), repeat=m)))
    hol=np.zeros(len(words),dtype=int)
    for column in words.T:
        hol=MULT[hol,column]
    encoding=CHAR[hol]/np.sqrt(len(words))
    return words,hol,encoding


def physical_hamiltonian(rates,bias):
    words,hol,encoding=word_basis(len(rates))
    count=len(words)
    shape=(6,)*len(rates)
    h=sum(rates)*eye(count,format="csr")-bias*diags(CHAR[hol,2])
    for site,rate in enumerate(rates):
        for tau in SWAPS:
            new=words.copy()
            new[:,site]=MULT[tau,words[:,site]]
            rows=np.ravel_multi_index(new.T,shape)
            h-=coo_matrix((np.full(count,rate/3),(rows,np.arange(count))),shape=(count,count))
    return h.tocsr(),encoding


def schmidt_probabilities(vector,nlinks,kept):
    other=[s for s in range(nlinks) if s not in kept]
    crossing=vector.reshape((6,)*nlinks).transpose(kept+other).reshape(6**len(kept),-1)
    singular=np.linalg.svd(crossing,compute_uv=False)
    return (singular**2)[singular>1e-11]


def entropy(probs):
    return float(-probs@np.log(probs))


def h_sector(rate,bias):
    fusion=np.array([[0,0,1],[0,0,1],[1,1,1]])
    return rate*np.diag([0,2,1])-bias*fusion


def ring_state(bias):
    energies,states=eigh(h_sector(1.,bias))
    amplitudes=states[:,0]
    p=amplitudes**2
    levels=[float(prob/d**2) for prob,d in zip(p,DIMS) for _ in range(int(d**2))]
    edge=float(2*p@np.log(DIMS))
    return dict(energy=float(energies[0]), p=p.tolist(), spectrum=sorted(levels,reverse=True),
                cut_entropy=entropy(np.array(levels)), center_entropy=entropy(p),
                completion_optimum=-edge, edge_entropy=edge,
                mean_character=float(amplitudes@np.array([[0,0,1],[0,0,1],[1,1,1]])@amplitudes))


def vacuum_replica(bias):
    state=ring_state(bias)
    _,vec=eigh(h_sector(1.,bias))
    amp=vec[:,0]
    p=amp**2
    rows=[]
    for m,kept in ((2,[0]),(3,[0]),(3,[0,1]),(4,[0,1]),(4,[0,2]),(5,[0,1])):
        _,_,encoding=word_basis(m)
        nbound=sum((i in kept)!=((i+1)%m in kept) for i in range(m))
        measured=schmidt_probabilities(encoding@amp,m,kept)
        predicted=np.sort(np.repeat(p/DIMS**nbound,(DIMS**nbound).astype(int)))[::-1]
        err=float(max(abs(measured-predicted)))
        if err>2e-12:
            raise ValueError((m,kept,err))
        measured_joint=encoding.T@encoding
        full_purity=float(np.trace((measured_joint@np.diag(p))@(measured_joint@np.diag(p))))
        replica=[]
        for n in (1.0002,1.3,2.,3.):
            marginal=float(sum(measured**n))
            replica.append(dict(n=n,regional_trace=marginal,
                                vacuum_quotient=1/marginal,optimal_quotient=float(sum(p**n))/marginal))
        rows.append(dict(links=m,kept=kept,cut_endpoints=nbound,spectrum_error=err,
                         entropy=entropy(measured),direct_optimal_joint_purity=full_purity,replicas=replica))
    return state,rows


def transfer():
    bias=.37
    h=h_sector(1.,bias)
    common=eigh(h)[1][:,-1]+.23*eigh(h)[1][:,0]
    source=np.array([.31,-.52,.77])
    generator_error=temporal_error=0.
    results=[]
    for rates in ([1.],[.81,.19],[.08,.34,.58]):
        material,emb=physical_hamiltonian(rates,bias)
        generator_error=max(generator_error,float(np.max(abs(material@emb-emb@h))))
        for time_split in ((.16,.64),(.57,.23)):
            a,b=time_split
            fine=expm_multiply(-b*material,expm_multiply(-a*material,emb@common))
            direct=expm(-.8*h)@common
            temporal_error=max(temporal_error,float(np.max(abs(fine-emb@direct))))
            results.append(dict(space_rates=rates,times=time_split,transition=float((emb@source)@fine)))
    if max(generator_error,temporal_error)>1e-12:
        raise ValueError((generator_error,temporal_error))
    v=np.diag([0.,2.,1.])  # electric record explicitly read at the movable intermediate time
    def marked(a):
        return float(source@expm(-(.8-a)*h)@v@expm(-a*h)@common)
    spectrum=eigh(h,eigvals_only=True)
    law=np.exp(-.8*spectrum)
    law/=law.sum()
    variance=float(law@(spectrum-law@spectrum)**2)
    return dict(generator_error=generator_error,temporal_error=temporal_error,
                time_hessian_eigenvalues=[0.,2*variance],
                records=results,marked_at_016=marked(.16),marked_at_057=marked(.57))


def response():
    bias=.37
    step=.0001
    plus,minus=ring_state(bias+step),ring_state(bias-step)
    ref=ring_state(bias)
    slopes={k:(plus[k]-minus[k])/(2*step) for k in ("energy","cut_entropy","center_entropy",
                                            "completion_optimum","edge_entropy","mean_character")}
    dp=(np.array(plus["p"])-minus["p"])/(2*step)
    modular=float(dp@(-np.log(np.array(ref["p"])/(DIMS**2))))
    # Replica-order derivatives use actual finite-state spectra on a four-link interval.
    def direct(n,s,pure):
        _,vec=eigh(h_sector(1.,s))
        _,_,encoding=word_basis(4)
        eigs=schmidt_probabilities(encoding@vec[:,0],4,[0,1])
        num=1. if pure else sum((vec[:,0]**2)**n)
        return np.log(num/sum(eigs**n))
    def slope(pure):
        order=.0003
        return float(-(direct(1+order,bias+step,pure)-direct(1-order,bias+step,pure)
                      -direct(1+order,bias-step,pure)+direct(1-order,bias-step,pure))/(4*order*step))
    pure,opt=slope(True),slope(False)
    if abs(modular+pure)>3e-6 or abs(opt-slopes["completion_optimum"])>3e-6:
        raise ValueError((pure,opt))
    return dict(modular=modular,finite_difference=slopes,
                actual_conditional_from_replica=pure,optimized_conditional_from_replica=opt)


def gauge_ball(refine):
    # Two tetrahedra joined on (0,1,2). Apexes 3,4. The new face vertex is 5.
    red=set(combinations(range(4),2))
    blue={(0,4),(1,4),(2,4)}
    if refine:
        red|={(0,5),(1,5),(2,5),(3,5)}
        blue|={(4,5)}
    edges=sorted(red)+sorted(blue)
    vertices=6 if refine else 5
    matrix=np.zeros((2**len(red),2**len(blue)))
    coarse=np.zeros((2**6,2**3,2 if refine else 1))
    for values in product(range(2),repeat=vertices-1):
        s=(0,)+values  # fix one public frame
        labels=[s[a]^s[b] for a,b in edges]
        def number(bits):
            return sum(v<<k for k,v in enumerate(bits))
        i,j=number(labels[:len(red)]),number(labels[len(red):])
        coeff=2**(-(vertices-1)/2)
        matrix[i,j]+=coeff
        # Inverse of the flat-link insertion recovers original frames plus one relative bit.
        original=[s[a]^s[b] for a,b in sorted(combinations(range(4),2))]
        exterior=[s[a]^s[4] for a in (0,1,2)]
        extra=(s[0]^s[5]) if refine else 0
        coarse[number(original),number(exterior),extra]+=coeff
    eigen=np.linalg.svd(matrix,compute_uv=False)**2
    eigen=eigen[eigen>1e-14]
    p_coarse=np.linalg.eigvalsh(np.einsum("abe,cbe->ac",coarse,coarse))
    p_coarse=p_coarse[p_coarse>1e-14]
    red_vertices={v for edge in red for v in edge}
    blue_vertices={v for edge in blue for v in edge}
    return dict(vertices=vertices,edges=len(edges),boundary_vertices=len(red_vertices&blue_vertices),
               entropy=entropy(eigen),regional_purity=float(eigen@eigen),
               pulled_back_entropy=entropy(p_coarse),pulled_back_purity=float(p_coarse@p_coarse))


def spacetime_simplex():
    # Stellar subdivision of a four-simplex inserts vertex 5 and 5 relative links.
    vertices=list(range(5))
    outer=list(combinations(vertices,2))
    interior=np.array(list(product((0,1),repeat=5)),dtype=int)
    max_error=0.
    compatible=0
    counts=set()
    for assignment in product((0,1),repeat=len(outer)):
        boundary=dict(zip(outer,assignment))
        direct=int(all(boundary[i,j]^boundary[j,k]^boundary[i,k]==0
                       for i,j,k in combinations(vertices,3)))
        internal_ok=np.ones(len(interior),dtype=bool)
        for i,j in outer:
            internal_ok &= (interior[:,i]^interior[:,j])==boundary[i,j]
        multiplicity=int(internal_ok.sum())
        compatible+=direct
        counts.add(multiplicity)
        max_error=max(max_error,abs(.5*multiplicity-direct))
    if max_error or compatible!=16:
        raise ValueError("Normalized spacetime subdivision failed.")
    return dict(boundary_assignments=2**len(outer),compatible_boundaries=compatible,
                raw_refinement_lifts=sorted(counts),normalized_max_error=max_error)


def run():
    state,records=vacuum_replica(.37)
    coarse,fine=gauge_ball(False),gauge_ball(True)
    if abs(fine["entropy"]-coarse["entropy"]-np.log(2))>1e-12:
        raise ValueError((coarse,fine))
    return dict(transfer=transfer(),ring_ground=state,cut_measurements=records,source_response=response(),
                tetrahedral_bipyramid=dict(coarse=coarse,refined=fine),spacetime_simplex=spacetime_simplex())


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    with threadpool_limits(limits=1):
        result=run()
    encoded=json.dumps(result,indent=2,allow_nan=False)
    if args.write:
        Path(__file__).with_name("ward.json").write_text(encoded+"\n",encoding="utf-8")
    print(encoded)
