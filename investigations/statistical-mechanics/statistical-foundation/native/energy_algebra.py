"""Read the 3D BCC ball modular response to a commutator of native time pulses."""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import block_diag
from scipy.sparse import csr_matrix
from threadpoolctl import threadpool_limits

from locked import PORT, ALPHA, BETA, RW


def lattice(length):
    coords=np.indices((length,)*3).reshape(3,-1).T
    coords=coords[(coords[:,0]%2==coords[:,1]%2)&(coords[:,0]%2==coords[:,2]%2)]
    lookup={tuple(x):i for i,x in enumerate(coords)}
    twist=np.full(3,np.pi/length)
    ks=np.array(np.meshgrid(np.arange(-length//2,length//2),
                            np.arange(-length//4,length//4),np.arange(-length//4,length//4),
                            indexing="ij")).reshape(3,-1).T
    assert len(ks)==len(coords)
    phase=(2*np.pi*ks/length+twist)@PORT.T
    d=-np.sin(phase)@PORT/4
    w=RW*(1-np.cos(phase).mean(axis=1))
    hk=np.einsum('ki,iab->kab',d,ALPHA)+w[:,None,None]*BETA
    ene=np.sqrt(np.sum(d*d,axis=1)+w*w)
    minus=(np.eye(4)-hk/ene[:,None,None])/2
    covariance=np.zeros((length,length,length,4,4),complex)
    covariance[tuple(ks.T)]=minus
    covariance=4*np.fft.ifftn(covariance,axes=(0,1,2))
    rows=[];cols=[];values=[]; midpoint=[]
    si,sj=np.indices((4,4)).reshape(2,-1)
    for port in PORT:
        t=(1j*np.einsum('i,iab->ab',port,ALPHA)-RW*BETA)*np.exp(1j*twist@port)/8
        here=np.arange(len(coords))
        there=np.array([lookup[tuple(x)] for x in (coords+port)%length])
        for i,j,mat in [(here,there,t),(there,here,t.conj().T),(here,here,RW*BETA/8),(there,there,RW*BETA/8)]:
            nonzero=np.flatnonzero(abs(mat.ravel())>1e-14)
            rows.extend((4*i[:,None]+si[nonzero]).ravel())
            cols.extend((4*j[:,None]+sj[nonzero]).ravel())
            values.extend(np.tile(mat.ravel()[nonzero],len(coords)))
            midpoint.append(np.repeat(coords+port/2,len(nonzero),axis=0))
    rows,cols,values=np.array(rows),np.array(cols),np.array(values)
    mids=np.concatenate(midpoint)
    def op(weights):
        result=csr_matrix((values*weights,(rows,cols)),shape=(4*len(coords),)*2)
        result.eliminate_zeros()
        return result
    # Use a fixed set of numbered low-energy physical Fourier modes in the central cone.
    chosen=np.linalg.norm(ks+.5,axis=1)<1.7
    waves=np.exp(2j*np.pi*(coords@ks[chosen].T)/length)/np.sqrt(len(coords))
    return coords, covariance, mids, op,np.kron(waves,np.eye(4)),block_diag(*minus[chosen])


def run(length):
    coords,kernel,mids,op,band,PB=lattice(length)
    center=np.array([length//2]*3)
    def periodic(x):
        return (x+length/2)%length-length/2
    def covariance(a,b):
        diff=(coords[a,None]-coords[b][None])%length
        return kernel[tuple(diff.transpose(2,0,1))].transpose(0,2,1,3).reshape(4*len(a),4*len(b))
    H=op(1.)
    check_sites=np.array([0,1]); all_sites=np.arange(len(coords))
    physical_P=covariance(all_sites,check_sites)
    support=np.unique(H[:,np.arange(8)].nonzero()[0]//4)
    inds=(4*support[:,None]+np.arange(4)).ravel()
    bare_residual=np.linalg.norm(H@physical_P-covariance(all_sites,support)@H[inds,:8].toarray())
    assert bare_residual<1e-11
    assert np.linalg.norm(physical_P.conj().T@physical_P-covariance(check_sites,check_sites))<1e-11
    wave=2*np.pi*(mids-center)/length
    # Smooth, fixed Fourier energy pulses. H[f] uses midpoint shares for transfer AND Wilson onsite terms.
    drives={"scalar":np.cos(wave).sum(axis=1),"directional":np.cos(wave[:,0])-np.cos(wave[:,1])}
    results=[]
    for label,f in drives.items():
        pulse=op(f)
        comm=(H@pulse-pulse@H).tocsr()
        yc=band.conj().T@(comm@band)*(length/(2*np.pi))**2
        dpband=yc@PB-PB@yc
        ef=band.conj().T@(pulse@band)
        f_sum=float(np.trace(ef@dpband).real)
        fsum_native=(pulse@comm-comm@pulse).tocoo()
        i,j=fsum_native.row,fsum_native.col
        index=(coords[j//4]-coords[i//4])%length
        fsum_full=np.sum(fsum_native.data*kernel[index[:,0],index[:,1],index[:,2],j%4,i%4]).real
        assert f_sum>0 and fsum_full>0
        for shift,scale in [([0,0,0],.21),([length/8,0,0],.21),([0,length/8,0],.21),([0,0,0],.30)]:
            c=center+shift
            R=length*scale
            seen=np.nonzero(np.sum(periodic(coords-c)**2,axis=1)<R**2)[0]
            region=(4*seen[:,None]+np.arange(4)).ravel()
            p=covariance(seen,seen)
            pval,U=np.linalg.eigh(p)
            ci=comm[region]
            neighbors=np.unique(ci.indices//4)
            orbitals=(4*neighbors[:,None]+np.arange(4)).ravel()
            up=ci[:,orbitals]@covariance(neighbors,seen)
            tangent=up+up.conj().T
            diag=np.diag(U.conj().T@tangent@U).real
            slopes=[]
            for clip in [1e-10,1e-12,1e-14]:
                spectrum=np.clip(pval,clip,1-clip)
                slopes.append(float(np.log((1-spectrum)/spectrum)@diag))
            # Independently read the native conformal-weighted energy from bond midpoints.
            r2=np.sum(periodic(mids-c)**2,axis=1)
            weight=np.maximum(R**2-r2,0)/(2*R)
            meter=op(weight).tocsr()
            # d<tr A> = tr([A,Y] P); P indexed only on the sparse commutator's support.
            measured=(meter@comm-comm@meter).tocoo()
            i,j=measured.row,measured.col
            index=(coords[j//4]-coords[i//4])%length
            energy=2*np.pi*np.sum(measured.data*kernel[index[:,0],index[:,1],index[:,2],j%4,i%4]).real
            select=band[region]
            lo_tangent=select@dpband@select.conj().T
            ldiag=np.diag(U.conj().T@lo_tangent@U).real
            lspec=np.clip(pval,1e-12,1-1e-12)
            low_mod=np.log((1-lspec)/lspec)@ldiag
            low_stress=2*np.pi*np.trace((band.conj().T@(meter@band))@dpband).real
            results.append(dict(L=length,source=label,center=c.tolist(),R=R,stations=len(seen),
                                ball_K_clips=slopes,regional_completion=-slopes[1],independent_ball_stress_integral=energy,
                                regional_particle_slope=float(np.trace(tangent).real),rod_area_slope=0.,Cspec_slope=0.,
                                native_energy_f_sum=fsum_full,restricted_energy_f_sum=f_sum,projector_stationarity_norm=bare_residual,
                                restricted_modes=PB.shape[0],restricted_modular=low_mod,restricted_stress=low_stress,
                                minimum_P=float(pval.min()),max_P=float(pval.max())))
    return results


if __name__=="__main__":
    with threadpool_limits(1):
        records=[row for L in (12,16,20) for row in run(L)]
    assert max(abs(r["ball_K_clips"][1]) for r in records if r["source"]=="scalar")>.1
    for L in (12,16,20):
        center,x,y,_=[r["ball_K_clips"][1] for r in records if r["source"]=="directional" and r["L"]==L]
        assert abs(center)<1e-6 and abs(x+y)<1e-6 and abs(x)>.0001
    Path(__file__).with_name("energy_algebra.json").write_text(json.dumps(records,indent=2)+"\n")
    for row in records:
        print(row["L"],row["source"],row["center"],row["R"],row["ball_K_clips"][1],row["independent_ball_stress_integral"])

