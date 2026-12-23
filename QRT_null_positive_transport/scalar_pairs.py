"""Relativistic pair creation, Mellin polar spectrum and independent scalar-exchange optics.

hbar=c=1, +---. Results are linear-response coefficients at tree level.
"""
from pathlib import Path
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
MASS, CLOCK_MASS = 1., 64.
Y_SOURCE, Y_CLOCK = .15, -.30
ETA = -np.pi*MASS*CLOCK_MASS/(3*Y_SOURCE*Y_CLOCK)
DIRECTIONS = np.array([[0.,0.,1.], [1.,2.,-.4], [-.7,.3,.2]])
DIRECTIONS /= np.linalg.norm(DIRECTIONS,axis=1)[:,None]
PACKET = [
    (2.23, (.31,.12,.23), .74+.16j),
    (2.61, (-.92,.28,.41), -.35+.21j),
    (3.12, (.2,1.32,-.44), .18-.41j),
    (3.96, (.18,-.66,.77), -.25-.12j),
]


def mink(a,b):
    return a[0]*b[0]-a[1:]@b[1:]


def gamma_matrices():
    ident=np.eye(2)
    zero=np.zeros((2,2))
    pauli=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    return [np.diag([1,1,-1,-1])]+[np.block([[zero,x],[-x,zero]]) for x in pauli]


GAMMA=gamma_matrices()


def slash(p):
    return GAMMA[0]*p[0]-sum(mat*component for mat,component in zip(GAMMA[1:],p[1:]))


def boost(p,velocity):
    gamma=1/np.sqrt(1-velocity@velocity)
    vdot=velocity@p[1:]
    spatial=p[1:]+(gamma*p[0]+gamma**2/(1+gamma)*vdot)*velocity
    return np.r_[gamma*(p[0]+vdot),spatial]


def stress_spin_trace(invariant, momentum, k):
    """Average the local symmetrized Dirac stress insertion over two-body phase space."""
    energy=np.sqrt(invariant**2+momentum@momentum)
    v=momentum/energy
    angles,weights=leggauss(6)
    eye=np.eye(4)
    scalar=0.
    stress=0.
    for z,weight in zip(angles,weights):
        for phi in np.arange(8)*np.pi/4:
            n=np.array([np.sqrt(1-z*z)*np.cos(phi),np.sqrt(1-z*z)*np.sin(phi),z])
            relative=n*np.sqrt(invariant**2/4-MASS**2)
            p=boost(np.r_[invariant/2,relative],v)
            q=boost(np.r_[invariant/2,-relative],v)
            pair=(slash(p)+MASS*eye)@(slash(q)-MASS*eye)
            scalar+=weight*np.trace(pair).real/16
            stress+=weight*mink(p-q,k)*np.trace(pair@slash(k)).real/32
    return stress/scalar


def mellin_spectrum(invariant, D, frequencies, angular_order):
    """Diagonals at unit scalar-density amplitude via the vacuum-to-pair vertex."""
    z,weights=leggauss(angular_order)
    beta=np.sqrt(1-(2*MASS/invariant)**2)
    p=D*(1+beta*z)/2
    q=D-p
    vertex=MASS*(q-p)/(invariant**2-4*MASS**2)
    phase=np.exp(1j*frequencies[:,None]*np.log(p/q))
    # Odd spin-summed vertex kills the cosine term in the angular integral.
    return -np.tanh(np.pi*frequencies)*((phase.imag/np.sqrt(p*q))@(weights*vertex/2))


def calibrate_port_mass(shift):
    """Read momentum at a specified locally measured group speed, as in the phase rod."""
    mass=CLOCK_MASS+shift
    speed=.42
    p=brentq(lambda x:x/np.hypot(mass,x)-speed,0,2*mass)
    return p*np.sqrt(1-speed*speed)/speed


