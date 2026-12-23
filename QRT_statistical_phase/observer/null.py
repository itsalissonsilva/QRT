"""Vacuum stress, restricted fermion entropy and pulse moments of a chiral null receiver."""
import json
from pathlib import Path

import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.special import expit


def circle_field(source,x,order=0):
    return float(2*np.real(sum(c*(1j*k)**order*np.exp(1j*k*x) for k,c in source.items())))


def circle_window(a,b,source):
    s=(b-a)/2
    f=lambda x,n:circle_field(source,x,n)
    ent=((f(b,0)-f(a,0))/np.tan(s)-f(a,1)-f(b,1))/12
    def w(x):
        return 2*np.sin((x-a)/2)*np.sin((b-x)/2)/np.sin(s)
    k_mod=quad(lambda x:-w(x)*(f(x,3)+f(x,1))/12,a,b,epsabs=1e-13)[0]
    assert abs(k_mod-ent)<1e-12
    return ent,k_mod


def gaussian_windows(n,source):
    modes=np.arange(n)-n/2+.5
    pos=2*np.pi*(np.arange(n)+.5)/n
    transform=np.exp(1j*pos[:,None]*modes[None,:])/np.sqrt(n)
    occ=modes<0
    vacuum=transform[:,occ]@transform[:,occ].conj().T
    # Tangent of the actual fermionic half-density transformation L=f d + f'/2.
    # Only pairs across the low-energy Fermi edge contribute. No cyclic UV wrap is inserted.
    delta=np.zeros((n,n),complex)
    stress=[]
    for k,coefficient in source.items():
        inside=np.flatnonzero(occ & (modes+k>0))
        outside=inside+k
        mid=modes[inside]+k/2
        block=1j*mid*coefficient
        delta+=((transform[:,outside]*block)@transform[:,inside].conj().T)
        direct=np.sum(mid*block)/(2*np.pi)
        central=1j*k*(k*k-1)*coefficient/(24*np.pi)
        assert abs(direct-central)<1e-15
        stress.append(dict(mode=k,direct=[direct.real,direct.imag],central=[central.real,central.imag]))
    delta+=delta.conj().T.copy()
    intervals=[(0,1/4),(1/8,1/2),(1/4,3/4)]
    logged=[]
    for lo,hi in intervals:
        l,r=round(n*lo),round(n*hi)
        c=vacuum[l:r,l:r]
        dc=delta[l:r,l:r]
        eig,basis=eigh(c)
        de=np.einsum("ij,ij->j",basis.conj(),dc@basis).real
        actual=[]
        for tol in (1e-8,1e-12):
            v=np.clip(eig,tol,1-tol)
            actual.append(float(np.dot(np.log1p(-v)-np.log(v),de)))
        pred,kmod=circle_window(2*np.pi*lo,2*np.pi*hi,source)
        logged.append(dict(interval_in_turns=[lo,hi],restricted_entropy=actual[-1],clip_change=actual[-1]-actual[0],
                           endpoint_entropy=pred,stress_modular=kmod,abs_difference=abs(actual[-1]-pred)))
    return dict(modes=n,stress=stress,windows=logged)


class Pulse:
    def __init__(self,coeff):
        p=Polynomial(coeff)
        x=Polynomial([0,1])
        self.polys=[p]
        for _ in range(3):
            p=p.deriv()-x*p
            self.polys.append(p)

    def __call__(self,x,n=0):
        return self.polys[n](x)*np.exp(-x*x/2)


def integrate(f,a,b):
    return quad(f,a,b,epsabs=1e-12,limit=200)[0]


