"""A physical phase pulse on the chiral Dirac vacuum in two longitudinal intervals."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss


HERE = Path(__file__).resolve().parent


def full_coefficient(distance):
    alpha = np.arcsin(1/distance)
    exact = (1-2*alpha/np.tan(2*alpha))/8
    a, b = (distance-1)/2, (distance+1)/2
    def modular_density(y):
        return a*b*(b*b-y*y)*(y*y-a*a)/(2*(b-a)*(y*y+a*b)**3)
    integral, _ = quad(modular_density, a, b, epsabs=1e-13)
    assert abs(exact-integral)<2e-14
    return exact


def packet_coefficient(distance, n):
    # Exact continuum projector compressed onto normalized constant subcells.
    # d*log|d| is the double primitive for the noncoincident Cauchy kernel.
    pos = np.r_[np.arange(n),np.arange(n)+distance*n]
    d = pos[:,None]-pos[None,:]
    def primitive(t):
        out=np.zeros_like(t)
        nonzero=t!=0
        out[nonzero]=t[nonzero]*np.log(abs(t[nonzero]))
        return out
    c = np.eye(2*n)/2-1j*(primitive(d+1)+primitive(d-1)-2*primitive(d))/(2*np.pi)
    val, vec = np.linalg.eigh(c)
    assert val.min()>0 and val.max()<1
    h = (vec*np.log((1-val)/val)) @ vec.conj().T
    coefficient=-np.trace(h[:n,n:]@c[n:,:n]).real
    theta=.28
    u=np.r_[np.full(n,np.exp(1j*theta)),np.ones(n)]
    cov=u[:,None]*c*u.conj()[None,:]
    modular=np.trace(h@(cov-c)).real
    assert abs(modular-2*(1-np.cos(theta))*coefficient)<3e-12
    return dict(modes_per_interval=n, coefficient=float(coefficient),
                branch_modular=float(modular), phase=theta)


def entropy(rho):
    v=np.linalg.eigvalsh(rho)
    assert min(v)>0
    return -float(v@np.log(v))


def smooth_pair(distance,full):
    # Unit-length shape sqrt(2) sin(pi x); the supports never touch.
    x, w = leggauss(72)
    x, w = (x+1)/2, w/2
    amp=np.sqrt(2)*np.sin(np.pi*x)*w
    z=float(np.sum(np.outer(amp,amp)/(distance+x[None,:]-x[:,None]))/(2*np.pi))
    expected=z*np.log((.5+z)/(.5-z))
    d=.25+z*z
    rho=np.diag([.25-z*z,d,d,.25-z*z]).astype(complex)
    rho[1,2]=1j*z
    rho[2,1]=-1j*z
    vals,basis=np.linalg.eigh(rho)
    k=-(basis*np.log(vals))@basis.conj().T
    theta=.002
    u=np.diag([1,1,np.exp(1j*theta),np.exp(1j*theta)])
    plus=u@rho@u.conj().T
    minus=u.conj().T@rho@u
    mixture=(plus+minus)/2
    gain=entropy(mixture)-entropy(rho)
    # S, H(K), and exact finite-angle entropy calculated independently.
    exact_eigs=np.array([.25-z*z,.25-z*z,d+z*np.cos(theta),d-z*np.cos(theta)])
    analytic=-exact_eigs@np.log(exact_eigs)-entropy(rho)
    assert abs(gain-analytic)<1.e-14
    assert abs(gain/theta**2-expected)<3.e-7 and 0<expected<full
    assert abs(entropy(plus)-entropy(rho))<1.e-13
    modular=float(np.trace(k@(mixture-rho)).real)
    assert abs(modular-2*(1-np.cos(theta))*expected)<1.e-14
    return dict(z=z, quadratic_entropy_coefficient=expected, phase=theta,
                measured_quadratic=gain/theta**2, measured_modular=modular,
                ratio_to_full=expected/full)


if __name__=="__main__":
    results=[]
    for distance in (1.5,2.,4.):
        coeff=full_coefficient(distance)
        grid=[packet_coefficient(distance,n) for n in (4,8,16,32,64,128,256)]
        values=[r["coefficient"] for r in grid]
        assert np.all(np.diff(values)>0)
        assert 0 < (coeff-values[-1])/coeff < .015
        results.append(dict(center_distance_over_width=distance, full_analytic=coeff,
                            relative_resolution_error=(coeff-values[-1])/coeff,
                            packet_resolutions=grid, two_smooth_modes=smooth_pair(distance,coeff)))
    record=dict(interval_width=1., geometries=results,
                far_field=[dict(distance=s, full=full_coefficient(s),
                                normalized=6*s*s*full_coefficient(s)) for s in (8,16,32,64)])
    (HERE/"null_seam.json").write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")
    print([(r["full_analytic"],r["relative_resolution_error"]) for r in results])
