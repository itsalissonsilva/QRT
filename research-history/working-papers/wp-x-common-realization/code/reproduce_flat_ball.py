"""Analytic normalization control only, not a physical common realization."""
from pathlib import Path
import json
import hashlib
import numpy as np
from scipy.integrate import quad

ROOT=Path(__file__).resolve().parents[1]


def evaluate():
    checks=[]
    names=set()
    def check(name,condition,value=None):
        if name in names:
            raise AssertionError("Duplicate check "+name)
        names.add(name)
        checks.append(dict(name=name,passed=bool(condition),value=value))
        if not condition:
            raise AssertionError(name+": "+str(value))
    ell,L=1.3,1.7
    volume0=4*np.pi*ell**3/3
    area0=4*np.pi*ell**2
    def radial(function):
        return quad(lambda r:4*np.pi*r*r*function(r),0,ell,
                    epsabs=2e-12,epsrel=2e-12)[0]
    def profiles(r):
        return np.array([(r*r-3*ell*ell/5)/(L*L),
                         (r**4-3*ell**4/7)/(L**4)])
    def gradients(r):
        return np.array([2*r/L**2,4*r**3/L**4])
    def laplacians(r):
        return np.array([6/L**2,20*r*r/L**4])
    def weight(r):
        return (ell*ell-r*r)/(2*ell)
    def state(eps):
        eps=np.asarray(eps)
        integral=radial(lambda r:np.exp(3*np.dot(eps,profiles(r))))
        offset=np.log(volume0/integral)/3
        def u(r):return np.dot(eps,profiles(r))+offset
        def curvature(r):
            return np.exp(-2*u(r))*(-4*np.dot(eps,laplacians(r))
                       -2*np.dot(eps,gradients(r))**2)
        vol=radial(lambda r:np.exp(3*u(r)))
        area=area0*np.exp(2*u(ell))
        spectral=radial(lambda r:weight(r)*curvature(r)*np.exp(3*u(r)))/(4*np.pi)
        return np.array([offset,vol,area,spectral])
    for i in range(2):
        mean=radial(lambda r,i=i:profiles(r)[i])/volume0
        check("profile_"+str(i+1)+"_zero_volume_mean",abs(mean)<1e-13,mean)
    weighted_volume=radial(weight)
    weighted_r2=radial(lambda r:weight(r)*r*r)
    check("weight_mass_exact",abs(weighted_volume-4*np.pi*ell**4/15)<1e-12)
    check("weighted_r_squared_exact",abs(weighted_r2-4*np.pi*ell**6/35)<1e-12)
    area_slopes=np.array([16*np.pi*ell**4/(5*L**2),
                          32*np.pi*ell**6/(7*L**4)])
    spectral_slopes=np.array([-8*ell**4/(5*L**2),
                              -16*ell**6/(7*L**4)])
    curvature_profiles=[[-24/L**2,0.],[0.,-80/L**4]]
    for i in range(2):
        check("direction_"+str(i+1)+"_exact_weighted_identity",
              abs(area_slopes[i]+2*np.pi*spectral_slopes[i])<1e-12)
    rows=[]
    directions={"quadratic":[1.,0.],"quartic":[0.,1.],"mixed":[.7,-.4]}
    steps=[.02,.01,.005,.0025]
    for name,direction in directions.items():
        d=np.asarray(direction)
        previous=None
        for j,step in enumerate(steps):
            plus,minus=state(step*d),state(-step*d)
            derivative=(plus-minus)/(2*step)
            analytic=np.array([0.,0.,np.dot(d,area_slopes),
                                np.dot(d,spectral_slopes)])
            error=np.abs(derivative-analytic)
            residual=derivative[2]-2/ell*derivative[1]+2*np.pi*derivative[3]
            check(name+"_step_"+str(j)+"_exact_volume_path",
                  max(abs(plus[1]-volume0),abs(minus[1]-volume0))<2e-12)
            if previous is not None:
                ratio=previous/max(abs(residual),1e-30)
                check(name+"_step_"+str(j)+"_second_order_residual",
                      3.8<ratio<4.2,ratio)
            previous=abs(residual)
            rows.append(dict(direction=name,vector=direction,step=step,
                             derivative=derivative.tolist(),analytic=analytic.tolist(),
                             absolute_errors=error.tolist(),weighted_residual=float(residual)))
        check(name+"_final_derivative_tolerance",
              max(error[2:])<3e-5,float(max(error[2:])))
    step=.002
    c_second=(state([step,0])[0]+state([-step,0])[0]-2*state([0,0])[0])/step**2
    c_expected=-36*ell**4/(175*L**4)
    check("normalization_second_derivative",
          abs(c_second-c_expected)<2e-8,dict(actual=c_second,exact=c_expected))
    # Supplied Euclidean sphere, pure normal displacement:
    # g=cos(theta) has zero integral and hence delta V=delta A=0.
    volume_shape=2*np.pi*ell**2*quad(lambda z:z,-1,1)[0]
    area_shape=2/ell*volume_shape
    check("pure_boundary_control_zero_volume",abs(volume_shape)<1e-14)
    check("pure_boundary_control_zero_area",abs(area_shape)<1e-14)
    return dict(
        status="analytic control only; no physical state, entropy law or gravitational achievement",
        reference=dict(ell=ell,L=L,volume=volume0,area=area0),
        exact=dict(area_slopes=area_slopes.tolist(),
                   spectral_curvature_slopes=spectral_slopes.tolist(),
                   curvature_profiles_constant_and_r_squared=curvature_profiles,
                   normalization_second_derivative=c_expected),
        rows=rows,checks=checks,checks_count=len(checks),distinct_check_names=len(names),
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


if __name__=="__main__":
    out=evaluate()
    target=ROOT/"data"/"flat_ball_benchmark.json"
    target.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(json.dumps(dict(path=str(target),checks=out["checks_count"])))

