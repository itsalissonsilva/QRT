"""Smooth radial gain history and the vacuum stress response in the weak-curvature limit."""
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.special import spherical_jn, sici


HERE=Path(__file__).resolve().parent
START, STOP=.22,.35
T=np.pi/8
CT=2/np.pi**4


def bump(r):
    v=np.maximum(1-((r-(START+STOP)/2)/((STOP-START)/2))**2,0.)
    return v**8


def real_response(R):
    # Both light fronts traverse the entire support before the initial slice.
    assert 0 < R-STOP < R-START < T < R+START
    def integrand(r):
        t=R-r
        sinc=spherical_jn(0,t)
        first=-spherical_jn(1,t)
        second=-sinc-2*first/t
        return r*bump(r)*(R*second-3*first+3*sinc/R)
    return -np.pi**4 * CT / 60 * quad(integrand, START, STOP,epsabs=1e-14)[0]


def fourier(R,kmax):
    radial_x,radial_w=leggauss(160)
    r=(START+STOP)/2+(STOP-START)*radial_x/2
    weighted_f=4*np.pi*radial_w*(STOP-START)/2*bump(r)*r*r
    x,w=leggauss(16)
    total=0.
    for lo in np.arange(0,kmax,4):
        k=lo+2*(x+1)
        ft=spherical_jn(0,k[:,None]*r)@weighted_f
        wt=4*np.pi*R**4*spherical_jn(2,k*R)/(k*R)**2
        time=(sici((1+k)*T)[0]+sici((1-k)*T)[0])/2
        total+=2*np.dot(w,k**6*wt*ft*time)
    return -np.pi*CT*total/240


def main():
    rows=[]
    for R in (.48,.58):
        exact=real_response(R)
        measured=[fourier(R,kmax) for kmax in (512,1024,2048)]
        np.testing.assert_allclose(measured[-1],exact,rtol=2e-5)
        rows.append(dict(radius=R,slope=exact,fourier_checks=measured))
    result=dict(CT=CT,duration=T,profile_support=[START,STOP],spheres=rows,
                J=rows[0]["slope"]+rows[1]["slope"],half_L=rows[1]["slope"],
                R=0.,defect=rows[0]["slope"])
    (HERE/"smooth_limit.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",
                                         encoding="utf-8")
    print(result)


if __name__=="__main__":
    main()
