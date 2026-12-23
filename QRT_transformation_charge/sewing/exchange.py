"""Ordinary ground-state susceptibility of coherent contact and pair exchange."""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix, diags, bmat, csc_matrix
from scipy.sparse.linalg import spsolve, eigsh
from threadpoolctl import threadpool_limits

from ports import angular_modes, experiment


def attachments():
    core = ("0124","0134","0234","1245")
    patches = []
    for tip in ("0123","0125","1456"):
        slots = [f for cell in (*core,tip) for f in combinations(cell,3)]
        incidence = Counter(slots)
        patches.append([j for j,face in enumerate(slots) if incidence[face]==1])
    return patches


def ensemble(p):
    patches=attachments()
    ids={}
    words=[]
    for a,open_ports in enumerate(patches):
        mask=sum(1<<j for j in open_ports)
        for bits in range(1<<len(open_ports)):
            value=(2**20-1)^mask
            value+=sum(((bits>>k)&1)<<j for k,j in enumerate(open_ports))
            ids[a,value]=len(words)
            words.append((a,value))
    def matrix(entries):
        r,c,data=zip(*entries)
        return coo_matrix((data,(r,c)),shape=(len(words),len(words))).tocsc()
    exchange, moves=[],[]
    for i,(a,value) in enumerate(words):
        for j in patches[a]:
            occupied=(value>>j)&1
            exchange.append((i,i,1-p if occupied else p))
            exchange.append((i,ids[a,value^(1<<j)],-np.sqrt(p*(1-p))))
        k=ids.get((a+1,value))
        if k is not None:
            moves.extend([(i,i,1.),(k,k,1.),(i,k,-1.),(k,i,-1.)])
    labels=np.array([a for a,value in words])
    count=np.array([len(patches[a]) for a in labels])
    matter=np.array([value.bit_count() for a,value in words])
    state=np.sqrt(p**matter*(1-p)**(20-matter))
    state/=np.linalg.norm(state)
    phi=np.column_stack([state*(labels==a) for a in range(len(patches))])
    phi/=np.linalg.norm(phi,axis=0)
    return matrix(exchange),matrix(moves),state,phi,count,matter,labels,np.array([w for a,w in words])


def tangent(h,state,action):
    rhs=-action+(state@action)*state
    col=csc_matrix(state[:,None])
    return spsolve(bmat([[h,col],[col.T,csc_matrix((1,1))]],format="csc"),
                   np.append(rhs,0.))[:-1]


def run():
    pair=angular_modes(256)[0]
    p,b,eps=pair["p"],pair["b"],pair["modular_cost"]
    exchange,moves,state,phi,count,matter,labels,words=ensemble(p)
    assert np.linalg.norm(exchange@state)+np.linalg.norm(moves@state)<3e-14
    area_unit=9*np.sqrt(3)
    flat_eta=experiment(np.array([0,1]),1,p,b,np.array([0,1]),[1.],area_unit)["eta_measured"]
    assert abs(flat_eta-eps*(1-p)/area_unit)<1e-10
    flat_k=-np.log(state**2)
    _,word_index=np.unique(words,return_inverse=True)
    k_without_shape=-np.log(np.bincount(word_index,weights=state**2))[word_index]
    assert np.ptp(flat_k-eps*matter)<2e-13
    hp=phi.T@(moves@phi)
    ref=phi.T@state
    # Removing the diagonal of the pair exchange isolates the existing
    # coherent carrier-transfer energy on every exposed pair.
    transfer=(exchange-diags(exchange.diagonal()))/np.sqrt(p*(1-p))
    sources={"shape_1":diags((labels==1).astype(float)),"shape_2":diags((labels==2).astype(float)),
             "resolved_matter_boost":diags(b*matter),"matter_transfer_energy":transfer}
    result=[]
    for rate in (1.,4.,16.,64.,256.,1024.):
        h=rate*exchange+moves
        for name,source in sources.items():
            d=tangent(h,state,source@state)
            def deriv(x):
                return 2*(state*x)@d
            ds=-deriv(flat_k)
            da=area_unit*deriv(count)
            jext=-b*deriv(matter)
            high=d-phi@(phi.T@d)
            row=dict(rate=rate,source=name,area_slope=da,completion_slope=ds,outward_slope=jext,
                     charge_entropy_error=ds-eps/b*jext,
                     geometry_defect=ds-flat_eta*da,
                     relative_geometry_defect=(ds-flat_eta*da)/ds if abs(ds)>1e-12 else None,
                     completion_slope_without_shape_record=-deriv(k_without_shape),
                     high_tangent_norm=float(np.linalg.norm(high)))
            assert abs(row["charge_entropy_error"])<1e-10
            if name=="resolved_matter_boost":
                weights=state**2
                dw=2*state*d
                replicas=[]
                for n in (2,3):
                    direct=-n*np.dot(weights**(n-1),dw)/sum(weights**n)
                    angle=(n-1)*eps/b
                    def moment(tau):
                        exponential=np.exp(tau*b*(20-matter))
                        return -n*(exponential@dw)/(exponential@weights)
                    replicas.append(dict(n=n,swap=direct,outward=moment(angle),
                                         half_angle=moment(angle/2)))
                    assert abs(direct-moment(angle))<1.e-10
                row["transverse_replicas"]=replicas
            result.append(row)
    # Independent diagonalization of the three-state, equilibrated-port limit.
    limit=[]
    for name,source in sources.items():
        xs=phi.T@(source@phi)
        d=tangent(csc_matrix(hp),ref,xs@ref)
        delta_count=2*(ref*np.array([6,8,10]))@d
        limit.append(dict(source=name,area_slope=area_unit*delta_count,
                          completion_slope=eps*(1-p)*delta_count))
    # Direct finite difference at finite positive exchange rate.
    rate=4.
    h=rate*exchange+moves
    step=1.e-5
    st=[]
    for sign in (-1,1):
        _,v=eigsh(h+sign*step*diags(b*matter),k=1,which="SA",v0=state,tol=1e-13)
        w=v[:,0]**2
        st.append([np.dot(w,np.log(w)),area_unit*(w@count)])
    fd=(np.array(st[1])-st[0])/(2*step)
    check=next(r for r in result if r["source"]=="resolved_matter_boost" and r["rate"]==rate)
    assert np.allclose(fd,[check["completion_slope"],check["area_slope"]],atol=1e-7)
    # Independent mixed derivative of the ordinary vacuum energy, keeping the
    # same absolute pulse phase on open and capped incidences.
    def mixed_energy(step_e):
        result=0.
        for se in (-1,1):
            for ue in (-1,1):
                potential=b*step_e*(se*matter+ue*(20-matter))
                lowest=eigsh(h+diags(potential),k=1,which="SA",v0=state,
                             return_eigenvectors=False,tol=1e-13)[0]
                result+=se*ue*lowest/(4*step_e**2)
        return result
    mixed=(4*mixed_energy(.001)-mixed_energy(.002))/3
    assert abs(mixed-check["outward_slope"])<6e-8
    return dict(dimension=len(state),flat_eta=flat_eta,vacuum_residual=float(np.linalg.norm((exchange+moves)@state)),
                projected_gap=float(np.linalg.eigvalsh(hp)[1]),runs=result,limit=limit,
                direct_check_at_rate_four=list(fd),ordinary_mixed_energy_derivative_at_four=mixed)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    with threadpool_limits(limits=1):
        result=json.dumps(run(),indent=2,allow_nan=False)
    if parser.parse_args().write:
        Path(__file__).with_suffix(".json").write_text(result+"\n",encoding="utf-8")
    print(result)
