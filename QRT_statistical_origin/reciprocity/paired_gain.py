"""Boson-paired occupied Wilson sea, occupied-band force, and flat acoustic calibration."""
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import cholesky, eigh, eigvalsh
from scipy.optimize import minimize_scalar
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

from response import BETA, D, GAMMA, COUPLING, SPRING

HERE=Path(__file__).resolve().parent
CHIRAL=np.kron(np.array([[0,-1j],[1j,0]]),np.eye(2))


def wilson(u,ky,kz,linear=False):
    n=len(u)
    gain=COUPLING*u if linear else 1+COUPLING*np.sin(u)
    edge=(gain+np.roll(gain,-1))/2
    spin=np.einsum("ij,jab->iab",D,GAMMA[:3])
    hop=np.einsum("i,iab->ab",np.exp(1j*(D[:,1]*ky+D[:,2]*kz)),(1j*spin-.5*BETA)/8)
    shift=np.diag(edge[:-1],k=1).astype(complex)
    shift[-1,0]=-edge[-1]
    h=np.kron(shift,hop)
    return h+h.conj().T+np.kron(np.diag(edge+np.roll(edge,1)),BETA/4)


def vacuum_check():
    n=12
    z,u=eigh(CHIRAL)
    plus=np.kron(np.eye(n),u[:,z>0])
    minus=np.kron(np.eye(n),u[:,z<0])
    rows=[]
    for phi in (np.zeros(n),.7*np.sin(np.arange(n)),np.random.default_rng(948).normal(size=n)):
        h=wilson(phi,.2,.3)
        np.testing.assert_allclose(plus.conj().T@h@plus,0,atol=1e-15)
        d=plus.conj().T@h@minus
        occupied=eigvalsh(h)[:2*n].sum()
        # Each complex bosonic coordinate contains two real oscillators.
        bosonic=np.sqrt(eigvalsh(d.conj().T@d)).sum()
        np.testing.assert_allclose(occupied+bosonic,0,atol=3e-13)
        rows.append(dict(rms_gain_input=np.linalg.norm(phi)/np.sqrt(n),fermion_sea=occupied,
                         boson_zero_point=bosonic,vacuum_sum=occupied+bosonic))
    return rows


def response_to_particle(n):
    q=2*np.pi/n
    ky,kz=np.pi*np.array([.7,.45])/n
    shape=np.cos(q*np.arange(n))
    metric_filter=np.cos(q/2)**2
    h=wilson(np.zeros(n),ky,kz)
    e,v=eigh(h)
    e0=e[2*n]
    low=v[:,np.abs(e-e0)<1e-10]
    w=wilson(shape,ky,kz,True)
    slope,spin=eigh(low.conj().T@w@low)
    psi=low@spin[:,0]
    # Recompute the excess energy independently from the response to each
    # individual site's native hopping. A cosine modulation costs half its
    # amplitude times the Fourier component of the excess energy.
    density=np.array([np.vdot(psi,wilson(col,ky,kz,True)@psi).real/COUPLING
                      for col in np.eye(n)])
    np.testing.assert_allclose(density.sum(),e0,atol=3e-13)
    proper_energy=2*shape@density/4
    lap=8*(1-np.cos(q))
    derivative=-2*slope[0]/(SPRING*lap)
    scalar=-4*q*q*COUPLING*metric_filter*derivative
    np.testing.assert_allclose(scalar/proper_energy,16*COUPLING**2*q*q*metric_filter/(SPRING*lap))
    density_test=1e-4
    def energy(amp):
        h=wilson(amp*shape,ky,kz)
        pos=eigvalsh(h,subset_by_index=[2*n,2*n])[0]
        return SPRING*lap*amp*amp/4 + density_test*(pos-e0)
    opt=minimize_scalar(energy,bounds=(0,2.2*density_test*derivative),method="bounded",
                        options=dict(xatol=2e-11))
    np.testing.assert_allclose(opt.x/density_test,derivative,rtol=.003)
    return dict(period=n,q=q,lowest_energy=e0,lowest_multiplicity=low.shape[1],
                splitting_slopes=slope.tolist(),excess_energy_per_proper_volume=proper_energy,
                spring_laplacian=SPRING*lap,mean_displacement_per_excess=derivative,
                finite_occupation_displacement_per_excess=opt.x/density_test,
                density_in_minimization=density_test,scalar_curvature_per_excess=scalar,
                curvature_over_excitation_density=scalar/proper_energy,
                eta_required_by_force=4*np.pi*proper_energy/scalar)


def interval(n,lo,hi):
    x,w=leggauss(n)
    return (hi+lo+(hi-lo)*x)/2,w*(hi-lo)/2


def planar(gap,order,mass=1.,stiffness=SPRING):
    width=gap
    n=gap*64
    indices=np.r_[np.arange(width),width+gap+np.arange(width)]
    diff=indices[:,None]-indices
    kx=2*np.pi*(np.arange(n)+.5)/n
    def entropy(x,p):
        l=cholesky(x,lower=True)
        occupation=np.maximum(np.sqrt(eigvalsh(l.conj().T@p@l))-.5,0)
        return np.sum((1+occupation)*np.log1p(occupation)-xlogy(occupation,occupation))
    total=0.
    # Transverse phase space is the square [-pi/2,pi/2]^2 in BCC coordinates.
    for phi,wphi in zip(*interval(6,0,np.pi/4)):
        max_scaled=gap*np.pi/(2*np.cos(phi))
        split=min(max_scaled,5.)
        panels=[(0.,split)]+([(split,max_scaled)] if max_scaled>split else [])
        for lo,hi in panels:
            for t,wt in zip(*interval(order,lo,hi)):
                y,z=t/gap*np.array([np.cos(phi),np.sin(phi)])
                v=np.sqrt(mass*stiffness*8*(1-np.cos(kx)*np.cos(y)*np.cos(z)))
                x,p=[np.fft.ifft(s)[diff%n]*np.exp(1j*np.pi*diff/n) for s in (1/(2*v),v/2)]
                half=entropy(x[:width,:width],p[:width,:width])-entropy(x,p)/2
                total+=8*wphi*wt*t*half/(2*np.pi*gap)**2
    return float(total)


def main():
    with threadpool_limits(limits=1):
        vacuum=vacuum_check()
        rows=[response_to_particle(n) for n in (8,16,32,64)]
        planes=[]
        for gap in (2,4,8,16):
            a=planar(gap,30)
            b=planar(gap,42)
            np.testing.assert_allclose(a,b,rtol=6e-5)
            np.testing.assert_allclose(a,planar(gap,30,mass=100.),rtol=3e-8)
            planes.append(dict(gap=gap,width=gap,eta=b,eta_times_gap_squared=b*gap**2,
                               quadrature_difference=b-a))
        result=dict(spring=SPRING,gain_vertex=COUPLING,vacuum_cancellation=vacuum,occupied=rows,
                    flat_planar=planes,infrared_eta_required=np.pi*SPRING/COUPLING**2)
    (HERE/"paired_results.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print("Static force requires eta",result["infrared_eta_required"])
    print("Flat finite-detector calibrations",[(r["gap"],r["eta"]) for r in planes])
    print("Curvature per excitation density",[(r["period"],r["curvature_over_excitation_density"]) for r in rows])


if __name__=="__main__":
    main()
