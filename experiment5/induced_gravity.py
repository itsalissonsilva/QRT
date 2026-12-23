"""Supplied four-dimensional scalar geometry: identical regulated action and cone measure."""
import numpy as np
from scipy.integrate import quad
from scipy.special import exp1
from common import save

def proper_integral(m,eps,regulator='sharp'):
    z=(m*eps)**2
    if regulator=='sharp':
        return (np.exp(-z)-z*exp1(z))/eps**2 if z>0 else 1/eps**2
    if regulator!='smooth':raise ValueError(regulator)
    f=lambda x:(-np.expm1(-x))**3*np.exp(-z*x)/x**2
    return quad(f,0,np.inf,epsabs=2e-11,epsrel=2e-11)[0]/eps**2

def cone_coefficient(n,xi=0.):
    # The xi term is the linear deficit/contact term only, not an exact finite-n formula.
    return (1/n-n)/12-xi*(1-n)

def sphere_heat(s,radius,xi):
    l=np.arange(int(np.ceil(np.sqrt(45*radius**2/s)))+1)
    return float(np.sum((2*l+1)*np.exp(-s*(l*(l+1)+2*xi)/radius**2)))

def run():
    rows=[]
    for reg in ('sharp','smooth'):
        for m in (0.,.5,2.):
            for eps in (.1,.2):
                j=proper_integral(m,eps,reg)
                for xi in (0.,1/6,.25):
                    invg=(1-6*xi)*j/(12*np.pi)
                    ent=j/(48*np.pi);contact=-xi*j/(8*np.pi)
                    step=1e-5
                    dw=lambda n:-j*cone_coefficient(n,xi)/(8*np.pi)
                    deriv=(dw(1+step)-dw(1-step))/(2*step)
                    rows.append(dict(regulator=reg,mass=m,cutoff=eps,xi=xi,J=j,
                      inverse_G_induced=invg,entropy_density_vN=ent,contact_density=contact,
                      generalized_density=ent+contact,action_density=invg/4,
                      replica_derivative=deriv,derivative_error=abs(deriv-invg/4)))
    heat=[]
    for radius in (.8,1.3):
        for xi in (0.,.1):
            target=8*np.pi*(1/6-xi)
            for s in (.01,.005,.002,.001):
                extracted=(4*np.pi*s*sphere_heat(s,radius,xi)-4*np.pi*radius**2)/s
                heat.append(dict(radius=radius,xi=xi,s=s,curvature_coefficient=extracted,
                                 expected=target,error=abs(extracted-target)))
    species=[(1,0.,0.),(2,.5,0.),(1,2.,.1)]
    invg=sum(n*(1-6*xi)*proper_integral(m,.1)/(12*np.pi) for n,m,xi in species)
    ent=sum(n*(1-6*xi)*proper_integral(m,.1)/(48*np.pi) for n,m,xi in species)
    return dict(units='hbar=c=1; d=4; entropy and curvature comparison per unit planar area',
      geometry='Supplied Rindler half-space and smooth S2 x R2 heat-trace calibration, not selected geometry',
      coupling_rows=rows,sphere_heat=heat,mixed_species=dict(species=species,inverse_G=invg,entropy_density=ent),
      sharp_coarse_shell=dict(cutoffs=[.1,.2],mass=.5,delta_inverse_G=(proper_integral(.5,.1)-proper_integral(.5,.2))/(12*np.pi)),
      qualifications='Nonminimal equality uses generalized/conical entropy including contact term; no finite renormalized G fixed without bare coupling and renormalization condition.')

if __name__=='__main__':save('induced_gravity',run())
