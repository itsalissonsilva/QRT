"""Eight cyclic relative rotors and the half-filled BCC Wilson torus, all links live."""
from pathlib import Path
import sys
import json
import warnings
from itertools import product
import numpy as np
from scipy.linalg import eigh, expm
from scipy.sparse import csr_matrix, eye, kron, diags
from scipy.sparse.linalg import LinearOperator, lobpcg
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "native"))
from locked import bond_matrices, fock, BETA

C = np.array([[0.,1/np.sqrt(2)],[1/np.sqrt(2),.5]])
D = np.diag([0.,1.])
COMM = D@C-C@D
WORDS = np.array(list(product(range(2), repeat=8)))
OCC = np.array([i for i in range(256) if i.bit_count()==4])
IA, IB = OCC % 16, OCC // 16


def lift(op,e):
    return kron(eye(2**e),kron(csr_matrix(op),eye(2**(7-e))),format="csr")


def local(t,v):
    E,u=eigh(t*D-v*C)
    f=u[:,0]*np.sign(u[0,0])
    p=np.array([f[0]**2,f[1]**2/2,f[1]**2/2])
    K=np.diag(-np.log(p[:2]))
    coeff=np.log(p[0]/p[1])*v/t
    centered=lambda op: op@f-(f@op@f)*f
    sus=2*abs(u[:,1]@C@f)**2/(E[1]-E[0])
    return dict(t=t,lock=v,c=float(f@C@f),prob=p.tolist(),seam_S=float(-np.sum(xlogy(p,p))),
                schmidt_per_cosine=float(coeff),operator_error=float(np.linalg.norm(centered(K)-coeff*centered(C))),
                dc_dv=sus),f


def schmidt(psi):
    slab=np.zeros((256,16,16),complex)
    slab[:,IA,IB]=psi
    u,s,v=np.linalg.svd(slab,full_matrices=False)
    p=s*s
    log_mult=WORDS.sum(axis=1)*np.log(2.)
    modular=(u*(s*(log_mult[:,None]-np.log(np.maximum(p,1e-300))))[:,None,:])@v
    entropy=-np.sum(xlogy(p,p))+np.sum(log_mult*p.sum(axis=1))
    return entropy,modular[:,IA,IB]


