"""Exact lapse/curvature certificates and independently extracted-lapse controls."""
from pathlib import Path
import json
import sympy as sp
from scipy.optimize import brentq
from scipy.special import spherical_jn

ROOT=Path(__file__).resolve().parents[1]


def main():
    x,y,z,L,b=sp.symbols('x y z L b',real=True)
    r2=x*x+y*y+z*z
    coords=(x,y,z)
    w=(L*L-r2)/(2*L)
    lap=lambda f:sum(sp.diff(f,t,2) for t in coords)
    adj=sp.hessian(w,coords)-sp.eye(3)*lap(w)
    assert sp.simplify(adj-sp.eye(3)*2/L)==sp.zeros(3)
    # Independent linearized-curvature calculation for the WP12 RNC control.
    xx=sp.Matrix(coords)
    h=-(r2*sp.eye(3)-xx*xx.T)*(1+b*r2)/3
    dr=sp.expand(sum(sp.diff(h[i,j],coords[i],coords[j]) for i in range(3) for j in range(3))-lap(sp.trace(h)))
    assert sp.simplify(dr-6-sp.Rational(50,3)*b*r2)==0
    r=sp.symbols('r',nonnegative=True)
    a0,a2,a4=sp.symbols('a0 a2 a4',real=True)
    wf=L*(a0+a2*(r/L)**2+a4*(r/L)**4)
    DR=6+sp.Rational(50,3)*b*r*r
    dA=-4*sp.pi*L**4/5-20*sp.pi*b*L**6/21
    weighted=sp.integrate(4*sp.pi*r*r*wf*DR,(r,0,L))/2
    residual=sp.factor(dA+weighted)
    assert sp.simplify(residual.subs({a0:sp.Rational(1,2),a2:-sp.Rational(1,2),a4:0}))==0
    # Equality for two scalar radial responses does NOT certify the full lapse.
    moments=sp.Matrix([[sp.Rational(1,3),sp.Rational(1,5),sp.Rational(1,7)],
                       [sp.Rational(1,5),sp.Rational(1,7),sp.Rational(1,9)]])
    null=moments.nullspace()[0]
    assert moments*null==sp.zeros(2,1)
    mass=sp.integrate(4*sp.pi*r*r*(L*L-r*r)/(2*L),(r,0,L))
    second=sp.integrate(4*sp.pi*r**4*(L*L-r*r)/(2*L),(r,0,L))/6
    assert sp.simplify(mass-4*sp.pi*L**4/15)==0
    assert sp.simplify(second/mass-L*L/14)==0
    kernel_root=brentq(lambda t:spherical_jn(2,t),5.,6.)
    assert abs(spherical_jn(2,kernel_root))<1e-14
    # Space form in geodesic radius: both signs, exact normalization and adjoint.
    q=sp.symbols('q',positive=True)
    forms=[]
    for sign in (1,-1):
        s=sp.sin(q*r)/q if sign==1 else sp.sinh(q*r)/q
        c=sp.diff(s,r)
        se=sp.sin(q*L)/q if sign==1 else sp.sinh(q*L)/q
        ce=sp.cos(q*L) if sign==1 else sp.cosh(q*L)
        kap=sign*q*q
        wk=(c-ce)/(kap*se)
        # Radial Hessian eigenvalues w'', (c/s)w'; Ric=2κg.
        rr=sp.diff(wk,r,2)
        tt=c/s*sp.diff(wk,r)
        assert sp.simplify(rr-(rr+2*tt)-2*kap*wk-2*ce/se)==0
        assert sp.simplify(tt-(rr+2*tt)-2*kap*wk-2*ce/se)==0
        assert sp.simplify(wk.subs(r,L))==0
        assert sp.simplify(sp.diff(wk,r).subs(r,L)+1)==0
        forms.append(dict(sign=sign,weight=str(wk),adjoint_coefficient=str(2*ce/se)))
    dataset=json.loads((ROOT/'data'/'weight_reconstruction.json').read_text(encoding='utf-8'))
    controls=[]
    for row in dataset['runs']:
        if row['dimension']!=3:continue
        coeff=row['coefficients'];radius=row['radius']
        # Independent geometric perturbations, NOT realized network backreaction.
        for beta in (0.,1./radius**2):
            val=float(residual.subs({L:radius,b:beta,a0:coeff[0],a2:coeff[1],a4:coeff[2]}))
            area=float(dA.subs({L:radius,b:beta}))
            controls.append(dict(state=row['state'],sites=row['sites'],lattice=row['lattice'],b_radius2=beta*radius**2,
                supplied_geometric_area_response=area,area_weight_residual=val,
                residual_over_abs_area=val/abs(area)))
    out=dict(flat_adjoint=str(adj),linearized_curvature=str(dr),radial_area_response=str(dA),
             arbitrary_fitted_weight_residual=str(residual),moment_blind_direction=[str(t) for t in null],
             weighted_ball_mass=str(mass),normalized_second_moment=str(sp.simplify(second/mass)),
             fixed_radius_plane_wave_blind_wavenumber=kernel_root,
             space_forms=forms,geometric_controls=controls,
             status='exact identities; exported lattice lapse tested on supplied continuum perturbations, not microscopic curved geometry')
    (ROOT/'data'/'curvature_compatibility.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps({'symbolic_assertions':'passed','geometric_lapse_controls':len(controls),'moment_blind_direction':out['moment_blind_direction']}))


if __name__=='__main__':main()
