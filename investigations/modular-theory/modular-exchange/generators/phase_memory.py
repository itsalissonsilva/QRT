"""Native local phase preparation with identical first-order rods at curved readout."""
import json
from itertools import product
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.special import xlogy
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]/"../emergent-geometry/common-state-sector"/"code"))
from controller import one_edge
from evolved_sea import compress, position_form, stationary_symbol


SLOPE = .12
RADIUS = .48
GAP = .20
END = np.pi/2
DURATION = np.pi/8
DIRS = np.array([[1,y,z] for y,z in product((-1,1),repeat=2)])


def setup(a, source):
    # Sphere radii are specified in proper units of the affine continuum rods.
    n=int(np.ceil((RADIUS+2*GAP)*1.25/a))
    sites=np.array([p for p in product(range(-n,n+1),repeat=3) if p[0]%2==p[1]%2==p[2]%2])
    dist=2*np.arcsinh(SLOPE*a*np.linalg.norm(sites,axis=1)/(2*np.sqrt(1+SLOPE*a*sites[:,0])))/SLOPE
    # Verify the ambiguous stations against the actual four-forward-port chart.
    from affine_modular_ball import rod_distance
    for radius in (RADIUS,RADIUS-1.5*GAP,RADIUS-.5*GAP,RADIUS+.5*GAP,RADIUS+1.5*GAP):
        shell=radius*SLOPE*a/np.exp(-SLOPE*(radius+.1))
        sel=abs(dist-radius)<shell
        assert all((rod_distance(p*a,a,SLOPE) < radius)==(d < radius) for p,d in zip(sites[sel],dist[sel]))
    chosen=dist<RADIUS+1.5*GAP
    dist, sites=dist[chosen], sites[chosen]
    masks={"D":dist<RADIUS,"X":(dist>RADIUS-1.5*GAP)&(dist<RADIUS-.5*GAP),
           "Y":dist>RADIUS+.5*GAP}
    edge=np.array(source)
    edgegain=SLOPE*a*edge[:,0].mean()
    assert not any(np.any(np.all(sites[masks["Y"]]==s,axis=1)) for s in edge)
    return sites,masks,edge,edgegain


def entropy_and_modular(cov,derivative):
    eigen,vec=eigh((cov+cov.conj().T)/2,check_finite=False)
    assert eigen.min()>1e-11 and eigen.max()<1-1e-11
    K=(vec*(np.log1p(-eigen)-np.log(eigen)))@vec.conj().T
    return dict(entropy=float(np.sum(-xlogy(eigen,eigen)-xlogy(1-eigen,1-eigen))),
                derivative=float(np.trace(K@derivative).real),
                least_occupation=float(eigen[0]),greatest_occupation=float(eigen[-1]))


def mask_indices(sites):
    return (4*sites[:,None]+np.arange(4)).ravel()


