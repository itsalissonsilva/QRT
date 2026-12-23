"""Flat Dirac strain calibration and independent subthreshold stress/entropy response."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.special import exp1, roots_legendre
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
MASS, EPS = 1.0, 0.18
I2 = np.eye(2)
SX = np.array([[0., 1.], [1., 0.]])
SY = np.array([[0., -1j], [1j, 0.]])
SZ = np.diag([1., -1.])
ALPHA = np.array([np.kron(SX, s) for s in (SX, SY, SZ)])
BETA = np.kron(SZ, I2)


def cone_density(m, eps):
    """A planar proper-time determinant per coordinate area, in nats."""
    x = (m*eps)**2
    return (np.exp(-x)/eps**2 - m*m*exp1(x))/(24*np.pi)


def cone_derivative(m, eps):
    # Two independent 1+1 Dirac determinants at each transverse momentum.
    return quad(lambda p: -m*p*np.exp(-eps**2*(p*p+m*m)) /
                (6*np.pi*(p*p+m*m)), 0, np.inf, epsabs=2e-13)[0]


def ordinary_spin_response(mu, m, n=48):
    """UV-convergent difference tau(mu)-tau(0), from the ordinary stress operator."""
    v, wv = roots_legendre(n)
    cosines, weights = roots_legendre(6)
    result = 0.
    for node, weight in zip(v,wv):
        angle = np.pi*(1+node)/4
        radius = m*np.tan(angle)
        radial_jacobian = m*np.pi/(4*np.cos(angle)**2)
        energy = np.hypot(m,radius)
        for cosine, angular_weight in zip(cosines, weights):
            p = radius*np.array([np.sqrt(1-cosine**2),0,cosine])
            h = np.tensordot(p,ALPHA,axes=1) + m*BETA
            e,u = np.linalg.eigh(h)
            occupied, empty = u[:,:2], u[:,2:]
            vertex = occupied.conj().T@(p[2]*ALPHA[2])@empty
            mass_vertex = empty.conj().T@BETA@occupied
            trace = np.trace(vertex@mass_vertex).real
            weight_difference = mu**2/(4*energy**3*(4*energy**2-mu**2))
            result += radial_jacobian*radius**2*weight*angular_weight*trace*weight_difference
    return result/(4*np.pi**2)


def predicted_difference(mu, m):
    s = (mu/(2*m))**2
    return -m*s/(12*np.pi**2)*quad(lambda u:u**4/(1-s+s*u*u),0,1,
                                   epsabs=1e-13)[0]


def slab_mode_derivative(p, mu, m, n, length, wilson, include_static=False):
    """Half-torus restricted covariance in an exact transverse continuum channel."""
    # Wilson regulate the axial wave number after diagonalizing the transverse mass.
    # This is a numerical regulator, not a proposed native geometric instrument.
    a = length/n
    k = 2*np.pi*(np.arange(n)+.5)/length
    transverse_mass = np.hypot(m,p)
    dirac = np.sin(k*a)[:,None,None]*SX/a
    mass_vertex = transverse_mass + wilson*(1-np.cos(k*a))/a
    e,u = np.linalg.eigh(dirac+mass_vertex[:,None,None]*SZ)
    hole,particle = u[:,:,0],u[:,:,1]
    spatial = np.exp(1j*np.outer(np.arange(n//2)*a,k))/np.sqrt(n)
    restrict_minus = np.einsum('zk,ks->zsk',spatial,hole).reshape(n,n)
    restrict_plus = np.einsum('zk,ks->zsk',spatial,particle).reshape(n,n)
    _,vec = eigh(restrict_minus@restrict_minus.conj().T)
    minus = vec.conj().T@restrict_minus
    plus = vec.conj().T@restrict_plus
    modular = np.log(np.sum(abs(plus)**2,axis=1)/np.sum(abs(minus)**2,axis=1))
    transition = np.einsum('ks,st,kt->k',particle.conj(),SZ,hole)*m/transverse_mass
    en = e[:,1]
    dispersive = -transition*mu**2/(2*en*(4*en**2-mu**2))
    local_response = modular @ (plus*minus.conj())
    # Two identical 2-spinor copies in 3+1 dimensions; two entangling planes.
    species = 1 if wilson else 2
    delta = float(2*np.real(local_response @ dispersive))/species
    if include_static:
        static = float(2*np.real(local_response @ (-transition/(2*en))))/species
        return np.array([static,static+delta])
    return delta


def entropy_measurement(mu,m,n,length,wilson,radial_nodes=18):
    nodes, weights = roots_legendre(radial_nodes)
    angles = (nodes+1)*np.pi/4
    momenta = m*np.tan(angles)
    measure = weights*m*np.pi/(4*np.cos(angles)**2)*momenta/(2*np.pi)
    return sum(w*slab_mode_derivative(p,mu,m,n,length,wilson) for p,w in zip(momenta,measure))


def main():
    m,eps=MASS,EPS
    derivative=cone_derivative(m,eps)
    tau0= -m*exp1((m*eps)**2)/(24*np.pi**2)
    assert abs(derivative/(2*np.pi)-tau0)<1e-13
    reference = dict(mass=m,epsilon=eps,cone_entropy_per_material_area=cone_density(m,eps),
                     entropy_mass_derivative=derivative,ordinary_tau_zero=tau0,
                     fixed_receiver_eta_zero=-np.pi*m*tau0)
    h=1e-4
    def proper(mprime):
        return cone_density(mprime, eps*m/mprime)
    raw=-(proper(m+h)-proper(m-h))/(2*h)*m/2
    reference["raw_moving_receiver_eta_zero"]=raw
    assert abs(raw+cone_density(m,eps))<2e-11
    spectral=[]
    for mu in (.2,.6,1.2,1.8):
        actual=ordinary_spin_response(mu,m)
        formula=predicted_difference(mu,m)
        assert abs(actual-formula)<3e-13
        spectral.append(dict(shell_mass=mu,ordinary_tau_difference=actual,
                             analytic_difference=formula,eta_fixed_material=-np.pi*m*(tau0+actual)))
    # This test compares a UV-finite *difference* to an independent modular logarithm.
    # The box is fixed in material Compton units; the table retains finite-spacing errors.
    checks=[]
    mu=1.2
    expected=2*np.pi*predicted_difference(mu,m)
    for wilson in (1,0):
        for n in (32,64,128,256):
            measured=entropy_measurement(mu,m,n,16.,wilson)
            checks.append(dict(axial_sites=n,axial_size=16.,shell_mass=mu,
                               axial_wilson=wilson,dirac_copies=1 if wilson else 2,
                               covariance_derivative_difference=measured,
                               continuum_from_ordinary_stress=expected,ratio=measured/expected))
    out=dict(reference=reference,spectral=spectral,slab=checks)
    print(json.dumps(out,indent=2))
    (HERE/"determinant.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":
    with threadpool_limits(1):
        main()
