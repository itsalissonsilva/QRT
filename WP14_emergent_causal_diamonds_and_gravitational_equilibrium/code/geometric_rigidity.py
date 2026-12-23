"""Analytic geometry diagnostics; no modular fit or gravity equation imposed."""
from pathlib import Path
import json
import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]


def main():
    checks = []
    x, y, z, ell = sp.symbols("x y z ell", positive=True)
    coords = (x, y, z)
    w = (ell**2-x*x-y*y-z*z)/(2*ell)
    hess = sp.hessian(w, coords)
    adj = hess-sp.trace(hess)*sp.eye(3)
    assert sp.simplify(adj-2/ell*sp.eye(3)) == sp.zeros(3)
    checks.append("flat Hessian, adjoint and normalization")
    s = sp.symbols("s", real=True)
    v = sp.Rational(5,21)-sp.Rational(10,9)*s*s+s**4
    moments = [sp.integrate(v*s**p, (s,0,1)) for p in (2,4)]
    assert moments == [0,0] and v.subs(s,1) == sp.Rational(8,63)
    checks.append("moment-null control with nonzero Dirichlet defect")
    # Fibonacci directions; axes are included so exact extrema are sampled.
    n = 8192
    zz = 1-2*(np.arange(n)+.5)/n
    az = np.arange(n)*np.pi*(3-np.sqrt(5))
    dirs = np.column_stack((np.sqrt(1-zz*zz)*np.cos(az),
                            np.sqrt(1-zz*zz)*np.sin(az), zz))
    dirs = np.vstack((dirs, np.eye(3), -np.eye(3)))
    rows = []
    for shape in (0., .01, .03, .06, .1, .2, .4):
        axes = np.exp([shape, -.5*shape, -.5*shape])
        inv2 = 1/axes**2
        # Boundary x = axes*unit direction; w=(1-x^T D x)/2.
        pts = dirs*axes
        gradnorm = np.linalg.norm(pts*inv2, axis=1)
        h = -np.diag(inv2)
        dr = h-np.trace(h)*np.eye(3)
        lam = np.trace(dr)/3
        c = lam/2
        eps = np.linalg.norm(h+c*np.eye(3), 2)
        nu = np.max(np.abs(gradnorm-1))
        # H=div(Dx/|Dx|), outward trace convention.
        H = inv2.sum()/gradnorm-np.sum(pts**2*inv2**3, axis=1)/gradnorm**3
        bulk = np.linalg.norm(dr-lam*np.eye(3), 2)
        observed = max(abs(axes.min()-1/c), abs(axes.max()-1/c))
        bound = (nu+eps/c)/(c-eps) if eps<c and nu<1 else None
        if bound is not None:
            assert observed <= bound+1e-12
        rows.append(dict(shape=shape, axes=axes.tolist(), volume=4*np.pi/3,
                         scale_L=1., lambda_bulk=lam, bulk_op=bulk,
                         dirichlet_max=0., neumann_max=nu,
                         mean_curvature_max=float(np.max(abs(H-lam))),
                         hessian_epsilon=eps, c=c,
                         actual_radial_deviation=observed, proven_bound=bound))
    assert rows[0]["bulk_op"] == 0 and rows[-1]["bulk_op"] > .1
    checks.append("ellipsoid defects and convex uniform bound")
    tt, kk = sp.symbols("t k", positive=True)
    ww = sp.sin(kk*tt)/kk
    wpp = sp.diff(ww,tt,2)
    assert sp.simplify(-wpp-kk**2*ww) == 0
    assert sp.diff(ww,tt).subs(tt,0) == 1
    assert sp.diff(ww,tt).subs(tt,sp.pi/kk) == -1
    checks.append("Nariai cylinder bulk equation and both outward derivatives")
    # Boundary shift leaves bulk unchanged but violates D=0; rescaling fails N.
    controls = dict(moment_null_coefficients=["5/21","-10/9","1"],
                    moment_null_radial_moments=[str(m) for m in moments],
                    moment_null_boundary="8/63",
                    correct_bulk_shifted_lapse_dirichlet=.2,
                    scaled_lapse_neumann_defect=.1,
                    nariai=dict(dimension=3, r0=1., k=1., lambda_value=0.,
                                scalar_curvature=2., boundary_components=2,
                                residual=0., outward_derivatives=[-1.,-1.]))
    result = dict(status="all analytic checks passed", checks=checks,
                  theorem_scope="convex, exact Dirichlet, uniform Hessian and Neumann bounds",
                  ellipsoids=rows, negative_controls=controls)
    (ROOT/"data").mkdir(exist_ok=True)
    (ROOT/"data/geometric_rigidity.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(dict(checks=len(checks), ellipsoids=len(rows),
                         max_asphericity=rows[-1]["actual_radial_deviation"])))


if __name__ == "__main__":
    main()
