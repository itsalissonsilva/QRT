"""WP11 supplementary audit: independent regulator, replica and 4D response checks.

No metric is derived here. The continuum loop uses D=-Delta_g+m^2+xi R,
the covariant scalar measure, and a fixed proper-time lower limit epsilon.
The spatial test reuses precisely the WP11F finite-difference matrices.
"""
from pathlib import Path
import argparse
import json
import numpy as np
from scipy.integrate import quad
from scipy.special import erfc, exp1, gammaincc, gamma, roots_jacobi
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parent
RES = ROOT / "results"


def J(epsilon, m2):
    return 1 / epsilon if m2 == 0 else np.exp(-epsilon*m2)/epsilon-m2*exp1(epsilon*m2)


def pt_weight(a, epsilon):
    a = np.asarray(a)
    return .5*np.sqrt(a)*erfc(np.sqrt(epsilon*a))-np.exp(-epsilon*a)/(2*np.sqrt(np.pi*epsilon))


def energy_weight(a, lam):
    return .5*np.sqrt(a)*np.exp(-a/lam**2)


def spectral_moment(lam, m2):
    # t=k^2; t=v^2 removes the integrable threshold singularity.
    return quad(lambda v: 2*np.sqrt(v*v+m2)*np.exp(-(v*v+m2)/lam**2), 0, np.inf,
                epsabs=1e-12)[0]


def coefficient_table():
    rows = []
    for lam in (.4, .6):
        for m2 in (0., .01):
            for xi in (0., 1/6, 1/3):
                mf, j = spectral_moment(lam,m2), J(lam**-2,m2)
                bf, bp = (1/6-xi)*mf/(16*np.pi**2), -(1/6-xi)*j/(32*np.pi**2)
                rows.append(dict(Lambda=lam,m2=m2,xi=xi,M_F=mf,J=j,B_F=bf,B_PT=bp,
                                 invG_F=-16*np.pi*bf,invG_PT=-16*np.pi*bp))
    return rows


def variation_audit():
    rng = np.random.default_rng(11011)
    q,_ = np.linalg.qr(rng.normal(size=(7,7)))
    a = (q*np.linspace(.12,2,7))@q.T
    r = rng.normal(size=(7,7)); da=(r+r.T)/8
    ev,u = np.linalg.eigh(a); diag=np.diag(u.T@da@u)
    lam=.8; eps=lam**-2; h=1e-5
    full=(.25/np.sqrt(ev)*np.exp(-ev/lam**2)-.5*np.sqrt(ev)/lam**2*np.exp(-ev/lam**2))@diag
    naive=(.25/np.sqrt(ev)*np.exp(-ev/lam**2))@diag
    fd=(energy_weight(np.linalg.eigvalsh(a+h*da),lam).sum()-energy_weight(np.linalg.eigvalsh(a-h*da),lam).sum())/(2*h)
    pt=(.25/np.sqrt(ev)*erfc(np.sqrt(eps*ev)))@diag
    fdpt=(pt_weight(np.linalg.eigvalsh(a+h*da),eps).sum()-pt_weight(np.linalg.eigvalsh(a-h*da),eps).sum())/(2*h)
    rows=[]
    for m2 in (0.,.01,.3):
        ordinary=quad(lambda k:k*k/(8*np.pi**2*np.sqrt(k*k+m2))*np.exp(-(k*k+m2)/lam**2),0,np.inf)[0]
        response=quad(lambda k:-k*k*np.sqrt(k*k+m2)/(4*np.pi**2*lam**2)*np.exp(-(k*k+m2)/lam**2),0,np.inf)[0]
        rows.append(dict(m2=m2,ordinary_mass_derivative=ordinary,regulator_response=response,
                         full_mass_derivative=ordinary+response,
                         independent_integration_by_parts=-spectral_moment(lam,m2)/(16*np.pi**2)))
    direct=[]
    for v in (.01,.4,2.):
        integ=-quad(lambda s: np.exp(-s*v)/s**1.5,eps,np.inf,epsabs=1e-13)[0]/(4*np.sqrt(np.pi))
        direct.append(dict(eigenvalue=v,integral=integ,closed_form=float(pt_weight(v,eps))))
    return dict(noncommuting=dict(full=float(full),finite_difference=float(fd),naive=float(naive),
                                  PT=float(pt),PT_finite_difference=float(fdpt)),
                flat_mass_variation=rows,ultrastatic_eigenvalue_integrals=direct)


