"""Independent symbolic checks of the conditional chain; writes only Final."""
from pathlib import Path
import json
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
checks=[]
def zero(name,expression):
    residual=s.simplify(expression)
    checks.append({"name":name,"passed":bool(residual==0),"exact_residual":str(residual)})
    if residual!=0: raise AssertionError((name,residual))

ell,r,hbar,G,eta,lam,kappa=s.symbols("ell r hbar G eta lam kappa",positive=True)
w=(ell**2-r**2)/(2*ell)
mass=s.integrate(4*s.pi*r**2*w,(r,0,ell))
zero("three-dimensional lapse mass",mass-4*s.pi*ell**4/15)
moment=s.integrate(4*s.pi*r**4*w,(r,0,ell))/(3*mass)
zero("normalized Cartesian second moment",moment-ell**2/7)
zero("second Taylor coefficient",moment/2-ell**2/14)
zero("boundary Dirichlet",w.subs(r,ell))
zero("outward normal derivative",s.diff(w,r).subs(r,ell)+1)

sg,sm,q,a,v,curv,km=s.symbols("dSG dSM dQ dA dV dSspec dKM")
es=sg+sm;ep=sg-lam*q;eq=q-kappa*a;em=sm-km
ec=a-2*v/ell+2*s.pi*curv
res=s.expand(es-ep-lam*eq-em-lam*kappa*ec)
zero("five residual identity without volume suppression",
     res-(km-2*s.pi*lam*kappa*curv+2*lam*kappa*v/ell))
zero("fixed volume composition",res.subs(v,0)-(km-2*s.pi*lam*kappa*curv))
zero("Einstein coupling",2*s.pi/(hbar*eta.subs(eta,1/(4*hbar*G)))-8*s.pi*G)
T,R3,Guu=s.symbols("deltaT deltaR3 deltaGuu")
balance=2*s.pi*T/hbar-eta*R3/2
zero("Gauss and weighted Einstein sign",
     (-balance/eta).subs({R3:2*Guu,eta:1/(4*hbar*G)})-(Guu-8*s.pi*G*T))
zero("constant curvature area response",
     -mass*R3/2+2*s.pi*R3*ell**4/15)

x,y,z=s.symbols("x y z",real=True)
wc=(ell**2-x*x-y*y-z*z)/(2*ell)
coords=(x,y,z)
hess=s.hessian(wc,coords);lap=s.trace(hess)
for i in range(3):
    for j in range(3):
        zero(f"flat adjoint component {i}{j}",hess[i,j]-(lap+2/ell)*int(i==j))

xi,J,n,A,cR=s.symbols("xi_R J n A cR",real=True)
action_coeff=-hbar*(1-6*xi)*J/(192*s.pi**2)
ginv=hbar*(1-6*xi)*J/(12*s.pi)
entropy=(1-6*xi)*J/(48*s.pi)
zero("covariant induced Einstein action coefficient",action_coeff+ginv/(16*s.pi))
zero("common contact entropy normalization",entropy-ginv/(4*hbar))
zero("ordinary plus nonminimal contact",J/(48*s.pi)-xi*J/(8*s.pi)-entropy)
cone=cR*4*s.pi*(1-n)*A
zero("replica cone derivative sign",s.diff(cone,n).subs(n,1)/hbar+4*s.pi*cR*A/hbar)
zero("conformal generalized leading coefficient",entropy.subs(xi,s.Rational(1,6)))

out={"scope":"Exact symbolic verification of already stated conditional identities; no microscopic gravity simulation.",
     "sympy_version":s.__version__,"checks":checks,"passed":all(x["passed"] for x in checks),
     "distinct_checks":len({x["name"] for x in checks})}
(ROOT/"data").mkdir(exist_ok=True)
(ROOT/"data/gravity_normalization_reproduction.json").write_text(
    json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"passed":out["passed"],"distinct_checks":out["distinct_checks"]}))