def fibre_response(nx,nt,a,ticks,source,duration=DURATION):
    sites,masks,edge,edgegain=setup(a,source)
    plane,pid=np.unique(sites[:,0],return_inverse=True)
    pp=mask_indices(pid)
    ti=mask_indices(plane+nx//2)
    ei=mask_indices(edge[:,0]+nx//2)
    probe=np.eye(4*nx,dtype=complex)[:,ti]
    selector=np.ix_(pp,pp)
    N=4*len(sites)
    cend=np.zeros((N,N),complex)
    cinit=np.zeros_like(cend)
    gauss=np.array([.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)])
    ret=np.zeros((ticks,2,N,8),complex)
    mixed=np.zeros_like(ret)
    dt=duration/ticks
    mid=END-duration+(np.arange(ticks)+.5)*dt
    ramp=np.clip(SLOPE*(np.arange(nx)-nx//2+.5)*a,-.25,.25)
    transverse=2*np.pi*np.fft.fftfreq(nt//2,2)
    for ky,kz in product(transverse,repeat=2):
        phase=np.repeat(np.exp(1j*sites[:,1:]@[ky,kz]),4)
        edge_phase=np.repeat(np.exp(1j*edge[:,1:]@[ky,kz]),4)
        site_factor=phase[:,None]*phase.conj()/len(transverse)**2
        mixed_factor=phase[:,None]*edge_phase.conj()/len(transverse)**2
        hop,projector=stationary_symbol(nx,ky,kz,a)
        flat=compress(projector,np.eye(4*nx))
        cinit+=flat[np.ix_(ti,ti)][selector]*site_factor
        h0=position_form(np.ones(nx),hop,a).toarray()
        v=position_form(ramp,hop,a).toarray()
        # Sample the exact within-tick insertion by two-point Gauss quadrature.
        U=[]
        for time in mid:
            energy,ev=eigh(h0+np.sin(time)*v,check_finite=False,driver="evd")
            U.append([(ev*np.exp(-1j*t*dt*energy))@ev.conj().T for t in (1,*gauss)])
        backward=probe
        for s in reversed(range(ticks)):
            full, u1,u2=U[s]
            for j,u in enumerate((u2,u1)):
                z=(u.conj().T@backward)[ei].conj().T
                ret[s,j]+=z[pp]*mixed_factor
            backward=full.conj().T@backward
        forward=flat@backward
        cend+=(backward.conj().T@forward)[selector]*site_factor
        for s,(full,u1,u2) in enumerate(U):
            for j,u in enumerate((u1,u2)):
                z=(u@forward)[ei].conj().T
                mixed[s,j]+=z[pp]*mixed_factor
            forward=full@forward
    h=one_edge(edge[1]-edge[0])/a
    def tangent(A,W,weight):
        # dC=-i[G,C], with the physical, time-ordered Heisenberg insertion.
        left=(A@h)@W.conj().T
        return -1j*weight*(left-left.conj().T)
    dc=np.zeros_like(cend)
    for s,time in enumerate(mid):
        for j in range(2):
            dc+=tangent(ret[s,j],mixed[s,j],edgegain*np.cos(time)*dt/2)
    rows={}
    for label,mask in dict(**masks,XY=masks["X"]|masks["Y"]).items():
        ix=np.ix_(np.repeat(mask,4),np.repeat(mask,4))
        rows[label]=entropy_and_modular(cend[ix],dc[ix])
        rows[label]["sites"]=int(mask.sum())
        rows[label]["reference_relative_change_from_initial"]=float(
            np.linalg.norm((cend-cinit)[ix])/np.linalg.norm(cinit[ix]))
    d,k,y,xy=(rows[label]["derivative"] for label in ("D","X","Y","XY"))
    # All controller reduced spectra are fixed. Factorization makes full
    # XY mutual information the sum of controller and matter values.
    i_m=k+y-xy
    i_y_p=y+xy-k
    return dict(period_x=nx,period_transverse=nt,spacing=a,ticks=ticks,duration=duration,
                readout_time=END,radius=RADIUS,gap=GAP,source=edge.tolist(),source_ramp=edgegain,
                derivatives=rows,matter_MI_slope=i_m,outer_purifier_MI_slope=i_y_p,
                J=d+y,half_L=(i_m+i_y_p)/2,R=0.,defect=d+y-(i_m+i_y_p)/2,
                curvature=-6*SLOPE**2,volume_slope=0.)


def direct_small(period,a,ticks,source,angle):
    # Full connected 3D BCC Hamiltonian. Independent finite-angle check of
    # both the Heisenberg insertion and its transverse reconstruction.
    sites,masks,edge,edgegain=setup(a,source)
    full=np.array([p for p in product(range(-period//2,period//2),repeat=3)
                   if p[0]%2==p[1]%2==p[2]%2])
    lookup={tuple(p):i for i,p in enumerate(full)}
    def idx(p): return lookup[tuple((p+period//2)%period-period//2)]
    rows=[]; cols=[]; vals=[]; gradients=[]
    for i,p in enumerate(full):
        for d in DIRS:
            right=p+d
            e=one_edge(d).copy()/a
            if right[0]==period//2:
                e[:4,4:]*=-1; e[4:,:4]*=-1
            ix=mask_indices(np.array([i,idx(right)]))
            r,c=np.nonzero(e)
            rows.extend(ix[r]); cols.extend(ix[c]); vals.extend(e[r,c])
            gradients.extend(e[r,c]*np.clip(SLOPE*a*(p[0]+.5),-.25,.25))
    shape=(len(full)*4,)*2
    def build(values): return coo_matrix((values,(rows,cols)),shape).tocsr()
    base,v=build(vals),build(gradients)
    h=one_edge(edge[1]-edge[0])/a
    r,c=np.nonzero(h); ei=mask_indices(np.array([idx(e) for e in edge]))
    local=coo_matrix((h[r,c],(ei[r],ei[c])),shape).tocsr()
    # Negative-energy sea from the complete one-body Hamiltonian.
    eig,vec=eigh(base.toarray(),check_finite=False,driver="evd")
    assert np.min(abs(eig)) > .0001
    occupied=vec[:,eig<0]
    ids=mask_indices(np.array([idx(s) for s in sites]))
    out=[]
    dt=DURATION/ticks
    for lam in (-angle,0.,angle):
        z=np.zeros((len(eig),len(ids)),complex)
        z[ids,np.arange(len(ids))]=1
        for t in reversed(END-DURATION+(np.arange(ticks)+.5)*dt):
            ham=base+np.sin(t)*v+edgegain*(np.sin(t+lam)-np.sin(t))*local
            z=expm_multiply(1j*dt*ham,z)
        amp=occupied.conj().T@z
        cov=amp.conj().T@amp
        ent={}
        for label,mask in dict(**masks,XY=masks["X"]|masks["Y"]).items():
            ix=np.ix_(np.repeat(mask,4),np.repeat(mask,4))
            ent[label]=entropy_and_modular(cov[ix],np.zeros_like(cov[ix]))["entropy"]
        out.append(ent)
    slopes={key:(out[2][key]-out[0][key])/(2*angle) for key in out[0]}
    return dict(period=period,angle=angle,ticks=ticks,states=out,central_slopes=slopes)


def main():
    with threadpool_limits(limits=1):
        edge=np.array([[1,1,1],[2,0,0]])
        rows=[]
        for nx,nt,ticks in [(10,10,8),(16,16,8),(24,16,8),(24,24,8),(24,24,16)]:
            row=fibre_response(nx,nt,.2,ticks,edge)
            rows.append(row)
            print(nx,nt,ticks,row["J"],row["half_L"],row["defect"],flush=True)
        checks=[direct_small(10,.2,8,edge,a) for a in (np.pi/64,np.pi/128,.001)]
        for key in checks[-1]["central_slopes"]:
            np.testing.assert_allclose(checks[-1]["central_slopes"][key],
                                       rows[0]["derivatives"][key]["derivative"],atol=3e-8)
        data=dict(phase_histories=rows,direct_finite_angle=checks)
        (HERE/"results.json").write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