def replica_audit():
    """Independent cone trace vs smooth heat coefficient, same cutoff/shell/CT."""
    rows=[]
    for eps in (2.,6.25):
        for m2 in (0.,.01,.3):
            for xi in (0.,1/6,1/3):
                j=quad(lambda s:np.exp(-m2*s)/s**2,eps,np.inf,epsabs=1e-12)[0]
                # Bare R coefficient is held fixed in every variation and replica.
                bare_R=.0007
                def defect(n):
                    cone=(1/n-n)/12-xi*(1-n)  # nonminimal: linear defect only
                    matter=-j*cone/(8*np.pi)
                    return matter+4*np.pi*bare_R*(1-n)
                step=1e-5
                sent=(defect(1+step)-defect(1-step))/(2*step)
                b=-((1/6-xi)/(32*np.pi**2))*J(eps,m2)
                phi2=j/(16*np.pi**2)
                rows.append(dict(epsilon=eps,m2=m2,xi=xi,phi2=phi2,
                                 ordinary_entropy=j/(48*np.pi),contact=-2*np.pi*xi*phi2,
                                 replica_with_counterterm=sent,action_with_counterterm=-4*np.pi*(b+bare_R),
                                 matter_mass_response=phi2/2))
    # A Wilsonian proper-time shell is integrated independently of the two totals.
    shell=quad(lambda s:np.exp(-.01*s)/s**2,2.,6.25)[0]
    return dict(rows=rows,shell_integral=shell,shell_difference=J(2.,.01)-J(6.25,.01),
                scope="Planar cone; nonminimal result is first order at n=1, not a finite-n delta-potential theory.")


def sphere_quadrature(order=6):
    x,wx=roots_jacobi(order,.5,.5); y,wy=np.polynomial.legendre.leggauss(order)
    points=[]; weights=[]
    for a,wa in zip(x,wx):
        for b,wb in zip(y,wy):
            for p in 2*np.pi*np.arange(16)/16:
                points.append([a,np.sqrt(1-a*a)*b,np.sqrt((1-a*a)*(1-b*b))*np.cos(p),
                               np.sqrt((1-a*a)*(1-b*b))*np.sin(p)])
                weights.append(wa*wb/(16*np.pi))
    return np.asarray(points),np.asarray(weights)


def radial_moments(epsilon,m2):
    # f(a)=-1/2 int_epsilon^infty ds exp(-sa)/s. No EH coefficient is used.
    out=[]
    for power,derivative in ((0,1),(2,2),(4,3),(6,4)):
        def integrand(t):
            a=t+m2
            fn=.5*(-1)**(derivative+1)*gamma(derivative)*gammaincc(derivative,epsilon*a)/a**derivative
            return t*t**(power/2)*fn/(16*np.pi**2)
        out.append(quad(integrand,0,np.inf,epsabs=1e-13,epsrel=2e-11)[0])
    return np.asarray(out)


def loop_q2(e,n,xi,moments,points,weights):
    """Coefficient of amplitude^2*q^2 in Tr f(D) for h=e*cos(q n.x).

    Includes both the second-order operator vertex and the divided-difference
    two-vertex loop. The expression is derived on a fixed half-density space.
    """
    tr=np.trace(e); r2=np.trace(e@e); en=e@n
    a=np.einsum('bi,ij,bj->b',points,e,points)
    b=points@en; pn=points@n
    c=-tr/4+xi*(tr-n@en)
    vertex2=tr**2/32+xi*(2*(en@en)-r2-tr**2)/8
    r0,r2m,r4m,r6m=moments
    return float(r0*vertex2+.25*(r2m*(weights@(b*b-2*a*c))+
                 r4m*(weights@(2*a*b*pn+.5*a*a))+r6m*(weights@((2/3)*a*a*pn*pn))))


