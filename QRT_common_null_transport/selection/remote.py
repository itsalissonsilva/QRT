"""Separated sources for two mixed massive relationships and a Dirac stress continuum.

The ordinary spinor loop is evaluated independently of the transfer equations for
the two scalar clocks. Natural units, one charged four-component flavor.
"""
from pathlib import Path
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad

HERE = Path(__file__).resolve().parent
MASS = 1.
YUKAWA = .08
MATRIX = np.array([[1.15,-.45],[-.45,.68]])
MASSES2, AXES = np.linalg.eigh(MATRIX)
OVERLAP = AXES[0,:]*AXES[1,:]
# A specified flat two-derivative subtraction at scale 6m. Its operational
# identification with the moving receiver is a separate measurement.
TAU_ZERO = -MASS*np.log1p(6.**2)/(24*np.pi**2)


def stress_density(t):
    return -MASS/(24*np.pi**2)*np.maximum(0,1-4*MASS**2/t)**1.5


def residue(z):
    s = z/(4*MASS**2)
    shift = quad(lambda u:u**4/(1-s+s*u*u),0,1)[0]
    return TAU_ZERO-MASS*s*shift/(12*np.pi**2)


def transfer(z):
    return np.linalg.inv(MATRIX-z*np.eye(2))[1,0]


def kernels(r, masses, cosine):
    """Yukawa Green function and its first and second directional derivatives."""
    m = np.asarray(masses)
    val = np.exp(-r*m)/(4*np.pi*r)
    dr = -(m+1/r)*val
    drr = (m*m+2*m/r+2/r**2)*val
    return np.stack([val, cosine*dr,cosine*cosine*drr+(1-cosine*cosine)*dr/r])


def profile(events,normal,sources,order):
    # Integrate the two-fermion continuum in its invariant mass.
    nodes, weights=leggauss(order)
    u=(nodes+1)/2
    mass=2*MASS + u/(1-u)
    t=mass**2
    continuum_weight=(weights/2)*(2*mass)/(1-u)**2*stress_density(t)
    continuum_weight *= -MATRIX[1,0]/((MASSES2[0]-t)*(MASSES2[1]-t))
    tau=np.array([residue(v) for v in MASSES2])
    result=[]
    for xyz,time in events:
        optical=np.zeros(3)
        statistical=np.zeros(3)
        light=np.zeros(3)
        for position,amplitude in sources:
            vec=xyz-position
            distance=np.linalg.norm(vec)
            assert distance>abs(time)  # release has not arrived from this source
            direction=np.dot(vec,normal)/distance
            poles=kernels(distance,np.sqrt(MASSES2),direction)
            mass_kernel=kernels(distance,mass,direction)
            optical+=2*YUKAWA/MASS*amplitude*(poles@OVERLAP)
            light+=2*YUKAWA/MASS*amplitude*poles[:,0]*OVERLAP[0]
            statistical+=-2*np.pi*YUKAWA*amplitude*(poles@(OVERLAP*tau)+mass_kernel@continuum_weight)
        eta=-np.pi*MASS*tau[0]
        result.append(dict(t=time,position=xyz.tolist(),area_expansion_minus_R=optical.tolist(),
                           light_pole_optics=light.tolist(),completion_slope_curvature=statistical.tolist(),
                           Tkk=-statistical[2]/(2*np.pi),defect=(statistical-eta*optical).tolist()))
    return result


def main():
    profiles=[]
    for d in (2.5,5.,9.,13.):
        cases=(("single",[([d,0.,0.],1.)],[0.,0.,1.]),
               ("negative",[([d,0.,0.],-1.)],[0.,0.,1.]),
               ("offset_pair",[([d,.8,.5],1.),([d+1.,-.3,1.5],-.65)],[0.,.6,.8]),
               ("tilted",[([d,0.,0.],1.),([d,.5,-.8],.4)],[.36,.48,.8]))
        for name,sources,n in cases:
            direction=np.array(n)
            assert abs(np.linalg.norm(direction)-1)<1e-12
            events=[(v*direction,v) for v in np.linspace(-1.,1.,17)]
            data=profile(events,direction,sources,96)
            control=profile(events,direction,sources,64)
            err=np.max(np.abs(np.array([r["defect"] for r in data])-np.array([r["defect"] for r in control])))
            assert err<2e-11
            values=np.array([r["completion_slope_curvature"] for r in data])
            defects=np.array([r["defect"] for r in data])
            profiles.append(dict(offset=d,source=name,direction=n,events=data,
                            relative_defects=(np.linalg.norm(defects,axis=0)/np.linalg.norm(values,axis=0)).tolist(),
                            quadrature_difference=err))
    # Check the pole plus continuum decomposition by a separate ordinary
    # Euclidean-momentum evaluation, away from all isolated poles.
    residual=[]
    for z in (-.1,-1.,-5.):
        integral=quad(lambda t:stress_density(t)*transfer(t)/(t-z),4*MASS**2,np.inf,epsabs=1e-12)[0]
        split=sum(b*residue(v)/(v-z) for b,v in zip(OVERLAP,MASSES2))+integral
        residual.append(abs(split-transfer(z)*residue(z)))
    assert max(residual)<2e-11
    out=dict(mass_matrix=MATRIX.tolist(),masses=np.sqrt(MASSES2).tolist(),overlaps=OVERLAP.tolist(),
             tau_static=TAU_ZERO,tau_light=residue(MASSES2[0]),
             eta_light=-np.pi*MASS*residue(MASSES2[0]),ordinary_spectral_check=residual,profiles=profiles)
    (HERE/"remote.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    for row in profiles:
        if row["source"]=="single":print(row["offset"],row["relative_defects"])


if __name__=="__main__":
    main()
