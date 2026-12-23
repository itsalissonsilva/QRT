"""Resolve a held-out tensor perturbation of the previously calibrated relativistic scalar-exchange phase."""
from pathlib import Path
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from threadpoolctl import threadpool_limits


def modes(omega, cosine, sigma, isotropic=False):
    # +--- Dirac pair convention, source mass and real density amplitude equal to one.
    z,weights=leggauss(72)
    p=(omega+np.sqrt(omega**2-4)*z)/2
    q=omega-p
    p2=lambda z:(3*z*z-1)/2
    # Full relative-momentum azimuth integrated around the observed null axis.
    azimuth=1 if isotropic else 1-2.5*p2(cosine)*p2(z)
    vertex=(q-p)/(omega**2-4)
    return -np.tanh(np.pi*sigma)*(np.sin(sigma[:,None]*np.log(p/q))@
                                  (weights*vertex*azimuth/(2*np.sqrt(p*q))))


def main():
    mass,clock_mass,y,Y=1.,64.,.15,-.30
    eta=-np.pi*mass*clock_mass/(3*y*Y)
    sgrid,weights=leggauss(360)
    sigma=12*sgrid
    weighted=12*weights*2*np.pi*sigma/np.sinh(np.pi*sigma)
    curves=[]
    for omega in [2.23,2.61,3.96]:
        area=2*Y*y/(clock_mass*omega**2)
        c0=float(-weighted@modes(omega,0.,sigma,isotropic=True))
        for cos_u in [0.,.25,1/np.sqrt(3),.82,1.]:
            spectrum=modes(omega,cos_u,sigma)
            c=float(-weighted@spectrum)
            # Angular average of the local conserved physical stress trace.
            ordinary_Tkk=-mass*(1-cos_u**2)/2
            difference=c-c0
            curves.append(dict(pair_mass=omega,ray_axis_cosine=cos_u,
                               positive_polar_response=c,ordinary_null_stress=ordinary_Tkk,
                               predicted_from_pressure=2*np.pi*ordinary_Tkk/omega**2,
                               same_calibrated_area=eta*area,scalar_completion=c0,
                               change_relative_to_scalar=difference,
                               response_over_scalar=c/c0,
                               peak_polar_diagonal=float(np.max(abs(spectrum)))))
            assert abs(c-2*np.pi*ordinary_Tkk/omega**2)<2e-9
            assert abs(c0-eta*area)<2e-9
            assert abs(difference-np.pi*mass*(cos_u**2-1/3)/omega**2)<3e-9
    result=dict(eta_from_prior_flat_parameters=eta,profiles=curves)
    Path(__file__).with_suffix(".json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print("transverse and aligned completion / scalar",curves[0]["response_over_scalar"],
          curves[4]["response_over_scalar"],"aligned boost spectrum peak",curves[4]["peak_polar_diagonal"])


if __name__=="__main__":
    with threadpool_limits(limits=1):
        main()
