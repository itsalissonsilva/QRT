"""Actual forward and backward clock ticks of the clipped affine Wilson law."""
import json
from pathlib import Path

import numpy as np
from scipy import sparse
from threadpoolctl import threadpool_limits

from response import ALPHA, BETA, EDGES, BMAX, PHASE, geometry, flat_density, entropy


HERE = Path(__file__).resolve().parent


def specimen(n):
    z = np.arange(n)-n//2
    sites = np.stack(np.meshgrid(z,z,z,indexing="ij"),axis=-1).reshape(-1,3)
    sites = sites[(sites[:,0]%2==sites[:,1]%2)&(sites[:,0]%2==sites[:,2]%2)]
    table = np.full((n,n,n),-1,int)
    table[tuple((sites+n//2).T)] = np.arange(len(sites))
    return sites, table


def hamiltonian(n,a,offset,sites,table,phase):
    # The sign along x imposes the reference sea's antiperiodic seam.
    rows, cols, vals = [],[],[]
    def add(i,j,matrices):
        for s in range(4):
            for v in range(4):
                val = matrices[:,s,v]
                if np.any(val):
                    rows.append(4*i+s)
                    cols.append(4*j+v)
                    vals.append(val)
    onsite = np.zeros(len(sites))
    ix = np.arange(len(sites))
    for d in EDGES:
        other = sites+n//2+d
        # Midpoint assignment at the periodic join follows its positive-x endpoint.
        mx = (sites[:,0]+d[0]/2+n/2)%n - n/2
        gain = 1 + np.sin(phase)*np.clip(BMAX*(mx*a+offset[0]),-.25,.25)
        onsite += gain/8
        sign = np.where((other[:,0]<0)|(other[:,0]>=n),-1,1)
        spin = (1j*np.einsum("j,jst->st",d,ALPHA)-.5*BETA)/(8*a)
        add(ix,table[tuple((other%n).T)],(gain*sign)[:,None,None]*spin)
    add(ix,ix,onsite[:,None,None]*(.5/a)*BETA)
    h = sparse.coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),
                          shape=(4*len(ix),)*2).tocsr()
    diff = h-h.conj().T
    assert diff.nnz==0 or np.max(abs(diff.data))<1e-13
    return h


def projector(n):
    q = 2*np.pi*np.arange(n)/n
    x,y,z = np.meshgrid(q+np.pi/n,q,q,indexing="ij",sparse=True)
    cx,cy,cz = np.cos(x),np.cos(y),np.cos(z)
    d = np.stack([-np.sin(x)*cy*cz,-cx*np.sin(y)*cz,-cx*cy*np.sin(z),.5*(1-cx*cy*cz)],axis=-1)
    h = np.einsum("...j,jst->...st",d,[*ALPHA,BETA])
    return .5*(np.eye(4)-h/np.linalg.norm(d,axis=-1)[...,None,None])


def reduce_vacuum(probes,sites,n,p):
    grid = np.zeros((n,n,n,4,probes.shape[1]),complex)
    idx = sites+n//2
    grid[tuple(idx.T)] = probes.reshape(len(sites),4,-1)*np.exp(-1j*np.pi*idx[:,0]/n)[:,None,None]
    fk = np.fft.fftn(grid,axes=(0,1,2),norm="ortho")
    return fk.reshape(-1,probes.shape[1]).conj().T@(p@fk).reshape(-1,probes.shape[1])


def run(n,a):
    p = projector(n)
    sites,table = specimen(n)
    # 0.48*(x_offset+a/2) and all axial increments are exact multiples
    # of 1/1000 in the 2001-level amplitude recording of this specimen.
    offset = np.array([.125,.274,.355])*a
    assert abs(1000*.48*offset[0]-round(1000*.48*offset[0]))<1e-10
    def mask(phase,i):
        geo = geometry(phase)
        x = sites*a+offset-np.array([geo["centers"][i],0,0])
        return np.linalg.norm(x,axis=1)<geo["radii"][i]
    D,Yc = mask(PHASE,1),mask(PHASE,2)
    ids = np.flatnonzero(np.repeat(Yc,4))
    cols_d = np.flatnonzero(np.repeat(D[Yc],4))
    seed = np.zeros((4*len(sites),len(ids)),complex)
    seed[ids,np.arange(len(ids))] = 1
    base = reduce_vacuum(seed,sites,n,p)
    def stats(cov):
        return np.array([entropy(cov[np.ix_(cols_d,cols_d)]),entropy(cov)])
    flat = stats(base)
    rows=[]
    for ticks in [384,768]:
        step = 2*np.pi/ticks
        eigs=[]
        for direction in [-1,1]:
            final_phase = PHASE+direction*step
            assert np.array_equal(mask(final_phase,1),D) and np.array_equal(mask(final_phase,2),Yc)
            # X,Y endpoint categories are time independent for this registration.
            assert np.array_equal(mask(final_phase,0),mask(PHASE,0))
            h = hamiltonian(n,a,offset,sites,table,PHASE+direction*step/2)
            back = seed.copy()
            term = seed.copy()
            for order in range(1,11):
                term = (1j*direction*step/order)*(h@term)
                back += term
            assert np.linalg.norm(back.conj().T@back-np.eye(len(ids)))<1e-11
            eigs.append(stats(reduce_vacuum(back,sites,n,p)))
        slopes = (eigs[1]-eigs[0])/(2*step)
        area = (geometry(PHASE+step)["area"]-geometry(PHASE-step)["area"])/(2*step)
        # Hold the 384-level normalization for the paired time-refinement
        # check and also report the value for each actual register dimension.
        eta = flat_density(a)
        actual_eta = eta*np.log(ticks*2001)/np.log(384*2001)
        rows.append(dict(clock_period=ticks,step=step,minus=eigs[0].tolist(),plus=eigs[1].tolist(),
                         central_matter_rate=slopes[0],outer_matter_rate=slopes[1],
                         J_entropy_rate=sum(slopes),half_L_entropy_rate=slopes[1],
                         residual=-eta*area,eta_area=eta*area,
                         balance=slopes[0]+eta*area,actual_log_dimension=np.log(ticks*2001),
                         balance_in_this_register=slopes[0]+actual_eta*area))
    return dict(period=n,spacing=a,material_offset=offset.tolist(),sites_D=int(D.sum()),
                sites_Ycomplement=int(Yc.sum()),flat_S_D_and_outer=flat.tolist(),ticks=rows)


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        results=run(24,.25)
    (HERE/"tick.json").write_text(json.dumps(results,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(results,flush=True)
