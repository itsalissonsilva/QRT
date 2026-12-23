"""Clock cost of transferring a dual-rail Bell half through an oblique Dirac band."""
import argparse
import json
from itertools import product
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from threadpoolctl import threadpool_limits


def components(p, parameters):
    x,y,z=p.T
    a,b,c,d=parameters
    return 2*np.stack((a*np.sin(x),b*np.sin(y)-d*np.sin(2*x+y),c*np.sin(z)),axis=-1)


def hamiltonian(p, parameters):
    x,y,z=components(p.reshape(1,3),parameters)[0]
    return np.array([[z,x-1j*y],[x+1j*y,-z]])


def bracket_metric(scale, parameters):
    metric=np.empty((3,3))
    kicks=scale/8
    for i,ki in enumerate(np.eye(3)*scale):
        h0=hamiltonian(ki,parameters)
        for j,dq in enumerate(np.eye(3)*kicks):
            c=[]
            for shifted in (ki+dq,ki-dq):
                h1=hamiltonian(shifted,parameters)
                g=(h1+h0)/2
                commutator=h1@g-g@h0
                assert np.max(abs(commutator-np.eye(2)*np.trace(commutator)/2))<1e-12
                c.append(np.trace(commutator).real/2)
            metric[i,j]=(c[0]-c[1])/(2*kicks*scale)
    return metric


def capture(direction,k0,parameters,grid,weights):
    sigma=k0*.018*np.sqrt(k0/.20)
    time=10/sigma
    center=k0*np.array(direction)/np.linalg.norm(direction)
    p=center+sigma*grid
    energy=np.linalg.norm(components(p,parameters),axis=1)
    # A frequency-gradient estimate only seeds the search for the capture peak.
    def cone(k):
        return np.linalg.norm(components(k.reshape(1,3),parameters))
    eps=k0/500
    seed=time*np.array([(cone(center+e)-cone(center-e))/(2*eps) for e in np.eye(3)*eps])
    phase=np.exp(1j*(sigma*grid@seed-(energy-cone(center))*time))
    def objective(u):
        osc=weights*phase*np.exp(1j*(grid@u))
        value=osc.sum()
        grad=2*np.real(np.conj(value)*(1j*osc)@grid)
        return -abs(value)**2,-grad
    optimum=minimize(objective,np.zeros(3),jac=True,method="BFGS",tol=1e-12)
    cont=seed+optimum.x/sigma
    nearest=2*np.rint(cont/2)
    relative=np.array(list(product((-2,0,2),repeat=3)))
    candidates=nearest+relative
    probabilities=np.array([-objective((r-seed)*sigma)[0] for r in candidates])
    imax=probabilities.argmax()
    r=candidates[imax]
    return dict(launch=direction,clock_time=time,displacement=r.tolist(),speed=(r/time).tolist(),
                bell_capture_probability=probabilities[imax],continuous_peak=-optimum.fun,
                displacement_in_initial_widths=2*sigma*np.linalg.norm(r))


def design(v):
    x,y,z=v.T
    return np.stack((x*x,y*y,z*z,2*x*y,2*x*z,2*y*z),axis=1)


def clock_test(k0,parameters,h,grid,weight):
    unit=np.array([1.,2.,-1.])/np.sqrt(6)
    sigma=k0*.018*np.sqrt(k0/.20)
    momenta=k0*unit+sigma*grid
    mass=1.5*k0
    dm=.002*mass
    duration=30/k0
    def energies(points,m):
        return np.sqrt(np.sum(components(points,parameters)**2,axis=1)+m*m)
    splitting=energies(momenta,mass+dm/2)-energies(momenta,mass-dm/2)
    fringe=weight@np.exp(-1j*duration*splitting)
    measured=-np.angle(fringe)/(dm*duration)
    # Native centered momentum kicks and their accumulated dynamical phases.
    dp=k0/500
    v=np.array([weight@(energies(momenta+d,mass)-energies(momenta-d,mass))/(2*dp)
                for d in np.eye(3)*dp])
    predicted=np.sqrt(1-v@h@v)
    return dict(visibility=abs(fringe),mass=mass,rest_splitting=dm,clock_rate=measured,
                velocity=v.tolist(),flight_metric_prediction=predicted,
                relative_error=abs(predicted/measured-1))


def trial(k0,parameters,order):
    points,weights=np.polynomial.hermite_e.hermegauss(order)
    pgrid=np.array(list(product(points,repeat=3)))
    wgrid=np.prod(np.array(list(product(weights,repeat=3))),axis=1)/(2*np.pi)**1.5
    train=[[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,0,1],[0,1,1]]
    test=[[1,-1,0],[1,1,1],[1,2,-1],[-1,1,2],[2,-1,2]]
    rows=[capture(d,k0,parameters,pgrid,wgrid) for d in train+test]
    speed=np.array([r["speed"] for r in rows])
    coefficients=np.linalg.solve(design(speed[:6]),np.ones(6))
    xx,yy,zz,xy,xz,yz=coefficients
    h=np.array([[xx,xy,xz],[xy,yy,yz],[xz,yz,zz]])
    a,b,c,d=parameters
    velocity=2*np.array([[a,0,0],[-2*d,b-d,0],[0,0,c]])
    pred=np.linalg.inv(velocity.T@velocity)
    bracket=bracket_metric(k0,parameters)
    return dict(k0=k0,parameters=parameters,quadrature_order=order,measured_metric=h.tolist(),
                cone_metric=pred.tolist(),pulse_inverse_metric=bracket.tolist(),
                metric_relative_error=np.linalg.norm(h-pred)/np.linalg.norm(pred),
                pulse_vs_transmission=np.linalg.norm(bracket-np.linalg.inv(h))/np.linalg.norm(np.linalg.inv(h)),
                held_out_max_clock_error=float(np.max(abs(np.sqrt(design(speed[6:])@coefficients)-1))),
                min_capture=float(min(r["bell_capture_probability"] for r in rows)),directions=rows,
                clock=clock_test(k0,parameters,h,pgrid,wgrid))


def run():
    output=[]
    for params in ([1,1,1,0],[1.12,.94,.86,.16],[1.12,.94,.86,-.12]):
        for k0 in (.2,.1,.05,.025):
            output.append(trial(k0,params,10))
    check=trial(.1,[1.12,.94,.86,.16],14)
    expected=output[5]
    diff=max(abs(row["bell_capture_probability"]-ref["bell_capture_probability"])
             for row,ref in zip(check["directions"],expected["directions"]))
    assert diff<2.e-7 and min(row["min_capture"] for row in output)>.7
    return dict(runs=output,independent_quadrature_difference=diff)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    with threadpool_limits(limits=1):
        result=run()
    out=json.dumps(result,indent=2,allow_nan=False)
    if args.write: Path(__file__).with_suffix(".json").write_text(out+"\n",encoding="utf-8")
    print(out)
