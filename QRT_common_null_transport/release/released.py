"""Autonomous post-release squeezed links, nonstationary affine optics, exact finite-copy check."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh, expm

HERE = Path(__file__).resolve().parent
PORT = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]], dtype=float)
W, G = 1., .6
GAP = np.sqrt(W*W-G*G)
R0 = .5*np.arctanh(G/W)
U0 = .5*np.exp(2*R0)
N0 = np.sinh(R0)**2
DENSITY = .25
ETA = DENSITY*np.log1p(1/N0)*G/GAP
TIME_UNIT = 2.4                 # physical L/v_flat in units of reciprocal bare oscillator frequency
STEP = 1.e-4
NORMAL = 2


def shape(z, kind):
    def bump(c,w):
        return max(0.,1-((z-c)/w)**2)**6
    if kind=="single":
        return np.array([.7,-.2,.35,.6])*bump(.40,.29)
    if kind=="opposed":
        return np.array([.5,-.5,.2,-.2])*bump(.57,.31)
    return np.array([.7,-.35,.05,.4])*bump(.37,.24)-np.array([.4,.13,.55,-.16])*bump(.68,.20)


def bonds(detunings, real_time):
    r = .5*np.arctanh(G/(W-np.asarray(detunings)/2))
    up0, down0 = np.exp(2*r)/2, np.exp(-2*r)/2
    c2 = np.cos(GAP*real_time)**2
    # q_- and q_+ rotate under the original, unbiased oscillator Hamiltonian.
    up = up0*c2+down0*((W+G)/GAP)**2*(1-c2)
    down = down0*c2+up0*((W-G)/GAP)**2*(1-c2)
    n = (up+down-1)/2
    return up, n


def independent_bond(detune, real_time):
    eye = np.eye(2)
    cross = np.array([[0.,G],[G,0.]])
    v = np.diag([W-detune,W])+cross
    m = np.diag([W-detune,W])-cross
    ev, axes = eigh(m)
    root = (axes*np.sqrt(ev))@axes.T
    freq2, basis = eigh(root@v@root)
    q = ((root@basis)/np.sqrt(freq2)) @ (root@basis).T/2
    dual = np.linalg.solve(root,basis)
    p = (dual*np.sqrt(freq2)) @ dual.T/2
    zeros = np.zeros((2,2))
    hessian = np.block([[W*eye+cross,zeros],[zeros,W*eye-cross]])
    symplectic = np.block([[zeros,eye],[-eye,zeros]])
    evolution = expm(real_time*symplectic@hessian)
    covariance = evolution@np.block([[q,zeros],[zeros,p]])@evolution.T
    near = covariance[np.ix_([0,2],[0,2])]
    n = np.sqrt(np.linalg.det(near))-.5
    rel = np.array([1.,-1.,0.,0.])/np.sqrt(2)
    return rel@covariance@rel, n, np.sum(covariance*hessian)/2-W


def entropy(n):
    return np.log1p(n)+n*np.log1p(1/n)


def meters(t,z,s,kind,copies):
    u,n = bonds(s*shape(z,kind),TIME_UNIT*t)
    raw = u*np.sqrt(1+2/copies)
    gain = raw/(U0*np.sqrt(1+2/copies))
    invrates = 1/gain
    cov = PORT.T@(np.diag(invrates)-np.outer(invrates,invrates)/invrates.sum())
    h = cov@cov.T/4
    velocity = (PORT.T*(u/U0))@PORT/4
    inverse = velocity@velocity
    assert np.max(abs(inverse@h-np.eye(3)))<2e-13
    c_per_copy=-DENSITY*np.sum(entropy(n)-entropy(N0))
    return h,inverse,c_per_copy


def affine_ray(s,kind,samples,copies):
    step=1e-5
    def inverse(t,z):
        return meters(t,z,s,kind,copies)[1]
    def rates(_,state):
        t,x,y,z,energy,pz=state
        h_inv=inverse(t,z)
        change_t=(inverse(t+step,z)[2,2]-inverse(t-step,z)[2,2])/(2*step)
        change_z=(inverse(t,z+step)[2,2]-inverse(t,z-step)[2,2])/(2*step)
        return np.r_[energy,h_inv[:,2]*pz,.5*change_t*pz**2,-.5*change_z*pz**2]
    sol=solve_ivp(rates,(0.,1.),[0.,0.,0.,0.,1.,1.],t_eval=samples,
                  rtol=2e-10,atol=2e-13,max_step=.025)
    assert sol.success
    signals=[]
    for t,x,y,z,energy,pz in sol.y.T:
        h,inv,c=meters(t,z,s,kind,copies)
        signals.append([c,np.sqrt(np.linalg.det(h[:2,:2])),energy,pz,t,z])
        assert abs(-energy**2+inv[2,2]*pz**2)<1e-9
    return np.array(signals)


def ricci(t,z,s,kind,copies):
    # Full R_{mu nu} of the time-dependent four-metric. No optical entropies
    # or Jacobi-area derivatives enter.
    step=.0004
    def metric(t,z):
        out=np.eye(4)
        out[0,0]=-1.
        out[1:,1:]=meters(t,z,s,kind,copies)[0]
        return out
    def connection(t,z):
        h=metric(t,z)
        dh=np.zeros((4,4,4))
        dh[0]=(metric(t+step,z)-metric(t-step,z))/(2*step)
        dh[3]=(metric(t,z+step)-metric(t,z-step))/(2*step)
        return np.einsum('ab,bij->aij',np.linalg.inv(h),
                         dh.transpose(2,0,1)+dh.transpose(2,1,0)-dh)/2
    gc=connection(t,z)
    dg=np.zeros((4,4,4,4))
    dg[0]=(connection(t+step,z)-connection(t-step,z))/(2*step)
    dg[3]=(connection(t,z+step)-connection(t,z-step))/(2*step)
    r=np.einsum('aajk->jk',dg)-np.einsum('kaaj->jk',dg)
    r+=np.einsum('aal,ljk->jk',gc,gc)-np.einsum('akl,laj->jk',gc,gc)
    # At the flat reference the curvature is zero. Perturbing k and sampling
    # point has zero first variation in R_kk, so reference k suffices.
    k=np.array([1.,0,0,1.])
    return k@r@k


def profiles(kind,copies):
    samples=np.linspace(0,1,41)
    minus=affine_ray(-STEP,kind,samples,copies)
    plus=affine_ray(STEP,kind,samples,copies)
    slopes=(plus-minus)/(2*STEP)
    def predicted(v):
        rdot = G*shape(v,kind)/(4*GAP**2)
        return -rdot.sum()*np.cos(2*GAP*TIME_UNIT*v)
    h=.0003
    area0=np.array([predicted(v) for v in samples])
    area1=np.array([(predicted(v+h)-predicted(v-h))/(2*h) for v in samples])
    area2=np.array([(predicted(v+h)-2*predicted(v)+predicted(v-h))/h**2 for v in samples])
    checked=np.array([(ricci(v,v,STEP,kind,copies)-ricci(v,v,-STEP,kind,copies))/(2*STEP) for v in samples])
    err=max(abs(slopes[:,0]-ETA*slopes[:,1]))
    assert err<1e-6 and max(abs(checked+area2))<.02
    return dict(name=kind,affine=samples.tolist(),completion_per_copy=slopes[:,0].tolist(),
                fractional_area=slopes[:,1].tolist(),predicted_area=area0.tolist(),expansion=area1.tolist(),
                predicted_completion_prime_per_copy=(ETA*area1).tolist(),
                predicted_completion_second_per_copy=(ETA*area2).tolist(),curvature=checked.tolist(),
                emission_frequency_response=slopes[:,2].tolist(),
                redshift_peak=float(np.max(abs(slopes[:,2]))),
                cut_time_response=slopes[:,4].tolist(),cut_z_response=slopes[:,5].tolist(),
                max_defect=err,max_ricci_error=float(max(abs(checked+area2))))


def exact_port(copies, detune, time, transfer):
    # Carrier eigenbranches +/-; relative oscillator remains a pure Gaussian.
    # Choose times below the first caustic of either Gaussian prefactor.
    u,_=bonds(detune,0)
    width=1/(2*u)
    widths=[]
    factors=[]
    for sign in (1,-1):
        v=W-G+2*sign*transfer/copies
        assert v>0
        nu=np.sqrt((W+G)*v)
        cos=np.cos(nu*time)
        assert cos>0
        sn=np.sin(nu*time)/nu
        factor=cos+1j*(W+G)*sn*width
        widths.append((cos*width+1j*v*sn)/factor)
        factors.append(factor)
    overlap=np.sqrt(2*width/(widths[0]+np.conj(widths[1])))/(np.sqrt(factors[0])*np.sqrt(factors[1]).conj())
    echo=np.exp(copies*np.log(overlap))
    mean=quad(lambda t:bonds(detune,t)[0],0,time)[0]
    predicted=np.sin(transfer*mean)**2
    measured=(1-echo.real)/2
    return measured,predicted,abs(echo)


def main():
    copies=128
    profiles_out=[profiles(tag,copies) for tag in ("single","signed","opposed")]
    symmetric_checks=[]
    for s in (-.12,.08):
        for t in (0.,.23,.81,1.7):
            u,n=bonds(s,t)
            u_check,n_check,e=independent_bond(s,t)
            assert max(abs(u-u_check),abs(n-n_check))<1e-13
            symmetric_checks.append(dict(bias=s,time=t,variance=u,occupation=n,
                                         direct_variance=u_check,direct_occupation=n_check,native_energy=e))
    ports=[]
    for N in (32,128,512,2048):
        for t in (.31,.65,1.12):
            s=.08
            measured,predicted,coherence=exact_port(N,s,t,4.)
            dh=.0001
            plus=exact_port(N,dh,t,4.)
            minus=exact_port(N,-dh,t,4.)
            ports.append(dict(copies=N,time=t,bias=s,exact=measured,mean_prediction=predicted,
                              coherence=coherence,exact_zero_bias_slope=(plus[0]-minus[0])/(2*dh),
                              mean_zero_bias_slope=(plus[1]-minus[1])/(2*dh)))
    result=dict(omega=W,gamma=G,gap=GAP,macro_time=TIME_UNIT,reference_variance=U0,
                area_per_species_density=DENSITY,eta_per_copy=ETA,copies_in_ray_readout=copies,
                eta_total=copies*ETA,bond_covariance_check=symmetric_checks,profiles=profiles_out,ports=ports)
    (HERE/"released.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print([(r["name"],r["max_defect"],r["max_ricci_error"]) for r in profiles_out],flush=True)
    print([(r["copies"],r["exact"],r["mean_prediction"]) for r in ports if r["time"]==1.12],flush=True)


if __name__=="__main__":
    main()
