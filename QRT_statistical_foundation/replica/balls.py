"""Finite spherical receiver, full four-component BCC one-particle calculation."""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.special import xlogy
from threadpoolctl import threadpool_limits
from receiver import SX, SY, SZ, RW, binary, log_weight, transfer_derivative

DIR=Path(__file__).resolve().parent
ALPHA=[np.kron(SX,s) for s in [SX,SY,SZ]]
BETA=np.kron(SZ,np.eye(2))
I=np.eye(4)


def total_number_entropy(occupations):
    """Poisson-binomial number record and its derivative with respect to every mode."""
    p=np.clip(occupations,0.,1.)
    chain=[np.ones(1)]
    for x in p:
        old=chain[-1]
        chain.append(np.r_[(1-x)*old,0.]+np.r_[0.,x*old])
    final=chain[-1]
    dual=-np.log(np.maximum(final,1e-300))-1
    grad=np.zeros_like(p)
    for j in reversed(range(len(p))):
        grad[j]=chain[j]@(dual[1:]-dual[:-1])
        dual=(1-p[j])*dual[:-1]+p[j]*dual[1:]
    return float(-xlogy(final,final).sum()),grad


def priced_ball(radius):
    # Integrate four local cut tariffs on native tetrahedral stars under registration
    # averaging. The quadratic continuation is common to both profiles in this collar.
    E=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
    z,w=np.polynomial.legendre.leggauss(14)
    phi=2*np.pi*np.arange(28)/28
    zz,pp=np.meshgrid(z,phi,indexing='ij'); weights=w[:,None]*2*np.pi/28
    norm=np.stack([np.sqrt(1-zz*zz)*np.cos(pp),np.sqrt(1-zz*zz)*np.sin(pp),zz],axis=-1)
    def read(s,rad,face):
        points=rad*norm[...,None,:]+E/2
        j=np.sum(points**2,axis=-1)/radius**2-.6-.75/radius**2
        prices=1/(1+s*j)
        matrix=prices[...,None]*np.eye(4)-prices[...,None,:]*prices[...,:,None]/prices.sum(axis=-1)[...,None,None]
        star=E.T@matrix
        h=(star@star.swapaxes(-1,-2))/4
        dens=np.sqrt(np.linalg.det(h))
        if face:
            dens*=np.sqrt(np.einsum('...i,...ij,...j->...',norm,np.linalg.inv(h),norm))
        return rad**2*np.sum(weights*dens)
    def sample(s):
        volume=radius/2*sum(weight*read(s,radius*(a+1)/2,False) for a,weight in zip(z,w))
        return np.array([read(s,radius,True),volume])
    step=1e-4
    a,v=(sample(step)-sample(-step))/(2*step)
    return dict(step=step,area_slope=float(a),volume_slope=float(v),fixed_volume_slope=float(a-2*v/radius))


def symbol(x,y,z,q=0.):
    cx,cy,cz=np.cos(x),np.cos(y),np.cos(z)
    components=[-np.sin(x)*cy*cz,-cx*np.sin(y)*cz,-cx*cy*np.sin(z),RW*(np.cos(q/2)-cx*cy*cz)]
    return sum(a[...,None,None]*m for a,m in zip(components,[*ALPHA,BETA]))


