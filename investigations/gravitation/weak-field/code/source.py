"""Externally prepared positional mixtures and source-sector addition energies (no geometry import)."""
import numpy as np


def axes(L, a):
    k = 2*np.pi*np.fft.fftfreq(L,d=a)
    return np.meshgrid(k,k,k,indexing="ij",sparse=True)


def symbol(L, a, Kscale=1., Mscale=1., gradient_scale=1.):
    ks=axes(L,a)
    stiffness=Kscale*a**3+0.25*a*gradient_scale*sum(4*np.sin(k*a/2)**2 for k in ks)
    return stiffness, Mscale*a**3


def position_weights(spec):
    L,a=spec["L"],spec["a"]
    coords=[((np.arange(L)/L-c+.5)%1-.5)*L*a for c in spec["center_fraction"]]
    x,y,z=np.meshgrid(*coords,indexing="ij",sparse=True)
    theta=np.deg2rad(spec["angle_deg"])
    u,v=x*np.cos(theta)+y*np.sin(theta),-x*np.sin(theta)+y*np.cos(theta)
    w=spec["widths"]
    weights=np.exp(-.5*((u/w[0])**2+(v/w[1])**2+(z/w[2])**2))
    return weights/weights.sum()


def addition_energy(spec,Kscale=1.,gradient_scale=1.):
    """A single pinned particle measured once in the reference crystal, before the principal run.
    The excess energy density follows the local Hamiltonian with half of each bond per endpoint.
    """
    L,a,g=spec["L"],spec["a"],spec["coupling"]
    k=Kscale*a**3
    kappa=.25*a*gradient_scale
    stiffness,_=symbol(L,a,Kscale,gradient_scale=gradient_scale)
    x=-g*np.fft.ifftn(1/stiffness).real
    excess=.5*k*x**2
    for j in range(3):
        for step in (-1,1):
            excess+=.25*kappa*(x-np.roll(x,step,axis=j))**2
    excess[0,0,0]+=spec["energy"]+g*x[0,0,0]
    assert np.isclose(excess.sum(),spec["energy"]+g*x[0,0,0]/2,atol=1e-12)
    return excess


def density(spec,Kscale=1.,gradient_scale=1.):
    amp=spec["probability"]
    f=position_weights(spec)
    addition=addition_energy(spec,Kscale,gradient_scale)
    rho=amp*np.fft.ifftn(np.fft.fftn(f-f.mean())*np.fft.fftn(addition)).real/spec["a"]**3
    return rho,amp*addition.sum()


def external_fields(rho,a,G):
    k2=sum(k*k for k in axes(len(rho),a))
    numerator=-4*np.pi*G*np.fft.fftn(rho)
    potential=np.zeros_like(numerator)
    np.divide(numerator,k2,out=potential,where=k2>0)
    return 16*np.pi*G*rho,np.fft.ifftn(potential).real
