"""Positive-light-front spectral response of a physical two-flavor Yukawa mode.

Units hbar=c=1. The unit real scalar at the cut is 2 Re(phi_Q)=1.
"""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.special import expit, roots_legendre


M = np.array([1., 2.])
F = 20.
G = np.array([M[1], -M[0]]) / F
MU = .16
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
I2 = np.eye(2)


def pauli(k):
    return SX*k[0] + SY*k[1]


def pair_error(x, Q, q_perp, k, m, g):
    """Compare the exact spin matrices from the unreduced constraint and the pole."""
    p, l = x*Q, (1-x)*Q
    pp, lp = k + x*q_perp, (1-x)*q_perp - k
    numerator = .5*g*((m*I2-1j*pauli(pp))/p-(m*I2-1j*pauli(lp))/l)
    energy = (MU**2+q_perp@q_perp)/(2*Q)-(pp@pp+m*m)/(2*p)-(lp@lp+m*m)/(2*l)
    expected = g*(m*(2*x-1)*I2+1j*pauli(k))/(k@k+m*m-x*(1-x)*MU**2)
    return float(np.max(abs(numerator/energy-expected)))


def combined_transverse(x, cutoff=None):
    """Trace over the physical transverse continuum after summing positive species."""
    d1, d2 = [m*m-MU*MU*x*(1-x) for m in M]
    result = np.log(d2/d1)
    if cutoff is not None:
        result += np.log1p(d1/cutoff**2)-np.log1p(d2/cutoff**2)
    return M[0]*G[0]*result/(4*np.pi)


def direct_mellin():
    # t=log(p/l) covers all positive longitudinal momenta. The p,l plane
    # waves on the two sides are integrated against the actual Mellin modes.
    nt, wt = roots_legendre(500)
    t, wt = 60*nt, 60*wt
    x = expit(t)
    profile = np.tanh(t/2)*combined_transverse(x)/(2*np.cosh(t/2))
    def positive(s):
        return -np.tanh(np.pi*s)/(2*np.pi)*np.dot(np.sin(s*t),wt*profile)
    ns, ws = roots_legendre(520)
    s, ws = 12*ns, 12*ws
    h = np.array([positive(b) for b in s])
    weight = 2*np.pi*s/np.sinh(np.pi*s)
    c = float(-np.dot(ws,h*weight))
    return c,[dict(boost_frequency=v,polar_diagonal=float(positive(v))) for v in (.08,.36,.88,1.6,2.5)]


def rest_pressure():
    # The native equal-time Dirac pressure is p_z alpha_z. Its spin trace
    # with the mass vertex gives -2m p_z^2/E^2. Combine the flavors before
    # extending the radius to infinity. Substitution r=tan(theta) is smooth.
    def radial(theta):
        r = np.tan(theta)
        e1sq = r*r+M[0]**2
        increment = M[1]**2-M[0]**2
        log_ratio = -1.5*np.log1p(increment/e1sq)-np.log1p(4*increment/(4*e1sq-MU**2))
        val = M[0]*G[0]*(-np.expm1(log_ratio))/(e1sq**1.5*(4*e1sq-MU**2))
        return -(1+r*r)*r**4*val/(3*np.pi**2)
    return quad(radial,0,np.pi/2,epsabs=1e-15,epsrel=2e-13)[0]


def plane_responses(c, tau, b):
    # A signed finite Fourier quadrature of the same pole; every mode is
    # positive frequency. The Hessian is calculated from its physical energy.
    p = np.array([[.07,.02,-.06],[-.04,.09,.025],[.03,-.015,.13],[.035,.05,-.1]])
    en = np.sqrt(np.sum(p*p,axis=1)+MU*MU)
    amplitudes = np.array([.37,-.21,.18,.12])
    phases = np.array([.6,-.9,2.4,.3])
    rows=[]
    for vec in ([1.,0,0],[0.,1,0],[1.,-2,3.]):
        n=np.array(vec); n=n/np.linalg.norm(n)
        w = en - p@n
        for v in (-6.,0.,4.):
            terms = amplitudes*np.cos(phases-w*v)
            wave=float(np.sum(terms)); d2=float(-np.dot(terms,w*w))
            rows.append(dict(direction=n.tolist(),v=v,field=wave,completion=c*wave,
                             relative_area=2*b*wave,completion_second=c*d2,
                             stress=tau*d2,null_ricci=-2*b*d2))
    return rows


def main():
    c, samples = direct_mellin()
    tau=rest_pressure()
    c_flux=quad(lambda x:(2*x-1)**2*combined_transverse(x),0,1,epsabs=1e-13)[0]
    controls=[dict(cutoff=L,completion=quad(lambda x:(2*x-1)**2*combined_transverse(x,L),
                 0,1,epsabs=1e-14)[0]) for L in (4,8,16,32,64,128)]
    rng=np.random.default_rng(434)
    checks=[pair_error(rng.uniform(.03,.97),rng.uniform(.1,3),rng.normal(size=2),
                       rng.normal(size=2),m,g) for m,g in zip(M,G) for _ in range(32)]
    b=G/M
    assert max(checks)<1e-13
    assert abs(c-c_flux)<1e-11
    assert abs(c+2*np.pi*tau)<1e-12
    result=dict(masses=M.tolist(),vev_radius=F,couplings=G.tolist(),pole_mass=MU,
                pair_matrix_max_error=max(checks),pressure_tau=tau,lightfront_flux_completion=c_flux,
                polar_completion=c,mellin_samples=samples,max_polar_pressure_difference=abs(c+2*np.pi*tau),
                clock_phase_coefficients=b.tolist(),eta_from_pressure=(-np.pi*tau/b).tolist(),
                common_transverse_cutoffs=controls,wavepacket_samples=plane_responses(c,tau,b[0]))
    (Path(__file__).parent/"angular_pole.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:result[k] for k in ("pressure_tau","polar_completion","eta_from_pressure","max_polar_pressure_difference")},indent=2))


if __name__=="__main__":
    main()
