"""Exact finite-trace tests of WP15E. No files outside WP15 are written.

Three distinct checks: a two-level mechanical free-energy saddle; a general
noncommuting Gibbs derivative; and replicas of the D/F six-site charge-one ring.
They do not assign a gravitational area or identify coupling constants as shapes.
Numerical units: hbar = beta = 1 for the mechanical counterexample.
"""
from pathlib import Path
import itertools
import json
import math
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data"
CHECKS = []


def check(name, actual, expected, atol=1e-9):
    error = float(np.max(np.abs(np.asarray(actual) - np.asarray(expected))))
    CHECKS.append({"name": name, "error": error, "tolerance": atol,
                   "passed": bool(error <= atol)})
    if error > atol:
        raise AssertionError((name, actual, expected, error, atol))


def derivative(f, x, step=1e-5):
    return (f(x + step) - f(x - step)) / (2 * step)


def entropy(rho):
    eig = np.linalg.eigvalsh(rho)
    if eig.min() < -1e-11:
        raise ValueError("Nonpositive density matrix")
    eig = eig[eig > 1e-14]
    return float(-np.dot(eig, np.log(eig)))


def moment(rho, n):
    eig = np.linalg.eigvalsh(rho)
    if eig.min() < -1e-11 or n <= 0:
        raise ValueError("Positive moment domain required")
    return float(np.sum(np.maximum(eig, 0) ** n))


def cyclic_trace(kernel, n):
    """Independent index-contraction evaluation of Tr(K^n)."""
    d = len(kernel)
    ans = 0j
    for labels in itertools.product(range(d), repeat=n):
        prod = 1 + 0j
        for j in range(n):
            prod *= kernel[labels[j], labels[(j + 1) % n]]
        ans += prod
    return float(ans.real)


def gibbs(H, beta=1.0):
    K = expm(-beta * H)
    Z = float(np.trace(K).real)
    return K / Z, Z


def partial_trace(rho, keep, n=6):
    keep = tuple(keep)
    rest = tuple(i for i in range(n) if i not in keep)
    order = keep + rest + tuple(i + n for i in keep + rest)
    dg, de = 2 ** len(keep), 2 ** len(rest)
    x = rho.reshape([2] * (2 * n)).transpose(order).reshape(dg, de, dg, de)
    return np.einsum("aibi->ab", x)


def mechanical():
    x0 = math.log(3) / 2
    m, q0 = x0 - .25, .25
    Z = np.diag([1., -1.])

    def H(q):
        return q*q * np.eye(2) + (m + q) * Z

    def gamma(q, n=1.0):
        return -math.log(float(np.trace(expm(-n * H(q))).real))

    def grad(q, n=1.0):
        return n * (2*q - math.tanh(n*(m+q)))

    def saddle(n):
        return brentq(lambda q: grad(q, n), 0., .5, xtol=1e-14)

    slope = -3 * math.log(3) / 8
    hessian = 1.25
    velocity = 3 * math.log(3) / 10
    rho0, z0 = gibbs(H(q0))
    check("mechanical action saddle", grad(q0), 0)
    check("mechanical actual numerical first derivative", derivative(gamma, q0), 0)
    check("mechanical positive Hessian", derivative(grad, q0), hessian)
    check("mechanical nonzero entropy gradient", derivative(lambda q: entropy(gibbs(H(q))[0]), q0), slope)
    check("mechanical replica mixed derivative", derivative(lambda n: grad(q0, n), 1), slope)
    check("replica saddle velocity", derivative(saddle, 1), velocity)
    check("Hessian response identity", -hessian * velocity, slope)
    rows = []
    for n in [.8, .9, .99, 1., 1.01, 1.1, 1.2]:
        qn = saddle(n)
        check(f"actual saddle at n={n}", grad(qn, n), 0)
        rows.append({"n": n, "q_saddle": qn, "gamma_on_shell": gamma(qn, n),
                     "entropy_of_normalized_kernel": entropy(gibbs(H(qn))[0])})
    for n in range(1, 7):
        K = expm(-H(q0))
        check(f"mechanical cyclic gluing {n}", cyclic_trace(K, n), float(np.trace(np.linalg.matrix_power(K, n)).real))
        check(f"mechanical normalized moment {n}", math.exp(-gamma(q0, n) + n*gamma(q0)), moment(rho0, n))
    replica_entropy = derivative(lambda n: gamma(q0, n), 1) - gamma(q0)
    check("unnormalized replica entropy", replica_entropy, entropy(rho0))
    check("normalized replica entropy", -derivative(lambda n: math.log(moment(rho0, n)), 1), entropy(rho0))

    # A physical scalar potential changes the mechanical force but not rho(q).
    alpha = .37
    for q in [.1, q0, .4]:
        old, _ = gibbs(H(q))
        new, _ = gibbs(H(q) + alpha*q*np.eye(2))
        check(f"potential shift leaves conditional state at {q}", new, old)
        for n in [.7, 1., 1.4, 2.]:
            changed = -math.log(float(np.trace(expm(-n*(H(q)+alpha*q*np.eye(2)))).real))
            check(f"potential shift n-linear action {q},{n}", changed-gamma(q,n), n*alpha*q)
    shifted_force = derivative(lambda q: -math.log(gibbs(H(q)+alpha*q*np.eye(2))[1]), q0)
    check("potential shift physical force", shifted_force, alpha)

    # Eliminate q at each n with an independent field y coupled as y*q I.
    def gamma_y(q, n, y):
        return gamma(q,n)+n*y*q

    def saddle_y(n, y):
        return brentq(lambda q: grad(q,n)+n*y, -.2, .7, xtol=1e-14)

    def entropy_on_shell(y):
        # Envelope theorem: q_n motion drops from the first n derivative.
        q = saddle_y(1., y)
        return entropy(gibbs(H(q))[0])

    schur_gradient = (3*math.log(3)/8)/hessian
    check("on-shell entropy boundary derivative", derivative(entropy_on_shell,0.), schur_gradient)
    # d_y Gamma_n - d_y Gamma = 0 at fixed q; the entire response is Schur.
    check("Schur complement boundary correction", -slope/hessian, schur_gradient)
    return {"model": "H(q)=q^2 I+(m+q) sigma_z", "beta": 1., "hbar": 1.,
            "m": m, "q_star": q0, "rho_eigenvalues": np.linalg.eigvalsh(rho0).tolist(),
            "gamma_star": gamma(q0), "entropy": entropy(rho0), "action_hessian": hessian,
            "entropy_gradient": slope, "replica_saddle_velocity": velocity,
            "shifted_force": shifted_force, "boundary_entropy_derivative": schur_gradient,
            "replica_saddles": rows}


