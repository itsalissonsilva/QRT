"""Finite-resolution curvature response of the massless four-spinor critical control."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal, eigvalsh
from scipy.optimize import brentq
from scipy.special import xlogy, spherical_jn, sici
from numpy.polynomial.legendre import leggauss
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parent


def offset(c):
    return brentq(lambda a: quad(lambda r: r*r/(a+c*r*r)**3,0.,1.)[0]-1/3,
                  .8,1.2,xtol=2e-15)


def smooth(t):
    s = np.clip(t,0,1)
    return s**3*(10-15*s+6*s*s)


def standing_displacement(x):
    q=np.pi/2
    vol=3*spherical_jn(1,q)/q
    surf=spherical_jn(0,q)
    return .4*((sici(q*x)[0]-sici(q)[0])/q-vol*(x-1))/(surf-vol)


def material_radii(x, c, outer_stretch=3., interface_shift=None):
    # Use proper distance from r=1 on every measured shell. Recover r=0 at the
    # origin and move the distant outer boundary away without oversampling it.
    a=offset(c)
    local_x=np.clip(x,.15,1.95)
    d=local_x-1
    if c==0:
        t=d
    elif c>0:
        t=np.tan(np.sqrt(a*c)*d)/np.sqrt(a*c)
    else:
        t=np.tanh(np.sqrt(-a*c)*d)/np.sqrt(-a*c)
    near=(1+a*t)/(1-c*t)
    if interface_shift is not None:
        # First shape derivative: only the spherical average enters an isotropic vacuum.
        near=local_x+c*interface_shift(local_x)
    window=smooth((x-.12)/.32)*smooth((1.92-x)/.32)
    stretched=2+np.sinh(outer_stretch*np.maximum(x-2,0))/outer_stretch
    base=np.where(x>2,stretched,x)
    return base+window*(near-local_x)


def entropy(cov):
    ev=eigvalsh(cov,check_finite=False)
    assert ev.min()>-2e-10 and ev.max()<1+2e-10
    p=np.clip(ev,0,1)
    return -np.sum(xlogy(p,p)+xlogy(1-p,1-p))


def half_mi(cov, n):
    return float((entropy(cov[:n,:n])+entropy(cov[n:,n:])-entropy(cov))/2)


def shell(gaps_per_radius, cells_per_gap, c, *, outer_extent=3.55, kscale=13, profile="quadratic",
          interface_shift=None):
    b,n=gaps_per_radius,cells_per_gap
    h=1/(b*n)
    total=2*int(round(outer_extent/(2*h)))
    if profile=="standing":
        interface_shift=standing_displacement
    if profile!="quadratic" and interface_shift is None:
        raise ValueError("a first-order texture requires its interface displacement")
    edges=material_radii(np.arange(total+1)*h,c,interface_shift=interface_shift)
    widths=np.diff(edges)
    assert widths.min()>0
    centers=(edges[:-1]+edges[1:])/2
    hopping=.5/np.sqrt(widths[1:]*widths[:-1])
    # One staggered chain is one radial two-component Dirac field.
    signed_mass=(-1.)**np.arange(total)/centers
    stops=b*n + np.array([-3,-1,1,3])*n//2
    ix=np.r_[np.arange(stops[0],stops[1]),np.arange(stops[2],stops[3])]
    radii=edges[stops]
    for radius,s in zip(radii,[-1.5,-.5,.5,1.5]):
        err=(quad(lambda r:1/(offset(c)+c*r*r),1,radius)[0] - s/b if profile=="quadratic"
             else radius-1-s/b-c*interface_shift(1+s/b))
        assert abs(err)<2e-11
    # For each |kappa| there are 2*kappa magnetic components and two
    # signs. The opposite mass is entropy-equivalent by particle-hole symmetry.
    weights=[]
    for k in range(1,kscale*b+1):
        _,neg=eigh_tridiagonal(k*signed_mass,hopping,select='i',
                                select_range=(0,total//2-1),lapack_driver='stemr',
                                check_finite=False)
        restricted=neg[ix]
        weights.append(4*k*half_mi(restricted@restricted.T,n))
    return dict(c=c, gap=1/b,cells_per_gap=n,radial_sites=total,outer_material_radius=edges[-1],
                material_shell_boundaries=radii.tolist(),half_mi=sum(weights),kmax=k,
                last_angular_band=sum(weights[-b:]),shell_by_k=weights,
                profile=profile,proper_area=(4*np.pi/(offset(c)+c)**2 if profile=="quadratic"
                                             else 4*np.pi*(1-.8*c)))


def plane(n, order=48):
    # Plane at unit gap/width, same staggered discretization of the normal.
    # k is the dimensionless magnitude of transverse momentum in proper units.
    length=160*n
    q=2*np.pi*(np.arange(length)+.5)/length
    hop=n*(1+np.exp(-1j*q))/2
    ic=np.r_[np.arange(n//2),n+np.arange(n//2)]
    diff=ic[:,None]-ic[None,:]
    def mode(k):
        e=np.sqrt(k*k+abs(hop)**2)
        p=np.empty((length,2,2),complex)
        p[:,0,0]=(1-k/e)/2
        p[:,1,1]=(1+k/e)/2
        p[:,0,1]=-hop/(2*e)
        p[:,1,0]=p[:,0,1].conj()
        corr=np.fft.ifft(p,axis=0)[diff%length]*np.exp(1j*np.pi*diff/length)[:,:,None,None]
        return half_mi(corr.transpose(0,2,1,3).reshape(2*n,2*n),n)
    points,weights=leggauss(order)
    ans=0.
    for low,high in ((0.,1.),(1.,6.),(6.,16.),(16.,55.)):
        for t,w in zip(points,weights):
            k=(high+low+(high-low)*t)/2
            ans+=k*mode(k)*w*(high-low)/(2*np.pi)
    return ans


def sample(b,n,z,calibration,**opts):
    minus=shell(b,n,-z,**opts)
    plus=shell(b,n,z,**opts)
    eprime=(plus["half_mi"]-minus["half_mi"])/(2*z)
    eta=calibration*b*b
    delta_area=plus["proper_area"]-minus["proper_area"]
    return dict(radius_over_gap=b,cells_per_gap=n,step=z,flat_eta=eta,minus=minus,plus=plus,
                entropy_slope=eprime,area_slope=delta_area/(2*z),
                over_planar_prediction=(2*z*eprime)/(delta_area*eta))


def main():
    with threadpool_limits(limits=1):
        # All plane calibrations precede every curved evaluation.
        ns=[8,12,16]
        calibrations={n:plane(n) for n in ns}
        runs=[]
        def add(b,n,z=.0125,**opts):
            row=sample(b,n,z,calibrations[n],**opts)
            runs.append(row)
            print(b,n,z,opts,row["over_planar_prediction"],flush=True)
        for b in (3,4,6,8):
            for n in ns:
                add(b,n)
        add(4,16,.00625)
        add(4,16,outer_extent=4.05)
        add(4,16,kscale=18)
        result=dict(planar_scaled_eta=calibrations,runs=runs)
        (ROOT/"results.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
