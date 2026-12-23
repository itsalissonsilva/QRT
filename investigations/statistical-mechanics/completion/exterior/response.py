"""Static response of a Wilson sea to an exterior local energy source."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.special import entr, roots_legendre
from threadpoolctl import threadpool_limits


HERE=Path(__file__).resolve().parent
pauli=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
GAMMA=np.array([np.kron(pauli[0],s) for s in pauli]+[np.kron(pauli[2],np.eye(2))])
IDENTITY=np.eye(4)


def sites(period):
    g=np.arange(period)-period//2
    pts=np.array(np.meshgrid(g,g,g,indexing="ij")).reshape(3,-1).T
    return pts[(pts[:,0]%2==pts[:,1]%2)&(pts[:,1]%2==pts[:,2]%2)]


def band(period):
    q=2*np.pi*np.arange(period)/period
    x,y,z=np.meshgrid(q+np.pi/period,q,q,indexing="ij",sparse=True)
    cx,cy,cz=np.cos(x),np.cos(y),np.cos(z)
    terms=np.stack([-np.sin(x)*cy*cz,-cx*np.sin(y)*cz,-cx*cy*np.sin(z),
                    .5*(1-cx*cy*cz)],axis=0)
    e=np.linalg.norm(terms,axis=0)
    return e,terms/e


def blocks(kernels,d,period):
    idx=tuple(np.moveaxis(d%period,-1,0))
    phase=np.exp(1j*np.pi*d[...,0]/period)
    return np.einsum("a...,ast->...st",kernels[(slice(None),*idx)]*phase,
                     np.concatenate(([IDENTITY],GAMMA)))


def lookups(period,regions,source,order):
    e,unit=band(period)
    ref=np.concatenate([np.ones_like(e)[None],-unit])*.5
    kernel=np.fft.ifftn(ref,axes=(1,2,3))
    pts=sites(period)
    responses=[]
    for center,radius in regions:
        points=pts[np.linalg.norm(pts-center,axis=1)<radius]
        d=points[:,None,:]-points[None,:,:]
        dim=4*len(points)
        cov=blocks(kernel,d,period).transpose(0,2,1,3).reshape(dim,dim)
        occ,u=eigh(cov,driver="evd")
        # Compare two roundoff cutoffs. The source and ball have disjoint support.
        modular=[]
        for floor in [1e-11,1e-13]:
            pr=np.clip(occ,floor,1-floor)
            modular.append((u*(np.log1p(-pr)-np.log(pr)))@u.conj().T)
        separations=points-source
        distance=np.linalg.norm((separations+period//2)%period-period//2,axis=1).min()
        assert distance>np.sqrt(3)
        responses.append(dict(center=np.asarray(center).tolist(),radius=radius,stations=len(points),
                              separation=float(distance),offsets=separations,modular=modular,flux=np.zeros(2)))
    nodes,weights=roots_legendre(order)
    # Compactify Euclidean time without truncating its upper tail.
    for v,w in zip(nodes,weights):
        t=(1+v)/(1-v)
        exp=np.exp(-e*t)
        scales=np.stack([exp,exp*e])
        transformed=np.fft.ifftn(scales[:,None]*ref,axes=(-3,-2,-1))
        for row in responses:
            minus,em=[blocks(k,row["offsets"],period).reshape(-1,4) for k in transformed]
            pos=[]
            for k in transformed:
                # P_+ has the same identity coefficient and opposite Dirac vector.
                pos.append(blocks(k*np.array([1,-1,-1,-1,-1])[:,None,None,None],
                                  row["offsets"],period).reshape(-1,4))
            for i,logarithm in enumerate(row["modular"]):
                integrand=np.vdot(minus,logarithm@pos[1])-np.vdot(em,logarithm@pos[0])
                row["flux"][i]+=2*w/(1-v)**2*integrand.real
    for row in responses:
        row.pop("modular")
        row.pop("offsets")
        row["slopes"]=row.pop("flux").tolist()
        d=np.linalg.norm(source-np.array(row["center"]))
        row["continuum_infinite_space_point_cell"]=4*np.pi**3*(2/np.pi**4)*row["radius"]**4/(15*d*(d*d-row["radius"]**2)**3)
    return dict(period=period,source=source.tolist(),quadrature_order=order,balls=responses)


def dense_compare():
    period=8
    source=np.array([-4,0,0])
    points=sites(period)
    iy=int(np.flatnonzero((points==source).all(axis=1))[0])
    e,unit=band(period)
    counts=len(points)
    gram=np.fft.ifftn(np.concatenate([np.zeros_like(e)[None],unit*e]),axes=(1,2,3))
    h=blocks(gram,points[:,None,:]-points[None,:,:],period).transpose(0,2,1,3).reshape(4*counts,-1)
    mask=np.repeat(np.arange(counts)==iy,4)
    local=(mask[:,None]*h+h*mask)/2
    idx=np.flatnonzero(np.repeat(np.linalg.norm(points,axis=1)<1.9,4))
    def entropy(s):
        vals,u=eigh(h-s*local,subset_by_index=[0,2*counts-1],driver="evr")
        assert vals[-1]<0
        sub=u[idx,:]
        p=np.linalg.eigvalsh(sub@sub.conj().T)
        return (entr(p)+entr(1-p)).sum()
    reference=lookups(period,[(np.zeros(3),1.9)],source,42)["balls"][0]["slopes"][-1]
    data=[]
    for s in [.004,.001,.0005]:
        sm,sp=entropy(-s),entropy(s)
        slope=(sp-sm)/(2*s)
        data.append(dict(source_step=s,minus=sm,plus=sp,entropy_derivative=slope))
    np.testing.assert_allclose(data[-1]["entropy_derivative"],reference,atol=8e-10)
    return dict(period=period,source=source.tolist(),modular_derivative=reference,differences=data)


def continuum():
    # Test the Euclidean stress-tensor integral before doing the ball integral.
    def stress(t,d):
        length=d*d+t*t
        return ((1-2*t*t/length)**2-.25)/length**4
    tau=2*quad(stress,0,np.inf,args=(1.,),epsabs=1e-13)[0]
    np.testing.assert_allclose(tau,np.pi/8,rtol=2e-13)
    def ball_kernel(R,d):
        raw=quad(lambda r:r*(R**2-r*r)/(2*R)*((d-r)**-5-(d+r)**-5),
                 0,R,epsabs=1e-14)[0]*2*np.pi/(5*d)
        exact=4*np.pi*R**4/(15*d*(d*d-R*R)**3)
        np.testing.assert_allclose(raw,exact,rtol=2e-13)
        return exact
    rows=[]
    # A compact smooth nonnegative source, f(y)=(1-|y-y0|²/l²)^4_+.
    # In this test all dimensions and the wavelength are rescaled together.
    for scale in (1.,3.,8.):
        for cr,ratio in [(0.,1.),(.5,.875)]:
            radius=scale*ratio
            center=cr*scale
            length=.5*scale
            dist=2.5*scale-center
            def radial(s):
                angular=quad(lambda mu:ball_kernel(radius,np.sqrt(dist*dist+s*s+2*dist*s*mu)),
                             -1,1,epsabs=1e-13)[0]
                return 2*np.pi*s*s*(1-(s/length)**2)**4*angular
            susceptibility=2*np.pi*tau*quad(radial,0,length,epsabs=1e-14)[0]
            rows.append(dict(scale=scale,radius=radius,center=center,
                             modular_rate_per_CT=susceptibility,proper_area_rate=0.))
    np.testing.assert_allclose([x["modular_rate_per_CT"] for x in rows[::2]],rows[0]["modular_rate_per_CT"])
    np.testing.assert_allclose([x["modular_rate_per_CT"] for x in rows[1::2]],rows[1]["modular_rate_per_CT"])
    return dict(time_kernel_at_unit_separation=tau,balls=rows)


def run(quick=False):
    origin=np.zeros(3)
    direct=dense_compare()
    scans=[]
    for period in ([16] if quick else [16,24,32,40]):
        balls=[(origin,2.3),(np.array([0,2,0]),2.7)]
        source=np.array([6,0,0])
        scans.append(lookups(period,balls,source,28))
    if not quick:
        refined=lookups(24,balls,source,44)
        np.testing.assert_allclose([r["slopes"] for r in refined["balls"]],
                                   [r["slopes"] for r in scans[1]["balls"]],rtol=1e-6,atol=2e-12)
        scans.append(refined)
    return dict(continuum=continuum(),direct=direct,scans=scans)


if __name__=="__main__":
    with threadpool_limits(limits=1):
        result=run()
    (HERE/"results.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(result["direct"],[(r["period"],[b["slopes"][-1] for b in r["balls"]]) for r in result["scans"]])