def responses(direction, samples, extent, order, angular_order):
    raw,weights=leggauss(order)
    sigma=raw*extent
    weights=weights*extent
    modular=2*np.pi*sigma/np.sinh(np.pi*sigma)
    k=np.r_[1.,direction]
    records=[]
    for invariant,spatial,amp in PACKET:
        spatial=np.array(spatial)
        four=np.r_[np.hypot(invariant,np.linalg.norm(spatial)), spatial]
        D=mink(four,k)
        H=mellin_spectrum(invariant,D,sigma,angular_order)
        c=float(-weights@(modular*H))
        stress=stress_spin_trace(invariant,spatial,k)
        records.append((D,spatial,amp,invariant,c,stress,H))
    curves=[]
    for v in samples:
        position=np.array([.16,-.21,.11])
        c=c2=T=phi=phi2=massive_phi=0.
        for D,spatial,amp,invariant,coeff,stress,H in records:
            value=(amp*np.exp(1j*(D*v-spatial@position))).real
            c+=value*coeff
            c2-=D*D*value*coeff
            T+=value*stress
            phi+=Y_SOURCE*value/invariant**2
            phi2-=Y_SOURCE*D*D*value/invariant**2
            massive_phi+=Y_SOURCE*value/(invariant**2-.8**2)
        # Parallel null paths keep their coordinate spacing in a Weyl metric.
        # Calibrated local fringe gradients measure each of the two proper lengths.
        def area(shift):
            return (calibrate_port_mass(shift)/CLOCK_MASS)**2
        step=.002
        def area_slope(field):
            return (area(step*Y_CLOCK*field)-area(-step*Y_CLOCK*field))/(2*step)
        curves.append(dict(v=float(v),completion=c,completion_second=c2,
                           stress=T,area=area_slope(phi),ricci=-2*Y_CLOCK*phi2/CLOCK_MASS,
                           massive_area=area_slope(massive_phi)))
    summary=[]
    for D,_,_,mass,c,stress,H in records:
        summary.append(dict(pair_mass=mass,null_frequency=D,
                            polar_completion=c,spinor_stress=stress,
                            analytic_completion=-2*np.pi*MASS/(3*mass**2),
                            residual=abs(D*D*c-2*np.pi*stress)))
    return curves,summary


def retarded_check():
    # Abel-switch-on solves the driven KG equation from zero initial data.
    # Extrapolate the response at t=0 in the switch-on rate; none of the
    # invariant masses used here is at the exchange pole.
    results=[]
    for mu in [0.,.8]:
        mass,spatial,_=PACKET[1]
        q=np.linalg.norm(spatial)
        energy=np.hypot(mass,q)
        values=[]
        for eps in [.32,.16,.08,.04]:
            def deriv(t,y):
                return [y[1],-(q*q+mu*mu)*y[0]-Y_SOURCE*np.exp((eps+1j*energy)*t)]
            sol=solve_ivp(deriv,(-26/eps,0),[0j,0j],method="DOP853",rtol=1e-10,atol=2e-13)
            assert sol.success
            values.append(float(sol.y[0,-1].real))
        # The real part is even in the switch-on rate. Use the two smallest.
        extrap=(4*values[-1]-values[-2])/3
        results.append(dict(exchange_mass=mu,switched_values=values,extrapolated=extrap,
                            particular=Y_SOURCE/(mass**2-mu**2)))
    return results


def identical_null_sheet():
    """Two 4D scalar preparations with equal optical area at every point of one null sheet."""
    D=2.
    masses=[2.23,3.96]
    nodes,weights=leggauss(360)
    freq=12*nodes
    modular=2*np.pi*freq/np.sinh(np.pi*freq)
    samples=np.linspace(0,3,121)
    records=[]
    weighted=[]
    for mass in masses:
        # B/s is held equal, Q_perp=0 and Q^0-Q^3=D.
        amplitude=mass**2/masses[0]**2
        Q0=(D+mass**2/D)/2
        Qz=(mass**2/D-D)/2
        H=amplitude*mellin_spectrum(mass,D,freq,64)
        weighted.append(float(-12*weights@(H*modular)))
        saved=amplitude*mellin_spectrum(mass,D,samples,64)
        records.append(dict(pair_mass=mass,density_amplitude=amplitude,
                            four_momentum=[Q0,0,0,Qz],polar_diagonal=saved.tolist(),
                            optical_area=2*Y_CLOCK*Y_SOURCE*amplitude/(CLOCK_MASS*mass**2),
                            weighted_completion=weighted[-1]))
    delta=np.array(records[0]["polar_diagonal"])-records[1]["polar_diagonal"]
    gap=float(np.max(np.abs(delta)))
    assert gap>.004 and abs(weighted[0]-weighted[1])<1e-8
    return dict(boost_frequencies=samples.tolist(),examples=records,
                maximum_polar_difference=gap,weighted_difference=abs(weighted[0]-weighted[1]))


