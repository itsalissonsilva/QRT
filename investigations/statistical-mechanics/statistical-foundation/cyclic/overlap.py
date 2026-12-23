"""A single compensated source in two overlapping BCC rod balls, with a flat reference calibration."""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.linalg import expm
from geometry import band, momenta, microwave_states, local, C, COMM
from threadpoolctl import threadpool_limits


def shot(R,support,power,sign,cal,f):
    gamma=cal['gamma']
    normalization=R**3/(3*quad(lambda r:r*r*(1-(r/support)**2)**power,0,support)[0])
    profile=lambda r:sign*(1-normalization*max(0,1-(r/support)**2)**power)
    gap=R-support
    j0=np.sqrt(1+gamma**2/2+(2*gamma+gamma**2/2)*cal['c'])
    def readings(u):
        vec=expm(-cal['v']*u*COMM)@f
        prob=np.array([vec[0]**2,vec[1]**2/2,vec[1]**2/2])
        return np.sqrt(1+gamma**2/2+(2*gamma+gamma**2/2)*(vec@C@vec))/j0,-prob@np.log(prob)
    def radius_area(s):
        def volume(r):
            return quad(lambda z:z*z/readings(s*profile(z))[0]**3,0,r,points=[support],epsabs=1e-8)[0]
        r=brentq(lambda r:volume(r)-R**3/3,R*.98,R*1.02,xtol=5e-14)
        gain,S=readings(s*profile(r))
        # Translation average of the exact finite BCC endpoint-crossing count.
        cut=(4*np.pi*r*r-np.pi)*np.sqrt(3)/2
        return np.array([r,4*np.pi*r*r/gain**2,-cut*S])
    def integrate_lap(r):
        z=r/support
        lap_b=(-6*power*(1-z*z)**(power-1)+4*power*(power-1)*z*z*(1-z*z)**(power-2))/support**2
        w=(R*R-r*r)/(2*R)
        return 4*np.pi*r*r*w*4*cal['derivative_log_price_gain']*(-sign*normalization)*lap_b
    curv=quad(integrate_lap,0,support)[0]/(4*np.pi)
    direct=[]
    for h in [2e-4,5e-5,1e-5]:
        dr,da,ds=(radius_area(h)-radius_area(-h))/(2*h)
        direct.append(dict(step=h,material_edge_motion=dr,area=da,conditional_endpoints=ds))
    area0=4*np.pi*R**2
    cut=(area0-np.pi)*np.sqrt(3)/2
    # Finite-sphere calibration independent of curvature: stationary material aperture,
    # flat homogeneous drive. Matter state and cut are stationary to leading order.
    eta_R=cut*cal['derivative_S']/(2*area0*cal['derivative_log_price_gain'])
    return dict(R=R,sign=sign,support=support,power=power,strength_from_volume=normalization,
                flat_collar_thickness=gap,flat_eta_radius=eta_R,flat_eta_planar=cal['flat_conditional_eta'],
                signed_spectral_curvature=curv,delta_K_leading=sign*cal['derivative_S']*cut,
                full_completion_leading=-sign*cal['derivative_S']*cut,
                finite_radius_prediction=eta_R*(-2*np.pi*curv),
                large_plane_prediction=cal['flat_conditional_eta']*(-2*np.pi*curv),
                direct_readings=direct)


def main():
    g,t=.008,.3
    v=np.linalg.norm(band(momenta(64)),axis=1).mean()/2
    cal=microwave_states(t,g,v)
    _,f=local(t,v)
    # Centers are separated by a BCC translation. Each bump lies outside the other ball.
    # A constant background and both bumps constitute one preparation per sign.
    distance=42.
    radii=[24.,26.]
    supports=[12.,14.]
    assert distance<sum(radii) and all(distance-s>other for s,other in zip(supports,reversed(radii)))
    rows=[shot(R,s,p,sign,cal,f) for sign in [1,-1] for R,s,p in zip(radii,supports,[4,3])]
    for r in rows:
        assert abs(r['finite_radius_prediction']/r['full_completion_leading']-1)<1e-8
        assert abs(r['direct_readings'][-1]['area']/(-2*np.pi*r['signed_spectral_curvature'])-1)<1e-6
    data=dict(center_distance=distance,flat=cal,rows=rows)
    Path(__file__).with_name('overlap.json').write_text(json.dumps(data,indent=2)+'\n')
    for row in rows:
        print(row['R'],row['sign'],row['flat_eta_radius'],row['full_completion_leading'],row['direct_readings'][-1])


if __name__=='__main__':
    with threadpool_limits(1):
        main()