def noncommuting():
    H0 = np.array([[.3,.2,.1j],[.2,1.1,-.3],[-.1j,-.3,1.7]], complex)
    A = np.array([[.4,.3j,-.2],[-.3j,-.7,.1],[-.2,.1,.2]], complex)
    beta, q0, spring = .8, .13, 2.
    rho, _ = gibbs(H0+q0*A, beta)
    mean_A = float(np.trace(rho@A).real)
    # U'(q0)=-<A> fixes an independently stated scalar mechanical force.
    def H(q):
        return H0+q*A+(spring*(q-q0)**2/2-mean_A*(q-q0))*np.eye(3)
    def gamma(q, n=1.):
        return -math.log(gibbs(H(q), n*beta)[1])
    Hstar = H(q0)
    mean_H = float(np.trace(rho@Hstar).real)
    cov_HA = float(np.trace(rho@Hstar@A).real)-mean_H*mean_A
    entropy_slope = -beta**2*cov_HA
    p,U = np.linalg.eigh(rho)
    B = U.conj().T@(A-mean_A*np.eye(3))@U
    km = 0.
    for i in range(3):
        for j in range(3):
            weight = p[i] if abs(p[i]-p[j])<1e-13 else (p[i]-p[j])/(math.log(p[i])-math.log(p[j]))
            km += weight*abs(B[i,j])**2
    hessian = beta*spring-beta**2*km
    check("noncommuting mechanical saddle", derivative(gamma,q0),0)
    check("noncommuting entropy derivative",derivative(lambda q:entropy(gibbs(H(q),beta)[0]),q0),entropy_slope)
    check("noncommuting BKM action Hessian",(gamma(q0+1e-4)-2*gamma(q0)+gamma(q0-1e-4))/1e-8,hessian,3e-7)
    mixed = (gamma(q0+1e-4,1+1e-4)-gamma(q0-1e-4,1+1e-4)-gamma(q0+1e-4,1-1e-4)+gamma(q0-1e-4,1-1e-4))/(4e-8)
    check("noncommuting mixed derivative",mixed,entropy_slope,3e-7)
    for n in [1,2,3,4]:
        K=expm(-beta*Hstar)
        check(f"noncommuting cyclic trace {n}",cyclic_trace(K,n),float(np.trace(np.linalg.matrix_power(K,n)).real))
    return {"beta":beta,"q_star":q0,"commutator_norm":float(np.linalg.norm(Hstar@A-A@Hstar)),
            "entropy_gradient":entropy_slope,"action_hessian":hessian,"BKM_susceptibility":float(km)}


