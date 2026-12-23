"""Geodesic balls and actual Gaussian readout on a boundary-supported affine elastic state."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp,simpson
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from scipy.stats import qmc
from threadpoolctl import threadpool_limits

from curved_ball import ElasticBox,BallSampler,entropy


def balls(gradient,R,gap,mean,sigma2,resolution):
    # gradient is the derivative of normalized RMS J at the physical center.
    b=gradient*(mean**2+sigma2)/mean
    phi=np.linspace(0,np.pi,resolution)
    # Ray headings are measured from the material x-axis. Along proper length
    # (x',y',theta')=(J cos(theta),J sin(theta),J_x sin(theta)). Integrate
    # the initial-heading derivative as well to obtain the proper surface area.
    def rod(x):
        return np.sqrt(((mean+b*x)**2+sigma2)/(mean**2+sigma2))
    def equations(s,state):
        x,y,theta,dx,dy,dt=state[:-1].reshape(6,-1)
        j=rod(x)
        jx=b*(mean+b*x)/((mean**2+sigma2)*j)
        jxx=b*b*sigma2/((mean**2+sigma2)**2*j**3)
        cs,sn=np.cos(theta),np.sin(theta)
        area=2*np.pi*simpson(y*np.hypot(dx,dy)/j**2,x=phi)
        return np.r_[j*cs,j*sn,jx*sn,jx*dx*cs-j*sn*dt,jx*dx*sn+j*cs*dt,
                     jxx*dx*sn+jx*cs*dt,area]
    zero=np.zeros_like(phi)
    init=np.r_[zero,zero,phi,zero,zero,np.ones_like(phi),0.]
    sol=solve_ivp(equations,(0,1.5*R+gap),init,dense_output=True,rtol=1e-10,atol=1e-12)
    assert sol.success
    target=4*np.pi*R**3/3
    ell=brentq(lambda s:sol.sol(s)[-1]-target,.6*R,1.3*R,xtol=1e-13)
    def surface(s):
        state=sol.sol(s)
        x,y,t,dx,dy,dt=state[:-1].reshape(6,-1)
        material_angle=np.arctan2(np.maximum(y,0),x)
        assert np.all(np.diff(material_angle)>0)
        area=2*np.pi*simpson(y*np.hypot(dx,dy)/rod(x)**2,x=phi)
        return area,PchipInterpolator(np.cos(material_angle)[::-1],np.hypot(x,y)[::-1])
    return dict(gradient=gradient,relative_R_gradient=R*gradient,mean_gradient=b,proper_radius=ell,
                volume=float(sol.sol(ell)[-1]),area=surface(ell)[0],
                scalar_center=(4*sigma2-6*mean*mean)*b*b/(mean*mean+sigma2)**2),(
                    surface(ell-gap/2)[1],surface(ell+gap/2)[1])


def evaluate(grid,cov,center,surfaces):
    points=grid-center
    d=np.linalg.norm(points,axis=1)
    mu=points[:,0]/d
    inside,outer=[d<boundary(mu) for boundary in surfaces]
    assert np.all(outer[inside])
    ix=np.ix_(outer,outer)
    x,p=cov[0][ix],cov[1][ix]
    small=inside[outer]
    return .5*(entropy(x[np.ix_(small,small)],p[np.ix_(small,small)])+
               entropy(x,p)-entropy(x[np.ix_(~small,~small)],p[np.ix_(~small,~small)]))


def main():
    R,gap=2.5,2.
    box=ElasticBox(48)
    sigma2=box.covariances(np.array([[0,0,0]]))[0][0,0]
    mean=1.
    conditions=[balls(t/R,R,gap,mean,sigma2,129) for t in (0,.35,.6)]
    fine=balls(.6/R,R,gap,mean,sigma2,257)[0]
    assert abs(conditions[-1][0]['area']-fine['area'])<1e-6
    sampler=BallSampler(box,7.)
    angular=np.linspace(-1,1,2001)
    # Enclose every possible shifted outer surface in a single off-center ball.
    bound=max(np.max(np.sqrt(shape[1](angular)**2-2*shape[1](angular)*angular+1))
              for _,shape in conditions)+np.sqrt(3)+.1
    grid=sampler.grid[np.linalg.norm(sampler.grid-[1,0,0],axis=1)<=bound]
    cov=box.covariances(grid)
    estimates=[]
    with threadpool_limits(limits=1):
        for seed in range(8):
            offsets=qmc.Sobol(3,scramble=True,seed=3197+seed).random_base2(7)*2-1
            row=np.mean([[evaluate(grid,cov,center,s) for g,s in conditions] for center in offsets],axis=0)
            estimates.append(row.tolist())
            print(seed,row,flush=True)
    arr=np.asarray(estimates)
    dif=arr-arr[:,:1]
    stats=[dict(**g,registration_mean_MI=arr[:,i].mean(),
                paired_change=dif[:,i].mean(),paired_replicate_SE=dif[:,i].std(ddof=1)/np.sqrt(len(arr)))
           for i,(g,s) in enumerate(conditions)]
    out=dict(period=48,R=R,gap=gap,mean=mean,sigma2=sigma2,angular_control=fine,replicate_means=estimates,
             centered_sobol_registrations_per_replicate=len(offsets),rows=stats)
    Path(__file__).with_name('stationary.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    main()
