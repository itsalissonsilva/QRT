"""Independent spacelike and characteristic stress measurements for two Maxwell photons."""
import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss


def node_rule(n,a,b):
    x,w=leggauss(n)
    return a+(b-a)*(x+1)/2, (b-a)*w/2


def directions(n):
    z,w=node_rule(n,-1,1)
    phi=np.pi*(np.arange(2*n)+.37)/n
    x=np.sqrt(1-z[:,None]**2)*np.cos(phi)
    y=np.sqrt(1-z[:,None]**2)*np.sin(phi)
    norms=np.stack([x,y,np.broadcast_to(z[:,None],x.shape)],axis=-1)
    measure=np.broadcast_to(w[:,None]*np.pi/n,x.shape)
    return norms.reshape(-1,3),measure.ravel()


def modes():
    # Distinct momenta give orthogonal normalized photon modes in a 2pi box.
    first=[((1,2,0),(0,0,1),.8), ((1,0,2),(0,1,0),.6j)]
    second=[((-1,1,2),(1,1,0),1/np.sqrt(2)), ((2,-1,1),(1,2,0),np.exp(.3j)/np.sqrt(2))]
    return first,second


def receiver(spec, velocity, center, time):
    v=np.asarray(velocity)
    gamma=1/np.sqrt(1-v@v)
    rows=[]
    for k,pol,amplitude in spec:
        k=np.asarray(k,dtype=float)
        pol=np.asarray(pol,dtype=float)
        omega=np.linalg.norm(k)
        assert abs(pol@k)<1e-12
        coeff=amplitude*np.sqrt(omega/(2*(2*np.pi)**3))*np.exp(1j*(k@center-omega*time))
        e=coeff*pol/np.linalg.norm(pol)
        b=np.cross(k/omega,e)
        # Lorentz transform of the actual field components and propagating phases.
        er=gamma*(e+np.cross(v,b))-gamma**2/(gamma+1)*v*(v@e)
        br=gamma*(b-np.cross(v,e))-gamma**2/(gamma+1)*v*(v@b)
        kr=k+v*(gamma**2/(gamma+1)*(v@k)-gamma*omega)
        wr=gamma*(omega-v@k)
        assert np.linalg.norm(br-np.cross(kr/wr,er))<1e-12
        rows.append((kr,wr,er,br))
    def read(t,x):
        e=np.zeros(x.shape,dtype=complex)
        b=np.zeros_like(e)
        for kr,wr,er,br in rows:
            phase=np.exp(1j*(x@kr-wr*t))[:,None]
            e+=phase*er
            b+=phase*br
        return e,b
    return read


def test(n, radius, center, time, velocity, phase):
    fields=[receiver(spec,velocity,center,time) for spec in modes()]
    factor=np.exp(1j*phase)
    normal,measure=directions(n)
    sphere=0.
    for r,weight in zip(*node_rule(n,0,radius)):
        (ea,ba),(eb,bb)=[read(0,r*normal) for read in fields]
        energy=2*np.real(factor*np.sum(ea*eb+ba*bb,axis=1))
        sphere+=weight*r**2*(radius**2-r*r)/(2*radius)*(measure@energy)
    normal,measure=directions(n+1)
    flux=0.
    stress_flux=0.
    for t,weight in zip(*node_rule(n+2,0,radius)):
        r=radius-t
        (ea,ba),(eb,bb)=[read(t,r*normal) for read in fields]
        def proj(a):
            return np.sum(a*normal,axis=1)
        def tangent(e,b):
            return e-normal*proj(e)[:,None]-np.cross(normal,b)
        angular=4*np.real(factor*np.sum(tangent(ea,ba)*tangent(eb,bb),axis=1))
        e0=np.sum(ea*eb+ba*bb,axis=1)
        sr=proj(np.cross(ea,bb)+np.cross(eb,ba))
        rr=e0-2*(proj(ea)*proj(eb)+proj(ba)*proj(bb))
        # Deliberately read radial energy transport alone as a negative control.
        angular_wrong=2*np.real(factor*(sr+rr))
        scale=weight*r*r*t*r/radius
        flux+=scale*(measure@angular)
        stress_flux+=scale*(measure@angular_wrong)
    return dict(order=n, R=radius, event=[time,*center], velocity=velocity, phase=phase,
                interior=sphere, outgoing_characteristic_flux=flux, signed_balance=sphere-flux,
                omitted_moving_surface_term=stress_flux)


def run():
    reference=(1.15, [.17,-.23,.14], .09)
    cases=[(*reference,[0.,0.,0.],.21),(*reference,[.48,0.,0.],.21),
           (*reference,[0.,.48,0.],.21),(*reference,[.48,0.,0.],.21+np.pi),
           (.92,[.4,.05,-.02],.16,[.22,-.27,.1],.21)]
    out=[test(n,*case) for case in cases for n in (4,8,14)]
    assert max(abs(row["signed_balance"]) for row in out if row["order"]==14)<1e-12
    assert min(abs(row["interior"]) for row in out if row["order"]==14)>1e-5
    # Pressureless uniform rest dust has energy density one and stress trace minus one.
    radius=reference[0]
    a,wa=node_rule(12,0,radius)
    interior=4*np.pi*sum(wa*a**2*(radius**2-a**2)/(2*radius))
    mantle=4*np.pi*sum(wa*(radius-a)**2*a*(radius-a)/radius)
    defect=-4*np.pi/(3*radius)*sum(wa*a*(radius-a)**3)
    assert abs(mantle-interior-defect)<1e-13
    return dict(convention="hbar=c=1; vacuum derivative per real amplitude", cases=out,
                conserved_dust=dict(radius=radius,interior=interior,mantle=mantle,trace_work=defect))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    result=json.dumps(run(),indent=2,allow_nan=False)
    if parser.parse_args().write:
        Path(__file__).with_suffix(".json").write_text(result+"\n",encoding="utf-8")
    print(result)
