"""Small exact/finite controls for the WP15B/C abstract theorems.

No old package imports, lattice scaling simulation, or fitted area ensemble.
Run from any cwd; outputs only WP15/data/modular_* and equilibrium_* JSON.
"""
from pathlib import Path
import json
import itertools
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq

ROOT=Path(__file__).resolve().parents[1]
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Z=np.diag([1.,-1.]).astype(complex)


def fun(a,f):
    d,u=np.linalg.eigh(a)
    return (u*f(d))@u.conj().T


def density(logweight):
    w=fun(logweight,np.exp)
    return w/np.trace(w).real


def relent(r,s):
    return float(np.trace(r@(fun(r,np.log)-fun(s,np.log))).real)


def entropy(r):
    return float(-np.trace(r@fun(r,np.log)).real)


def bkm(r,a):
    d,u=np.linalg.eigh(r);v=u.conj().T@a@u
    coeff=np.empty((len(d),len(d)))
    for i in range(len(d)):
        for j in range(len(d)):
            coeff[i,j]=1/d[i] if abs(d[i]-d[j])<1e-12 else (np.log(d[i])-np.log(d[j]))/(d[i]-d[j])
    return float(np.sum(abs(v)**2*coeff))


def modular_controls():
    # Infinite l2 vector psi_j=sqrt(6)/pi/j: exact single-mode errors.
    modes=[4,8,16,32,64]
    escaping=[dict(n=n,endpoint_phase_sup_error=2*np.sqrt(6)/np.pi/n,
        operator_norm_phase_error=2.,generator_error=np.sqrt(6)/np.pi*n)
        for n in modes]
    # C_n -> 0: k_n=n, phase at t=pi alternates, so endpoint assumption matters.
    endpoint=[dict(n=n,C=float(1/(1+np.exp(n))),phase_at_pi=float((-1)**n)) for n in range(2,8)]
    # CCR: N=I, N_n=I+(n^4-1)|e_n><e_n|; D_n=N_n/(1+N_n)->I/2 strongly.
    ccr=[]
    for n in modes:
        occupation=1+(n**4-1)*6/(np.pi*np.pi*n*n)
        ccr.append(dict(n=n,occupation_form=occupation,
            weyl_expectation=float(np.exp(-(1+2*occupation)/4)),
            limiting_weyl_expectation=float(np.exp(-3/4)),
            bounded_transform_vector_error=float(abs(n**4/(1+n**4)-.5)*np.sqrt(6)/np.pi/n)))
    # Tracial M2 standard representation in normalized Hermitian Pauli basis.
    phase=np.diag([1,1j,1,1]);j_alt=phase@phase.T
    conjugation=dict(all_modular_operators_identity=True,
                     alternating_J_distance=float(np.linalg.norm(j_alt-np.eye(4),2)))
    # Two MASAs on C2 with same cyclic/separating Omega=|+>; U_theta fixes Omega.
    omega=np.ones(2)/np.sqrt(2)
    d_basis=np.column_stack([I.reshape(-1)/np.sqrt(2),Z.reshape(-1)/np.sqrt(2)])
    p_d=d_basis@d_basis.conj().T
    intersections=[]
    for theta in (.2,.1,.05,.025):
        u=expm(1j*theta*(X-I));z=u@Z@u.conj().T
        b=np.column_stack([I.reshape(-1)/np.sqrt(2),z.reshape(-1)/np.sqrt(2)])
        dim=4-np.linalg.matrix_rank(np.column_stack([d_basis,b]),tol=1e-10)
        intersections.append(dict(theta=theta,intersection_dimension=int(dim),
            limit_intersection_dimension=2,
            algebra_projection_distance=float(np.linalg.norm(b@b.conj().T-p_d,2)),
            J_distance=float(np.linalg.norm(u@u.T-I,2)),
            vacuum_error=float(np.linalg.norm(u@omega-omega))))
    assert escaping[-1]['endpoint_phase_sup_error']<escaping[0]['endpoint_phase_sup_error']/10
    assert escaping[-1]['generator_error']>10*escaping[0]['generator_error']
    assert ccr[-1]['weyl_expectation']<1e-100 and ccr[-1]['bounded_transform_vector_error']<.01
    assert conjugation['alternating_J_distance']>1.9
    assert all(r['intersection_dimension']==1 and r['vacuum_error']<1e-12 for r in intersections)
    assert intersections[-1]['algebra_projection_distance']<.06
    return dict(checks=6,escaping_modes=escaping,endpoint_failure=endpoint,
        ccr_regular_state_failure=ccr,modular_conjugation_failure=conjugation,
        intersection_discontinuity=intersections)


