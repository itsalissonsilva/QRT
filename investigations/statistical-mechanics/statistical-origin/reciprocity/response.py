"""Static reciprocal response of the occupied, strain-dependent BCC Wilson model."""
import json
import sys
from itertools import product
from pathlib import Path

import numpy as np
from scipy.linalg import eigh, eigvalsh
from scipy.optimize import brentq
from scipy.special import spherical_jn, entr
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]/"../emergent-geometry/collective-geometry"/"strain"))
from occupied import band, momenta, one_edge, D, SPRING, COUPLING

SX = np.array([[0,1],[1,0]])
SY = np.array([[0,-1j],[1j,0]])
SZ = np.diag([1,-1])
GAMMA = np.array([np.kron(SX,g) for g in [SX,SY,SZ]]+[np.kron(SZ,np.eye(2))])
BETA = GAMMA[3]


def vertices(k,q):
    a,b = band(k),band(k+[q,0,0])
    ea,eb = np.linalg.norm(a,axis=1),np.linalg.norm(b,axis=1)
    phase=(k+[q/2,0,0])@D.T
    v=np.column_stack((-np.sin(phase)@D/4,.5*(np.cos(q/2)-np.cos(phase).mean(axis=1))))
    return ea,eb,a/ea[:,None],b/eb[:,None],v


def equilibrium(n):
    k=momenta(n)
    energy=-2*np.mean(np.linalg.norm(band(k),axis=1))
    s=brentq(lambda t:12*SPRING*t+COUPLING*np.cos(t)*energy,0,.5)
    return k,s,energy


def response(n,wave_index,radius=None):
    k,s,h0=equilibrium(n)
    q=2*np.pi*wave_index/n
    gain=1+COUPLING*np.sin(s)
    gp=COUPLING*np.cos(s)
    stiffness=36*SPRING-COUPLING*np.sin(s)*h0
    ea,eb,a,b,v=vertices(k,q)
    w=np.broadcast_to([0,0,0,1],v.shape)
    dot=lambda x,y:(x*y).sum(axis=1)
    def kubo(x,y):
        num=(1+dot(a,b))*dot(x,y)-dot(a,x)*dot(b,y)-dot(a,y)*dot(b,x)
        return float(np.mean(2*num/(gain*(ea+eb))))
    hh,hm,mm=kubo(v,v),kubo(v,w),kubo(w,w)
    relaxed=stiffness-gp**2*hh
    assert relaxed>0
    sigma=-gp*hm/relaxed
    spin_response=mm-gp*hm*sigma
    bond_response=hm-gp*hh*sigma
    gain_response=gp*sigma
    # Diagonal rod metric at each site averages the four directed port gains.
    price_filter=np.cos(q/2)
    scalar_response=-4*gain*q*q*gain_response*price_filter
    rho=gain**4*bond_response/4
    row=dict(grid=n,wave_index=wave_index,q=q,s=s,gain=gain,gain_derivative=gp,
             clamped_stiffness=stiffness,relaxed_stiffness=relaxed,
             clamped_bond_bond=hh,clamped_bond_mass=hm,clamped_mass_mass=mm,
             strain_from_mass=sigma,mass_from_pressure=-gp*hm/relaxed,
             mass_from_mass=spin_response,bond_energy_from_mass=bond_response,
             rod_gain_from_mass=gain_response,scalar_curvature_from_mass=scalar_response,
             reference_energy_density_from_mass=rho,curvature_over_density=scalar_response/rho,
             eta_required_if_continuum_stress=4*np.pi*rho/scalar_response)
    np.testing.assert_allclose(stiffness*sigma,-gp*bond_response,atol=2e-14)
    if radius is not None:
        points=np.array([p for p in product(range(-int(radius),int(radius)+1),repeat=3)
                         if p[0]%2==p[1]%2==p[2]%2 and np.linalg.norm(p)<radius])
        def matrix(vec):
            return np.einsum("ka,aij->kij",vec,GAMMA)
        p=(np.eye(4)-matrix(a))/2
        pb=(np.eye(4)-matrix(b))/2
        potential=matrix(gain_response*v-w)
        dp=-((np.eye(4)-pb)@potential@p+pb@potential@(np.eye(4)-p))/(2*gain*(ea+eb)[:,None,None])
        delta=points[:,None]-points[None,:]
        dif,inv=np.unique(delta.reshape(-1,3),axis=0,return_inverse=True)
        phase=np.exp(1j*(dif@k.T))/len(k)
        def restrict(m):
            return (phase@m.reshape(len(k),16))[inv].reshape(len(points),len(points),4,4)
        area0=4*np.pi*(radius/gain)**2
        avg=3*spherical_jn(1,q*radius)/(q*radius)
        surface=spherical_jn(0,q*radius)
        darea=-2*area0*(surface-avg)*gain_response*price_filter/gain
        c=restrict(p).transpose(0,2,1,3).reshape(4*len(points),-1)
        da=(np.exp(1j*q*points[:,0])[:,None,None,None]*restrict(dp)).transpose(0,2,1,3).reshape(c.shape)
        dc=da+da.conj().T
        ev,u=eigh(c)
        assert ev.min()>0 and ev.max()<1
        ds=np.dot(np.log1p(-ev)-np.log(ev),np.diag(u.conj().T@dc@u).real)
        row["ball"]=dict(radius_material=radius,stations=len(points),central_modular_slope=ds,
                         compensated_uniform_gain=-avg*gain_response*price_filter,
                         first_order_fixed_volume_area=darea,required_eta=-ds/darea)
    return row


