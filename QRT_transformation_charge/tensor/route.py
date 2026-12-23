"""Copy costs of heralded Bell-pair routing via native vacuum links."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize_scalar
from scipy.special import ive
from threadpoolctl import threadpool_limits

from tilt import hopping


def probabilities(length, shear):
    nq=length//2
    momenta=2*np.pi*(np.arange(nq)+.5)/length-np.pi/2
    ds=np.array([[1,0,0],[0,1,0],[0,0,1],[2,1,0]])
    x,y,z=ds.T
    idx=(2*(x%2)+y%2)*length+z
    bond=np.zeros(len(ds),complex)
    for kx in momenta:
        for ky in momenta:
            hx,hy,hz=hopping(length,kx,ky)
            e,u=eigh((1+shear)*hx+(1-shear)*hy+hz,driver="evd")
            v=u[:,e<0]
            bond+=(v[idx]@v[0])*np.exp(1j*(kx*x+ky*y))/nq**2
    return abs(bond)**2/4


def covariance(prob):
    ds=np.array([[1,0,0],[0,1,0],[0,0,1],[2,1,0]])[:len(prob)]
    return (ds.T*prob)@ds/len(prob)


def endpoint(r,t,prob):
    nu=t*prob/len(prob)
    if len(prob)==3:
        return np.prod(ive(abs(r),nu))
    limit=int(18*np.sqrt(1+nu[3])+np.max(abs(r))+24)
    j=np.arange(-limit,limit+1)
    return float(ive(abs(r[2]),nu[2]) * (ive(abs(j),nu[3])*ive(abs(r[1]-j),nu[1]))@ive(abs(r[0]-2*j),nu[0]))


def measure(r,prob):
    r=np.array(r)
    cov=covariance(prob)
    prediction=r@np.linalg.solve(cov,r)/5
    predicted_cost=np.exp(2.5)*(2*np.pi)**1.5*np.sqrt(np.linalg.det(cov))*prediction**2.5
    # Generic span brackets the optimum from every tested protocol. No time prediction seeds the minimization.
    def objective(log_time):
        t=np.exp(log_time)
        p=endpoint(r,t,prob)
        return log_time-np.log(max(p,1e-300))
    fit=minimize_scalar(objective,bounds=(np.log(.01),np.log(1e9)),method="bounded",
                        options={"xatol":1e-10})
    t=np.exp(fit.x)
    return dict(displacement=r.tolist(),observed_best_budget=t,asymptotic_budget=prediction,
                expected_copies=np.exp(fit.fun),success_probability=endpoint(r,t,prob),
                cost_ratio=np.exp(fit.fun)/predicted_cost,time_ratio=t/prediction)


def run():
    step=.0002
    probabilities_by_size=[]
    for length in (8,16,24):
        base,plus,minus=[probabilities(length,s) for s in (0,step,-step)]
        slope=(np.log(plus[0])-np.log(minus[0]))/(2*step)
        probabilities_by_size.append(dict(length=length,flat=base.tolist(),plus=plus.tolist(),
                                          minus=minus.tolist(),shear_step=step,
                                          x_log_variance_slope=slope,cone_slope=2.,
                                          area_scale_independent_ratio=slope/2))
    records=[]
    for m in (3,4):
        p=np.array(probabilities_by_size[-1]["flat"][:m])
        data=[]
        for size in (2,8,32,96):
            for ray in ((1,0,0),(0,1,0),(1,1,0),(1,-1,0),(1,1,1)):
                data.append(measure(size*np.array(ray),p))
        final=data[-5:]
        xx,yy,diag,anti,_=[row["observed_best_budget"]*5/96**2 for row in final]
        matrix=np.linalg.inv(covariance(p))
        recovered=(diag-anti)/4
        assert max(abs(row["time_ratio"]-1) for row in final)<.001
        assert abs(recovered-matrix[0,1])<.02
        records.append(dict(port_count=m,covariance=covariance(p).tolist(),gram=matrix.tolist(),
                            measured_xx=xx,measured_yy=yy,measured_xy=recovered,tests=data))
    return dict(vacuum_calibrations=probabilities_by_size,records=records)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    with threadpool_limits(limits=1):
        result=run()
    raw=json.dumps(result,indent=2,allow_nan=False)
    if args.write: Path(__file__).with_suffix(".json").write_text(raw+"\n",encoding="utf-8")
    print(raw)
