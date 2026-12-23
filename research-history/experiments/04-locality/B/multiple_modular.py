"""Two translated wedge modular generators in a MASSIVE 1+1 representation.

H=m cosh(theta), p=m sinh(theta), B=i d/dtheta on L2(R,dtheta).
This verifies a known continuum symmetry representation, NOT emergence of
algebras from a finite matrix state. Finite periodic differentiation is tested
only on localized smooth packets; global exact covariance is impossible.
"""
import json
from pathlib import Path
import numpy as np


def run():
    out={'mass':1.,'domain':'[-10,10), periodic Fourier regulator',
         'interpretation':'known massive representation; no finite-dimensional HSMI claim',
         'rows':[]}
    L=20.
    for n in (32,64,128,256):
        th=np.linspace(-L/2,L/2,n,endpoint=False)
        wave=np.exp(-th**2/(2*.7**2))*(1+.12j*th)
        wave/=np.linalg.norm(wave)
        freq=2*np.pi*np.fft.fftfreq(n,d=L/n)
        B=lambda f:np.fft.ifft(-freq*np.fft.fft(f))
        H=np.cosh(th); p=np.sinh(th)
        qp=(H+p)/2;qm=(H-p)/2
        rel=lambda x,y:float(np.linalg.norm(x-y)/max(np.linalg.norm(y),1e-30))
        errH=rel(B(H*wave)-H*B(wave),1j*p*wave)
        errp=rel(B(p*wave)-p*B(wave),1j*H*wave)
        # Modular logarithms of translated wedges in this representation.
        # U(a)=exp(i*a*q), U B U*=B+a*q' . Differences recover q±.
        a=.4
        Ap=lambda f:B(f)+a*qp*f
        Am=lambda f:B(f)-a*qm*f
        comm=Ap(Am(wave))-Am(Ap(wave))
        cross=rel(comm,1j*a*(qm-qp)*wave)
        # Finite boosts: e^(i eta B) f(theta)=f(theta-eta).
        # Apply conjugation on multiplication to a packet, exact shift via FFT.
        eta=.15
        shift=lambda f,s:np.fft.ifft(np.exp(-1j*freq*s)*np.fft.fft(f))
        cov=rel(shift(qp*shift(wave,-eta),eta),np.exp(-eta)*qp*wave)
        out['rows'].append({'grid':n,'BH_residual':errH,'Bp_residual':errp,
                            'translated_wedge_cross_residual':cross,
                            'null_boost_covariance_residual':cov,
                            'translation_commutator_norm':float(np.linalg.norm(qp*qm*wave-qm*qp*wave))})
    return out

if __name__=='__main__':
    out=run(); (Path(__file__).parent/'results'/'multiple_modular.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(out,indent=2))
