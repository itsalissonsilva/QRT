"""BCC shape derivatives with a fixed proper collar and actual occupied-band entropy."""
from itertools import permutations,product
from pathlib import Path
import json
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigvalsh
from scipy.special import xlogy
from threadpoolctl import threadpool_limits
from balls import mathieu,PORT,sky
from locked import ALPHA,BETA,RW


def kernel(points,period=24):
    axis=2*np.pi*(np.fft.fftfreq(period)+.5/period)
    k=np.stack(np.meshgrid(axis,axis,axis,indexing="ij"),axis=0)
    argu=np.einsum("ej,jxyz->exyz",PORT,k)
    d=-np.einsum("ej,exyz->jxyz",PORT,np.sin(argu))/4
    wil=RW*np.sum(1-np.cos(argu),axis=0)/4
    coeff=np.concatenate([d,wil[None]],axis=0)
    coeff/=np.linalg.norm(coeff,axis=0)[None]
    dx=points[:,None,:]-points[None,:,:]
    inds=tuple((dx%period).transpose(2,0,1))
    twist=np.exp(1j*np.pi*dx.sum(axis=-1)/period)
    out=sum(np.einsum("nm,ij->nimj",np.fft.ifftn(-.5*u)[inds]*twist,gm)
            for u,gm in zip(coeff,[*ALPHA,BETA]))
    mat=out.reshape(4*len(points),-1)
    return np.eye(len(mat))*.5+(mat+mat.conj().T)/2


def cubic():
    return np.array([m for axes in permutations(range(3)) for s in product((-1,1),repeat=3)
                     if np.linalg.det(m:=np.eye(3)[list(axes)]*np.array(s))>.5])


def native_flat(j,s0,a,c,rlo,rhi):
    extent=int(np.ceil(rhi/a+2))
    pts=np.array([p for p in product(range(-extent,extent+1),repeat=3) if p[0]%2==p[1]%2==p[2]%2])
    x=a*(pts+c)
    rad=np.linalg.norm(x,axis=1)
    order=np.argsort(rad)
    order=order[rad[order]<rhi]
    pts,x,rad=pts[order],x[order],rad[order]
    cov=kernel(pts)
    beg=int((rad<rlo).sum())
    def read(n):
        q=np.clip(eigvalsh(cov[:4*n,:4*n],check_finite=False,driver="evd"),0,1)
        sm=-np.sum(xlogy(q,q)+xlogy(1-q,1-q))
        inside={tuple(p) for p in pts[:n]}
        seams=sum(tuple(p+s*v) not in inside for p in pts[:n] for v in PORT for s in (-1,1))
        return np.array([sm,float(seams)*s0])
    data=np.array([read(n) for n in range(beg,len(rad)+1)])
    return rad[beg:],x[beg:]/rad[beg:,None],np.diff(data,axis=0),data[[0,-1]]


def physical_seam_tangent(a,offset,center,rlo,rhi,group,choice):
    edge=np.sqrt(3)*a
    m=int(np.ceil((rhi+edge)/a))+2
    starts=a*(np.array([p for p in product(range(-m,m+1),repeat=3)
                         if p[0]%2==p[1]%2==p[2]%2])+offset)
    total=0.
    for port in PORT:
        ends=starts+a*port
        d1=np.linalg.norm(starts,axis=1)**3
        d2=np.linalg.norm(ends,axis=1)**3
        probability=np.maximum(0,np.minimum(rhi**3,np.maximum(d1,d2))-
                               np.maximum(rlo**3,np.minimum(d1,d2)))/(rhi**3-rlo**3)
        ok=probability>0
        mid=(ends[ok]+starts[ok])/2
        physical=np.einsum("rij,ej->rei",group,mid)+center
        vect=group@port
        if choice=="shear":
            gain=physical[:,:,0]*physical[:,:,2]*(vect[:,0]*vect[:,2])[:,None]
        else:
            gain=(physical**2).sum(axis=2)-.6
        total+=np.sum(gain.mean(axis=0)*probability[ok])
    return float(total)


