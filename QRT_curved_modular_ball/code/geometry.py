"""Rod-metric geodesic ball and scalar-curvature-adjoint Dirichlet trace problem.

All internal lengths are expressed in proper-radius units. The two meridian
coordinates are scaled by J(0)*R. Lattice coordinates in the public API have a=1.
"""
from functools import lru_cache
from pathlib import Path
import json

import numpy as np
from numpy.polynomial.chebyshev import chebder, chebval, chebvander
from numpy.polynomial.legendre import leggauss, legvander
from scipy.integrate import solve_bvp, solve_ivp
from scipy.interpolate import RectBivariateSpline
from threadpoolctl import threadpool_limits


J0 = 1.3
ROOT = Path(__file__).resolve().parents[1]


def quadrature(n):
    nodes, weights = leggauss(n)
    return (nodes + 1) / 2, weights / 2


class LapseField:
    def __init__(self, P, R, A, degree):
        self.P, self.R, self.A = float(P), float(R), float(A)
        self.q = 2 * np.pi * J0 * R / P
        self.eta = A / J0
        self.degree = degree
        self.inds = np.asarray([(2*i, 2*j) for i in range(degree+1)
                                for j in range(degree+1-i)]).T
        self._rays()
        self._solve_trace()
        self.boundary_slope_mean = self.boundary_slopes()['area_weighted_mean']

    def material(self, x):
        q = self.q
        return (1 + self.eta * (np.cos(q*x) - 1),
                -self.eta*q*np.sin(q*x), -self.eta*q*q*np.cos(q*x))

    def _rays(self):
        angle = np.linspace(0, np.pi/2, 101)
        s = np.linspace(0, 1.80, 145)
        transverse_p = np.sin(angle)

        def ode(_, state):
            x, _, p = state.reshape(3, -1)
            j, dj, _ = self.material(x)
            return np.r_[j*j*p, j*j*transverse_p, -j*dj*(p*p+transverse_p**2)]

        initial = np.r_[np.zeros(2*len(angle)), np.cos(angle)]
        sol = solve_ivp(ode, (0,s[-1]), initial, method='DOP853', t_eval=s,
                        rtol=4e-13, atol=2e-14)
        if not sol.success:
            raise RuntimeError(sol.message)
        x, u, _ = sol.y.reshape(3, len(angle),len(s))
        self.map_x = RectBivariateSpline(s,angle,x.T,kx=5,ky=5)
        self.map_u = RectBivariateSpline(s,angle,u.T,kx=5,ky=5)

    def coordinates(self,s,theta):
        return self.map_x.ev(s,theta), self.map_u.ev(s,theta)

    def polar(self, points):
        points = np.asarray(points, dtype=float).reshape(-1,3)/(J0*self.R)
        x = abs(points[:,0])
        u = np.hypot(points[:,1],points[:,2])
        s = np.hypot(x,u)
        theta = np.arctan2(u,x)
        nz = s > 1e-11
        for _ in range(10):
            xh,uh = self.coordinates(s[nz],theta[nz])
            rx,ru = x[nz]-xh,u[nz]-uh
            a = self.map_x.ev(s[nz],theta[nz],dx=1)
            b = self.map_x.ev(s[nz],theta[nz],dy=1)
            c = self.map_u.ev(s[nz],theta[nz],dx=1)
            d = self.map_u.ev(s[nz],theta[nz],dy=1)
            jac = a*d-b*c
            s[nz] += (d*rx-b*ru)/jac
            theta[nz] = np.clip(theta[nz]+(a*ru-c*rx)/jac,0,np.pi/2)
            if np.max(abs(rx)+abs(ru), initial=0)<3e-12:
                break
        if (s > 1.80+1e-10).any():
            raise ValueError('Points exceed the configured geodesic collar, r/R <= 1.8')
        xh,uh = self.coordinates(s,theta)
        if np.max(abs(x-xh)+abs(u-uh),initial=0)>2e-9:
            raise RuntimeError('Geodesic inversion did not converge')
        return s,theta

    def _basis(self,x,u):
        # Direct meridian-coordinate trial functions with exact parity at both axes.
        order = 2*self.degree
        ident = np.eye(order+1)
        def poly(v):
            return (chebvander(v,order), chebval(v,chebder(ident,1,axis=0)).T,
                    chebval(v,chebder(ident,2,axis=0)).T)
        px,dx,dxx = poly(x)
        pu,du,duu = poly(u)
        i,k = self.inds
        axis_lap = np.divide(du,u[:,None],out=duu.copy(),where=abs(u[:,None])>1e-11)
        return (px[:,i]*pu[:,k], dx[:,i]*pu[:,k], px[:,i]*du[:,k],
                dxx[:,i]*pu[:,k], px[:,i]*duu[:,k], px[:,i]*axis_lap[:,k],
                dx[:,i]*du[:,k])

    def _solve_trace(self):
        n = 2*self.degree+7
        s, _ = quadrature(n)
        mu, _ = quadrature(n)
        ss,tt = np.meshgrid(s,np.arccos(mu),indexing='ij')
        x,u = self.coordinates(ss.ravel(),tt.ravel())
        j,dj,ddj = (v[:,None] for v in self.material(x))
        val,dx,_,dxx,duu,dzz,_ = self._basis(x,u)
        scalar = 4*j*ddj-6*dj*dj
        trace_eq = -2*j*j*(dxx+duu+dzz-dj/j*dx)-scalar*val
        theta = np.linspace(0,np.pi/2,2*n+1)
        xb,ub = self.coordinates(np.ones_like(theta),theta)
        boundary = self._basis(xb,ub)[0]
        # Well-resolved overdetermined collocation for a scalar Dirichlet PDE.
        # Both blocks contain geometry only. Independent nodes check their residuals.
        weight = 8*np.sqrt(len(x)/len(xb))
        matrix = np.vstack([trace_eq,weight*boundary])
        rhs = np.r_[np.full(len(x),6.),np.zeros(len(xb))]
        self.coeff,_,_,_ = np.linalg.lstsq(matrix,rhs,rcond=1e-14)

    def evaluate(self,points):
        """Return proper distances and trace lapses at native Cartesian positions."""
        points=np.asarray(points).reshape(-1,3)
        s,_=self.polar(points)
        x = abs(points[:,0])/(J0*self.R)
        u = np.hypot(points[:,1],points[:,2])/(J0*self.R)
        return self.R*s,self.R*(self._basis(x,u)[0]@self.coeff)

    def boundary_slopes(self):
        mu,wt = quadrature(60)
        theta=np.r_[0,np.arccos(mu),np.pi/2]
        s=np.ones_like(theta)
        x,u=self.coordinates(s,theta)
        _,fx,fu,*_=[v@self.coeff for v in self._basis(x,u)]
        j,*_=self.material(x)
        measure = u*np.hypot(self.map_x.ev(s,theta,dy=1),self.map_u.ev(s,theta,dy=1))/j**2
        num = measure[1:-1]*wt/np.sqrt(1-mu**2)
        slope=j*np.hypot(fx,fu)
        return dict(area_weighted_mean=float(slope[1:-1]@num/num.sum()),
                    polar=float(slope[0]),equatorial=float(slope[-1]),
                    area_over_4piR2=float(num.sum()))

    def small_ball(self,s,theta):
        k = -self.eta*self.q**2
        scal = 4*k
        tf_nn=k*(np.cos(theta)**2-1/3)
        return (1-s*s)/2 + scal*(5-6*s*s+s**4)/144 + tf_nn*(s*s-s**4)/42

    def diagnostics(self):
        s,wt=quadrature(21)
        mu,wtmu=quadrature(26)
        ss,tt=np.meshgrid(s,np.arccos(mu),indexing='ij')
        weight=(wt[:,None]*wtmu[None,:]).ravel()
        ss,tt=ss.ravel(),tt.ravel()
        x,u=self.coordinates(ss,tt)
        a=self.map_x.ev(ss,tt,dx=1)
        b=self.map_x.ev(ss,tt,dy=1)
        c=self.map_u.ev(ss,tt,dx=1)
        d=self.map_u.ev(ss,tt,dy=1)
        f,fx,fu,fxx,fuu,fzz,fxu=[v@self.coeff for v in self._basis(x,u)]
        j,dj,ddj=self.material(x)
        weight *= u*abs(a*d-b*c)/(j**3*np.sin(tt))
        weight /= weight.sum()
        hx=j*j*fxx+j*dj*fx
        hu=j*j*fuu-j*dj*fx
        hz=j*j*fzz-j*dj*fx
        hxu=j*j*fxu+j*dj*fu
        lap = hx+hu+hz
        ricx = 2*(j*ddj-dj*dj)
        ricu = j*ddj - 2*dj*dj
        tensor = np.array([hx-ricx*f-lap-2,hu-ricu*f-lap-2,hz-ricu*f-lap-2])
        trace=tensor.sum(axis=0)
        tf=tensor-trace/3
        shear2=(tf*tf).sum(axis=0)+2*hxu**2
        boundary_angle=np.linspace(0,np.pi/2,133)
        xx,uu=self.coordinates(np.ones_like(boundary_angle),boundary_angle)
        bval=self._basis(xx,uu)[0]@self.coeff
        center=self.evaluate([[0,0,0]])[1][0]/self.R
        return dict(P=self.P,R=self.R,A=self.A,degree=self.degree,
                    center_w_over_R=float(center), center_small_ball=float(self.small_ball(0,0)),
                    curvature_at_center_R2=-4*self.eta*self.q**2,
                    relative_rms_tf=float(np.sqrt(weight@shear2/12)),
                    relative_max_tf=float(np.sqrt(shear2.max()/12)),
                    max_trace_equation_error_over_6=float(np.max(abs(trace))/6),
                    max_abs_boundary_w_over_R=float(np.max(abs(bval))),
                    rms_small_ball_error_over_R=float(np.sqrt(weight@((f-self.small_ball(ss,tt))**2))),
                    boundary=self.boundary_slopes())


