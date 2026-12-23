"""Regression controls for independently derived identities and failed selectors."""
import sys
from pathlib import Path
import json
import itertools
import numpy as np
import pytest

BASE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(BASE))
from common6 import *
from information_flow import history_unitary,closure_controls
from preparation_recovery import recovery_model
from dirac_continuum import symbol,effective_h,energy,realspace_walk

def data(name):
    return json.loads((BASE/'results'/f'{name}.json').read_text())

@pytest.mark.parametrize('seed',[4,19,71])
def test_full_functional_norm_cross_identity(seed):
    rng=np.random.default_rng(seed)
    a=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    rho=a@a.conj().T;rho/=np.trace(rho)
    x=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    b=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2));y=kron(b,I2)
    e=lambda v:depolarize_factor(v,(2,2),1)
    cross=np.trace(rho@y.conj().T@(x-e(x)))
    identity=np.trace((rho-e(rho))@y.conj().T@x)
    eps=np.linalg.svd(rho-e(rho),compute_uv=False).sum()
    assert abs(cross-identity)<1e-12
    assert abs(cross)<=eps*np.linalg.norm(x,2)*np.linalg.norm(y,2)+1e-12

@pytest.mark.parametrize('row',data('quantitative_obstruction')['exact_expectations'])
def test_finite_cyclicity_failure_and_projection_formula(row):
    lam=row['lambda_']
    assert row['epsilon']==pytest.approx(1.5*lam,abs=2e-14)
    assert row['y_norm']==pytest.approx(lam,abs=2e-14)
    assert row['distance']==pytest.approx(np.sqrt(1-lam*lam),abs=2e-14)
    assert row['cross']<=row['cross_bound']+1e-13
    assert row['a']**2<=row['quadratic_bound']+1e-13
    assert row['cyclic_rank']==4<row['ambient_dimension']

def test_idempotence_alone_is_insufficient():
    rows=data('quantitative_obstruction')['approximate_maps']
    for r in rows:
        q=r['q']
        assert r['inner']==pytest.approx(1-q)
        assert r['projection_witness']==pytest.approx(q*(1-q))
        assert r['inner']<=r['state_error']+r['bimodule_witness']+1e-14
    assert rows[0]['projection_witness']==0
    assert rows[0]['fixing_witness']==1

def test_resource_scalings_have_explicit_uniform_hypotheses():
    for r in data('quantitative_obstruction')['conditional_resource_bounds']:
        assert r['operator_norm_lower']*r['epsilon']==pytest.approx(.9)
        assert r['postselection_probability_upper']/r['epsilon']**2==pytest.approx((1.1/.9)**2)

def window_basis(sites,u,n):
    return [u.conj().T@kron(*[ops[sites.index(j)] if j in sites else I2 for j in range(n)])@u/np.sqrt(2**n)
            for ops in itertools.product((I2,X,Y,Z),repeat=len(sites))]

def test_output_algebra_intersections_and_joins():
    n=4;u=history_unitary(.43,3)
    bi=window_basis([1,2],u,n);bj=window_basis([2,3],u,n)
    common=window_basis([2],u,n)
    # Commuting orthogonal projections onto these operator subspaces.
    pi=projector(bi);pj=projector(bj)
    assert np.linalg.norm(pi@pj-projector(common))<1e-12
    gens=[u.conj().T@local(p,j,n)@u for j in (1,2,3) for p in (X,Z)]
    joined=algebra_generated(gens)
    assert len(joined)==64
    assert algebra_audit(bi)['multiplication_leakage']<1e-12
    assert algebra_audit(joined)['multiplication_leakage']<1e-12

def test_old_output_embedding_is_history_consistent():
    u2=history_unitary(.43,2);u3=history_unitary(.43,3)
    old=kron(u2.conj().T@local(X,1,3)@u2,I2)
    new=u3.conj().T@local(X,1,4)@u3
    assert np.linalg.norm(old-new)<1e-12

def test_correlated_windows_fail_product_state_criterion():
    for r in data('information_flow')['windows']:
        assert r['product_state_norm_error']>.3
        assert r['mutual_information']>.1
        assert r['cyclic_rank']==r['algebra_dimension']<r['ambient_GNS_dimension']

@pytest.mark.parametrize('theta',[.13,.43,.81])
def test_transmission_amplitudes_from_excitation_conservation(theta):
    steps=3;u=history_unitary(theta,steps);psi=np.eye(16)[:,8]
    out=u@psi
    expected=np.zeros(16,complex);expected[8]=np.cos(theta)**3
    for j in range(1,4):expected[2**(3-j)]=-1j*np.sin(theta)*np.cos(theta)**(j-1)
    assert np.linalg.norm(out-expected)<1e-12
    nsum=sum(local((I2-Z)/2,j,4) for j in range(4))
    assert np.linalg.norm(u@nsum-nsum@u)<1e-12

