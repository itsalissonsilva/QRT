"""Independent partial-wave calculation of the long-wavelength acoustic scalar."""
import json
from pathlib import Path

import numpy as np
from scipy.special import roots_legendre
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.integrate import quad
from threadpoolctl import threadpool_limits

from curved_ball import entropy


def radial_run(inner,outer,box,lmax,infinite_s_wave=True):
    """Indices count included radial sites at r=1..n; boundary is n+1/2."""
    grid=np.arange(1,box+1,dtype=float)
    jumps=(-2,-1,0,1,2)
    masks=sorted(set([(inner+i,outer) for i in jumps]+[(inner,outer+i) for i in jumps]))
    total={key:0. for key in masks}
    tail={key:0. for key in masks}
    for l in range(lmax+1):
        if l==0 and infinite_s_wave:
            # Exact half-line sine waves, eliminating the dominant IR wall error.
            t,w=roots_legendre(4*outer+40)
            k=(t+1)*np.pi/2
            v=np.sin(grid[:outer+2,None]*k[None,:])
            h=2*np.sin(k/2)
            x=(v*(w/(2*h)))@v.T
            p=(v*(w*h/2))@v.T
        else:
            vals,vec=eigh_tridiagonal(2+l*(l+1)/grid**2,-np.ones(box-1),lapack_driver='stemr')
            h=np.sqrt(vals)
            v=vec[:outer+2]
            x=(v*(.5/h))@v.T
            p=(v*(.5*h))@v.T
        sizes=sorted({i for m in masks for i in m})
        ent={i:entropy(x[:i,:i],p[:i,:i]) for i in sizes}
        for (a,b) in masks:
            coll=entropy(x[a:b,a:b],p[a:b,a:b])
            contribution=(2*l+1)*(ent[a]+ent[b]-coll)/2
            total[a,b]+=contribution
            if l>=lmax-5:
                tail[a,b]+=contribution
    def grad(axis):
        seq=np.array([total[(inner+d,outer) if axis==0 else (inner,outer+d)] for d in jumps])
        return float(seq @ np.array([1,-8,0,8,-1])/12)
    em,ep=grad(0),grad(1)
    R=(inner+outer+1)/2
    eps=outer-inner
    a=eps/2
    def vel(s):
        return .4*s+s*s/R+s**3/(3*R**2)
    actual=em*vel(-a)+ep*vel(a)
    pred=-.4*R*(em+ep)
    return dict(inner_sites=inner,outer_sites=outer,radial_site_count=box,l_max=lmax,infinite_s_wave=infinite_s_wave,
                radius=R,gap=eps,gap_fraction=eps/R,flat_half_MI=total[inner,outer],
                last_six_wave_maximum=max(abs(v) for v in tail.values()),
                flat_eta=(em+ep)/(8*np.pi*R),predicted=pred,actual=actual,
                ratio=actual/pred,continuum_ratio=1-5*eps**2/(12*R**2))


def stationary_geometry(R,eps,B):
    def s(x):
        return np.sinh(B*x)/B if B else x
    def volume(r):
        return 4*np.pi*quad(lambda t:s(t)**2,0,r)[0]
    ell=brentq(lambda r: volume(r)-4*np.pi*R**3/3,.8*R,1.1*R)
    a=eps/2
    radii=np.array([s(ell-a),s(ell+a)])
    centers=(np.cosh(B*np.array([ell-a,ell+a]))-1)/B if B else np.zeros(2)
    inversive=(radii@radii-np.diff(centers)[0]**2)/(2*radii.prod())
    effective=a*s(ell)/s(a)
    flat_log=np.log((effective+a)/(effective-a))
    assert abs(np.cosh(flat_log)-inversive)<3e-14
    return dict(gradient=B,radii=list(radii),center_shift=float(np.diff(centers)[0]),
                area=4*np.pi*s(ell)**2,volume=volume(ell),effective_flat_radius=effective)


def main():
    rows=[]
    with threadpool_limits(limits=1):
        for i,o,n,l in [(12,20,144,46),(24,40,192,50),(36,60,288,50),
                         (8,24,144,32),(16,48,192,35),(24,72,288,35),
                         (16,48,384,45),(24,40,384,62)]:
            row=radial_run(i,o,n,l)
            rows.append(row)
            print(i,o,n,row['ratio'],row['continuum_ratio'],flush=True)
        wall=radial_run(16,48,192,35,False)
        hyper=[stationary_geometry(1.,eps,b) for eps in (.2,.5,.8) for b in (0.,.001,.01,.2)]
    Path(__file__).with_name('radial.json').write_text(json.dumps(dict(partial_waves=rows,
        hyperbolic_geometry=hyper,finite_s_wave_control=wall),indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    main()
