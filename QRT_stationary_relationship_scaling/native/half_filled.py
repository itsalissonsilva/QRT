"""Fully interacting half-filled four-station Wilson star on three native BCC axes."""
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import json
import sys

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh, LinearOperator
from threadpoolctl import threadpool_limits

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parents[1]/"QRT_common_state_sector"/"code"))
from controller import PORTS, one_edge
from ground import entropy

OCCUPIED=8
ORB=16
G=.25
I=4.
DETS=np.array(list(combinations(range(ORB),OCCUPIED)),dtype=int)
MASKS=np.sum(1<<DETS,axis=1)
LOOKUP=np.full(1<<ORB,-1,dtype=int)
LOOKUP[MASKS]=np.arange(len(DETS))
POPCOUNT=np.array([i.bit_count() for i in range(1<<ORB)])


def lift(h):
    rows,cols,data=[],[],[]
    for i,j in zip(*np.nonzero(h)):
        src=np.flatnonzero(MASKS & (1<<j))
        removed=MASKS[src]^(1<<j)
        free=(removed&(1<<i))==0
        src,removed=src[free],removed[free]
        dst=LOOKUP[removed|(1<<i)]
        sign=(POPCOUNT[MASKS[src]&((1<<j)-1)]+POPCOUNT[removed&((1<<i)-1)])%2
        rows.extend(dst)
        cols.extend(src)
        data.extend(h[i,j]*(1-2*sign))
    op=sparse.coo_matrix((data,(rows,cols)),shape=(len(DETS),len(DETS))).tocsr()
    op.eliminate_zeros()
    return op


def star():
    edges=[]
    for j in range(3):
        ids=np.r_[0:4,4*(1+j):4*(2+j)]
        h=np.zeros((ORB,ORB),complex)
        h[np.ix_(ids,ids)]=one_edge(PORTS[j])
        edges.append(h)
    return edges


def rotors(cut):
    labels=np.array([np.bincount(s,minlength=3) for k in range(cut+1)
                     for s in combinations_with_replacement(range(3),k)])
    lookup={tuple(v):i for i,v in enumerate(labels)}
    transitions=[]
    for e in range(3):
        rows,cols,weights=[],[],[]
        for i,n in enumerate(labels):
            if sum(n)==cut:
                continue
            new=n.copy()
            new[e]+=1
            rows.append(lookup[tuple(new)])
            cols.append(i)
            weights.append(1/np.sqrt(2.) if n[e]==0 else .5)
        op=sparse.coo_matrix((weights,(rows,cols)),shape=(len(labels),len(labels))).tocsr()
        transitions.append(op+op.T)
    return labels,transitions


