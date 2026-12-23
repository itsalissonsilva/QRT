"""Flat rotor calibration, exact registered BCC link derivatives and anisotropic priced balls."""
import json
from pathlib import Path
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import eye
from scipy.sparse.linalg import expm_multiply
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"native"))
from locked import G, PORT, instruments, mathieu


def flat_slabs(alpha):
    """Independent pure-state, two-sided angular pulse readout on flat slabs."""
    half=int(np.ceil(10*np.sqrt(alpha)))
    ell,cosine,generators=instruments(half)
    _,basis=eigh_tridiagonal(ell**2/(2*alpha**2),np.full(2*half,-.5),select="i",select_range=(0,0))
    gain=eye(len(ell))+G*cosine
    rows=[]
    for eps in (.002,.001):
        read=[]
        for angle in [-eps,eps]:
            state=expm_multiply(angle*generators[0],basis[:,0])
            p=state**2
            jj=np.linalg.norm(gain@state)
            # Planar slabs: fixed material face area one, normal separation chosen by volume;
            # unit total material area after dividing by the number of faces. Angular
            # average of four inherited crossing densities in units c0 gives two.
            read.append(dict(rotor_conditional=2*np.sum(xlogy(p,p)),proper_area=jj**-2,gain=jj,
                             separation_for_unit_volume=jj**3))
        est=(read[1]['rotor_conditional']-read[0]['rotor_conditional'])/(read[1]['proper_area']-read[0]['proper_area'])
        rows.append(dict(pulse=eps,readouts=read,eta_in_units_of_c0=est))
    return rows


def quadrature(a,b,n):
    x,w=leggauss(n)
    return .5*((b-a)*x+(a+b)),.5*(b-a)*w


def frame(unit):
    p=np.array([0.,0.,1.]) if abs(unit[2])<.95 else np.array([1.,0.,0.])
    v=np.cross(unit,p)
    v=v/np.linalg.norm(v)
    return v,np.cross(unit,v)


def disk_circle(unit, n=32):
    u,v=frame(unit)
    angle=2*np.pi*np.arange(n)/n
    return np.cos(angle)[:,None]*u+np.sin(angle)[:,None]*v


def sky(unit,lo=-1.,hi=1.,n=18):
    mu,weights=quadrature(lo,hi,n)
    circle=disk_circle(unit,2*n)
    directions=(mu[:,None,None]*unit+np.sqrt(1-mu**2)[:,None,None]*circle[None,:,:]).reshape(-1,3)
    return directions,np.repeat(weights*2*np.pi/len(circle),len(circle))


SIGNS=PORT[:,0]*PORT[:,2]
def gain_source(x, kind):
    x=np.asarray(x)
    if kind=="radial":
        base=(x*x).sum(axis=-1)-.6
        return base[...,None]*np.ones(4)
    if kind=="flat":
        return np.ones(x.shape[:-1]+(4,))
    if kind=="shear" or kind=="reversed":
        sign=1 if kind=="shear" else -1
        return (sign*x[...,0]*x[...,2])[...,None]*SIGNS
    raise ValueError(kind)


def perturbation(x,kind):
    return np.einsum("...e,ei,ej->...ij",gain_source(x,kind),PORT,PORT)/4


def rays(n,c,R,kind):
    # Tangent of material radius of the geodesic sphere at fixed proper volume.
    r,w=quadrature(0,R,5)
    s=np.sum([wr*np.einsum("...i,...ij,...j->...",n,perturbation(c+u*n,kind),n) for u,wr in zip(r,w)],axis=0)
    if kind=="radial":
        fmean=np.dot(c,c)+3*R*R/5-.6
        optical_mean=R*(np.dot(c,c)-.6+R*R/3)
        constant=R*fmean-optical_mean
    elif kind=="flat":
        constant=0.
    else:
        constant=(-1 if kind=="shear" else 1)*2*R**3/45
    return s+constant,constant


def price_gram(x,kind,amplitude,j):
    gains=j*(1+amplitude*gain_source(x,kind))
    resist=1/gains
    diag=np.eye(4)*resist[...,None,:]
    star=diag-resist[...,None,:]*resist[...,:,None]/resist.sum(axis=-1)[...,None,None]
    P=np.einsum("ia,...ij->...aj",PORT,star)
    return (P@P.swapaxes(-1,-2))/4


def priced_geometry(c,R,kind,j):
    axis=np.array([0.,0.,1.])
    n,w=sky(axis,n=20)
    rshift,_=rays(n,c,R,kind)
    # First variations of full price area and volume on the actual moving cut.
    hdot=(price_gram(c+R*n,kind,1e-5,j)-price_gram(c+R*n,kind,-1e-5,j))*j*j/(2e-5)
    surf=.5*R*R/j**2*w@(np.trace(hdot,axis1=-2,axis2=-1)-np.einsum("ni,nij,nj->n",n,hdot,n))
    transport=2*R/j**2*(w@rshift)
    r,rw=quadrature(0,R,8)
    vol=-sum(rr**2*ww*(w@np.trace(perturbation(c+rr*n,kind),axis1=-2,axis2=-1)) for rr,ww in zip(r,rw))
    vmove=R**2*(w@rshift)
    return dict(intrinsic_area=surf,transport_area=transport,area=surf+transport,
                volume_slope=(vol+vmove)/j**3,
                analytic_area=(8*np.pi*R**4/(15*j*j)*{"shear":1,"reversed":-1,"radial":-6,"flat":0}[kind]))


