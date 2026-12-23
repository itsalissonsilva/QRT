"""PV-regulated large-N scalar determinant behind the collective response.

kernel(s) returns the real retarded spin-2 and scalar response factors relative
to the infrared pole. The whole packet support must lie below the bath cut.
"""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.special import gammaln


BATH_MASS = 2.
PAULI_VILLARS = 512.
SPECIES = 2**20


def moment(mass=BATH_MASS, regulator=PAULI_VILLARS):
    a, h = mass**2, regulator**2
    if not 0 < a < h:
        raise ValueError("The physical mass must be below the regulator.")
    return h/2 + a*np.log(a/h) - a*a/(2*h)


def curvature_coefficient(bath_mass=BATH_MASS, count=SPECIES, regulator=PAULI_VILLARS):
    return count*moment(bath_mass,regulator)/(12*(4*np.pi)**2)


def flat_saddle_potential(bath_mass=BATH_MASS, count=SPECIES, regulator=PAULI_VILLARS):
    a,h = bath_mass**2,regulator**2
    return count*(h*h-4*h*a+2*a*a*np.log(h/a)+3*a*a)/(128*np.pi**2)


def integrated_forms(s, bath_mass=BATH_MASS, regulator=PAULI_VILLARS, terms=400):
    """PV scalar form factors by termwise integration over proper time.

    Integrated Taylor coefficients are in powers of s/(4m²). Multiplying the
    coefficient by 4**n before combining logarithms keeps high orders stable.
    """
    s = np.asarray(s,dtype=float)
    a, h = bath_mass**2, regulator**2
    if not 0 < a < h or np.any(np.abs(s)>=4*a):
        raise ValueError("Series requires |s| < the two-bath-particle threshold.")
    n = np.arange(terms,dtype=float)
    d = 1-a/h
    # c_n=n!/(2n+1)!; moment(n)=Gamma(n)*[1−PV], n>=1.
    m = n[1:]
    factors = np.empty(terms)
    factors[0] = np.log(h/a)-d-d*d/2
    factors[1:] = np.exp(gammaln(m+1)+gammaln(m)-gammaln(2*m+2)+m*np.log(4.))
    factors[1:] *= 1-(a/h)**m*(1+m*d+m*(m+1)*d*d/2)
    next1 = 1/(2*(2*n+3))
    next2 = next1/(2*(2*n+5))
    cric = factors*next2
    cscalar = factors*(1/32.-next1/8.-next2/8.)
    arg = s/(4*a)
    return np.polynomial.polynomial.polyval(arg,cric),np.polynomial.polynomial.polyval(arg,cscalar)


def kernel(s, bath_mass=BATH_MASS, regulator=PAULI_VILLARS):
    """Factors multiplying -T2/(b*s), and T0/(2*b*s), respectively."""
    s = np.asarray(s,dtype=float)
    ric,curv = integrated_forms(s,bath_mass,regulator)
    inv = moment(bath_mass,regulator)
    return 1/(1+6*s*ric/inv),1/(1-12*s*(ric+3*curv)/inv)


def oscillator_kernel(s,bath_mass=BATH_MASS,regulator=PAULI_VILLARS):
    """Independent momentum integration of the scalar response in a time-varying spatial metric.

    Only the value and slope at zero are subtracted. The finite slope is fixed
    by the PV bath. The primitive mass derivatives are obtained analytically
    from their rational factors, at fixed spatial loop momentum.
    """
    a, h = bath_mass**2, regulator**2
    if s>=4*a:
        raise ValueError("The real-axis oscillator integral requires a subthreshold transfer.")
    b = curvature_coefficient(bath_mass,1,regulator)
    def radial(k,channel):
        k2 = k*k
        def primitive(mass2):
            e2 = k2 + mass2
            denom = 4*e2-s
            # TT angular average (k_i e_ij k_j)^2=2 k^4/15, e:e=1.
            # Trace angular average uses e=I/sqrt(3).
            val = (k2*k2/120 if channel==2 else (3*e2-k2)**2/48)
            val *= (k2/(2*np.pi**2)) / (e2**2.5*denom)
            d1 = -2.5/e2-4/denom
            d2 = 2.5/e2**2+16/denom**2
            if channel==0:
                d1 += 6/(3*e2-k2)
                d2 -= 18/(3*e2-k2)**2
            return val,val*d1,val*(d1*d1+d2)
        value = primitive(a)[0]
        pv,vp,vpp=primitive(h)
        return value-pv+(h-a)*vp-(h-a)**2*vpp/2
    # Split on the scales where the physical and regulator integrands change.
    spans=[0,bath_mass,4*bath_mass,regulator,8*regulator,100*regulator,np.inf]
    values=[sum(quad(radial,lo,hi,args=(channel,),epsabs=2e-14,epsrel=1e-9)[0]
                for lo,hi in zip(spans,spans[1:])) for channel in (2,0)]
    return 1/(1+s*values[0]/b), 1/(1-s*values[1]/(2*b))


def main():
    checks=[]
    for omega in (0.,.1,2.36,2.6,2.84,2.96,3.2,3.44,3.6,3.84):
        s=omega**2
        ric,r=integrated_forms(s)
        u2,u0=kernel(s)
        o2,o0=oscillator_kernel(s)
        np.testing.assert_allclose([o2,o0],[u2,u0],rtol=1.e-12,atol=0)
        checks.append(dict(omega=omega,F_Ric=float(ric),F_R=float(r),
                           u2=float(u2),u0=float(u0),independent_u2=o2,independent_u0=o0))
    record=dict(bath_mass=BATH_MASS,PV_mass=PAULI_VILLARS,bath_multiplicity=SPECIES,
                vacuum_moment=moment(),b=curvature_coefficient(),
                flat_saddle_V0=flat_saddle_potential(),checks=checks)
    (Path(__file__).parent/"bubble.json").write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")
    print("b",record["b"],"endpoint",checks[-1])


if __name__=="__main__":
    main()