def universal_fermion_gain():
    # Choose a heavy exchange frequency independently of the pair source.
    mu=3.6
    central=2.5
    y=.003
    Y=y*CLOCK_MASS/MASS
    static_factor=-np.pi*MASS*CLOCK_MASS/(3*y*Y)
    eta0=static_factor*(1-mu**2/central**2)
    raw,weights=leggauss(360)
    sigma=12*raw
    modular=2*np.pi*sigma/np.sinh(np.pi*sigma)
    rows=[]
    for mass in [2.25,2.47,central,2.53,2.95]:
        for direction in DIRECTIONS:
            spatial=np.array([.24,-.81,.62])
            D=np.hypot(mass,np.linalg.norm(spatial))-spatial@direction
            c=float(-12*weights@(modular*mellin_spectrum(mass,D,sigma,64)))
            d=2*Y*y/(CLOCK_MASS*(mass**2-mu**2))
            pred=eta0*d
            rows.append(dict(pair_mass=mass,direction=direction.tolist(),
                             polar_completion=c,area=d,predicted_completion=pred,
                             fractional_prediction_error=(pred-c)/c))
    assert eta0>0 and max(abs(r["fractional_prediction_error"]) for r in rows if r["pair_mass"]==central)<1e-8
    assert min(abs(r["fractional_prediction_error"]) for r in rows if r["pair_mass"]==2.95)>.3
    return dict(exchange_mass=mu,reference_pair_mass=central,source_charge=y,probe_charge=Y,
                common_fractional_mass_coupling=y/MASS,flat_prediction=eta0,rows=rows)


def main():
    samples=np.linspace(-2,3,35)
    screens=[]
    for n in DIRECTIONS:
        curves,items=responses(n,samples,12,280,44)
        c=np.array([r["completion"] for r in curves])
        a=np.array([r["area"] for r in curves])
        am=np.array([r["massive_area"] for r in curves])
        rms=lambda x:float(np.sqrt(np.mean(x*x)))
        screens.append(dict(direction=n.tolist(),spectral_lines=items,curves=curves,
                            area_relative_rms=rms(c-ETA*a)/rms(c),
                            massive_relative_rms=rms(c-ETA*am)/rms(c),
                            stat_focus_error=max(abs(r["completion_second"]+2*np.pi*r["stress"]) for r in curves),
                            geom_focus_error=max(abs(r["completion_second"]+ETA*r["ricci"]) for r in curves)))
    eta_same_sign=-ETA
    resolutions=[]
    for extent,count in [(4,96),(7,180),(10,240),(12,280)]:
        _,items=responses(DIRECTIONS[0],[],extent,count,44)
        resolutions.append(dict(max_boost_frequency=extent,nodes=count,
                                max_weighted_error=max(abs(r["polar_completion"]-r["analytic_completion"]) for r in items)))
    response=dict(units="hbar=c=1",fermion_mass=MASS,clock_mass=CLOCK_MASS,
                  source_coupling=Y_SOURCE,clock_coupling=Y_CLOCK,
                  eta_opposite_charge=ETA,eta_same_magnitude_equal_sign=eta_same_sign,
                  screens=screens,mellin_convergence=resolutions,retarded_drive=retarded_check(),
                  identical_null_sheet=identical_null_sheet(),universal_fermion_gain=universal_fermion_gain())
    assert max(r["area_relative_rms"] for r in screens)<1e-7
    assert max(r["stat_focus_error"] for r in screens)<2e-9
    assert max(r["geom_focus_error"] for r in screens)<2e-9
    assert min(r["massive_relative_rms"] for r in screens)>.03
    assert max(abs(r["extrapolated"]-r["particular"]) for r in response["retarded_drive"])<2e-7
    (HERE/"scalar_pairs.json").write_text(json.dumps(response,indent=2)+"\n",encoding="utf-8")
    print("Sectors",[(r["area_relative_rms"],r["massive_relative_rms"]) for r in screens])
    print("Mellin convergence",resolutions)
    print("Driven mediator",response["retarded_drive"])


if __name__=="__main__":
    with threadpool_limits(limits=1):
        main()
