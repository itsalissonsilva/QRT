"""Physical BCC gain modes and the four-dimensional trace term of a diamond."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import spherical_jn


def gain_shape(r, k):
    return spherical_jn(0,k*r)


def measure(k, c, R):
    def J(t,r):
        return 1+c*gain_shape(r,k)*np.cos(t)
    def volume(r):
        return quad(lambda y:y*y/J(0.,y)**3,0.,r,epsabs=1e-13)[0]
    edge=brentq(lambda r:volume(r)-R**3/3,.8*R,1.2*R,xtol=1e-14)
    area=4*np.pi*(edge/J(0.,edge))**2
    def arrival(T):
        return solve_ivp(lambda t,r:[J(t,r[0])],(-T,0.),[0.],method='DOP853',
                         rtol=1.e-12,atol=5.e-15).y[0,-1]
    T=brentq(lambda T:arrival(T)-edge,.8*R,1.2*R,xtol=1.e-14)
    return np.array([edge,area,T])


def test(k,R):
    def ric(r):
        v=gain_shape(r,k)
        vr=-k*spherical_jn(1,k*r)
        vrr=-k*k*v-2*vr/r if r else -k*k/3
        t=r-R
        return (vrr-(2+k*k)*v)*np.cos(t)-4*vr*np.sin(t)
    cone=4*np.pi*quad(lambda r:r**3*(R-r)/R*ric(r),0.,R)[0]
    def trace(t):
        return quad(lambda r:r*r*(6-4*k*k)*gain_shape(r,k)*np.cos(t),0.,t+R)[0]
    bulk=4*np.pi*quad(lambda t:-t/R*trace(t),-R,0.)[0]
    waist=4*np.pi*quad(lambda r:(R*R-r*r)/(2*R)*r*r*2*k*k*gain_shape(r,k),0.,R)[0]
    # At t=0, (d/dc) G00 = -2 Laplacian[-v] = -2 k^2 v.
    raw=[]
    for step in (.01,.002,.0004):
        plus=measure(k,step,R); minus=measure(k,-step,R)
        diff=(plus-minus)/(2*step)
        raw.append(dict(step=step,plus=plus.tolist(),minus=minus.tolist(),
                        edge_slope=diff[0],area_slope=diff[1],tip_slope=diff[2]))
    assert abs(waist+cone+bulk)<2e-11
    assert abs(raw[-1]['area_slope']-waist)<1.e-5
    return dict(k=k,R=R,linear_waist_area_slope=waist,cone_Rkk=cone,volume_trace=bulk,
                algebraic_residual=waist+cone+bulk,direct=raw)


if __name__=='__main__':
    data=[test(k,R) for R in (.6,1.,1.3) for k in (0.,.7,np.sqrt(1.5),1.8)]
    Path(__file__).with_name('diamond_trace_data.json').write_text(json.dumps(data,indent=2)+'\n')
    for row in data:
        if row['R']==1.:
            print(row['k'],row['cone_Rkk'],row['volume_trace'],row['direct'][-1]['area_slope'])