def experiment(gamma,t,hs,many,ev,eu):
    h0=csr_matrix(sum(many))
    ref=eu[:,0]
    v=-np.array([np.vdot(ref,h@ref).real for h in many])
    assert np.ptp(v)<1e-10
    benchmark,f=local(t,v.mean())
    r0=np.prod(np.where(WORDS,f[1],f[0]),axis=1)
    seeds=[np.outer(r0,ref).ravel()]
    for e in [0]:
        orth=np.array([-f[1],f[0]])
        rotor=r0*np.where(WORDS[:,e],orth[1]/f[1],orth[0]/f[0])
        seeds.append(np.outer(rotor,ref).ravel())
    lifted=[lift(C,e) for e in range(8)]
    h=kron(eye(256),h0,format="csr")+gamma*kron(diags(t*WORDS.sum(axis=1)),eye(70),format="csr")
    for op,bond in zip(lifted,many):
        h+=gamma*kron(op,csr_matrix(bond),format="csr")
    # Bare electronic gap preconditioner, retaining every virtual many-body state.
    inv=(eu*(1/(ev-ev[0]+gamma*.5)))@eu.conj().T
    def pre(vectors):
        vc=vectors.reshape(256,70,-1).transpose(0,2,1)@inv.T
        return vc.transpose(0,2,1).reshape(vectors.shape)
    M=LinearOperator(h.shape,matvec=pre,matmat=pre,dtype=complex)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        en,vec=lobpcg(h,np.stack(seeds,axis=1),M=M,largest=False,tol=2e-11,maxiter=450)
    psi=vec[:,0].reshape(256,70)
    res=float(np.linalg.norm(h@psi.ravel()-en[0]*psi.ravel()))
    assert res<1e-8, res
    entropy,Kpsi=schmidt(psi)
    cosine=sum(lifted)@psi
    gains=np.array([np.sqrt(1+gamma**2/2+(2*gamma+gamma**2/2)*np.vdot(psi,c@psi).real) for c in lifted])
    coeff=benchmark["schmidt_per_cosine"]
    def measure(name,direction):
        ds=2*np.vdot(direction,Kpsi).real
        dc=2*np.vdot(direction,cosine).real
        cost=sum((gamma+gamma**2/4)/gain**2*2*np.vdot(direction,c@psi).real for c,gain in zip(lifted,gains))
        flat_gain_sq=1+gamma**2/2+(2*gamma+gamma**2/2)*benchmark["c"]
        predicted=-coeff*flat_gain_sq/(gamma+gamma**2/4)*cost
        return dict(source=name,complete_conditional_slope=-ds,regional_modular_slope=ds,
                    summed_dcos=dc,summed_dlog_rms=cost,flat_predicted_completion=predicted,
                    completion_minus_prediction=-ds-predicted,tangent_norm=np.linalg.norm(direction))
    seam=lift(COMM,0)@psi
    # Actual commutator of endpoint kinetic and carrier-assisted edge exchange.
    assisted=seam@many[0].T
    seam_all=sum(lift(COMM,e)@psi@many[e].T for e in range(8))
    mass=np.zeros((8,8),complex)
    mass[:4,:4]=BETA
    mf=fock(mass,OCC.tolist())
    carrier=sum(many)@mf-mf@sum(many)
    current=psi@carrier.T
    dressed=current+gamma*sum(c@psi@(op@mf-mf@op).T for c,op in zip(lifted,many))
    rows=[measure(s,d) for s,d in [("relative_rotor",seam),("native_assisted_edge",assisted),
            ("native_assisted_all",seam_all),("carrier_commutator",current),("assisted_plus_carrier",assisted+current),
            ("total_hamiltonian_mass_commutator",dressed),("assisted_plus_dressed",assisted+dressed)]]
    def moved(eps):
        # Independent Schmidt finite difference for a finite pure joint unitary.
        eig,basis=eigh(many[0])
        out=psi@basis.conj()
        for j,l in enumerate(eig):
            out[:,j]=lift(expm(eps*l*COMM),0)@out[:,j]
        return schmidt(out@basis.T)[0]
    finite=(moved(.0002)-moved(-.0002))/.0004
    np.testing.assert_allclose(finite,rows[1]["regional_modular_slope"],rtol=1e-6,atol=2e-8)
    ov=np.linalg.svd(psi,compute_uv=False)**2
    free_overlap=abs(np.vdot(seeds[0],psi.ravel()))**2
    return dict(gamma=gamma,t=t,reference=benchmark,dimension=h.shape[0],filled_particle_number=4,
                vacuum_energy=en[0],next_Ritz_energy=en[1],ground_residual=res,ideal_overlap=free_overlap,
                rotor_matter_entropy=-np.sum(xlogy(ov,ov)),full_site_conditional=-entropy,
                flat_rms_gain=gains.mean(),links=8,rows=rows,entropy_finite_difference=finite)


def main():
    hs=bond_matrices()
    many=[fock(h,OCC.tolist()) for h in hs]
    ev,eu=eigh(sum(many))
    result=[experiment(g,t,hs,many,ev,eu) for g,t in [(.25,.3),(.08,.3),(.025,.3),(.008,.3),(.08,.7)]]
    assert all(abs(row['rows'][3]['summed_dcos'])<1e-12 for row in result)
    assert all(row['reference']['operator_error']<1e-12 for row in result)
    Path(__file__).with_name("joint.json").write_text(json.dumps(result,indent=2)+"\n")
    for r in result:
        print(r["gamma"],r["t"],r["ideal_overlap"],r["rows"][1],r["rows"][3],flush=True)


if __name__=="__main__":
    with threadpool_limits(1):
        main()