def equilibrium_controls():
    # Explicit non-Gibbs passive qutrit and a three-copy activation cycle.
    p=np.array([.5,.4,.1]);ener=np.arange(3.)
    lower=(0,0,2);higher=(1,1,1)
    gain=(np.prod(p[list(higher)])-np.prod(p[list(lower)]))*(sum(higher)-sum(lower))
    beta=.7;g=np.exp(-beta*ener);g/=g.sum()
    tuples=list(itertools.product(range(3),repeat=3))
    eg=np.array([sum(z) for z in tuples]);pg=np.array([np.prod(g[list(z)]) for z in tuples])
    gibbs_inversion=max([pg[j]-pg[i] for i in range(len(eg)) for j in range(len(eg)) if eg[i]<eg[j]])
    passivity=dict(energies=ener.tolist(),single_copy_probabilities=p.tolist(),
        single_copy_passive=bool(np.all(np.diff(p)<=0)),copies=3,
        lower_energy_configuration=lower,higher_energy_configuration=higher,
        extracted_work=float(gain),gibbs_max_higher_energy_probability_excess=float(gibbs_inversion),
        zero_hamiltonian_all_states_completely_passive=True)
    # Moving-reference diagonal valley and transverse BKM Hessian.
    sigma=lambda q:density(-(.7+q)*Z-.2*q*X)
    qstep=1e-4;s=sigma(0);sd=(sigma(qstep)-sigma(-qstep))/(2*qstep)
    tangent=.07*X+.03*Z
    measured=(relent(s+qstep*tangent,sigma(qstep))+relent(s-qstep*tangent,sigma(-qstep)))/(qstep*qstep)
    predicted=bkm(s,tangent-sd)
    valley=[dict(q=q,relative_entropy=relent(sigma(q),sigma(q)),entropy=entropy(sigma(q))) for q in (-.3,0.,.3)]
    # Noncommuting information projection with a fixed physical charge.
    c=.2;coupling=.4
    def project(q):
        l=q*Z+coupling*X
        lam=brentq(lambda lam:float(np.trace(density(l-lam*Z)@Z).real)-c,-10,10)
        sg=density(l-lam*Z);tau=density(l)
        z=float(np.trace(fun(l,np.exp)).real)
        return sg,tau,z,lam
    q=.3;sg,tau,z,lam=project(q)
    rho=.5*I+.1*Z+.05*X
    pythagorean=relent(rho,tau)-relent(rho,sg)-relent(sg,tau)
    # Information-prior normalization changes geometric force by d log Tr exp L.
    def objectives(q):
        sg,tau,z,_=project(q)
        l=q*Z+coupling*X
        unnormalized=float(np.trace(sg@(fun(sg,np.log)-l)).real)
        return np.array([relent(sg,tau),unnormalized,np.log(z)])
    forces=(objectives(q+qstep)-objectives(q-qstep))/(2*qstep)
    normalization=[]
    for q in (-.4,0.,.4):
        theta=expm(q*Z+coupling*X);phi=.7*q+q*q
        shifted=np.exp(phi)*theta
        normalization.append(dict(q=q,phi=phi,
            normalized_state_difference=float(np.linalg.norm(theta/np.trace(theta)-shifted/np.trace(shifted))),
            log_partition_shift=float(np.log(np.trace(shifted).real)-np.log(np.trace(theta).real)),
            force_shift=.7+2*q))
    # Same geometry labels: simultaneous state+embedding relabelling leaves reduction fixed.
    a=np.diag([.8,.2]);b=np.diag([.3,.7]);global_r=np.kron(a,b)
    h=np.zeros((4,4),complex);h[1,2]=h[2,1]=1
    u=expm(-.4j*h)
    partial=lambda r:np.einsum('abcb->ac',r.reshape(2,2,2,2))
    moved_access=partial(u.conj().T@global_r@u)
    relabel=partial(u.conj().T@(u@global_r@u.conj().T)@u)
    assert passivity['single_copy_passive'] and abs(gain-.039)<1e-12
    assert gibbs_inversion<0
    assert abs(measured-predicted)<2e-6
    assert max(abs(r['relative_entropy']) for r in valley)<1e-14
    assert abs(valley[0]['entropy']-valley[-1]['entropy'])>.1
    assert abs(pythagorean)<1e-12
    assert abs(forces[0]-forces[1]-forces[2])<1e-10
    assert all(r['normalized_state_difference']<1e-12 and abs(r['log_partition_shift']-r['phi'])<1e-12 for r in normalization)
    assert abs(entropy(moved_access)-entropy(a))>.05 and np.linalg.norm(relabel-a)<1e-12
    return dict(checks=9,passivity_activation=passivity,self_reference_valley=valley,
        transverse_hessian=dict(BKM=predicted,finite_difference=measured),
        information_projection=dict(pythagorean_error=pythagorean,charge=c,multiplier=lam,
            normalized_prior_force=float(forces[0]),unnormalized_measure_force=float(forces[1]),
            normalization_force=float(forces[2])),normalization_invisibility=normalization,
        comparison_map_control=dict(initial_entropy=entropy(a),fixed_global_state_moved_access_entropy=entropy(moved_access),
            common_relabelling_error=float(np.linalg.norm(relabel-a))))


def main():
    a=modular_controls();b=equilibrium_controls();out=ROOT/'data';out.mkdir(parents=True,exist_ok=True)
    for name,payload in [('modular_universal_controls.json',a),('equilibrium_information_controls.json',b)]:
        (out/name).write_text(json.dumps(payload,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print('15 abstract-theorem controls passed.')
    print('Three-copy work gain:',b['passivity_activation']['extracted_work'])
    print('Information/measure/normalization forces:',b['information_projection'])


if __name__=='__main__':main()