def real_space(j,pressure,n=4,read_ball=False):
    _,s,_=equilibrium(n)
    sites=np.array([p for p in product(range(n),repeat=3) if p[0]%2==p[1]%2==p[2]%2])
    size=len(sites)
    idx={tuple(x):i for i,x in enumerate(sites)}
    q=2*np.pi/n
    edges=[]
    for i,x in enumerate(sites):
        for d in D:
            y=x+d
            ids=np.r_[4*i:4*i+4,4*idx[tuple(y%n)]:4*idx[tuple(y%n)]+4]
            op=one_edge(d).copy()
            twist=(-1.)**int((y//n).sum())
            op[:4,4:]*=twist
            op[4:,:4]*=twist
            edges.append((np.ix_(ids,ids),op,np.cos(q*(x[0]+.5))))
    mass=np.kron(np.diag(np.cos(q*sites[:,0])),BETA)
    def measure(strain):
        h=-j*mass.copy().astype(complex)
        dh=np.zeros_like(h)
        for ids,op,co in edges:
            e=s+strain*co
            h[ids]+=(1+COUPLING*np.sin(e))*op
            dh[ids]+=COUPLING*np.cos(e)*co*op
        _,u=eigh(h,subset_by_index=[0,2*size-1])
        state=u@u.conj().T
        force=36*SPRING*strain+2*np.trace(state@dh).real/size-pressure
        observed_mass=2*np.trace(state@mass).real/size
        value=0.
        if read_ball:
            centered=(sites+n//2)%n-n//2
            keep=np.flatnonzero(np.repeat(np.linalg.norm(centered,axis=1)<1.83,4))
            eig=eigvalsh(state[np.ix_(keep,keep)])
            value=float(np.sum(entr(eig)+entr(1-eig)))
        return force,observed_mass,value
    strain=brentq(lambda v:measure(v)[0],-.05,.05,xtol=1e-14)
    return np.r_[strain,measure(strain)[1:]]


def main():
    with threadpool_limits(limits=1):
        runs=[response(32,m,1.83) for m in (1,2,3,4,6)]
        runs += [response(n,1) for n in (16,24,48,64)]
        row=response(4,1)
        checks=[]
        for step in (.002,.0005):
            d1=(real_space(step,0)-real_space(-step,0))/(2*step)
            d2=(real_space(0,step)-real_space(0,-step))/(2*step)
            np.testing.assert_allclose([d1[0],d2[1]],
                                       [row["strain_from_mass"],row["mass_from_pressure"]],atol=2e-7)
            np.testing.assert_allclose(d1[1],row["mass_from_mass"],rtol=1e-5)
            checks.append(dict(step=step,strain_from_mass=d1[0],mass_from_pressure=d2[1],
                               mass_from_mass=d1[1],strain_from_pressure=d2[0]))
        step=.0001
        center=response(8,1,1.83)["ball"]["central_modular_slope"]
        finite=(real_space(step,0,8,True)[2]-real_space(-step,0,8,True)[2])/(2*step)
        np.testing.assert_allclose(finite,center,rtol=1e-6)
        data=dict(approach="Clamped sea with adiabatic static relaxation",scans=runs,
                  ball_check_period_8=dict(modular_slope=center,central_entropy_difference=finite,step=step),
                  direct_torus_prediction=row,independent_real_space=checks)
    (HERE/"results.json").write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print("Reciprocal derivatives on the real torus:",checks[-1])
    for r in runs[:5]:
        print(r["q"],r["curvature_over_density"],r["ball"]["central_modular_slope"],
              r["ball"]["required_eta"])


if __name__=="__main__":
    main()
