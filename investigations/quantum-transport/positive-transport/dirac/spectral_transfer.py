"""Direct null-plane spectral and stress measurements for finite Dirac pair excitations."""
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.special import expit, gammaln, loggamma, roots_legendre


@dataclass(frozen=True)
class Packet:
    sign: int
    pole_order: int
    width: float
    center: float
    transverse_center: tuple
    transverse_width: float
    transverse_momentum: tuple
    spin: tuple

    @property
    def norm(self):
        m = self.pole_order
        return np.exp(((2*m-1)*np.log(self.width) + gammaln(m) -
                       .5*np.log(np.pi) - gammaln(m-.5))/2)

    def value(self, v, derivative=0):
        a = self.width - 1j*self.sign*(v-self.center)
        if derivative:
            return self.norm*self.pole_order*1j*self.sign/a**(self.pole_order+1)
        return self.norm/a**self.pole_order

    def transverse(self, y):
        d = np.array(y) - self.transverse_center
        w = self.transverse_width
        return np.exp(-d@d/(2*w*w) + 1j*np.dot(y, self.transverse_momentum))/(np.sqrt(np.pi)*w)

    def mellin(self, cut, side, s):
        z = .5-1j*s
        m = self.pole_order
        a = self.width - 1j*self.sign*(cut-self.center)
        b = -1j*self.sign*side
        return self.norm/np.sqrt(2*np.pi)*np.exp(loggamma(z) + loggamma(m-z)
                    - gammaln(m) + (z-m)*np.log(a) - z*np.log(b))


def transverse_coefficient(p, h, amplitude, y):
    return amplitude*p.transverse(y)*h.transverse(y).conjugate()*np.vdot(h.spin,p.spin)


def point_stress(p, h, amp, v):
    # Symmetric, normal-ordered null translation density on this light-front component.
    return float(np.imag(amp*p.value(v,1)*h.value(v).conjugate() +
                         amp.conjugate()*h.value(v,1)*p.value(v).conjugate()))


def boost_completion(p, h, amp, cut):
    total = quad(lambda x: x*point_stress(p,h,amp,cut+x), 0, np.inf,
                 epsabs=2e-13, epsrel=2e-12, limit=200)[0]
    return -2*np.pi*total


def polar_diagonal(p,h,amp,cut,s):
    pr,pl = (p.mellin(cut,side,s) for side in (1,-1))
    hr,hl = (h.mellin(cut,side,s) for side in (1,-1))
    z = -1j*(amp*pl*np.conj(hr)+np.conj(amp)*hl*np.conj(pr))
    return np.real(z)


def spectral_completion(p,h,amp,cut,nodes,weights):
    kernel = np.where(nodes != 0, 2*np.pi*nodes/np.sinh(np.pi*nodes), 2.)
    return float(-np.dot(weights, kernel*polar_diagonal(p,h,amp,cut,nodes)))


def fourier_pair(p,h,amp,cut,order=88):
    # Fourier transform f(v)=(2pi)^(-1/2) int dk fhat(k) exp(i sign k v).
    # The wavepackets are Laplace transforms. Gauss-Laguerre quadrature integrates
    # their independent positive momentum magnitudes without a finite box.
    from scipy.special import roots_laguerre
    x,wx = roots_laguerre(order)
    def modes(a):
        k = x/a.width
        coeff = (np.sqrt(2*np.pi)*a.norm/np.exp(gammaln(a.pole_order)) *
                 wx*k**(a.pole_order-1)/a.width *
                 np.exp(1j*a.sign*k*(cut-a.center)))
        return k,coeff
    k,cp=modes(p)
    l,ch=modes(h)
    K,L=k[:,None],l[None,:]
    tangent=amp*cp[:,None]*np.conj(ch[None,:])
    entropy=np.sum((K-L)/(K+L)**2*np.real(tangent))
    pressure=np.sum((K-L)/(2*np.pi)*np.real(tangent))
    return float(entropy),float(pressure)


