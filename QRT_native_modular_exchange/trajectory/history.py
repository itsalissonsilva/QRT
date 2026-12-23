"""Measure adjacent native ticks after evolving the sea from the original flat slice."""
import json
from pathlib import Path

import numpy as np
from scipy import sparse
from threadpoolctl import threadpool_limits

from response import ALPHA, BETA, BMAX, PHASE, geometry, entropy, flat_density
from tick import specimen


HERE = Path(__file__).resolve().parent
POS = np.array([[1,y,z] for y in [-1,1] for z in [-1,1]])
SPIN = (1j*np.einsum("ai,ist->ast",POS,ALPHA)-.5*BETA)/8


def fiber(n,a,ky,kz,planes,ticks,offset,instantaneous=False):
    k = 2*np.pi*(np.arange(n)+.5)/n
    hop = np.einsum("a,ast->st",np.exp(1j*(POS[:,1]*ky+POS[:,2]*kz)),SPIN)
    forward = np.exp(1j*k[:,None,None])*hop
    h = (.5*BETA+forward+forward.conj().transpose(0,2,1))/a
    ev,vec = np.linalg.eigh(h)
    assert np.all(ev[:,1]<0) and np.all(ev[:,2]>0)
    p = vec[:,:,:2]@vec[:,:,:2].conj().transpose(0,2,1)
    ix = np.arange(n)
    def matrix(weight):
        signed = weight.copy()
        signed[-1] *= -1
        shift = sparse.coo_matrix((signed,(ix,(ix+1)%n)),shape=(n,n))
        off = sparse.kron(shift,hop/a,format="csr")
        onsite = sparse.kron(sparse.diags((weight+np.roll(weight,1))/(4*a)),BETA,format="csr")
        return (onsite+off+off.conj().T).tocsr()
    h0 = matrix(np.ones(n))
    midx = (ix-n//2+.5)*a+offset
    v = matrix(np.clip(BMAX*midx,-.25,.25))
    indices = (4*(planes+n//2)[:,None]+np.arange(4)).ravel()
    probe = np.eye(4*n,dtype=complex)[:,indices]
    dt = 2*np.pi/ticks
    count = ticks//6
    assert np.isclose(dt*count,PHASE)
    def backstep(columns,which):
        matrix = 1j*dt*(h0+np.sin((which+.5)*dt)*v)
        total=columns.copy()
        term=columns
        for j in range(1,8):
            term=(matrix@term)/j
            total+=term
        return total
    if instantaneous:
        end_h = h0+np.sin(PHASE)*v
        back = np.column_stack((probe,end_h@probe))
        steps_back=count
    else:
        back = np.column_stack((probe,backstep(probe,count-1),
                                backstep(backstep(probe,count),count-1)))
        steps_back=count-1
    for idx in reversed(range(steps_back)):
        back = backstep(back,idx)
    if instantaneous:
        f = np.fft.fft(back.reshape(n,4,-1)*np.exp(-1j*np.pi*np.arange(n)/n)[:,None,None],
                       axis=0,norm="ortho")
        pq = f.reshape(4*n,-1).conj().T@(p@f).reshape(4*n,-1)
        m = len(indices)
        hc = pq[m:,:m]
        return np.array([pq[:m,:m],-1j*(hc-hc.conj().T)]),0.
    outputs=[]
    norm_error=0.
    for columns in np.hsplit(back,3):
        norm_error=max(norm_error,np.max(abs(columns.conj().T@columns-np.eye(len(indices)))))
        block=columns.reshape(n,4,-1)*np.exp(-1j*np.pi*np.arange(n)/n)[:,None,None]
        f=np.fft.fft(block,axis=0,norm="ortho")
        outputs.append(f.reshape(4*n,-1).conj().T@(p@f).reshape(4*n,-1))
    assert norm_error<1e-8
    return np.array(outputs),norm_error


def run(n,a,ticks,instantaneous=False):
    sites,_ = specimen(n)
    offset = a*np.array([.125,.274,.355])
    def mask(phase,i):
        g = geometry(phase)
        return np.linalg.norm(sites*a+offset-[g["centers"][i],0,0],axis=1)<g["radii"][i]
    step=2*np.pi/ticks
    for i in range(3):
        found=mask(PHASE,i)
        assert all(np.array_equal(found,mask(PHASE+k*step,i)) for k in [-1,1])
    outer=mask(PHASE,2)
    d = np.flatnonzero(np.repeat(mask(PHASE,1)[outer],4))
    selected=sites[outer]
    planes,ip=np.unique(selected[:,0],return_inverse=True)
    ix = (4*ip[:,None]+np.arange(4)).ravel()
    entries=np.ix_(ix,ix)
    result=np.zeros((2 if instantaneous else 3,len(ix),len(ix)),complex)
    grid=2*np.pi*np.fft.fftfreq(n//2,2)
    gram=0.
    for ky in grid:
        for kz in grid:
            blocks,err=fiber(n,a,ky,kz,planes,ticks,offset[0],instantaneous)
            gram=max(gram,err)
            phase=np.repeat(np.exp(1j*(selected[:,1]*ky+selected[:,2]*kz)),4)
            phi=phase[:,None]*phase.conj()/len(grid)**2
            for state,c in enumerate(blocks):
                result[state]+=c[entries]*phi
    if instantaneous:
        obs=[]
        for ids in [d,np.arange(len(ix))]:
            e,u=np.linalg.eigh(result[0][np.ix_(ids,ids)])
            k=np.log1p(-e)-np.log(e)
            dc=result[1][np.ix_(ids,ids)]
            obs.append(dict(rate=np.dot(k,np.einsum("ij,ij->j",u.conj(),dc@u).real),
                            derivative_norm=np.linalg.norm(dc)))
        return dict(period=n,spacing=a,clock_period=ticks,central_tick=ticks//6,
                    covered_fibers=len(grid)**2,central_and_outer_complement=obs)
    raw=np.array([[entropy(c[np.ix_(d,d)]),entropy(c)] for c in result])
    rates=(raw[2]-raw[0])/(2*step)
    center=result[1][np.ix_(d,d)]
    e,u=np.linalg.eigh(center)
    k=np.log1p(-e)-np.log(e)
    change=(result[2]-result[0])[np.ix_(d,d)]/(2*step)
    fixed_k=np.dot(k,np.einsum("ij,ij->j",u.conj(),change@u).real)
    eta=flat_density(a)
    area_dot=(geometry(PHASE+step)["area"]-geometry(PHASE-step)["area"])/(2*step)
    return dict(period=n,spacing=a,clock_period=ticks,central_tick=ticks//6,
                transverse_fibers=len(grid)**2,step=step,maximum_norm_error=gram,
                three_matter_entropies=raw.tolist(),central_matter_slope=rates[0],
                central_reference_modular_slope=fixed_k,exterior_matter_slope=rates[1],
                J_centered_entropy_slope=rates.sum(),half_L_centered_entropy_slope=rates[1],
                geometric_residual=-eta*area_dot,balance=rates[0]+eta*area_dot,
                balance_in_this_register=rates[0]+eta*area_dot*np.log(ticks*2001)/np.log(384*2001))


if __name__=="__main__":
    rows=[]
    with threadpool_limits(limits=1):
        for n,ticks in ((24,384),(24,768),(32,384)):
            row=run(n,.25,ticks)
            print(row,flush=True)
            rows.append(row)
            (HERE/"history.json").write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n",encoding="utf-8")
        currents=run(24,.25,384,instantaneous=True)
        (HERE/"current.json").write_text(json.dumps(currents,indent=2,allow_nan=False)+"\n",encoding="utf-8")