def test_reduced_collision_semigroup_convergence():
    rows=data('information_flow')['continuous_collision_limit']
    for r in rows:
        assert r['population_retention']==pytest.approx(np.cos(np.sqrt(.7*r['dt']))**(2*r['collisions']))
    ratios=[rows[i]['error']/rows[i+1]['error'] for i in range(3)]
    assert all(1.98<x<2.03 for x in ratios)

def test_generic_history_closure_negative_control():
    controls=closure_controls()
    assert [r['dimension'] for r in controls['shift']]==[4,16,64]
    assert [r['dimension'] for r in controls['generic']]==[4,64,64]
    assert [r['dimension'] for r in controls['onsite']]==[4,4,4]
    assert controls['conjugation_projector_error']<1e-12

@pytest.fixture(scope='module')
def recovery():
    return recovery_model()

def choi(fn,d):
    j=np.zeros((d*d,d*d),complex)
    for i in range(d):
        for k in range(d):
            e=np.zeros((d,d),complex);e[i,k]=1
            j+=kron(e,fn(e))
    return j

def test_averaged_recovery_is_cptp(recovery):
    _,_,_,r,tail=recovery
    j=choi(r,2)
    assert np.linalg.norm(j-j.conj().T)<1e-12
    assert np.linalg.eigvalsh(j).min()>-1e-12
    assert np.linalg.norm(partial_trace(j,[2,2],[0])-I2)<1e-12
    assert tail<2.5e-11

def test_reference_recovery_does_not_imply_projection(recovery):
    ks,sigma,_,r,_=recovery
    f=lambda a:r(channel(ks,a))
    s=superop(f,2)
    assert np.linalg.norm(f(sigma)-sigma)<1e-12
    assert np.linalg.norm(s@s-s,2)>.24
    assert np.linalg.matrix_rank(s)==4

@pytest.mark.parametrize('eps',[.04,.08,.16])
def test_rotated_recovery_fidelity_inequality(recovery,eps):
    ks,sigma,_,r,tail=recovery
    rho=sigma+eps*Z/2;nr=channel(ks,rho);rec=r(nr)
    loss=relative_entropy(rho,sigma)-relative_entropy(nr,channel(ks,sigma))
    bound=-2*np.log(root_fidelity(rho,rec))
    assert loss>bound+1e-5
    assert trace_distance(rho,rec)<np.sqrt(max(0,1-np.exp(-loss)))+1e-10

@pytest.mark.parametrize('k',[0,3,6])
def test_postselection_and_completed_instrument_do_not_signal(k):
    d=7;lam=.6**np.arange(d);lam/=lam.sum()
    om=np.zeros(d*d);om[np.arange(d)*(d+1)]=np.sqrt(lam)
    rho=np.outer(om,om)
    success=np.zeros((d,d));success[0,k]=1
    failure=np.eye(d);failure[k,k]=0
    state=kron(success,np.eye(d))@om
    target=np.zeros(d*d);target[k]=1
    assert np.linalg.norm(state-np.sqrt(lam[k])*target)<1e-13
    completed=sum(kron(a,np.eye(d))@rho@kron(a.T,np.eye(d)) for a in (success,failure))
    assert np.linalg.norm(partial_trace(completed,[d,d],[1])-np.diag(lam))<1e-13
    # Conditional remote state changes, while the averaged remote state does not.
    remote=partial_trace(np.outer(state,state)/lam[k],[d,d],[1])
    assert np.linalg.norm(remote-np.diag(lam))>.5

@pytest.mark.parametrize('k,a',[(-2.,.2),(0.,.1),(.35,.05),(1.4,.025)])
def test_walk_unitarity_and_effective_generator_branch(k,a):
    u=symbol(k,a);h=effective_h(k,a)
    assert np.linalg.norm(u.conj().T@u-I2)<1e-13
    assert np.linalg.norm(expm(-1j*a*h)-u)<1e-13
    assert abs(np.cos(a*energy(k,a))-np.cos(.7*a)*np.cos(k*a))<1e-13

def test_fourier_symbol_matches_realspace_convention():
    cells=17;a=.1;k=2*np.pi*3/(cells*a);u=realspace_walk(cells,a)
    spin=np.array([1,1j])/np.sqrt(2)
    phase=np.exp(1j*k*a*np.arange(cells))/np.sqrt(cells)
    assert np.linalg.norm(u@kron(phase,spin).reshape(-1)-kron(phase,symbol(k,a)@spin).reshape(-1))<1e-12

