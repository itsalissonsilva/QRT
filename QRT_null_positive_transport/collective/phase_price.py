"""Compulsory Bell bills from a Dirac interference phase in a local chart."""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq


def momentum_at_speed(mass, velocity):
    """Calibrate the opposing beams by the native current of a positive spinor."""
    alpha = np.array([[0.,1.],[1.,0.]])
    beta = np.diag([1.,-1.])
    def error(p):
        _,eigenvectors = np.linalg.eigh(alpha*p+beta*mass)
        spinor=eigenvectors[:,-1]
        return spinor@alpha@spinor-velocity
    return brentq(error,0,8*mass)


def main():
    rng = np.random.default_rng(24271)
    chart=np.array([[0,0,0],[.84,-.13,.2],[-.22,.64,.08],[.18,.12,-.81]])
    directions=rng.normal(size=(360000,3))
    directions/=np.linalg.norm(directions,axis=1,keepdims=True)
    phase_coordinates=directions@chart.T
    radius,velocity,window=20.,.6,4.
    thresholds=rng.uniform(-window,window,len(directions))
    theta0=np.arctan(.5)
    rows=[]
    for species,trig in enumerate((np.sin,np.cos),1):
        for field in (-.4,0.,.4):
            mass=np.sqrt(5)*trig(theta0+field/radius)
            p=momentum_at_speed(mass,velocity)
            phases=2*p*phase_coordinates
            assert np.max(abs(phases))<window
            flags=phases>thresholds[:,None]
            admitted=np.any(flags!=flags[:,:1],axis=1)
            counts=[]
            for left,right in ((0,1),(1,2),(2,3)):
                paid=flags[:,left]!=flags[:,right]
                predicted=p*np.linalg.norm(chart[left]-chart[right])/(2*window)
                se=np.sqrt(predicted*(1-predicted)/len(paid))
                assert abs(np.mean(paid)-predicted)<5*se
                assert abs(np.mean(paid[admitted])*np.mean(admitted)-np.mean(paid))<1e-14
                counts.append(dict(pair=[left,right],bills=int(np.sum(paid)),trials=len(paid),
                                   price=float(np.mean(paid)),predicted=float(predicted),
                                   standard_error=float(se)))
            rows.append(dict(species=species,angular_field=field,rest_mass=float(mass),
                             momentum=float(p),admitted=int(np.sum(admitted)),pairs=counts))
    result=dict(beam_speed=velocity,threshold_halfwidth=window,chart=chart.tolist(),tests=rows)
    (Path(__file__).parent/"phase_price.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print("Verified",sum(len(r["pairs"]) for r in rows),"raw split probabilities")


if __name__=="__main__":
    main()
