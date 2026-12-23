"""Signed restriction-measure layer cake. Synthetic edges, not a Regge realization."""
from pathlib import Path
import json
import numpy as np
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parents[1]


def inside_bounds(p, q, radius):
    d = q-p
    aa = float(d@d)
    bb = float(2*p@d)
    cc = float(p@p-radius*radius)
    disc = bb*bb-4*aa*cc
    if disc <= 0:
        return 0., 0.
    lo = max(0., (-bb-np.sqrt(disc))/(2*aa))
    hi = min(1., (-bb+np.sqrt(disc))/(2*aa))
    return (lo, hi) if hi > lo else (0., 0.)


def main():
    ell = 1.
    edges = [
        ([-1.4,.1,0], [1.2,.1,0], .41),
        ([-.7,-.6,.2], [.7,.6,.2], -.27),
        ([.15,.15,.15], [.95,.15,.15], .19),
        ([1.1,-.3,0], [1.3,.7,0], -.13),
        ([0,0,-1.4], [0,0,-.2], .32),
    ]
    edges = [(np.array(p,float),np.array(q,float),e) for p,q,e in edges]
    rows=[]
    direct=0.
    for p,q,deficit in edges:
        d=q-p
        length=float(np.linalg.norm(d))
        lo,hi=inside_bounds(p,q,ell)
        # Integral of (ell²-|p+td|²)/(2ell), analytically.
        primitive=lambda t: ((ell**2-p@p)*t-(p@d)*t*t-(d@d)*t**3/3)/(2*ell)
        val=length*(primitive(hi)-primitive(lo))
        direct += deficit*val
        rows.append(dict(p=p.tolist(),q=q.tolist(),deficit=deficit,
                         full_length=length,clipped_length=length*(hi-lo),
                         weighted_length=val, weighted_contribution=deficit*val))
    def qball(radius):
        total=0.
        for p,q,e in edges:
            lo,hi=inside_bounds(p,q,radius)
            total += e*np.linalg.norm(q-p)*(hi-lo)
        return float(total)
    layer,quaderr=quad(lambda s:s*qball(s)/ell,0,ell,epsabs=1e-11,
                      epsrel=1e-11,limit=500)
    assert abs(layer-direct)<2e-9
    refinements=[]
    for count in (32,64,128,256,512,1024):
        ss=(np.arange(count)+.5)*ell/count
        estimate=ell/count*sum(s*qball(s)/ell for s in ss)
        refinements.append(dict(samples=count, layer_value=estimate,
                                absolute_error=abs(estimate-direct)))
    midpoint=0.
    for p,q,e in edges:
        mid=(p+q)/2
        midpoint += e*np.linalg.norm(q-p)*max(ell**2-mid@mid,0)/(2*ell)
    artificial_boundary = .2
    # Example extraneous area term b(s)=.2*s² in recomputed cut-region action.
    contaminated=layer+artificial_boundary*ell**3/4
    assert abs(midpoint-direct)>1e-3 and abs(contaminated-direct)>.01
    res=dict(status="passed", scope="synthetic signed edge measures; no metric realization claimed",
             ell=ell, edges=rows, direct_weighted_integral=direct,
             nested_integral=layer, quadrature_error_estimate=quaderr,
             spectral_weighted_value=direct/(2*np.pi),
             midpoint_value=midpoint, boundary_contaminated_value=contaminated,
             refinements=refinements,
             radius_relabeling=dict(original=1/3,relabel_s_squared=1/4),
             derivative_control=[dict(a=a,uniform_bound=a,derivative_at_zero=1/a)
                                 for a in (.1,.05,.025,.0125)])
    (ROOT/"data/nested_curvature.json").write_text(json.dumps(res,indent=2)+"\n")
    print(json.dumps(dict(direct=direct,layer=layer,error=abs(direct-layer))))


if __name__ == "__main__":
    main()