def real_line():
    pulses=[Pulse([0,1]),Pulse([0,0,.5])]
    def T1(p,x):
        return -p(x,3)/(24*np.pi)
    response=[]
    for p in pulses:
        flux=integrate(lambda x:T1(p,x),0,14)
        moment=integrate(lambda x:2*np.pi*x*T1(p,x),0,14)
        whole=[integrate(lambda x:x**j*T1(p,x),-14,14) for j in range(3)]
        assert abs(flux-p(0,2)/(24*np.pi))<1e-13 and abs(moment+p(0,1)/12)<1e-13
        assert max(abs(np.array(whole))) < 1e-13
        response.append(dict(total_conformal_moments=whole,half_flux=flux,modular=moment,
                             minus_entropy_slope=p(0,1)/12))
    gram=np.array([[integrate(lambda u:u*p(u,2)*q(u,2)/12,0,14) for q in pulses] for p in pulses])
    assert min(np.linalg.eigvalsh(gram))>0
    p=Pulse([0,.8,-.275])
    finite=[]
    a,b,c,d=-1.3,-.25,.7,1.9
    def cmi(map_):
        x,y,z,w=[map_(u) for u in (a,b,c,d)]
        return np.log((z-x)*(w-y)/((z-y)*(w-x)))/6
    for s in (.15,.075,.0375,-.075):
        F=lambda u:u+s*p(u)
        slope=lambda u:1+s*p(u,1)
        lp=lambda u:s*p(u,2)/slope(u)
        lpp=lambda u:s*p(u,3)/slope(u)-lp(u)**2
        schwarz=lambda u:lpp(u)-.5*lp(u)**2
        assert min(slope(np.linspace(-14,14,2001)))>.8
        delta_s=-np.log(slope(0))/12
        delta_k=integrate(lambda u:-u*schwarz(u)/12,0,14)
        relative=integrate(lambda u:u*lp(u)**2/24,0,14)
        assert abs(relative-(delta_k-delta_s))<1e-13 and relative>0
        finite.append(dict(s=s,entropy=delta_s,modular=delta_k,relative=relative,
                           relative_over_half_s_squared=2*relative/s**2,
                           conditional_mutual_information=cmi(F)))
    held=np.array([.8,-.55])
    return dict(operators=response,relative_hessian=gram.tolist(),hessian_eigenvalues=np.linalg.eigvalsh(gram).tolist(),
                cmi_vac=cmi(lambda x:x),finite=finite,heldout_hessian=float(held@gram@held))


def resolution_cost():
    """Smooth compactly supported odd diffeomorphisms fix the detector and outer affine frame."""
    alpha=.12
    def switch(t):
        if t<=0 or t>=1:
            return (1. if t<=0 else 0.),0.,0.
        z=1/t-1/(1-t)
        q=expit(z)
        pair=q*expit(-z)
        a=t**-2+(1-t)**-2
        b=pair*a
        deriv=pair*(-(1-2*q)*a*a-2/t**3+2/(1-t)**3)
        return q,b,deriv
    coeff=integrate(lambda t:switch(t)[1]**2,0,1)
    rows=[]
    for width in (2.,4.,8.,16.,32.,64.):
        eps=np.exp(-width)
        excess=eps*np.expm1(alpha)+width*integrate(
            lambda y:np.expm1(alpha*switch(y)[0])*np.exp(-width*(1-y)),0,1)
        def outer(y):
            _,b,db=switch(y)
            return -excess*db/(1-excess*b)
        min_slope=min(1-excess*switch(y)[1] for y in np.linspace(0,1,501))
        assert min_slope>.6
        anchor=excess*(1-integrate(lambda y:switch(y)[1],0,1))
        assert abs(anchor)<1e-12
        inner=alpha**2*coeff/(24*width)
        relative=inner+integrate(lambda y:(1+y)*outer(y)**2,0,1)/24
        half_energy=alpha**2/width*integrate(lambda y:switch(y)[1]**2*np.exp(width*(1-y)),0,1)
        energy=(half_energy+integrate(lambda y:outer(y)**2,0,1))/(24*np.pi)
        rows.append(dict(log_range=width,inner_resolution=eps,minus_entropy=alpha/12,
                         inner_relative=inner,full_relative=relative,full_line_energy=energy,
                         minimum_outer_slope=min_slope,compensating_length=excess,anchor_error=anchor))
    assert rows[-1]["full_relative"]<rows[0]["full_relative"]/16
    assert rows[-1]["full_line_energy"]>1000*rows[0]["full_line_energy"]
    return dict(alpha=alpha,log_window_coefficient=coeff,rows=rows)


def main():
    sources=[{2:.31-.22j,4:-.07+.13j},{3:-.12+.19j,5:.09+.04j}]
    sets=[]
    for s in sources:
        windows=[gaussian_windows(n,s) for n in (96,192,384,768)]
        first=max(r["abs_difference"] for r in windows[0]["windows"])
        last=max(r["abs_difference"] for r in windows[-1]["windows"])
        assert last<first/15 and last<.0002
        sets.append(dict(fourier={str(k):[v.real,v.imag] for k,v in s.items()},regulated=windows))
    report=dict(chiral_central_charge=1,circle_radius=1,sets=sets,line=real_line(),
                resolution_cost=resolution_cost())
    Path(__file__).with_suffix(".json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print([(r["modes"],max(o["abs_difference"] for o in r["windows"])) for r in sets[0]["regulated"]])
    print("line",report["line"]["operators"],report["line"]["hessian_eigenvalues"])


if __name__=="__main__":
    main()