@lru_cache(maxsize=24)
def geometry_field(P,R,A,degree=7):
    with threadpool_limits(limits=1):
        return LapseField(P,R,A,degree)


def ball_geometry(P,R,A,degree=7):
    field=geometry_field(P,R,A,degree)
    cap=J0*R*max(1.,1.-2*A/J0)
    ids=np.arange(-int(np.ceil(cap)),int(np.ceil(cap))+1)
    sites=np.stack(np.meshgrid(ids,ids,ids,indexing='ij'),axis=-1).reshape(-1,3)
    keep=(np.ptp(sites%2,axis=1)==0)&(np.linalg.norm(sites,axis=1)<=cap*(1+1e-12))
    sites=sites[keep]
    d,w=field.evaluate(sites)
    keep=d<R
    d,w=d[keep],w[keep]
    return dict(points=sites[keep],distance=d,w=w,w_flat_radial=(R*R-d*d)/(2*R),
                boundary_slope_mean=field.boundary_slope_mean)


def space_form_control(k):
    """Independent radial BVP, with dimensionless k = sectional curvature times R^2."""
    def funcs(t):
        root=np.sqrt(abs(k))
        if k>0:
            return np.sin(root*t)/root,np.cos(root*t)
        return np.sinh(root*t)/root,np.cosh(root*t)

    eps=2e-5
    r=np.linspace(eps,1.,180)
    def rhs(x,y):
        s,c=funcs(x)
        return np.vstack([y[1],-3-3*k*y[0]-2*c/s*y[1]])
    def condition(ya,yb):
        return np.array([ya[1]+eps*(1+k*ya[0]),yb[0]])
    solution=solve_bvp(rhs,condition,r,np.vstack([(1-r*r)/2,-r]),tol=5e-10)
    if not solution.success:
        raise RuntimeError(solution.message)
    r=np.linspace(0.001,1.,401)
    f,fp=solution.sol(r)
    s,c=funcs(r)
    s1,c1=funcs(1.)
    exact=(c/c1-1)/k
    # For radial w, the Hessian shear is w'' - (S_k'/S_k) w'.
    second=solution.sol(r,1)[1]
    return dict(k_R2=k, max_lapse_error_over_R=float(np.max(abs(f-exact))),
                max_radial_tangential_adjoint_difference=float(np.max(abs(second-c/s*fp))),
                boundary_slope=float(-fp[-1]), exact_boundary_slope=float(s1/c1),
                center_exact=float((1/c1-1)/k))


