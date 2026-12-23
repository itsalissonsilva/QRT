"""Ordinary static potential and overlapping modular logarithms on the same torus."""
import argparse
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits

from packets import Ball,Torus,HERE,LIFT,GAMMA,SPIN


def ground_susceptibility(box,ball,order,width=.245*5.5):
    g,hole=box.orbital(width,[1.75/5.5,0,0])
    u,w=leggauss(order)
    tau,weights=(1+u)/(1-u),2*w/(1-u)**2
    sites=[(0,0,0),(2,0,0),(4,0,0)]
    observables=np.zeros((len(sites),2))
    energy_second_coefficient=0.
    # P'=-int (|a><b|+h.c.) d tau. The locally measured reference energy
    # density is Re (h P') at each site, including bonds through the surface.
    for t,dt in zip(tau,weights):
        filt=np.exp(-box.energy*t)[...,None]
        ga,gb=g*filt,hole*filt
        # Norm squares carry twice the imaginary-time exponent of the
        # single particle-hole energy denominator.
        energy_second_coefficient+=2*dt*np.linalg.norm(ga)**2*np.linalg.norm(gb)**2
        a,b=box.position(ga),box.position(gb)
        ha,hb=box.position(ga*box.energy[...,None]),-box.position(gb*box.energy[...,None])
        ed=-(np.sum(b.conj()*ha+a.conj()*hb,axis=-1)).real
        for i,s in enumerate(sites):
            ix=ball.ind(s)
            am,bm=ball.modes(a[ix]),ball.modes(b[ix])
            observables[i]+=dt*np.array([-2*np.vdot(bm,ball.logs*am).real,
                                          2*np.pi*ball.weight@ed[ix]])
    return dict(period=box.n,radius=ball.radius,quadrature=order,source_orbital_width=width,physical_total_energy_linear=0.,
                reference_energy_quadratic_coefficient=energy_second_coefficient,
                probes=[dict(relative_source=list(s),modular_slope=m,energy_density_lapse_slope=e)
                        for s,(m,e) in zip(sites,observables)])


def apply_regional(ball,origin,field):
    inds=tuple((ball.sites+origin).T)
    rot=ball.logs*ball.modes(field[inds])
    p,m=np.split(rot,2)
    l=(ball.u@((p+m)/np.sqrt(2))).reshape(-1,2)
    r=(ball.vh.conj().T@((p-m)/np.sqrt(2))).reshape(-1,2)
    out=np.zeros_like(field)
    out[inds]=np.column_stack([l,r])@LIFT.T
    return out


def overlap(box):
    a,b=Ball(box,3.5),Ball(box,4.5)
    ca,cb=np.array([0,0,0]),np.array([2,0,0])
    g,_=box.orbital(1.35,[.35,0,0])
    packet=box.position(g/np.linalg.norm(g))
    ka,kb=apply_regional(a,ca,packet),apply_regional(b,cb,packet)
    comm=-2*np.vdot(ka,kb).imag
    assert abs(comm)>1e-4
    # Gluing in the localized site basis from the independently diagonalized windows.
    def reconstruct(ball,center):
        left=ball.u@(ball.s[:,None]*ball.vh)
        n=len(ball.sites)
        z=np.zeros_like(left)
        sig=np.block([[z,left],[left.conj().T,z]])
        chi=np.kron(np.eye(n),LIFT)
        permutation=np.arange(4*n).reshape(n,4).T.reshape(4,n)
        inds=np.r_[permutation[:2].T.ravel(),permutation[2:].T.ravel()]
        q=np.zeros_like(sig)
        q[np.ix_(inds,inds)]=sig
        return .5*(np.eye(n*4)-chi@q@chi.conj().T),{tuple(p+center):i for i,p in enumerate(ball.sites)}
    cr,ia=reconstruct(a,ca)
    cs,ib=reconstruct(b,cb)
    shared=sorted(ia.keys()&ib.keys())
    ai=np.array([[4*ia[p]+j for j in range(4)] for p in shared]).ravel()
    bi=np.array([[4*ib[p]+j for j in range(4)] for p in shared]).ravel()
    err=float(np.max(abs(cr[np.ix_(ai,ai)]-cs[np.ix_(bi,bi)])))
    assert err<5e-13
    return dict(period=box.n,radii=[a.radius,b.radius],centers=[ca.tolist(),cb.tolist()],
                shared_stations=len(shared),covariance_overlap_maximum_difference=err,
                expectation_i_commutator_in_packet=comm)


