"""Spatial stress bubble and scalar-probe vertices on the tuned flat large-N saddle.

The detector reads no entropy coefficient and uses no gravitational propagator.
The three spatial axes are in the rest frame of the external timelike momentum.
"""
from functools import lru_cache

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.special import gammainc


MASS = 2.
PV_MASS = 512.
SPECIES = 2**20
BASIS = list(np.eye(3)[:, :, None] * np.eye(3)[:, None, :])
for i,j in ((0,1),(0,2),(1,2)):
    off_diagonal = np.zeros((3,3))
    off_diagonal[i,j] = off_diagonal[j,i] = 1/np.sqrt(2.)
    BASIS.append(off_diagonal)
BASIS = np.array(BASIS)
TRACES = np.trace(BASIS,axis1=1,axis2=2)


@lru_cache(maxsize=1)
def tadpole():
    """The native radial tadpole, with the PV3 subtraction applied before integration."""
    a,L = MASS**2,PV_MASS**2
    def integrand(log_t):
        t = np.exp(log_t)
        return np.exp(-a*t)*gammainc(3,(L-a)*t)/t
    return quad(integrand,-48.,np.log(80/a),epsabs=1e-8,epsrel=2e-13)[0]


def log_integral(z):
    a,L = MASS**2,PV_MASS**2
    r = (L-a)/(L+z)
    return np.log((L+z)/(a+z))-r-r*r/2


def stress_matrix(s, order=40):
    """Return C_ij,kl(s)-C_ij,kl(0), including the q-dependent numerator tadpole."""
    if s >= 4*MASS**2:
        raise ValueError("The real retarded kernel here requires subthreshold transfer.")
    v,w = leggauss(order)
    t = (v+1)/2
    weights = w/2
    x = -s
    z = x*t*(1-t)
    primitive = log_integral(z[:,None]*t)
    i2 = tadpole()-z*(primitive@weights)
    delta_i3 = -z*tadpole()+z**2*(primitive@(weights*(1-t)))
    # Tensor structures from the Gaussian internal momentum moments.
    a = (weights@delta_i3)/4
    b = a + x*(weights@i2)/4 + x*x*(weights@log_integral(z))/16 - x*tadpole()/8
    return SPECIES/(8*np.pi**2)*(2*a*np.eye(6)+b*np.outer(TRACES,TRACES))


@lru_cache(maxsize=1024)
def inverse_matrix(s):
    return np.linalg.inv(stress_matrix(s))


def solve_exchange(omega,rest_stress):
    # Spatial Gram perturbation, from stationarity with the external scalar stress.
    frequencies, idx = np.unique(omega,return_inverse=True)
    matrices = np.array([inverse_matrix(float(f*f)) for f in frequencies])
    source = np.einsum("aij,nij->na",BASIS,rest_stress)
    return -2*np.einsum("nab,nb->na",matrices[idx],source)


def tagged_screen(response,omega,longitudinal_q,launch_ratio):
    """Infer a screen from sidebands of a distinguished massive species of the same theory.

    Both transverse launches, both sidebands and the rest-clock measurement enter
    before the full-plane momentum integral. Output is independent of source/modular code.
    """
    q = longitudinal_q
    p0 = np.hypot(omega,q)
    def transfer(tangent_momentum):
        kx,ky = tangent_momentum
        energy = np.sqrt(MASS**2+kx*kx+ky*ky)
        l = np.column_stack([np.full_like(q,kx),np.full_like(q,ky),-q*energy/omega])
        ell_dot_p = energy*p0
        values = []
        for side in (-1,1):
            vertex = 2*l[:,:,None]*l[:,None,:]+(side*ell_dot_p)[:,None,None]*np.eye(3)
            detector = np.einsum("aij,nij->na",BASIS,vertex)
            detuning = omega**2+2*side*ell_dot_p
            driven_wave = -.5*np.einsum("na,na->n",detector,response)/detuning
            values.append(-detuning*driven_wave)
        return (values[0]+values[1])/2
    k = launch_ratio*MASS
    rest = transfer((0.,0.))
    area = np.zeros_like(q)
    for t in ((k,0.),(0.,k)):
        forward = transfer(t)
        backward = transfer((-t[0],-t[1]))
        area += ((forward+backward)/2-(1+k*k/MASS**2)*rest)/(2*k*k)
    return area
