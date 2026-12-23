"""Tilted and overlapping linearized BCC diamonds. All integrals in receiver frame."""
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import spherical_jn


def calc(kappa, center, vel, R, order):
    nodes, weights=leggauss(order)
    phi=2*np.pi*np.arange(2*order)/(2*order)
    z,az=np.meshgrid(nodes,phi,indexing='ij')
    ns=np.stack([np.sqrt(1-z*z)*np.cos(az),np.sqrt(1-z*z)*np.sin(az),z],
                axis=-1).reshape(-1,3)
    angw=np.repeat(weights,len(phi))*2*np.pi/len(phi)
    vel=np.array(vel)
    ctr=np.array(center)
    speed2=vel@vel
    gamma=1/np.sqrt(1-speed2)
    boost=np.eye(3)+(gamma*gamma/(gamma+1))*np.outer(vel,vel)
    time_axes=gamma*vel
    spatial_rays=ns@boost.T
    temporal_rays=ns@time_axes
    k0=gamma+temporal_rays
    ks=gamma*vel+spatial_rays
    # The surface and volume probes use coordinate differences and rod+clock Grams.
    def chart(t,r):
        return ctr[0]+gamma*t+temporal_rays*r,ctr[1:]+gamma*vel*t+spatial_rays*r
    def shape(pos):
        return spherical_jn(0,kappa*np.linalg.norm(pos,axis=-1))
    def slice_phi(r):
        t,pos=chart(0.,r)
        return -shape(pos)*np.cos(t)
    boundary=R**2*(angw@(slice_phi(R)*(2+time_axes@time_axes-temporal_rays**2)))
    radii=(nodes+1)*R/2
    rr=weights*R/2
    volume=sum(w*r*r*(angw@slice_phi(r)) for w,r in zip(rr,radii))
    area=boundary-2/R*(3+time_axes@time_axes)*volume
    # Independently integrate the native reconstructed curvature over the mantle.
    def optical(r):
        t,pos=chart(r-R,r)
        rrpos=np.linalg.norm(pos,axis=-1)
        direction=pos/np.where(rrpos==0,1.,rrpos)[:,None]
        v=shape(pos)
        vr=-kappa*spherical_jn(1,kappa*rrpos)
        fac=np.divide(vr,rrpos,out=np.full_like(vr,-kappa*kappa/3),where=rrpos!=0)
        vrr=-kappa*kappa*v-2*fac
        kd=np.sum(ks*direction,axis=-1)
        hkk=(vrr-fac)*kd**2+fac*k0*k0
        ric=(hkk-(2+kappa*kappa)*k0*k0*v)*np.cos(t)-4*k0*vr*kd*np.sin(t)
        return r**3*(R-r)/R*(angw@ric)
    mantle=sum(w*optical(r) for w,r in zip(rr,radii))
    bulk=0.
    for w,s in zip(rr,radii):
        # s=t_frame+R is the past cone radius at this time.
        for u,x in zip(weights*s/2,(nodes+1)*s/2):
            time,pos=chart(s-R,x)
            sc=(6-4*kappa**2)*shape(pos)*np.cos(time)
            bulk+=w*(1-s/R)*u*x*x*(angw@sc)
    return dict(order=order,kappa=kappa,R=R,center=center,velocity=vel.tolist(),
                boundary=boundary,volume_adjustment=area-boundary,area=area,
                mantle=mantle,bulk=bulk,residual=area+mantle+bulk)


if __name__=='__main__':
    settings=[([0.,0.,0.,0.],[0.,0.,0.],1.),
              ([.2,.43,-.12,.18],[.35,0.,0.],.9),
              ([-.15,-.33,.12,.19],[0.,-.21,.37],1.05)]
    data=[calc(k,ctr,v,R,n) for n in (6,10,16) for k in (.7,np.sqrt(1.5),1.8)
          for ctr,v,R in settings]
    assert max(abs(x['residual']) for x in data if x['order']==16)<1.e-11
    Path(__file__).with_name('tilted_data.json').write_text(json.dumps(data,indent=2)+'\n')
    for row in data:
        if row['order']==16 and abs(row['kappa']**2-1.5)<1.e-12:
            print(row['area'],row['mantle'],row['bulk'])