def run():
    local=mathieu(16)
    j,s0=local["gain_rms"],local["seam_entropy"]
    first=local["sources"][0]
    chi=j*first["entropy"]/first["gain_rms"]
    group=cubic()
    a=.3
    cset=[[.173,.287,.439],[.314,.108,.263],[.052,.419,.234],[.247,.361,.123]]
    rr,ww=leggauss(20)
    core=.43
    r=core*(1+rr)/2
    w=ww*core/2
    envelope=(1-(r/core)**2)**4
    b=3*np.dot(w,r*r*envelope)
    q2=np.dot(w,(r/core)**2*envelope)
    q3=np.dot(w,(r/core)**3*envelope)
    q4=np.dot(w,(r/core)**4*envelope)
    translated=np.array([.14,0.,0.])
    def path(n):
        cn=n@translated
        end=-cn+np.sqrt(cn**2+core**2-translated@translated)
        u,uw=leggauss(6)
        return sum(t*end/2*(1-((translated+(.5*(v+1)*end)[...,None]*n)**2).sum(axis=-1)/core**2)**4
                   for v,t in zip(u,uw))
    reference_dirs,weights=sky(np.array([1.,0.,0.]),n=32)
    path_mean=weights@path(reference_dirs)/(4*np.pi)
    cases=[]
    for rlo,rhi in [(.85,1.05),(.98,1.22),(1.09,1.33)]:
        av=4*np.pi*(rhi*rhi-rlo*rlo)/j**2
        dv=4*np.pi*(rhi**3-rlo**3)/(3*j**3)
        vchange=4*np.pi*b/j**3
        rows=[]
        for c in cset:
            rad,n,dent,bounds=native_flat(j,s0,a,np.array(c),rlo,rhi)
            nrot=np.einsum("rij,nj->rni",group,n)
            # Cubic-invariant flat entropy jumps at each rotated mask follow from the
            # three identical antiperiodic boundaries and the spin representation.
            y2=nrot[:,:,2]**2-nrot[:,:,0]**2
            y3=nrot[:,:,0]*nrot[:,:,1]*nrot[:,:,2]
            y4=np.sum(nrot**4,axis=2)-3/5
            sources={}
            for label,mean,shape in [("monopole",b,0*y2),("signed",-b,0*y2),("quad_oct",b,3*q2*y2+4*q3*y3),
                                     ("pure_quadrupole",0,3*q2*y2),("cubic_control",b,2*q4*y4),
                                     ("translated_same_monopole",b,path(nrot)-path_mean)]:
                move=mean/rad**2+shape
                transport=4*np.pi*rad**2/j**3*move
                marginal=(transport@dent)/dv
                sources[label]=dict(mean=(-marginal.mean(axis=0)).tolist(),first_registration=(-marginal[0]).tolist())
            driven=[]
            for kind,center in [("shear",np.zeros(3)),("shear",np.array([.21,0,-.16])),("radial",np.zeros(3))]:
                nx,nz=nrot[:,:,0],nrot[:,:,2]
                r=rad[None,:]
                if kind=="shear":
                    shape=2*nx*nz*(center[0]*center[2]*r+
                            (nx*center[2]+nz*center[0])*r*r/2+nx*nz*r**3/3)-2*r**3/45
                else:
                    shape=r*(np.dot(center,center)+3*r*r/5-.6)+r*r*np.einsum("rni,i->rn",nrot,center)
                move=4*np.pi*r*r*shape/j**3
                transport=-(move@dent).mean(axis=0)/dv
                intrinsic=-chi*physical_seam_tangent(a,np.array(c),center,rlo,rhi,group,kind)
                driven.append(dict(kind=kind,center=center.tolist(),matter_transport=transport[0],
                     rotor_transport=transport[1],rotor_intrinsic=intrinsic,total_complete=intrinsic+transport.sum()))
            rows.append(dict(offset=c,cut_jumps=len(rad),flat_sizes=bounds.tolist(),sources=sources,driven=driven))
        sec=-np.mean([np.diff(r["flat_sizes"],axis=0)[0] for r in rows],axis=0)/av
        area=vchange*av/dv
        sources={key:np.mean([row["sources"][key]["mean"] for row in rows],axis=0).tolist() for key in rows[0]["sources"]}
        for lab,sgn in [("monopole",1),("signed",-1),("quad_oct",1),("pure_quadrupole",0)]:
            assert np.max(abs(np.array(sources[lab])-sgn*sec*area))<1e-10
        held=[]
        for z in range(3):
            rr=[row["driven"][z] for row in rows]
            coef=1. if rr[0]["kind"]=="shear" else -6.
            weighted_area=coef*8*np.pi/(15*j*j)*3/7*(rhi**7-rlo**7)/(rhi**3-rlo**3)
            means={k:float(np.mean([x[k] for x in rr])) for k in ("matter_transport","rotor_transport","rotor_intrinsic","total_complete")}
            held.append(dict(kind=rr[0]["kind"],center=rr[0]["center"],volume_fixed_area=weighted_area,
                             independently_predicted=sec.sum()*weighted_area,**means,
                             defect=means["total_complete"]-sec.sum()*weighted_area))
        cases.append(dict(radius_bin=[rlo,rhi],a=a,flat_coefficients=sec.tolist(),area_slope=area,
                   additional_held_out_sources=held,
                   matter_and_rotor_completion=sources,registrations=rows))
    record=dict(order="Each pair is [occupied Wilson sea, complete rotor ends].",
                J0=j,alpha=16,compact_source_radius=core,material_radius_volume_moment=b,
                cubic_group_size=len(group),cases=cases)
    Path(__file__).with_name("collar.json").write_text(json.dumps(record,indent=2)+"\n")
    for x in cases:
        print(x["radius_bin"],x["flat_coefficients"],x["area_slope"],x["matter_and_rotor_completion"])


if __name__=="__main__":
    with threadpool_limits(1):
        run()