def first_amplitude_response(P,R,points):
    """Flat-background shape derivative at fixed Cartesian points, per unit A.

    Solves the independent linearized Poisson problem on the *unit flat ball*
    by separation of variables and radial Green kernels. No curved solver or
    finite differencing of curved data is used.
    """
    q=2*np.pi*J0*R/P
    points=np.asarray(points,dtype=float).reshape(-1,3)/(J0*R)
    distances=np.linalg.norm(points,axis=1)
    if distances.max(initial=0)>1+1e-10:
        raise ValueError('Linearized Dirichlet solution is defined on the closed flat ball.')
    mu,wmu=quadrature(38)
    t,wt=quadrature(32)
    orders=np.arange(0,15,2)
    harmonics=legvander(mu,orders[-1])[:,orders]
    projection=wmu[:,None]*harmonics*(2*orders+1)[None,:]
    d_boundary=np.sinc(q*mu/np.pi)-1
    bc=d_boundary@projection

    def source(rad):
        qx=q*rad[:,None]*mu
        return ((6*(np.cos(qx)-1) + qx*np.sin(qx)
                 + q*q*(1-rad[:,None]**2)*np.cos(qx))@projection)

    point_mu=np.divide(abs(points[:,0]),distances,out=np.ones_like(distances),where=distances>1e-14)
    point_h=legvander(point_mu,orders[-1])[:,orders]
    response=np.zeros(len(points))
    radial,inv=np.unique(distances,return_inverse=True)
    for i,r in enumerate(radial):
        rt=r*t
        st=r+(1-r)*t
        term1=(r*r*(1-r**(2*orders+1))
               *np.sum(wt[:,None]*t[:,None]**(orders+2)*source(rt),axis=0))
        term2=(1-r)*np.sum(wt[:,None]*st[:,None]*((r/st[:,None])**orders)
                          *(1-st[:,None]**(2*orders+1))*source(st),axis=0)
        coeff=bc*r**orders-(term1+term2)/(2*orders+1)
        response[inv==i]=point_h[inv==i]@coeff
    slope=((np.cos(q*mu)-1+d_boundary)@wmu - (wt*t*t)@source(t)[:,0])/J0
    return dict(dw_dA=R*response/J0, dmean_slope_dA=float(slope),
                dnormalized_w_dA=R*response/J0 - R*(1-distances**2)*slope/2)


