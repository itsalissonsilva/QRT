"""Exact symbolic checks of the weighted flat-ball identity and its corrections."""
from pathlib import Path
import json
import sympy as s

def run():
    x,y,z,L,b=s.symbols('x y z L b', positive=True)
    X=s.Matrix([x,y,z]); r2=(X.T*X)[0]
    # Coefficient of epsilon in a radial Riemann-normal metric, R(0)=6 epsilon.
    h=-(r2*s.eye(3)-X*X.T)*(1+b*r2)/3
    tr=s.trace(h); xs=[x,y,z]
    dr=s.expand(sum(s.diff(h[i,j],xs[i],xs[j]) for i in range(3) for j in range(3))-sum(s.diff(tr,a,a) for a in xs))
    assert s.simplify(dr-6-s.Rational(50,3)*b*r2)==0
    r=s.symbols('r',nonnegative=True)
    R=6+s.Rational(50,3)*b*r*r
    w=(L*L-r*r)/(2*L)
    dQ=s.integrate(2*s.pi*r*r*R,(r,0,L))
    dQw=s.integrate(2*s.pi*r*r*w*R,(r,0,L))
    dV=s.integrate(-4*s.pi*s.Rational(1,3)*r**4*(1+b*r*r),(r,0,L))
    dA_fixed_radius=-4*s.pi*s.Rational(1,3)*L**4*(1+b*L*L)
    dA=s.expand(dA_fixed_radius-2*dV/L)
    assert s.simplify(dA+dQw)==0
    correction=s.simplify(dA+L*dQ/5)
    assert correction==8*s.pi*b*L**6/21
    # Adjoints prove identity for arbitrary h, not only radial example.
    ww=(L*L-r2)/(2*L)
    adj=s.hessian(ww,xs)-s.eye(3)*sum(s.diff(ww,a,a) for a in xs)
    assert adj==2/L*s.eye(3)
    results={'linearized_scalar_curvature':str(dr),'dA_fixed_volume':str(dA),
             'dQ_unweighted':str(dQ),'dQ_weighted':str(dQw),
             'unweighted_correction':str(correction),'weighted_identity_exact':True,
             'scalar_curvature_adjoint':str(adj),
             'scope':'exact first variation about flat ball; no gravitational equations assumed'}
    p=Path(__file__).resolve().parents[1]/'data'/'bridge_identities.json'
    p.write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results,indent=2))

if __name__=='__main__':run()
