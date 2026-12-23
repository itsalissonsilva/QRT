"""Smooth fixed-volume rod deformation with identical observed collar boundaries."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from threadpoolctl import threadpool_limits

from curved_ball import ElasticBox,BallSampler


def bump(x):
    if abs(x)>=1:
        return 0.
    return np.exp(1-1/(1-x*x))


def example(R,eps):
    a=eps/2
    def profile(r):
        x=(r-R)/a
        if abs(x)>=1:
            return 0.
        return bump(x)*(1-2*x*x/(1-x*x)**2)
    def center(r):
        return bump(r/(R-a))
    def inside(fn):
        return quad(fn,0,R,points=[R-a],epsabs=1e-11)[0]
    bdot=-inside(lambda r:r*r*profile(r))/inside(lambda r:r*r*center(r))
    f=lambda r:profile(r)+bdot*center(r)
    def curvature_integrand(r):
        dr=R*3e-5
        d1=(f(r+dr)-f(r-dr))/(2*dr)
        d2=(f(r+dr)-2*f(r)+f(r-dr))/dr**2
        # w=(R^2-r^2)/(2R), scalar tangent of J=1-t f is -4 Laplacian f.
        return 4*np.pi*(R*R-r*r)/R*(r*r*d2+2*r*d1)
    predicted=inside(curvature_integrand)
    np.testing.assert_allclose(predicted,8*np.pi*R**2,rtol=3e-6)
    box=ElasticBox(48)
    variance=float(box.covariances(np.array([[0,0,0]],dtype=int))[0][0,0])
    sampler=BallSampler(box,R+a)
    offset=np.array([.137,-.241,.313])
    rows=[]
    for amp in (-.02,0.,.02):
        def vol(b):
            return 4*np.pi*inside(lambda r:r*r*(1+amp*profile(r)+b*center(r))**3)
        V=4*np.pi*R**3/3
        b=brentq(lambda z:vol(z)-V,-.8,.8,xtol=1e-14)
        ell=lambda r:1+amp*profile(r)+b*center(r)
        radii=[brentq(lambda r:quad(ell,R,r)[0]-h,0.3*R,2*R,xtol=1e-13) for h in (-a,a)]
        np.testing.assert_allclose(radii,[R-a,R+a],atol=1e-10)
        allg=1/np.array([ell(r) for r in np.linspace(0,1.8*R,801)])
        mean=np.sqrt((1+variance)*allg**2-variance)
        np.testing.assert_allclose(np.sqrt((mean**2+variance)/(1+variance)),allg)
        e=sampler.measurement(offset,*radii)
        rows.append(dict(t=amp,volume=vol(b),area=4*np.pi*(R*ell(R))**2,b=b,
                         material_radii=radii,MI_half=e,minimum_rod_gain=min(allg),maximum_rod_gain=max(allg)))
    assert np.ptp([r['MI_half'] for r in rows])<1e-13
    return dict(radius=R,gap=eps,flat_weighted_curvature_slope=predicted,area_slope=8*np.pi*R**2,
                box_gain_variance=variance,registration=offset.tolist(),rows=rows)


if __name__=='__main__':
    with threadpool_limits(limits=1):
        out=example(2.5,2.)
    print(out)
    Path(__file__).with_name('fixed_masks.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