def link_counts(c,R,d,kind):
    rho=1/(4*(d/np.sqrt(3))**3)
    cut_integrals=[]; transport=[]
    for e,port in enumerate(PORT):
        axis=port/np.sqrt(3)
        dirs,ww=sky(axis,-d/(2*R),d/(2*R))
        motion=2*rho*R*R*(ww@rays(dirs,c,R,kind)[0])
        circle=disk_circle(axis)
        # Midpoints of links with opposite endpoint membership. Transverse cylindrical
        # coordinates give two signed axial intervals even on grazing chords shorter than d.
        total=0.
        for lo,hi in ((0.,d/2),(d/2,R)):
            H,HW=quadrature(lo,hi,8)
            for h,hw in zip(H,HW):
                z,zw=quadrature(abs(h-d/2),h+d/2,5)
                base=c+np.sqrt(R*R-h*h)*circle
                for zz,wwz in zip(z,zw):
                    val=gain_source(base+zz*axis,kind)[:,e]+gain_source(base-zz*axis,kind)[:,e]
                    total+=2*np.pi*h*hw*wwz*val.mean()
        cut_integrals.append(float(rho*total))
        transport.append(float(motion))
    return np.array(cut_integrals),np.array(transport)


def geodesic_check(c,R,kind):
    # Rescale the background clocked rod units to J0=1 for ODE integration.
    n=np.array([[.6,0,.8],[1.,0,0],[0,0,1.],[-1,1,1.]])
    n=n/np.linalg.norm(n,axis=1)[:,None]
    expected,ds=rays(n,c,R,kind)
    def run(eps,n0):
        def A(x):
            return np.eye(3)+eps*perturbation(x,kind)
        def ode(_,y):
            x,p=y[:3],y[3:]
            a=A(x)
            grads=np.array([(A(x+1e-4*e)-A(x-1e-4*e))/(2e-4) for e in np.eye(3)])
            return np.r_[a@(a@p),-np.einsum("i,xij,j->x",a@p,grads,p)]
        p=np.linalg.solve(A(c),n0)
        xy=solve_ivp(ode,(0.,R+eps*ds),np.r_[c,p],rtol=1e-11,atol=1e-13).y[:3,-1]
        return np.linalg.norm(xy-c)
    delta=1e-4
    observed=np.array([(run(delta,v)-run(-delta,v))/(2*delta) for v in n])
    return dict(expected_radius_slopes=expected.tolist(),shot_radius_slopes=observed.tolist(),
                max_error=float(np.max(abs(observed-expected))))


def main():
    with threadpool_limits(1):
        local=mathieu(16)
        j=local['gain_rms']; s0=local['seam_entropy']
        # Response under the same elementary angular dilation, calibrated before all curved balls.
        tr=local['sources'][0]
        chi=j*tr['entropy']/tr['gain_rms']
        slabs=flat_slabs(16)
        eta0=(4*slabs[1]["eta_in_units_of_c0"]-slabs[0]["eta_in_units_of_c0"])/3
        assert abs(eta0/(j*j*chi)-1)<1e-8
        rows=[]
        for name,centre,R in [("radial",[0,0,0],1.),("radial",[.2,0,-.3],1.),
                ("radial",[0,0,0],1.3),("shear",[0,0,0],1.),("shear",[.2,0,-.3],1.),
                ("shear",[.4,.1,.22],1.3),("reversed",[.2,0,-.3],1.),("flat",[0,0,0],1.)]:
            c=np.array(centre,dtype=float)
            geom=priced_geometry(c,R,name,j)
            assert abs(geom["area"]-geom["analytic_area"])<1e-7 and abs(geom["volume_slope"])<1e-10
            for a in (.1,.05,.025):
                # Report per unit c0=station_density * physical edge length.
                d=np.sqrt(3)*a
                c0=d/(4*a**3)
                eta=c0*eta0
                intrinsic,motion=link_counts(c,R,d,name)
                stat=-chi*sum(intrinsic)-s0*sum(motion)
                ratio=stat/(eta*geom["area"]) if abs(geom["area"])>1e-8 else None
                rows.append(dict(source=name,center=centre,radius=R,a=a,absolute_eta_flat=eta,
                       geometry=geom,completion_intrinsic=-chi*sum(intrinsic),
                       completion_from_transport=-s0*sum(motion),rotor_completion=stat,
                       predicted_completion=eta*geom['area'],curvature_price=-geom['area']/(2*np.pi),
                       defect=stat-eta*geom['area'],measured_ratio=ratio,
                       cut_gain_by_port=intrinsic.tolist(),change_of_seams_by_port=motion.tolist()))
        checks={typ:geodesic_check(np.array([.16,0,-.22]),1.,typ) for typ in ("shear","radial","flat")}
        assert max(x["max_error"] for x in checks.values())<1e-6
        shear_target=-1.25-s0/(3*chi)
        for row in rows:
            if row["a"]==.025 and row["source"]=="shear":
                assert abs(row["measured_ratio"]-shear_target)<.005
        out=dict(alpha=16,J0=j,one_end_entropy=s0,flat_entropy_log_gain_derivative=chi,
                 flat_slab_calibration=slabs,flat_eta_in_units_of_c0=eta0,
                 sign_conventions="Conditional exterior entropy of pure paired rotors; orientation-averaged flat slab gain calibration.",
                 analytic_shear_to_flat_ratio=shear_target,rows=rows,geodesic_checks=checks)
        Path(__file__).with_name("balls.json").write_text(json.dumps(out,indent=2)+"\n")
        for r in rows[2::3]:
            print(r["source"],r["center"],r["radius"],r["geometry"]["area"],r["measured_ratio"])
        print("flat slope, shear ratio",chi,shear_target)


if __name__=="__main__":
    main()