def eh_q2(e,n):
    tr=np.trace(e); en=e@n
    return -np.trace(e@e)/8+tr**2/8+(en@en)/4-tr*(n@en)/4


def four_dimensional_audit():
    pts,w=sphere_quadrature(); basis=[]
    for i in range(4):
        for j in range(i,4):
            e=np.zeros((4,4));e[i,j]=e[j,i]=1;basis.append(e)
    n=np.array([1.,2.,3.,4.]);n/=np.linalg.norm(n)
    tt=np.diag([0.,1.,-1.,0.]); rows=[]
    for m2 in (.01,.3):
        moments=radial_moments(6.25,m2)
        for xi in (0.,.1,1/6,1/3):
            fn=lambda e:loop_q2(e,n,xi,moments,pts,w)
            diag=[fn(e) for e in basis];hess=np.diag(diag)
            for i in range(10):
                for j in range(i+1,10):
                    hess[i,j]=hess[j,i]=(fn(basis[i]+basis[j])-diag[i]-diag[j])/2
            gauge=[]
            for v in np.eye(4):
                e=np.outer(n,v)+np.outer(v,n)
                gauge.append(np.array([e[i,j] for i in range(4) for j in range(i,4)]))
            bpt=-(1/6-xi)*J(6.25,m2)/(32*np.pi**2)
            temporal=loop_q2(tt,np.array([1.,0,0,0]),xi,moments,pts,w)
            spatial=loop_q2(tt,np.array([0.,0,0,1.]),xi,moments,pts,w)
            testmats=basis+[basis[i]+basis[j] for i in range(10) for j in range(i+1,10)]
            rows.append(dict(m2=m2,xi=xi,B_PT=bpt,TT_temporal=temporal,TT_spatial=spatial,
                             TT_expected=-bpt/4,
                             maximum_EH_coefficient_error=max(abs(fn(e)-bpt*eh_q2(e,n)) for e in testmats),
                             maximum_mixed_Ward_residual=float(np.max(np.abs(hess@np.asarray(gauge).T))),
                             Hessian_rank=int(np.linalg.matrix_rank(hess,tol=1e-12)),
                             radial_moments=moments.tolist(),quadrature_weight_sum=float(w.sum())))
    return dict(rows=rows,scope="4D continuum scalar determinant, complete q^2 response including all 10 metric components; volume tadpole subtracted. Not a microscopic gravitational constraint derivation.")


