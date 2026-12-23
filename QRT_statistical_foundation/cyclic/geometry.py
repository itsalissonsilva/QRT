"""A flat completion calibration, transported proper balls and the occupied BCC response."""
import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import Legendre
from scipy.integrate import quad
from scipy.linalg import expm
from threadpoolctl import threadpool_limits
from joint import C, COMM, local
from locked import PORT


def band(k):
    phase=k@PORT.T
    return np.column_stack((-np.sin(phase)@PORT/4, .5*(1-np.cos(phase).mean(axis=1))))


def momenta(L):
    x=2*np.pi*((np.arange(L)+.5)/L-.5)
    y=np.pi*((np.arange(L//2)+.5)/(L//2)-.5)
    return np.stack(np.meshgrid(x,y,y,indexing="ij"),axis=-1).reshape(-1,3)


def microwave_states(t,g,v):
    row,f=local(t,v)
    beta=row['schmidt_per_cosine']
    def record(s):
        ff=expm(s*(-v)*COMM)@f
        p=np.array([ff[0]**2,ff[1]**2/2,ff[1]**2/2])
        c=ff@C@ff
        rms=np.sqrt(1+g*g/2+(2*g+g*g/2)*c)
        return np.array([-np.sum(p*np.log(p)), c, np.log(rms), np.log(1+g*c)])
    h=.0001
    dS,dc,dlog,dlog_coh=(record(h)-record(-h))/(2*h)
    # Mean BCC crossing density per unit spherical area in calibrated flat proper lattice units.
    density=np.sqrt(3)/2
    eta=density*dS/(2*dlog)
    return dict(gamma=g,t=t,v=v,c=row['c'],S=row['seam_S'],susceptibility=row['dc_dv'],
                derivative_S=dS,derivative_c=dc,derivative_log_price_gain=dlog,
                derivative_log_clocked_gain=dlog_coh,flat_conditional_eta=eta,
                analytic_eta=density*beta*dc/(2*dlog),angular_coefficient=beta)


def balls(cal,ratio,ell,vboost,axis):
    # R/a is varied at fixed hardware. The congruent profiles have zero zeroth
    # and second radial moments, so the *same* cut retains its distance and volume.
    R=ratio
    n=np.asarray(axis,dtype=float); n/=np.linalg.norm(n)
    gamma=1/np.sqrt(1-vboost**2)
    boost=gamma**2-1
    poly=Legendre.basis(ell)
    dp,ddp=poly.deriv(),poly.deriv(2)
    signed=1 if ell==4 else -1
    f=lambda r:signed*poly(r/R)
    def lap(r):
        return signed*(ddp(r/R)/R**2+2*dp(r/R)/(R*r))
    dl=cal['derivative_log_price_gain']
    area0=4*np.pi*R**2
    darea=-2*area0*(1+boost/3)*dl*f(R)
    curv_int=quad(lambda r:4*np.pi*r*r*(R*R-r*r)/(2*R)*4*(1+boost/3)*dl*lap(r),0,R)[0]
    # Independently integrate the finite-link measure over both endpoint half-shells.
    lengths=np.sqrt(np.sum(PORT**2,axis=1)-vboost**2*(PORT@n)**2)
    def cut(d):
        r0=np.sqrt(R*R-d*d/4)
        def integrand(r):
            return 4*np.pi*r*r*f(r)*(1-abs(r*r+d*d/4-R*R)/(r*d))
        return quad(integrand,R-d/2,r0)[0]+quad(integrand,r0,R+d/2)[0]
    weighted_cut=gamma*sum(cut(d) for d in lengths)/4
    ds=-cal['derivative_S']*weighted_cut
    return dict(R_over_a=R,radial_drive=ell,sign=signed,velocity=vboost,axis=n.tolist(),
                delta_Smax=ds,delta_K=-ds,delta_K_matter_leading=0,delta_area_fixed_V=darea,
                delta_Cspec_from_curvature=curv_int/(4*np.pi),flat_area_prediction=cal['flat_conditional_eta']*darea,
                signed_absolute_defect=ds-cal['flat_conditional_eta']*darea,
                ratio=ds/(cal['flat_conditional_eta']*darea),
                continuum_ratio=gamma*np.mean(lengths)/(np.sqrt(3)*(1+boost/3)),
                volume_integral=quad(lambda x:x*x*f(x*R),0,1)[0],
                radial_distance_integral=quad(lambda x:f(x*R),0,1)[0])


def scalar(cal,L):
    # Positive band susceptibility to a static matter-hopping source of wavevector q.
    k=momenta(L); q=2*np.pi/L
    a,b=band(k),band(k+[q,0,0])
    ea,eb=np.linalg.norm(a,axis=1),np.linalg.norm(b,axis=1)
    a,b=a/ea[:,None],b/eb[:,None]
    phase=(k+[q/2,0,0])@PORT.T
    vert=np.column_stack((-np.sin(phase)@PORT/4, .5*(np.cos(q/2)-np.cos(phase).mean(axis=1))))
    dot=lambda x,y:(x*y).sum(axis=1)
    tr=(1+dot(a,b))*dot(vert,vert)-2*dot(a,vert)*dot(b,vert)
    gain=1+cal['gamma']*cal['c']
    # Divide the summed, symmetry-equivalent four-port response by four to get response per edge.
    Pi=np.mean(2*tr/(gain*(ea+eb)))/4
    chi=cal['susceptibility']
    deriv_log=cal['derivative_log_price_gain']/cal['derivative_c']
    # The equilibrium equation delta c = -chi delta e uses the measured physical bond load.
    # delta e = delta e_in - Pi delta J, with delta J=gamma delta c.
    correction=1-cal['gamma']*chi*Pi
    return dict(L=L,q=q,sea_hopping_susceptibility_per_edge=Pi,feedback_denominator=correction,
                gain_per_incident_edge_energy=-deriv_log*chi/correction,
                minus_q2_loggain_per_total_proper_energy=q*q*deriv_log*chi/gain,
                eta_times_running_residue=cal['flat_conditional_eta']*q*q*deriv_log*chi/gain)


def main():
    v=np.linalg.norm(band(momenta(64)),axis=1).mean()/2
    calibrations=[microwave_states(.3,g,v) for g in [.25,.08,.025,.008]]
    cal=calibrations[-1]
    rows=[balls(cal,R,ell,speed,axis) for R in (4.,8.,16.,32.,64.)
          for ell in (4,6) for speed,axis in [(0.,[1,0,0]),(.35,[1,0,0]),(.6,[1,0,0]),(.8,[1,0,0]),(.8,[1,1,1])]]
    tests=[scalar(c,L) | {'gamma':c['gamma']} for c in (calibrations[0],cal) for L in [16,32,64,96]]
    assert max(abs(r['delta_area_fixed_V']+2*np.pi*r['delta_Cspec_from_curvature']) for r in rows)<1e-9
    assert max(abs(r['volume_integral'])+abs(r['radial_distance_integral']) for r in rows)<1e-13
    assert all(r['feedback_denominator']>.9 for r in tests)
    data=dict(flat=calibrations,balls=rows,static_scalar=tests)
    Path(__file__).with_name("geometry.json").write_text(json.dumps(data,indent=2)+"\n")
    print(cal)
    for row in rows[-10:-5]:
        print(row['velocity'],row['axis'],row['delta_Smax'],row['delta_area_fixed_V'],row['ratio'],row['continuum_ratio'])
    print(tests[-1])


if __name__=="__main__":
    with threadpool_limits(1):
        main()