def direct_small(h=.0003):
    """Independent dense source-ground-state diagonalization on a period-eight torus."""
    n=8
    box=Torus(n)
    ball=Ball(box,2.5)
    sites=np.argwhere(box.native)
    points=[tuple(i) for i in sites]
    lookup={p:i for i,p in enumerate(points)}
    d=sites[:,None,:]-sites[None,:,:]
    hd=np.fft.ifftn(box.sign*box.energy,axes=(1,2,3))
    coeff=hd[(slice(None),*tuple(np.moveaxis(d%n,-1,0)))]*np.exp(1j*np.pi*d.sum(axis=2)/n)
    hh=np.einsum("aij,ast->isjt",coeff,GAMMA).reshape(4*len(sites),-1)
    g,k=box.orbital(.245*5.5,[1.75/5.5,0,0])
    orbital=box.position(g+k)[tuple(sites.T)]*np.exp(1j*np.pi*(sites-(sites+n//2)%n+n//2).sum(axis=1)/n)[:,None]
    perturb=np.outer(orbital.ravel(),orbital.ravel().conj())
    signed=ball.sites
    corner=np.exp(1j*np.pi*(signed-signed%n).sum(axis=1)/n)
    ind=np.array([[4*lookup[tuple(p%n)]+i for i in range(4)] for p in signed]).ravel()
    def read(t):
        e,v=eigh(hh+t*perturb,subset_by_index=[0,len(hh)//2-1])
        matter=v[ind].reshape(len(signed),4,-1)*corner[:,None,None]
        # Transform each occupied orbital to the vacuum ball's entanglement modes.
        return sum(float((abs(ball.modes(matter[:,:,i]))**2)@ball.logs) for i in range(len(e))),float(e.sum()-t*np.linalg.norm(orbital.ravel().conj()@v)**2)
    plus,zero,minus=[read(x) for x in [h,0,-h]]
    measured_k=(plus[0]-minus[0])/(2*h)
    measured_energy=(plus[1]-2*zero[1]+minus[1])/(2*h*h)
    exact=ground_susceptibility(box,ball,32)
    np.testing.assert_allclose(measured_k,exact["probes"][0]["modular_slope"],atol=3e-7)
    np.testing.assert_allclose(measured_energy,exact["reference_energy_quadratic_coefficient"],atol=2e-6)
    return dict(period=n,step=h,modular_direct=measured_k,energy_quadratic_direct=measured_energy,analytic=exact)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--quick",action="store_true")
    args=parser.parse_args()
    with threadpool_limits(limits=1):
        direct=direct_small()
        old=HERE/"static.json"
        if args.quick:
            ref=json.loads(old.read_text(encoding="utf-8"))
            np.testing.assert_allclose(ref["small"]["modular_direct"],direct["modular_direct"],atol=4e-8)
            return
        box=Torus(32)
        ball=Ball(box,5.5)
        op=overlap(box)
        print(direct,op,flush=True)
        rows=[ground_susceptibility(box,ball,order) for order in [16,32]]
        np.testing.assert_allclose([r["modular_slope"] for r in rows[0]["probes"]],
                                   [r["modular_slope"] for r in rows[1]["probes"]],atol=2e-4)
        onsite=ground_susceptibility(box,ball,32,0.)
        old.write_text(json.dumps(dict(small=direct,overlap=op,static=rows,strictly_onsite=onsite),
                                  indent=2,allow_nan=False)+"\n",encoding="utf-8")
        print(rows,flush=True)


if __name__=="__main__":
    main()
