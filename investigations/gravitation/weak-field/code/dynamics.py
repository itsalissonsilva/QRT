"""Static adiabatic experiment in a conserved one-impurity sector. No entropy or gravity inputs."""
import numpy as np
from geometry import geometry, ramsey_potential


def stiffness_grid(L,a,Kscale=1.,gradient_scale=1.):
    line=4*np.sin(np.pi*np.fft.fftfreq(L))**2
    return Kscale*a**3+0.25*a*gradient_scale*(line[:,None,None]+line[None,:,None]+line[None,None,:])


def run_native(weights,a,probability,g,nu,Kscale=1.,Mscale=1.,gradient_scale=1.,protocol="single"):
    """Thermal populations are fixed by preparation; solve the isolated zero-frequency response."""
    L=len(weights)
    d=stiffness_grid(L,a,Kscale,gradient_scale)
    mass=Mscale*a**3
    variance=np.mean(0.5/np.sqrt(mass*d))
    unit_displacement=-g*np.fft.ifftn(1/d).real
    branch_sine=np.exp(-variance/2)*np.sin(unit_displacement)
    s0=probability*branch_sine.mean()
    s=probability*np.fft.ifftn(np.fft.fftn(weights)*np.fft.fftn(branch_sine)).real
    geometry_response=geometry(s,a,nu,protocol)
    # A uniform reference has a constant geometric response, even for the alternate
    # service. A 4-cube periodic patch suffices for that strictly local Regge stencil.
    ref=geometry(np.full((4,4,4),s0),a,nu,protocol)
    phi=ramsey_potential(s,s0,nu)
    return {"R":geometry_response["R"]-ref["R"][0,0,0],"Phi":phi,
            "Psi":geometry_response["psi"]-ref["psi"][0,0,0],
            "volume":geometry_response["volume"],"s":s,
            "s_uniform":float(s0),"variance":float(variance),"uniform_gap":float(np.sqrt(Kscale/Mscale))}
