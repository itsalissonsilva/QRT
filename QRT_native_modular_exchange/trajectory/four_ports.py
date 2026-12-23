"""Check the anchored proper ball with the measured four-forward-port Gram."""
import json
from itertools import product
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp,solve_bvp
from scipy.optimize import brentq
from threadpoolctl import threadpool_limits

from response import BMAX,PHASE,R,GAP,geometry,flat_density


HERE=Path(__file__).resolve().parent
ROT = np.array([[1.,0,0],[0,1/np.sqrt(2),1/np.sqrt(2)],[0,1/np.sqrt(2),-1/np.sqrt(2)]])


def gains(x,b,a):
    j=1+b*x
    return np.array([j,j+b*a/2,j-b*a/2])


def inspect(phase,a,order):
    b=BMAX*np.sin(phase)
    mu,w=np.polynomial.legendre.leggauss(order)
    ang=np.arange(2*order)*np.pi/order
    mu,phi=np.meshgrid(mu,ang,indexing="ij")
    weights=np.broadcast_to(w[:,None]*np.pi/order,mu.shape).ravel()
    mu,phi=mu.ravel(),phi.ravel()
    def direction(u,p):
        t=np.sqrt(1-u*u)
        return [u,t*np.cos(p),t*np.sin(p)]
    eps=1e-5
    dirs=np.concatenate([direction(mu+dm,phi+dp) for dm,dp in
                         [(0,0),(eps,0),(-eps,0),(0,eps),(0,-eps)]],axis=1)
    momenta=dirs/gains(0.,b,a)[:,None]
    init=np.vstack((np.zeros_like(momenta),momenta))
    def rhs(t,v):
        y=v.reshape(init.shape)
        g=gains(y[0],b,a)
        return np.vstack((g*g*y[3:],-b*(g*y[3:]**2).sum(axis=0),np.zeros_like(y[1:3]))).ravel()
    sol=solve_ivp(rhs,(0,R+GAP),init.ravel(),method="DOP853",dense_output=True,rtol=2e-10,atol=1e-12)
    assert sol.success
    def integrate(ell):
        xy,mp,mm,pp,pm=np.hsplit(sol.sol(ell).reshape(init.shape)[:3],5)
        n=np.cross(((pp-pm)/(2*eps)).T,((mp-mm)/(2*eps)).T).T
        g=gains(xy[0],b,a)
        den=1/np.prod(g,axis=0)
        vol=(.5*(xy[1:]*n[1:]).sum(axis=0)*den)@weights
        area=(np.linalg.norm(g*n,axis=0)*den)@weights
        return vol,area
    target=4*np.pi*R**3/3
    ell=brentq(lambda t:integrate(t)[0]-target,.98*R,1.02*R,xtol=1e-13)
    v,area=integrate(ell)
    # Verify whether the limiting-rod masks used by the native tick runs
    # coincide with actual forward-port distances on this registration.
    base=geometry(phase)
    offset=a*np.array([.125,.274,.355])
    stations=np.array([p for p in product(range(-4,5),repeat=3) if p[0]%2==p[1]%2==p[2]%2])
    xyz=stations*a+offset
    changed=[]
    for i,s in enumerate([-GAP/2,0,GAP/2]):
        rad=ell+s
        # Ellipticity bounds on this patch include every possible changed site.
        smooth=2*np.arcsinh(b*np.linalg.norm(xyz,axis=1)/(2*np.sqrt(1+b*xyz[:,0])))/b
        inside=smooth<base["proper_radius"]+s
        candidates=np.flatnonzero(abs(smooth-rad)<.035)
        alt=inside.copy()
        for k in candidates:
            end=ROT@xyz[k]
            ss=np.linspace(0,1,6)
            path=np.vstack((end[:,None]*ss,np.broadcast_to(end[:,None]/gains(0.,b,a)[:,None]**2,(3,len(ss)))))
            def path_rhs(s,z):
                g=gains(z[0],b,a)
                return np.vstack((g*g*z[3:],-b*(g*z[3:]**2).sum(axis=0),np.zeros_like(z[1:3])))
            bc=lambda left,right:np.r_[left[:3],right[:3]-end]
            solution=solve_bvp(path_rhs,bc,ss,path,tol=1e-7)
            assert solution.success
            d=np.linalg.norm(gains(0.,b,a)*solution.y[3:,0])
            alt[k]=d<rad
        changed.append(dict(count=int(alt.sum()),symmetric_difference=int(np.sum(alt!=inside)),
                            native_indices=stations[alt].tolist()))
    return dict(phase=phase,spacing=a,order=order,proper_radius=ell,proper_volume=v,
                proper_area=area,masks=changed,smooth_area=base["area"])


if __name__=="__main__":
    with threadpool_limits(limits=1):
        data=[]
        for order,step in [(10,2*np.pi/384),(16,2*np.pi/384),(16,2*np.pi/768),(16,.001)]:
            rows=[inspect(PHASE+s*step,.25,order) for s in [-1,0,1]]
            rate=(rows[2]["proper_area"]-rows[0]["proper_area"])/(2*step)
            display=[[s["symmetric_difference"] for s in r["masks"]] for r in rows]
            print(order, rate, flat_density(.25)*rate, display,flush=True)
            stable=[all(rows[0]["masks"][i]["native_indices"]==other["masks"][i]["native_indices"]
                        for other in rows[1:]) for i in range(3)]
            data.append(dict(angular_order=order,phase_step=step,area_rate=rate,area_term=flat_density(.25)*rate,
                             fixed_native_masks=stable,readings=rows))
        assert abs(data[1]["area_rate"]-data[0]["area_rate"])<1e-7
    (HERE/"four_ports.json").write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")