def spatial_spectrum(sector,amp,k,Nz,L,xi):
    """Same matrices as covariant_regulator.spectrum; group cosine degeneracies."""
    import covariant_regulator as cr
    z=np.arange(Nz);f=amp*np.cos(k*z);f1=-amp*k*np.sin(k*z);f2=-amp*k*k*np.cos(k*z)
    if sector=='conformal':
        m=np.exp(3*f);jx=jy=np.exp(f);jz=np.exp(amp*np.cos(k*(z+.5)));R=cr.R_CONF(f,f1,f2)*np.ones(Nz)
    else:
        m=np.sqrt(1-f*f);jx=m/(1+f);jy=m/(1-f);jz=np.sqrt(1-(amp*np.cos(k*(z+.5)))**2);R=cr.R_TT(f,f1,f2)*np.ones(Nz)
    indices=np.arange(L//2+1); mult=np.full(len(indices),2);mult[0]=mult[-1]=1
    s=2-2*np.cos(2*np.pi*indices/L);sx=np.repeat(s,len(s));sy=np.tile(s,len(s))
    weights=np.repeat(np.outer(mult,mult).ravel(),Nz)
    idx=np.arange(Nz);mat=np.zeros((len(sx),Nz,Nz))
    mat[:,idx,idx]=(jz+np.roll(jz,1))[None,:]+jx[None,:]*sx[:,None]+jy[None,:]*sy[:,None]+(m*(cr.MU2+xi*R))[None,:]
    mat[:,idx,(idx+1)%Nz]-=jz[None,:];mat[:,(idx+1)%Nz,idx]-=jz[None,:]
    d=1/np.sqrt(m);mat*=d[None,:,None]*d[None,None,:]
    ev=np.linalg.eigvalsh(mat).ravel()
    if ev.min()<=0: raise ValueError('Unstable matter operator; cannot clip its spectrum.')
    return ev,weights


def spatial_comparison(L=40,Nz=160,amp=.01):
    rows=[]
    with threadpool_limits(limits=1):
        for xi in (0.,1/6,1/3):
            for sector in ('conformal','TT'):
                ev,w=spatial_spectrum(sector,0.,0.,Nz,L,xi)
                base={}
                for lam in (.4,.6):
                    base[(lam,'F')]=float(w@energy_weight(ev,lam));base[(lam,'PT')]=float(w@pt_weight(ev,lam**-2))
                curves={key:[] for key in base}
                for j in (1,2,3,4):
                    k=2*np.pi*j/Nz
                    ep,wp=spatial_spectrum(sector,amp,k,Nz,L,xi)
                    em,wm=spatial_spectrum(sector,-amp,k,Nz,L,xi)
                    for lam,pres in curves:
                        f=(lambda a:energy_weight(a,lam)) if pres=='F' else (lambda a:pt_weight(a,lam**-2))
                        value=(wp@f(ep)+wm@f(em)-2*base[(lam,pres)])/(amp**2*L*L*Nz)
                        curves[(lam,pres)].append([k*k,float(value)])
                for (lam,pres),curve in curves.items():
                    x,y=np.asarray(curve).T
                    fit=np.linalg.lstsq(np.array([np.ones_like(x),x,x*x]).T,y,rcond=None)[0]
                    b=(1/6-xi)*spectral_moment(lam,.01)/(16*np.pi**2) if pres=='F' else -(1/6-xi)*J(lam**-2,.01)/(32*np.pi**2)
                    rows.append(dict(xi=xi,sector=sector,Lambda=lam,prescription=pres,a0=fit[0],a2=fit[1],a4=fit[2],
                                     a2_continuum=(2*b if sector=='conformal' else -b/2),curve=curve))
                print('same operator',sector,'xi',xi,'done',flush=True)
    return dict(L=L,Nz=Nz,amplitude=amp,m2=.01,rows=rows,
                subtraction="Flat energy removed; independent volume intercept and q^4 term fitted, not curvature subtracted.")


def hydrodynamic_audit():
    # An actual fluid F(b)=-b^2 on phi^I=x^I+u^I(t), not a supplied Hessian.
    import sympy as sp
    v=sp.Matrix(sp.symbols('v1 v2 v3',real=True))
    material=sp.eye(3)-v*v.T
    lagrangian=-material.det()  # b^2=det B, enthalpy=2 on b=1
    hessian=sp.hessian(lagrangian,list(v)).subs(dict.fromkeys(v,0))
    return dict(enthalpy=2.,lagrangian=str(sp.expand(lagrangian)),
                velocity_Hessian=np.array(hessian,dtype=float).tolist(),rank=int(hessian.rank()),
                primary_constraints=3-int(hessian.rank()),
                meaning="Perfect-fluid F(b)=-b^2 has an invertible displacement-velocity Hessian despite conserved currents and volume-preserving relabeling symmetry.")


def run(include_spatial=False):
    out=dict(coefficients=coefficient_table(),variation=variation_audit(),replica=replica_audit(),
             four_dimensional=four_dimensional_audit(),
             hydrodynamic_control=hydrodynamic_audit())
    RES.mkdir(exist_ok=True)
    (RES/'common_measure_audit.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print('analytic, loop, variation and replica checks saved',flush=True)
    if include_spatial:
        spatial=spatial_comparison()
        (RES/'same_operator_comparison.json').write_text(json.dumps(spatial,indent=2,allow_nan=False)+'\n',encoding='utf-8')


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--spatial',action='store_true');args=ap.parse_args()
    run(args.spatial)
