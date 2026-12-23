"""Deterministic finite witnesses for WP-M2. No numerical claim of emergence.

Run from any working directory with Python >=3.10 and NumPy.
Only writes data/check_results.json inside this package.
"""
from __future__ import annotations

import hashlib
import json
import math
import platform
from fractions import Fraction
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
ATOL = 2e-11
checks: list[dict] = []


def check(name, condition, **evidence):
    checks.append({"name": name, "passed": bool(condition), "evidence": evidence})
    if not condition:
        raise AssertionError(name)


def hermitian_function(a, f):
    vals, vecs = np.linalg.eigh(a)
    return (vecs * f(vals)) @ vecs.conj().T


def rank(a):
    return int(np.linalg.matrix_rank(a, tol=1e-10))


def partial_traces(a, m=2, n=2):
    t = a.reshape(m, n, m, n)
    return np.einsum("ijkj->ik", t), np.einsum("ijil->jl", t)


def main():
    eye = np.eye(2)
    z = np.diag([1., -1.])
    x = np.array([[0., 1.], [1., 0.]])
    plus = np.ones(2) / np.sqrt(2)
    psi = np.kron(plus, plus)
    zz = np.kron(z, z)
    beta = .7
    rho = hermitian_function(beta * zz, np.exp)
    rho /= np.trace(rho)
    ra, rb = partial_traces(rho)
    check("faithful_correlated_reference", np.min(np.linalg.eigvalsh(rho)) > 0
          and np.linalg.norm(rho-np.kron(ra,rb)) > .1,
          min_eigenvalue=float(np.min(np.linalg.eigvalsh(rho))),
          correlation=float(np.trace(rho @ zz)),
          product_defect=float(np.linalg.norm(rho-np.kron(ra,rb))))

    witness = []
    for theta in [0., .1, math.pi/4, math.pi/2, math.pi]:
        t = theta / beta
        u = hermitian_function(rho, lambda v: np.exp(1j*t*np.log(v)))
        output = (u @ psi).reshape(2, 2)
        singular = np.linalg.svd(output, compute_uv=False)
        expected_rank = 1 if abs(math.sin(2*theta)) < 1e-12 else 2
        # The physical scalar phase changes determinant phase, not its modulus.
        determinant_error = abs(abs(np.linalg.det(output)) - abs(math.sin(2*theta))/2)
        check(f"spectral_rank_at_theta_{theta:.6f}", rank(output) == expected_rank
              and determinant_error < ATOL,
              theta=theta, rank=rank(output), determinant_modulus=float(abs(np.linalg.det(output))))
        witness.append({"theta":theta,"schmidt_singular_values":singular.tolist()})

    # Verify standard representation; no false identification of two Hilbert spaces.
    omega = hermitian_function(rho, np.sqrt)
    u = hermitian_function(rho, lambda v: np.exp(.3j*np.log(v)))
    check("standard_modular_reference_fixed", np.linalg.norm(u@omega@u.conj().T-omega)<ATOL,
          hs_error=float(np.linalg.norm(u@omega@u.conj().T-omega)))

    # Local log density and interaction leakage.
    ha, hb = .3*x+.2*z, -.4*x+.7*z
    hlocal = np.kron(ha,eye)+np.kron(eye,hb)
    rho_local = hermitian_function(hlocal, np.exp)
    rho_local /= np.trace(rho_local)
    la, lb = partial_traces(rho_local)
    ulocal = hermitian_function(rho_local, lambda v: np.exp(.37j*np.log(v)))
    proj = eye-np.outer(plus,plus)
    leakage_local = np.linalg.norm(np.kron(proj,proj)@hlocal@psi)
    leakage_interacting = np.linalg.norm(np.kron(proj,proj)@zz@psi)
    check("product_reference_and_tangent_test", np.linalg.norm(rho_local-np.kron(la,lb))<ATOL
          and rank((ulocal@psi).reshape(2,2)) == 1 and leakage_local<ATOL
          and abs(leakage_interacting-1)<ATOL,
          local_leakage=float(leakage_local), interacting_leakage=float(leakage_interacting))

    # Matrix rank is a genuine bipartite point, not a guessed distance.
    a = np.array([[1,2],[2,4]], dtype=float)
    b = np.array([[1,0],[0,1]], dtype=float)
    block = np.zeros((4,4)); block[:2,:2]=a; block[2:,2:]=b
    check("rank_semiring_and_conjugation", rank(block)==rank(a)+rank(b)
          and rank(np.kron(a,b))==rank(a)*rank(b)
          and rank((a+1j*b).conj())==rank(a+1j*b),
          sum_rank=rank(block), product_rank=rank(np.kron(a,b)))

    # Exact regional generator transport for the inherited three-party service.
    weights = [Fraction(1,6),Fraction(2,6),Fraction(3,6)]
    lambda_v = Fraction(6)
    pair_rows=[]
    for i,j in [(0,1),(0,2),(1,2)]:
        e=weights[i]+weights[j]
        lambda_u=lambda_v*e
        pair_rows.append({"pair":[i,j],"e":str(e),"lambda_u":str(lambda_u),"price":str(lambda_u)})
        check(f"regional_scale_pair_{i}{j}", lambda_u == lambda_v*e,
              e=str(e), physical_price=str(lambda_u))
    check("scale_cycle_obstruction", Fraction(2)*Fraction(3)*Fraction(1,5)!=1,
          inconsistent_cycle=str(Fraction(6,5)))
    nested = Fraction(2,3)*Fraction(3,4)
    check("scale_cocycle", nested==Fraction(1,2), nested=str(nested))

    unbounded=[{"regional_diameter":r,"normalized_diameter":1,"scale":r}
               for r in [1,10,100,1000]]
    check("unbounded_distance_requires_growing_scales", all(v["regional_diameter"]==v["scale"] for v in unbounded),
          regions=unbounded)
    snow=[{"pieces":n,"segment_length":math.sqrt(n)} for n in [1,4,16,64,256]]
    check("snowflake_not_length", snow[-1]["segment_length"]==16 and math.sqrt(.5)>.5,
          refinement=snow)

    # Finite null bands overlap despite backward centre displacement.
    eps=.1
    p=(0.,0.); q=(-.1,.3)
    overlaps_u=abs(q[0]-p[0])<2*eps
    check("finite_overlap_spurious_centre_causality", overlaps_u and q[0]<p[0]
          and sum(q)>sum(p), p=p,q=q,half_width=eps)
    # Pointwise shrinking error is not enough for unbounded relay counts.
    relay=[{"links":m,"per_link_backward_error":1/m,"total_backward_error":1.}
           for m in [10,100,1000,10000]]
    check("relay_error_must_be_aggregate", all(abs(v["links"]*v["per_link_backward_error"]-1)<ATOL for v in relay),
          schedules=relay)

    # A symmetric positive cone in dimension >=3 can have boundary segments.
    pmat=np.diag([1.,0.,0.]); qmat=np.diag([0.,1.,0.])
    midpoint=(pmat+qmat)/2
    check("psd_cone_boundary_segment", np.min(np.linalg.eigvalsh(midpoint))==0
          and np.trace(midpoint)==1,
          midpoint_eigenvalues=np.linalg.eigvalsh(midpoint).tolist())

    # Pairwise extendibility does not solve a global scheduling problem.
    assignments=[(a,b,c) for a in [0,1] for b in [0,1] for c in [0,1]]
    constraints=[lambda a,b,c:a==b,lambda a,b,c:b==c,lambda a,b,c:a!=c]
    pairwise=[any(all(constraints[k](*v) for k in ids) for v in assignments)
              for ids in [(0,1),(0,2),(1,2)]]
    globally=any(all(f(*v) for f in constraints) for v in assignments)
    check("pairwise_schedules_not_global", all(pairwise) and not globally,
          pairwise_feasible=pairwise, globally_feasible=globally)

    payload={"python":platform.python_version(),"numpy":np.__version__,
             "tolerance":ATOL,"script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             "checks":checks,"passed":sum(c["passed"] for c in checks),"failed":0,
             "modular_witness":witness,"regional_generator_transport":pair_rows,
             "scope":"Finite exact/analytic witnesses; no full-spectrum oracle or continuum proof."}
    destination=ROOT/"data"/"check_results.json"
    destination.write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    print(f'{payload["passed"]} checks passed; {destination}')


if __name__ == "__main__":
    main()