def test_causal_support_for_every_input_component():
    cells=23;steps=5;u=np.linalg.matrix_power(realspace_walk(cells,.1),steps)
    # Block-operator test, stronger than propagation of one chosen state.
    for i in range(cells):
        for j in range(cells):
            distance=min((i-j)%cells,(j-i)%cells)
            if distance>steps:assert np.linalg.norm(u[2*i:2*i+2,2*j:2*j+2])==0

def test_band_bound_and_independent_convergence_orders():
    rows=data('dirac_continuum')['continuum']
    for r in rows:assert r['evolution_error']<=r['analytic_evolution_bound']
    for key in ('evolution_error','generator_error','vacuum_projector_error','heldout_spinor_covariance_error'):
        ratios=[rows[i][key]/rows[i+1][key] for i in range(3)]
        assert all(1.9<x<2.2 for x in ratios)
    for key in ('mass_shell_error','heldout_boost_dispersion_error'):
        assert all(3.8<rows[i][key]/rows[i+1][key]<4.2 for i in range(3))

def test_mass_shell_expansion_coefficient():
    k=1.3;m=.7;a=.01
    observed=(energy(k,a,m)**2-m*m-k*k)/a**2
    assert observed==pytest.approx(-m*m*k*k/3,rel=1e-4)

@pytest.mark.parametrize('eta,k',[(.2,-1.7),(.6,.35),(-.4,1.4)])
def test_continuum_spinor_boost_identity(eta,k):
    m=.7;e=np.sqrt(k*k+m*m);s=expm(-eta*Z/2)
    ep=e*np.cosh(eta)-k*np.sinh(eta);kp=k*np.cosh(eta)-e*np.sinh(eta)
    d=X@(e*I2-m*X-k*Z);dp=X@(ep*I2-m*X-kp*Z)
    assert np.linalg.norm(s@d@np.linalg.inv(s)-dp)<1e-12

def test_vacuum_covariance_is_positive_projection():
    for k in (-2.,0.,1.3):
        h=effective_h(k,.05);p=(I2-h/energy(k,.05))/2
        assert np.linalg.norm(p@p-p)<1e-13
        assert np.linalg.eigvalsh(p).min()>-1e-13
        assert np.linalg.norm(p@h-h@p)<1e-13

def test_unequal_speed_fails_common_metric_in_continuum():
    rows=data('dirac_continuum')['unequal_velocity_negative_control']
    k=1.1;e=np.sqrt(.7**2+4*k*k);eta=.4
    ep=e*np.cosh(eta)-k*np.sinh(eta);kp=k*np.cosh(eta)-e*np.sinh(eta)
    limit=abs(ep*ep-4*kp*kp-.7**2)
    assert limit>3.4
    errors=[abs(r['wrong_common_metric_residual']-limit) for r in rows]
    assert errors[2]<errors[1]<errors[0]

def test_port_reconstruction_requires_interfaces_and_is_covariant():
    r=data('dirac_continuum')['port_reconstruction']
    assert set(r['degree_per_port'])=={2}
    assert set(r['generic_degree'])=={r['cells']}
    assert r['conjugation_error']<1e-12

@pytest.mark.parametrize('theta',[.25,.55])
def test_hybrid_quantum_channel_transmits_entanglement(theta):
    u=history_unitary(theta,2);vac=np.diag([1.,0.])
    reduced=lambda r:partial_trace(u@kron(r,vac,vac)@u.conj().T,[2,2,2],[0])
    j=choi(reduced,2)/2
    pt=j.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
    assert np.linalg.eigvalsh(pt).min()==pytest.approx(-np.cos(theta)**4/2,abs=1e-13)

def test_conditional_decoder_recovers_entangled_input():
    # Reference R is not touched; decoder on S,Q1,Q2 recovers the R-S Bell pair.
    bell=np.array([1,0,0,1])/np.sqrt(2);r=np.outer(bell,bell)
    vac=np.diag([1.,0.]);rho=kron(r,vac,vac)
    for theta in (.25,.55):
        u=kron(I2,history_unitary(theta,2))
        encoded=u@rho@u.conj().T
        decoded=u.conj().T@encoded@u
        assert trace_distance(decoded,rho)<1e-12

def test_hybrid_branch_formula_and_record_information():
    d=data('hybrid_process')
    for r in d['branches']:
        assert r['memory_coherence']==pytest.approx(np.cos(r['theta'])**2)
        assert r['memory_excitation']==pytest.approx(np.cos(r['theta'])**4/2)
    assert d['each_record_information']==pytest.approx(np.log(2))
    assert d['classical_record_error']==0