def charge_ring():
    # Identical Q=1 graph Hamiltonian specified independently by WP15D/F.
    omega,J = 1., .37
    H=omega*np.eye(6)
    for i in range(6):
        H[i,(i+1)%6]=H[(i+1)%6,i]=J
    embedding=np.zeros((64,6))
    for i in range(6):
        embedding[2**(5-i),i]=1
    check("charge-one embedding isometry",embedding.T@embedding,np.eye(6))
    check("charge ring analytical spectrum",np.linalg.eigvalsh(H),np.sort([omega+2*J*math.cos(2*math.pi*k/6) for k in range(6)]))
    thermals=[]
    for beta in [0.,.4,1.2]:
        rho,Z=gibbs(H,beta)
        for n in [1,2,3,4]:
            Zn=gibbs(H,n*beta)[1]
            check(f"ring normalized thermal replica {beta},{n}",Zn/Z**n,moment(rho,n))
            check(f"ring thermal glued trace {beta},{n}",cyclic_trace(expm(-beta*H),n),Zn)
        thermals.append({"beta":beta,"partition":Z,"entropy_joint":entropy(rho),
                         "entropy_geometry":entropy(partial_trace(embedding@rho@embedding.T,[0,2,4])),
                         "entropy_matter":entropy(partial_trace(embedding@rho@embedding.T,[1,3,5]))})
    def state(p):
        weights=np.array([p/3 if i%2==0 else (1-p)/3 for i in range(6)])
        return np.diag(weights)
    def reductions(p):
        R=embedding@state(p)@embedding.T
        return partial_trace(R,[0,2,4]),partial_trace(R,[1,3,5])
    paths=[]
    for p in [.2,.4,.5,.6,.8]:
        rho=state(p); rg,rm=reductions(p)
        check(f"ring path energy {p}",float(np.trace(rho@H)),omega)
        for n in [.7,1.,1.3,2.,3.]:
            check(f"ring full path moment {p},{n}",moment(rho,n),3**(1-n)*(p**n+(1-p)**n))
            check(f"ring geometry moment {p},{n}",moment(rg,n),(1-p)**n+3**(1-n)*p**n)
            check(f"ring matter moment {p},{n}",moment(rm,n),p**n+3**(1-n)*(1-p)**n)
        paths.append({"p":p,"entropy_joint":entropy(rho),"entropy_geometry":entropy(rg),"entropy_matter":entropy(rm),
                      "mutual_information":entropy(rg)+entropy(rm)-entropy(rho)})
    joint=derivative(lambda p:entropy(state(p)),.5)
    sg=derivative(lambda p:entropy(reductions(p)[0]),.5)
    sm=derivative(lambda p:entropy(reductions(p)[1]),.5)
    check("ring joint entropy stationarity",joint,0)
    check("ring nonzero geometry entropy derivative",sg,math.log(3))
    check("ring nonzero matter entropy derivative",sm,-math.log(3))
    check("ring marginal compensation",sg+sm,0)
    check("ring maximum state physical measure",state(.5),np.eye(6)/6)
    return {"omega":omega,"J":J,"geometry_sites":[0,2,4],"matter_sites":[1,3,5],
            "charge_sector_dimension":6,"ambient_dimension":64,"thermal_rows":thermals,"path_rows":paths,
            "derivatives_at_half":{"joint":joint,"geometry":sg,"matter":sm},
            "scope":"Common D/F finite Hilbert trace; no spectral area or gravitational normalization is assigned."}


def fock_trace_control():
    beta,v0=1.,1.
    rows=[]
    for mu in [.5,.9,1.]:
        for cap in [10,100,1000]:
            z=float(np.exp(-beta*(v0-mu)*np.arange(cap+1)).sum())
            if mu==v0:
                check(f"zero gap trace divergence cap={cap}",z,cap+1)
            rows.append({"mu":mu,"occupation_cap":cap,"Z_capped":z})
    check("strict positive gap geometric trace",rows[2]["Z_capped"],1/(1-math.exp(-.5)))
    return {"single_mode_volume":v0,"beta":beta,"rows":rows,
            "condition":"For unrestricted finite-mode bosonic Fock trace, every v_alpha-mu>0; equality diverges."}


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    outputs={"replica_mechanical.json":mechanical(),"replica_noncommuting.json":noncommuting(),
             "replica_charge_ring.json":charge_ring(),"replica_fock_trace.json":fock_trace_control()}
    for name,data in outputs.items():
        (OUT/name).write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    validation={"count":len(CHECKS),"all_passed":all(c["passed"] for c in CHECKS),"checks":CHECKS,
                "provenance":"Deterministic exact matrix traces and finite differences; no old package executed."}
    (OUT/"replica_validation.json").write_text(json.dumps(validation,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"count":len(CHECKS),"all_passed":validation["all_passed"],
                      "mechanical_entropy_gradient":outputs["replica_mechanical.json"]["entropy_gradient"]}))


if __name__=="__main__":
    main()