def index_maps(sites):
    selected=[j for j in range(ORB) if j//4 in sites]
    other=[j for j in range(ORB) if j//4 not in sites]
    def compress(orbitals):
        a=np.zeros(len(DETS),int)
        for i,o in enumerate(orbitals):
            a+=((MASKS>>o)&1)<<i
        return a
    a,b=compress(selected),compress(other)
    swaps=np.zeros(len(DETS),int)
    for i in selected:
        occ=(MASKS&(1<<i))>0
        smaller=sum(1<<j for j in other if j<i)
        swaps+=POPCOUNT[MASKS&smaller]*occ
    sign=1-2*(swaps%2)
    maps=[]
    for q in range(len(selected)+1):
        ids=np.flatnonzero(POPCOUNT[a]==q)
        if len(ids):
            ar=np.unique(a[ids],return_inverse=True)[1]
            br=np.unique(b[ids],return_inverse=True)[1]
            maps.append((ids,ar,br,sign[ids]))
    return maps


def observe(psi,labels,sites,binary=False):
    # All observed sites are leaves. Every outside rotor partner is traced.
    axes=[s-1 for s in sites]
    record=labels[:,axes]>0 if binary else labels[:,axes]
    keys,key=np.unique(record,axis=0,return_inverse=True)
    mat_entropy=0.
    joint_entropy=0.
    p=np.zeros(len(keys))
    for ids,ar,br,sign in index_maps(sites):
        matrices=np.zeros((len(keys),max(ar)+1,max(ar)+1),complex)
        for j,vec in enumerate(psi):
            bipartite=np.zeros((max(ar)+1,max(br)+1),complex)
            bipartite[ar,br]=vec[ids]*sign
            matrices[key[j]]+=bipartite@bipartite.conj().T
        p+=np.trace(matrices,axis1=1,axis2=2).real
        joint_entropy+=entropy(np.linalg.eigvalsh(matrices))
        mat_entropy+=entropy(np.linalg.eigvalsh(matrices.sum(axis=0)))
    assert abs(p.sum()-1)<1e-11
    signs=0. if binary else np.log(2)*np.dot(p,np.count_nonzero(keys,axis=1))
    return np.array([joint_entropy+signs,mat_entropy,entropy(p)+signs])


def calculate(amp,cut,edges,ops,free,starter,warm):
    n,shifts=rotors(cut)
    kin=np.sum(n*n,axis=1)/(2*I)
    dim=len(n)*len(DETS)
    def apply(v):
        f=v.reshape(len(n),len(DETS))
        out=(free@f.T).T+kin[:,None]*f
        for shift,local in zip(shifts,ops):
            if amp:
                out+=G*amp*(local@(shift@f).T).T
        return out.ravel()
    y=np.zeros((len(n),len(DETS)),complex)
    if warm is None:
        y[0]=starter
    else:
        y[:len(warm)]=warm
    if amp:
        op=LinearOperator((dim,dim),matvec=apply,dtype=complex)
        # At the weak amplitudes below, a min-max bound protects this ground
        # sector against every other state, including odd rotor parities.
        val,vec=eigsh(op,k=1,which="SA",v0=y.ravel(),tol=2e-10,ncv=8,maxiter=120)
        psi=vec[:,0].reshape(y.shape)
        energy=float(val[0])
    else:
        psi=y
        energy=np.vdot(psi.ravel(),apply(psi.ravel())).real
    res=np.linalg.norm(apply(psi.ravel())-energy*psi.ravel())
    assert res<3e-9
    measurements={sites:observe(psi,n,sites) for sites in
                  ((1,),(2,),(3,),(1,2),(1,3),(2,3))}
    pairs=[]
    for a,b in combinations((1,2,3),2):
        full,matter,ctr=measurements[(a,)]+measurements[(b,)]-measurements[(a,b)]
        assert full+1e-10>=max(matter,ctr) and ctr>-2e-12
        pairs.append(dict(stations=[a,b],full_MI=full,matter_MI=matter,
                          controller_MI=ctr,excess=(full-matter)/2))
    shell=n.sum(axis=1)==cut
    weights=np.sum(abs(psi)**2,axis=1)
    gains=[]
    omitted=0.
    for e,shift in enumerate(shifts):
        c=shift@psi
        ws=np.where(n[shell,e]==0,.5,.25)
        c2=np.vdot(c,c).real+np.dot(weights[shell],ws)
        omitted+=abs(G*amp)*np.linalg.norm(ops[e]@(psi[shell]*np.sqrt(ws[:,None])).T)
        gain=np.sqrt(1+2*G*amp*np.vdot(psi,c).real+(G*amp)**2*c2)
        gains.append(float(gain))
    free_e=np.linalg.eigvalsh(sum(edges))
    free_ground=float(sum(free_e[:8]))
    free_gap=min(1/(2*I), free_e[8]-free_e[7])
    edge_norm=sum(np.abs(np.linalg.eigvalsh(h)).sum()/2 for h in edges)
    gap_to_exc=free_ground+free_gap-abs(G*amp)*edge_norm-energy
    assert gap_to_exc>0 and energy<free_ground+1e-13
    # The outside component is orthogonal to the finite-basis Ritz residual.
    total_res=np.hypot(omitted,res)
    tdist=total_res/gap_to_exc
    binary_mi=observe(psi,n,(1,),True)+observe(psi,n,(2,),True)-observe(psi,n,(1,2),True)
    coarse_excess=(binary_mi[0]-binary_mi[1])/2
    # Three complete and three matter entropies of one or two leaves.
    dims=np.array([32,32,32**2,16,16,16**2])
    binary_error=tdist*np.log(dims-1).sum()/2+3*entropy(np.array([tdist,1-tdist]))
    return dict(cutoff=cut,amplitude=amp,dimension=dim,energy=energy,
                gap_to_first_excited_lower_bound=gap_to_exc,residual=res,pairs=pairs,
                outside_residual_upper_bound=omitted,
                excited_component_norm_bound=tdist,
                binary_flag_ritz_excess=coarse_excess,
                binary_entropy_continuity_error=binary_error,
                untruncated_excess_lower_bound=max(0.,coarse_excess-binary_error),
                gains=gains,last_shell_probability=float(weights[shell].sum())),psi


def main():
    edges=star()
    e,vec=np.linalg.eigh(sum(edges))
    occ=vec[:,:OCCUPIED]
    initial=np.linalg.det(occ[DETS])
    assert abs(np.linalg.norm(initial)-1)<2e-14
    ops=[lift(h) for h in edges]
    flat=sum(ops)
    assert np.linalg.norm(flat@initial-sum(e[:8])*initial)<2e-13
    cov=occ@occ.conj().T
    def gaussian(sites):
        index=[j for j in range(ORB) if j//4 in sites]
        val=np.linalg.eigvalsh(cov[np.ix_(index,index)])
        return entropy(val)+entropy(1-val)
    free_mi=gaussian([1])+gaussian([2])-gaussian([1,2])
    out=dict(sites=np.vstack((np.zeros(3,int),PORTS[:3])).tolist(),
             mass=0,inertia=I,coupling=G,fermions=8,orbitals=16,free_matter_MI=free_mi,
             free_one_particle_energies=e.tolist(),runs=[])
    with threadpool_limits(limits=1):
        for amp,cuts in ((0.,[1]),(.1,[1,2,3]),(.05,[1,2,3,4,5])):
            warm=None
            for cut in cuts:
                result,warm=calculate(amp,cut,edges,ops,flat,initial,warm)
                if amp==0:
                    assert abs(result["pairs"][0]["matter_MI"]-free_mi)<2e-12
                out["runs"].append(result)
                (ROOT/"half_filled.json").write_text(json.dumps(out,indent=2,allow_nan=False)+"\n",encoding="utf-8")
                print(amp,cut,result["energy"],result["pairs"][0],result["residual"],flush=True)
                if amp==.05 and result["untruncated_excess_lower_bound"]>0.:
                    break

if __name__=="__main__":
    main()