def run(n,r,eps):
    grid=np.arange(-n//2,n//2)
    sites=np.array([[x,y,z] for x in grid for y in grid for z in grid
                    if (x-y)%2==0 and (y-z)%2==0 and x*x+y*y+z*z<r*r])
    dif=sites[:,None]-sites[None,:]
    delta=tuple((dif[:,:,i]%n) for i in range(3))
    twist=np.exp(1j*np.pi*np.sum(dif,axis=2)/n)
    def restrict(m,q=0.):
        kernel=np.fft.ifftn(m,axes=(0,1,2))[delta]
        phase=twist*np.exp(1j*q*sites[:,0,None])
        return (phase[:,:,None,None]*kernel).transpose(0,2,1,3).reshape(4*len(sites),-1)
    # The full cubic reciprocal cube oversamples the connected BCC component fourfold.
    # All sampled station differences lie on it, so the normalized Fourier sum is exact.
    kk=2*np.pi*(np.arange(n)+.5)/n
    x,y,z=np.meshgrid(kk,kk,kk,indexing="ij",sparse=True)
    h=symbol(x,y,z)
    e=np.sqrt((abs(h)**2).sum(axis=(-1,-2))/4)
    p=[(I+s*h/e[...,None,None])/2 for s in (-1,1)]
    t=np.exp(-.5*(eps*e)**2)
    c=restrict((t*t)[...,None,None]*p[0])
    eig,vec=eigh(c,driver="evd",check_finite=False)
    K=(vec*log_weight(eig,1e-13))@vec.conj().T
    number_entropy,number_weights=total_number_entropy(eig)
    number_K=(vec*number_weights)@vec.conj().T
    kerr=(vec*(log_weight(eig,1e-10)-log_weight(eig,1e-13)))@vec.conj().T
    def contract(mat,q,op=K):
        # trace(op @ restriction) is cheaper through the contraction of all repeated
        # site displacements. An explicit ball matrix is used at these modest sizes.
        return np.vdot(op,restrict(mat,q))
    # Two physical exterior continuations; both give r^2/R^2-3/5 at all points inside the sphere.
    xmid=((np.arange(n)+.5+n/2)%n)-n/2
    # Functions of signed midpoint coordinate multiplying the actual BCC bonds.
    def component(outer,collar=0.):
        zeta=abs(xmid)/r
        edge=1+collar/r
        offset=1/(4*r*r) if collar else 0.
        return np.where(zeta<=edge,zeta*zeta,edge**2+2*edge*outer*np.tanh((zeta-edge)/outer))-.2-offset
    shapes=[(.35,0.),(1.15,0.),(.35,1.),(1.15,1.)]
    profile=np.stack([np.fft.fft(component(o,w))/n*np.exp(-1j*(2*np.pi*np.fft.fftfreq(n))*.5)
                      for o,w in shapes])
    responses=np.zeros((len(shapes),4))
    stress=0.
    mean_density_shift=float(np.mean(np.sum(sites*sites,axis=1)/r**2-.6))
    uniform_K=contract((-2*(eps*e)**2*t*t)[...,None,None]*p[0],0).real
    bulk_symbol=t*t
    bulk_dilation=float(2*np.mean(log_weight(bulk_symbol,1e-15)*(-2*(eps*e)**2*bulk_symbol)))
    for m in range(n//2+1):
        q=2*np.pi*m/n
        # Replacing the Nyquist wavenumber by positive q requires conjugating its midpoint coefficient.
        amp=profile[:,m].conj() if m==n//2 else profile[:,m]
        multiplicity=1 if m in (0,n//2) else 2
        ep=np.roll(e,-m,axis=0); tp=np.roll(t,-m,axis=0)
        src=symbol(x+q/2,y,z,q)
        field=np.zeros_like(h); read=np.zeros_like(h); pulse=np.zeros_like(h)
        for i,sp in enumerate((-1,1)):
            for j,s in enumerate((-1,1)):
                occp,occ=float(sp==-1),float(s==-1)
                block=np.roll(p[i],-m,axis=0)@src@p[j]
                w=transfer_derivative(sp*ep,s*e,tp,t,eps)
                read+=(w*(occp*tp+occ*t))[...,None,None]*block
                if i!=j:
                    de=sp*ep-s*e
                    field+=(tp*t*(occp-occ)/de)[...,None,None]*block
                    if m==1:
                        pulse+=(tp*t*de*(occ-occp))[...,None,None]*block
        values=[contract(field,q),contract(read,q),contract(field+read,q,kerr),contract(field+read,q,number_K)]
        responses+=3*multiplicity*(amp[:,None]*np.array(values)[None,:]).real
        if m==1:
            stress=contract(pulse,q).real
    A=4*np.pi*r*r
    surf=(binary(eig).sum()-len(sites)*2*binary(t*t).mean())/A
    dA=-.8*A
    return dict(period=n,radius=r,sites=len(sites),clock_width=eps,
                flat_entropy=float(binary(eig).sum()),flat_spherical_surface_excess_per_area=surf,
                flat_number_record_entropy=number_entropy,
                max_absolute_material_gain_derivative=float(3*max(abs(component(1.15)))),
                marked_site_mean_j=mean_density_shift,homogeneous_K=uniform_K,
                bulk_density_per_site_log_gain_derivative=bulk_dilation,
                flat_constitutive_area=A,continuum_price_area_slope=dA,
                collar_registration_averaged_star=priced_ball(r),
                continuum_spectral_C=(4*np.pi*r**4/15)*(24/r**2)/(4*np.pi),
                wave_number_signed_matter_pulse=2*np.pi/n,
                matter_only_delta_K=stress,matter_only_delta_completion=-stress,matter_only_delta_area=0.,
                rows=[dict(exterior=outer,quadratic_collar=collar,field_K=row[0],receiver_K=row[1],
                           total_K=row[0]+row[1],completion=-row[0]-row[1],
                           completion_at_zero_marked_site_mean=-row[0]-row[1]+(mean_density_shift-(.75/r**2 if collar else 0.))*uniform_K,
                           spherical_flat_excess_prediction=-surf*dA,
                           log_clip_effect=row[2],regional_number_entropy_slope=row[3],
                           mean_intrasector_entropy_slope=row[0]+row[1]-row[3]) for row,(outer,collar) in zip(responses,shapes)])


def dense_check():
    n,r,eps=8,2.7,2.
    stations=np.array([[x,y,z] for x in range(-n//2,n//2) for y in range(-n//2,n//2)
                       for z in range(-n//2,n//2) if (x-y)%2==0 and (y-z)%2==0])
    lookup={tuple(p):j for j,p in enumerate(stations)}
    keep=(4*np.flatnonzero(np.sum(stations**2,axis=1)<r*r)[:,None]+np.arange(4)).ravel()
    h=np.zeros((len(stations),4,len(stations),4),complex)
    v=np.zeros_like(h)
    for i,point in enumerate(stations):
        for yy in (-1,1):
            for zz in (-1,1):
                direction=np.array([1,yy,zz]); endpoint=point+direction
                wrapped=(endpoint+n//2)%n-n//2
                sign=(-1)**np.count_nonzero(endpoint!=wrapped)
                j=lookup[tuple(wrapped)]
                mid=(point+.5*direction+n/2)%n-n/2
                d=abs(mid)/r
                profile=np.where(d<=1,d*d,1+.7*np.tanh((d-1)/.35)).sum()-.6
                hop=(1j*sum(k*a for k,a in zip(direction,ALPHA))-RW*BETA)/8
                for mat,gain in [(h,1.),(v,profile)]:
                    mat[i,:,j,:]+=gain*sign*hop; mat[j,:,i,:]+=gain*sign*hop.conj().T
                    mat[i,:,i,:]+=gain*RW*BETA/8; mat[j,:,j,:]+=gain*RW*BETA/8
    shape=(4*len(stations),)*2
    h=h.reshape(shape);v=v.reshape(shape)
    def calc(s):
        e,b=eigh(h+s*v,driver='evd'); occ=e<0
        g=b[keep][:,occ]*np.exp(-.5*(eps*e[occ])**2)
        occs=np.linalg.eigvalsh(g@g.conj().T)
        return np.array([binary(occs).sum(),total_number_entropy(occs)[0]])
    step=2.e-4
    direct=(calc(step)-calc(-step))/(2*step)
    values=run(n,r,eps)['rows'][0]
    fft=[values['total_K'],values['regional_number_entropy_slope']]
    assert max(abs(direct-fft))<2e-5,(direct,fft)
    return dict(period=n,radius=r,clock_width=eps,step=step,direct_derivatives=direct.tolist(),fft_derivatives=fft)


def main():
    rows=[]
    with threadpool_limits(1):
        dense=dense_check()
        for n,r,eps in [(16,3.55,3.),(24,4.85,3.),(32,6.15,3.),
                        (24,4.85,5.),(32,6.15,5.)]:
            result=run(n,r,eps)
            rows.append(result)
            print(n,r,eps,result['rows'][0],result['matter_only_delta_K'],flush=True)
    (DIR/'balls.json').write_text(json.dumps(dict(dense_check=dense,rows=rows),indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    main()