def inspect_matrices(p,h,amp,cut):
    s=np.array([-1.1,-.5,-.12,0.,.19,.6,1.3])
    h0=1/(2*np.cosh(np.pi*s))
    occ=expit(-2*np.pi*s)
    pr,pl=(p.mellin(cut,side,s) for side in (1,-1))
    hr,hl=(h.mellin(cut,side,s) for side in (1,-1))
    outer = lambda a,b: np.outer(a,np.conjugate(b))
    z=-1j*(amp*outer(pl,hr)+np.conj(amp)*outer(hl,pr))
    c1=amp*outer(pr,hr)+np.conj(amp)*outer(hr,pr)
    h1=(h0[:,None]*z + z.conj().T*h0[None,:])/(h0[:,None]+h0[None,:])
    other=(1-occ[:,None]-occ[None,:])*c1/(h0[:,None]+h0[None,:])
    delta=float(np.max(abs(h1-other)))
    assert delta<5e-13
    return dict(boost_frequencies=s.tolist(), real=h1.real.tolist(), imag=h1.imag.tolist(),
                max_sylvester_difference=delta, non_diagonal_norm=float(
                        np.linalg.norm(h1-np.diag(np.diag(h1)))))


def main():
    p=Packet(1,3,.93,-.42,(-.3,.2),.85,(.8,-.2),(1/np.sqrt(2),1j/np.sqrt(2)))
    h=Packet(-1,2,1.32,.29,(.15,-.22),1.1,(-.15,.44),(.6,.8j))
    fine,weights=roots_legendre(360)
    s,weights=13*fine,13*weights
    coarse,coarse_w=roots_legendre(240)
    coarse,coarse_w=11*coarse,11*coarse_w
    cuts=np.linspace(-2.4,2.4,17)
    output=[]
    for y,phase in [((.1,-.2),.13),((.58,.21),1.04),((-.4,.48),-.83)]:
        amp=transverse_coefficient(p,h,np.exp(1j*phase),y)
        entries=[]
        for cut in cuts:
            fn=lambda v:spectral_completion(p,h,amp,v,s,weights)
            eps=.00065
            c=fn(cut)
            d2=(-fn(cut+2*eps)+16*fn(cut+eps)-30*c+16*fn(cut-eps)-fn(cut-2*eps))/(12*eps**2)
            boost=boost_completion(p,h,amp,cut)
            pressure=point_stress(p,h,amp,cut)
            coarse_c=spectral_completion(p,h,amp,cut,coarse,coarse_w)
            fourier_c,fourier_p=fourier_pair(p,h,amp,cut)
            entries.append(dict(cut=float(cut), polar=c, independent_boost=boost,
                       point_split_stress=pressure, polar_second=d2,
                       quadrature_change=abs(c-coarse_c),
                       fourier_completion=fourier_c, fourier_stress=fourier_p))
        output.append(dict(y=list(y), phase=phase, cuts=entries,
                           full_kernel=inspect_matrices(p,h,amp,.39)))
    entries=[e for row in output for e in row['cuts']]
    errors=dict(max_polar_vs_boost=max(abs(r['polar']-r['independent_boost']) for r in entries),
                max_focusing_residual=max(abs(r['polar_second']+2*np.pi*r['point_split_stress']) for r in entries),
                max_quadrature_change=max(r['quadrature_change'] for r in entries),
                max_fourier_polar_error=max(abs(r['fourier_completion']-r['polar']) for r in entries),
                max_fourier_stress_error=max(abs(r['fourier_stress']-r['point_split_stress']) for r in entries),
                peak_completion=max(abs(r['polar']) for r in entries),
                peak_2pi_stress=max(2*np.pi*abs(r['point_split_stress']) for r in entries))
    assert errors['max_polar_vs_boost']<1e-10,errors
    assert errors['max_focusing_residual']<1e-6,errors
    assert errors['max_fourier_polar_error']<1e-4,errors
    assert errors['max_fourier_stress_error']<1e-6,errors
    result=dict(errors=errors,profiles=output)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(errors)


if __name__=="__main__":
    main()