if __name__=='__main__':
    with threadpool_limits(limits=1):
        cases=[]
        for frac in [1/8,1/12,1/16,1/24]:
            for amp in [-0.30,-0.15,0.,0.15,0.30]:
                field=geometry_field(32,32*frac,amp)
                row=field.diagnostics()
                row['sites']=len(ball_geometry(32,32*frac,amp)['points'])
                cases.append(row)
        orders=[geometry_field(32,4.,0.30,d).diagnostics() for d in (4,5,6,7,8)]
        controls=[space_form_control(k) for k in [-0.12,0.12]]
        points=ball_geometry(32,4.,0.)['points']
        positive=geometry_field(32,4.,.001)
        negative=geometry_field(32,4.,-.001)
        derivative=first_amplitude_response(32,4.,points)
        finite=(positive.evaluate(points)[1]-negative.evaluate(points)[1])/.002
        center=np.flatnonzero(np.all(points==0,axis=1))[0]
        response=dict(center_dw_over_R_dA=float(derivative['dw_dA'][center]/4),
                      mean_slope_dA=derivative['dmean_slope_dA'],
                      normalized_center_dw_over_R_dA=float(derivative['dnormalized_w_dA'][center]/4),
                      centered_difference_increment=.001,
                      max_all_station_derivative_difference=float(np.max(abs(finite-derivative['dw_dA']))),
                      mean_slope_derivative_difference=float((positive.boundary_slope_mean-negative.boundary_slope_mean)/.002-derivative['dmean_slope_dA']))
        assert response['max_all_station_derivative_difference']<1e-6
        assert all(c['max_radial_tangential_adjoint_difference']<1e-7 for c in controls)
        flat=next(row for row in cases if row['A']==0)
        assert abs(flat['center_w_over_R']-.5)<1e-10 and flat['relative_rms_tf']<1e-10
        assert abs(orders[-1]['relative_rms_tf']-orders[-2]['relative_rms_tf'])<1e-9
        out=ROOT/'results'/'geometry.json'
        out.parent.mkdir(exist_ok=True,parents=True)
        out.write_text(json.dumps(dict(cases=cases,polynomial_orders=orders,space_forms=controls,
                                       amplitude_derivative=response),indent=2),encoding='utf-8')
        for row in cases[:5]:
            print(row['A'],row['sites'],row['center_w_over_R'],row['relative_rms_tf'],row['max_trace_equation_error_over_6'])
