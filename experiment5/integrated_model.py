"""Collective-noise hybrid algebra with nontrivial dynamics, records, replicas and fluctuations."""
import numpy as np
from scipy.linalg import expm,eigh
from common import *
from algebra_selection import collective_basis,collective_jumps

def model():
    jumps=collective_jumps();j2=sum(j@j for j in jumps)
    pc=(j2-.75*np.eye(8))/3;pq=np.eye(8)-pc
    swap12=(np.eye(8)+sum(kron(p,p,I2) for p in (X,Y,Z)))/2
    swap23=(np.eye(8)+sum(kron(I2,p,p) for p in (X,Y,Z)))/2
    zl=pq@swap12@pq;xl=(pq@swap23@pq+.5*zl)/np.sqrt(.75)
    h=.3*pc+.4*zl
    return h,pc,pq,xl,zl

def kubo_covariance(rho,obs):
    p,u=eigh(rho);means=[np.trace(rho@o).real for o in obs]
    oc=[u.conj().T@(o-m*np.eye(len(rho)))@u for o,m in zip(obs,means)]
    lm=np.empty((len(p),len(p)))
    for i in range(len(p)):
        for j in range(len(p)):
            lm[i,j]=p[i] if abs(p[i]-p[j])<1e-12 else (p[i]-p[j])/(np.log(p[i])-np.log(p[j]))
    return np.array([[np.sum(lm*a*b.T).real for b in oc] for a in oc])

def run():
    h,pc,pq,xl,zl=model();beta=1.2;z=np.trace(expm(-beta*h)).real;rho=expm(-beta*h)/z
    basis,lf=collective_basis();proj=projector(basis)
    expectation=lambda a:unvec(proj@vec(a),8)
    full=lindblad_heis(collective_jumps(),h)
    centerprob=float(np.trace(rho@pc).real);qp=1-centerprob
    qeval=np.linalg.eigvalsh(pq@rho@pq);qeval=qeval[qeval>1e-12]
    # Each logical eigenvalue occurs twice, due to gauge multiplicity two.
    accessible=np.array([centerprob,2*qeval[0],2*qeval[-1]])
    reps=[]
    logpartition=lambda b:float(np.log(np.trace(expm(-b*h)).real))
    for n in (1,2,3,4):
        state=float(np.log(np.trace(np.linalg.matrix_power(rho,n)).real))
        determinant=logpartition(n*beta)-n*logpartition(beta)
        reps.append(dict(n=n,state_logZ=state,transfer_logZ=determinant,error=abs(state-determinant)))
    obs=[pq,xl,zl];cov=kubo_covariance(rho,obs)
    def w(j):return float(np.log(np.trace(expm(-beta*h+sum(v*o for v,o in zip(j,obs)))).real))
    eps=1e-4;num=np.empty((3,3));zero=np.zeros(3)
    for i in range(3):
        for j in range(3):
            ei=np.eye(3)[i]*eps;ej=np.eye(3)[j]*eps
            num[i,j]=(w(ei+ej)-w(ei-ej)-w(-ei+ej)+w(-ei-ej))/(4*eps**2)
    # A noncommuting perturbation of the same selected quantum sector.
    direction=xl/8;bh=bkm_hessian(rho,direction);rel=[];ks=-logm_pos(rho)
    for e in (.02,.01,.005):
        r=rho+e*direction;d=relative_entropy(r,rho)
        ds=entropy(r)-entropy(rho);dk=np.trace((r-rho)@ks).real
        rel.append(dict(epsilon=e,relative_entropy=d,identity_residual=abs(d-dk+ds),
                        twice_D_over_eps2=2*d/e**2,bkm_limit=bh))
    # Admissible record instrument duplicates central label, while preserving the logical sector.
    instrument=lambda a:pc@a@pc+pq@a@pq
    disturbance=max(np.linalg.norm(instrument(a)-a) for a in basis)
    root=matrix_function(rho,np.sqrt)
    cyclicrank=np.linalg.matrix_rank(np.column_stack([vec(a@root) for a in basis]),tol=1e-10)
    rates=eigh(-superop(lf,8),eigvals_only=True)
    heat=[dict(noise_rate=g,s=s,heat_trace=float(np.exp(-s*g*rates).sum())) for g in (.5,1.,2.) for s in (.1,1.,5.)]
    return dict(beta=beta,H_eigenvalues=np.linalg.eigvalsh(h).tolist(),state_eigenvalues=np.linalg.eigvalsh(rho).tolist(),
      full_entropy=entropy(rho),accessible_entropy=float(-np.dot(accessible,np.log(accessible))),
      accessible_state_eigenvalues=accessible.tolist(),center_record_entropy=float(-centerprob*np.log(centerprob)-qp*np.log(qp)),
      preserved_algebra=algebra_audit(basis),pointwise_fixed_dimension=len(kernel_basis(superop(full,8),8)),
      logical_X_motion_norm=float(np.linalg.norm(full(xl))),
      stationarity_residual=float(np.linalg.norm(superop(full,8).conj().T@vec(rho))),
      conditional_expectation_state_error=float(np.linalg.norm(expectation(rho)-rho)),
      central_record_disturbance=float(disturbance),common_GNS_cyclic_rank=int(cyclicrank),ambient_GNS_dimension=64,
      replicas=reps,kubo_covariance=cov.tolist(),collective_fluctuation_operator=np.linalg.inv(cov).tolist(),
      source_hessian_error=float(np.linalg.norm(cov-num)),noncommuting_relative_entropy=rel,noise_heat=heat,
      logical_pauli_error=float(np.linalg.norm(xl@xl-pq)+np.linalg.norm(zl@zl-pq)+np.linalg.norm(xl@zl+zl@xl)),
      assumptions='Collective SU(2) noise, admissible central measurement/logical controls, beta and Hamiltonian supplied. No spatial metric, local net or gravitational action derived.')

if __name__=='__main__':save('integrated_model',run())
