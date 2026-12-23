"""BCC frozen-band characteristics, independent cut-price transport and ball tests."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq


PORT = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1.]])
WILSON = .5
MOM = 32.
END = 2.2
GRID = np.linspace(0, END, 441)


def pattern(x, t, amp=1.):
    """Gain and spatial gradient of the bounded native Bell offset profile."""
    u, v, z = x
    angle = .83*z
    c, s = np.cos(angle), np.sin(angle)
    first, second = c*u+s*v, -s*u+c*v
    q = (.37*first**2-.14*second**2)/2
    dq = np.array([.37*c*first+.14*s*second, .37*s*first-.14*c*second,
                   .83*.51*first*second])
    val = np.tanh(q/.18)
    return 1.+amp*.18*val*np.cos(t), amp*(1-val**2)*np.cos(t)*dq


def cut_metric(x, t, spacing, amp=1.):
    gains = np.array([pattern(x+spacing*e/2, t, amp)[0] for e in PORT])
    inverse = 1/gains
    m = np.diag(inverse)-np.outer(inverse,inverse)/sum(inverse)
    p = PORT.T@m
    return p@p.T/4


def band(p, a):
    if a == 0:
        return np.linalg.norm(p), p/np.linalg.norm(p)
    phase = a*PORT@p
    si, co = np.sin(phase), np.cos(phase)
    d = -PORT.T@si/(4*a)
    w = WILSON*np.sum(2*np.sin(phase/2)**2)/(4*a)
    en = np.sqrt(d@d+w*w)
    dd = -(PORT.T*co)@PORT/4
    dw = WILSON*PORT.T@si/4
    return en, (dd.T@d+w*dw)/en


def integrate(rhs, y, times):
    return solve_ivp(rhs, (0., times[-1]), y, t_eval=times, method='DOP853',
                     rtol=2e-11, atol=1e-13).y.T


def arrivals(a, angle, times, amp):
    def rhs(t, state):
        j,dj = pattern(state[:3], t, amp)
        energy, velocity = band(state[3:], a)
        return np.r_[j*velocity, -energy*dj]

    # Label trajectories by the measured initial group-velocity angle.
    angle_labels, positions = [], []
    for i in (0,1):
        launch, paths = [], []
        for sign in (-1.,1.):
            p = np.array([0.,0.,MOM])
            p[i] = sign*angle*MOM
            speed = band(p,a)[1]
            launch.append(speed[:2]/speed[2])
            paths.append(integrate(rhs,np.r_[np.zeros(3),p],times)[:,:3])
        angle_labels.append((launch[1]-launch[0])/(2*angle))
        positions.append((paths[1]-paths[0])/(2*angle))
    tangent = np.stack(positions,axis=2)@np.linalg.inv(np.array(angle_labels).T)
    dzdt = band(np.array([0.,0.,MOM]),a)[1][2]
    matrices=[]
    for t,delta in zip(times,tangent):
        metric = cut_metric(np.array([0,0,dzdt*t]),t,a,amp)
        # Project the sampled displacement on the price-orthogonal screen.
        screen = metric[:2,:2]-np.outer(metric[:2,2],metric[2,:2])/metric[2,2]
        matrices.append(np.linalg.cholesky(screen).T@delta[:2])
    return np.array(matrices), dzdt


def tidal_from_prices(t, h=.001, amp=1.):
    # At the continuum price station, log J = -(1/6) log det h_ij.
    def logprice(x,y):
        metric=cut_metric(np.array([x,y,t]),t,0.,amp)
        return -np.linalg.slogdet(metric)[1]/6
    center=logprice(0,0)
    xx=(logprice(h,0)+logprice(-h,0)-2*center)/h**2
    yy=(logprice(0,h)+logprice(0,-h)-2*center)/h**2
    xy=(logprice(h,h)+logprice(-h,-h)-logprice(h,-h)-logprice(-h,h))/(4*h*h)
    return np.array([[xx,xy],[xy,yy]])


def tidal_analytic(t):
    c,s=np.cos(.83*t),np.sin(.83*t)
    rot=np.array([[c,-s],[s,c]])
    return (rot@np.diag([.37,-.14])@rot.T)*np.cos(t)


def optics(a, angle, amp=1., n=441):
    times=np.linspace(0, END, n)
    D, speed=arrivals(a, angle,times,amp)
    dt=times[1]-times[0]
    deriv=np.gradient(D,dt,axis=0,edge_order=2)
    which=np.arange(3,n-3)
    valid=which[times[which]>.40]
    B=deriv[1:]@np.linalg.inv(D[1:])
    dB=np.gradient(B,dt,axis=0,edge_order=2)
    # Differentiate D twice directly to avoid subtracting the diverging
    # vertex expansion in a finite difference for B. Both diagnostics saved.
    R=np.array([tidal_from_prices(t,amp=amp) for t in times[valid]])
    D2=(D[valid+1]-2*D[valid]+D[valid-1])/dt**2
    geom_resid=D2@np.linalg.inv(D[valid])+R
    linear_resid=dB[valid-1]+B[valid-1]@B[valid-1]+R
    bend=B[len(times)//2-1]
    sym=(bend+bend.T)/2
    btf=sym-np.eye(2)*np.trace(sym)/2
    stations=[]
    for idx in np.linspace(1,n-1,12,dtype=int):
        axis=np.array([0.,0.,speed*times[idx]])
        stations.append(dict(time=times[idx],center=axis.tolist(),D=D[idx].tolist(),
                             cut_gram=cut_metric(axis,times[idx],a,amp).tolist(),
                             price_tidal=tidal_from_prices(times[idx],amp=amp).tolist()))
    return dict(a=a,launch_slope=angle,n=n,amplitude=amp,velocity=float(speed),stations=stations,
                D_final=D[-1].tolist(),screen_area_final=float(np.linalg.det(D[-1])),
                B_mid=bend.tolist(),expansion_mid=float(np.trace(sym)),
                shear_norm_mid=float(np.linalg.norm(btf)),
                max_twist=float(np.max(np.abs(B[valid-1,0,1]-B[valid-1,1,0]))/2),
                max_D_equation=float(np.max(np.linalg.norm(geom_resid,axis=(1,2)))),
                max_optical_equation=float(np.max(np.linalg.norm(linear_resid,axis=(1,2)))),
                max_trace_equation=float(np.max(np.abs(np.trace(linear_resid,axis1=1,axis2=2)))))


def holonomy(side):
    """Parallel transport from spatial price finite differences around z then x."""
    t=.6
    center=np.array([0.,0.,t])
    def connection(pos):
        step=1.e-5
        def log_scale(y):
            return np.linalg.slogdet(cut_metric(y,t,0.))[1]/6
        grad=np.array([(log_scale(pos+step*e)-log_scale(pos-step*e))/(2*step)
                       for e in np.eye(3)])
        return (np.einsum('ij,k->ijk',np.eye(3),grad)
                +np.einsum('ik,j->ijk',np.eye(3),grad)
                -np.einsum('jk,i->ijk',np.eye(3),grad))
    E=np.eye(3); cols=[]
    for axis in (0,1):
        point=center.copy(); vec=E[2].copy()
        for dx in [side*E[2],side*E[axis],-side*E[2],-side*E[axis]]:
            base=point.copy()
            def rhs(frac,v):
                return -np.einsum('ijk,j,k->i',connection(base+frac*dx),dx,v)
            for ii in range(4):
                u=ii/4
                k1=rhs(u,vec)
                k2=rhs(u+.125,vec+.125*k1)
                k3=rhs(u+.125,vec+.125*k2)
                k4=rhs(u+.25,vec+.25*k3)
                vec=vec+(k1+2*k2+2*k3+k4)/24
            point=point+dx
        cols.append(vec[:2]/side**2)
    measured=np.array(cols).T
    return dict(side=side,tidal=measured.tolist(),
                error=float(np.linalg.norm(measured-tidal_analytic(t))))


def radial(power, amplitude):
    """Area and duration from direct conformal rods and a proper-volume root."""
    def scale(r):
        return np.exp(amplitude*r**power)
    def volume(r):
        return quad(lambda x:x*x*scale(x)**3,0,r,epsabs=1e-13)[0]
    boundary=brentq(lambda r:volume(r)-1/3,.6,1.3,xtol=1e-14)
    return np.array([4*np.pi*(boundary*scale(boundary))**2,quad(scale,0,boundary)[0]])


def ball(power):
    ric=lambda u:-2*power**2*u**(power-2)
    scalar=lambda u:-4*power*(power+1)*u**(power-2)
    fixed=-4*np.pi*quad(lambda u:u*(1-u**3)*ric(u)/3,0,1)[0]
    wscalar=-2*np.pi*quad(lambda u:.5*(1-u*u)*u*u*scalar(u),0,1)[0]
    fixed_tip=-4*np.pi*quad(lambda u:u*(1-u)*ric(u),0,1)[0]
    flux=4*np.pi*quad(lambda u:u**3*(1-u)*ric(u),0,1)[0]
    vals=[]
    for amp in (.01,.002,.0004):
        slope=(radial(power,amp)-radial(power,-amp))/(2*amp)
        vals.append(dict(step=amp,dA=slope[0],d_half_duration=slope[1]))
    return dict(power=power,kernel=fixed,spatial_scalar=wscalar,fixed_tip=fixed_tip,
                curvature_flux_moment=flux,duration_shift=(fixed-fixed_tip)/(8*np.pi),
                direct_measurements=vals)


def flrw(gamma):
    half=brentq(lambda T:T+gamma*np.sin(T)-1-gamma,.5,1.5)
    J=lambda t:1+gamma*np.cos(t)
    def ric(t):
        Hdot=gamma*np.cos(t)/J(t)+(gamma*np.sin(t)/J(t))**2
        return -2*Hdot*(J(t)/J(0))**2
    radius=(half+gamma*np.sin(half))/J(0)
    return dict(gamma=gamma,half_duration=half,waist_area=4*np.pi*radius**2,
                Rkk_waist=ric(0),Rkk_mid_generator=ric(-half/2))


def main():
    rays=[optics(a,.001) for a in (.004,.002,.001,0.)]
    rays.extend([optics(0.,.002),optics(0.,.0005),optics(0.,.001,0.),
                 optics(0.,.001,n=221)])
    def jac(t,y):
        d,v=y.reshape(2,2,2)
        return np.stack([v,-tidal_analytic(t)@d]).ravel()
    D=integrate(jac,np.r_[np.zeros(4),np.eye(2).ravel()],GRID)[-1,:4].reshape(2,2)
    radial_tests=[ball(2),ball(6)]
    ratio=radial_tests[0]['curvature_flux_moment']/radial_tests[1]['curvature_flux_moment']
    result=dict(band_momentum=MOM,time=END,rays=rays,analytic_D=D.tolist(),
                holonomy=[holonomy(s) for s in (.08,.04,.02,.01)],
                radial=radial_tests,equal_moment_scale=ratio,
                area_for_equal_moments=[radial_tests[0]['kernel'],ratio*radial_tests[1]['kernel']],
                flrw=[flrw(g) for g in (0,.15,-.15)])
    assert max(abs(i['kernel']-i['spatial_scalar']) for i in radial_tests)<1e-10
    assert np.linalg.norm(np.array(rays[3]['D_final'])-D)<1e-5
    assert result['holonomy'][-1]['error']<.006
    assert max(abs(i['waist_area']-4*np.pi) for i in result['flrw'])<1e-10
    Path(__file__).with_name('optics_data.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(ray_error=rays[3]['max_D_equation'],holonomy=result['holonomy'][-1],
                          equal_moment_areas=result['area_for_equal_moments']),indent=2))


if __name__=='__main__':
    main()
