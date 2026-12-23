"""Regression checks for mathematical identities, counterexamples and regulated limits."""
from pathlib import Path
import sys
import numpy as np
import pytest
from scipy.linalg import expm
from scipy.integrate import quad

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from common import *
from algebra_selection import run as algebra_run, qec_control, collective_basis
from records_recovery import run as records_run
from modular_selection import finite_tests,packet_test
from induced_gravity import proper_integral,cone_coefficient,sphere_heat
from gaussian_replica import potential,kernel_data,cyclic_logz,nu_logz,nu_entropy
from integrated_model import run as integrated_run,model,kubo_covariance
from graded_invariants import coefficients

@pytest.fixture(scope='module')
def algebra():return algebra_run()

@pytest.mark.parametrize('name,dimension,center',[
 ('random_unitary',1,1),('generic_cptp',1,1),('noiseless_M2',4,1),
 ('scrambled_local_dephasing',4,4),('collective_su2',5,2),
 ('global_degenerate_observable',14,3)])
def test_algebra_structure(algebra,name,dimension,center):
    a=algebra[name]
    assert a['dimension']==dimension and a['center_dimension']==center
    assert max(a['multiplication_leakage'],a['adjoint_leakage'],a['identity_leakage'])<1e-10

def test_nonfaithful_fixed_space_is_not_algebra(algebra):
    a=algebra['nonfaithful_counterexample']
    assert a['D_fixed_error']==0 and a['D_squared_fixed_error']==1
    assert a['center_dimension'] is None

def test_slow_mode_product_counterexample(algebra):
    assert algebra['slow_non_algebra']['explicit_product_leakage']==1

def test_metastability_window_and_perturbation(algebra):
    a=algebra['metastable']
    assert a['dimension']==4 and a['exact_dimension']==1
    assert a['slow_retention_t5']>.95 and a['fast_retention_t5']<.007
    p=a['perturbations']
    assert p[-1]['projector_distance']>p[1]['projector_distance']>0
    assert p[-1]['multiplication_leakage']>p[1]['multiplication_leakage']>1e-9

def test_scrambling_covariance(algebra):
    assert algebra['scrambled_local_dephasing']['covariance_error']<1e-12
    assert algebra['collective_su2']['global_conjugation_error']<1e-12

def test_error_correction_and_failure():
    a=qec_control()
    assert a['kl_residual']<1e-12 and a['normalized_choi_trace_distance']<1e-12
    assert a['recovery_tp_error']<1e-12
    assert a['uncorrected_phase_error_distance']==pytest.approx(1)

def test_operational_influence_orders(algebra):
    a=algebra['locality_chain_positive_control'];b=algebra['locality_complete_negative_control']
    assert a[1]['near']/a[0]['near']==pytest.approx(2,rel=1e-5)
    assert a[1]['far']/a[0]['far']==pytest.approx(4,rel=1e-5)
    assert b[0]['near']==pytest.approx(b[0]['far'])

@pytest.fixture(scope='module')
def records():return records_run()

def test_holevo_is_not_readout_information(records):
    row=next(x for x in records['records'] if x['overlap']==.6 and x['fragments']==1)
    assert row['helstrom_error']==pytest.approx(.1)
    assert row['helstrom_mutual_information']<row['holevo']<np.log(2)

def test_information_saturation_false_positive(records):
    a=records['werner_control']
    assert a['mutual_information']==a['system_entropy']
    assert a['discord']>.35

def test_pairwise_is_not_joint_independence(records):
    a=records['parity_control']
    assert max(abs(x) for x in a['pairwise_conditional_information'])<1e-12
    assert a['conditional_total_correlation']==pytest.approx(np.log(2))

@pytest.mark.parametrize('name',['classical','quantum_split_B'])
def test_exact_markov_petz_recovery(records,name):
    a=records['markov_recovery'][name]
    assert abs(a['cmi'])<1e-12 and a['petz_trace_distance']<1e-12

def test_perturbed_markov_is_not_exact(records):
    a=records['markov_recovery']['perturbed_classical']
    assert a['cmi']>0 and a['petz_trace_distance']>.01

def test_modular_invariance_is_two_sided_and_not_common_cyclic():
    rows=finite_tests()
    for a in rows:
        assert a['common_GNS_cyclic_rank']<a['ambient_GNS_dimension']
        if a['state']=='product':assert a['subspace_leakage']<1e-12
        else:assert a['subspace_leakage']>.2
    assert rows[4]['subspace_leakage']==pytest.approx(rows[7]['subspace_leakage'])

def test_domain_convergence_does_not_imply_global_covariance():
    a=packet_test(48,8,.6);b=packet_test(96,8,.6)
    assert b['packet_lie_relative']<1e-9<a['packet_lie_relative']
    assert b['packet_covariance_relative']<1e-9
    assert b['global_lie_relative']>a['global_lie_relative']>1
    assert b['minimum_translation_eigenvalue']>0

@pytest.mark.parametrize('reg',['sharp','smooth'])
def test_massless_regulator_normalization(reg):
    factor=1 if reg=='sharp' else 3*np.log(4/3)
    assert proper_integral(0,.2,reg)==pytest.approx(factor/.2**2,rel=1e-10)

def test_massive_integral_against_independent_quadrature():
    mass=.7;eps=.2
    integral=quad(lambda s:np.exp(-mass**2*s)/s**2,eps**2,np.inf)[0]
    assert proper_integral(mass,eps)==pytest.approx(integral,rel=1e-10)

@pytest.mark.parametrize('xi',[0.,1/6,.25])
def test_conical_entropy_action_and_contact(xi):
    j=proper_integral(.5,.1);step=1e-5
    # Action coefficient inferred from a smooth-background a2, independently of cone derivative.
    target=(1/6-xi)*j/(8*np.pi)
    derivative=-j*(cone_coefficient(1+step,xi)-cone_coefficient(1-step,xi))/(16*np.pi*step)
    assert derivative==pytest.approx(target,abs=1e-9)
    vn=j/(48*np.pi);contact=-xi*j/(8*np.pi)
    assert vn+contact==pytest.approx(target,abs=1e-12)
    if xi==1/6:assert vn>0 and abs(target)<1e-12

@pytest.mark.parametrize('radius,xi',[(.8,0.),(1.3,.1)])
def test_independent_curved_heat_spectrum(radius,xi):
    target=8*np.pi*(1/6-xi)
    def err(s):return abs((4*np.pi*s*sphere_heat(s,radius,xi)-4*np.pi*radius**2)/s-target)
    assert err(.001)<.12*err(.01)

@pytest.mark.parametrize('region',[[0],[0,1]])
@pytest.mark.parametrize('n',[1,2,3,4])
def test_gaussian_cyclic_gluing_against_state_spectrum(region,n):
    a,b,nu,_,_=kernel_data(potential(4,.5,.7),region)
    assert cyclic_logz(a,b,n)==pytest.approx(nu_logz(nu,n),abs=1e-11)
    if n==1:assert abs(cyclic_logz(a,b,n))<1e-11

def test_gaussian_replica_derivative():
    a,b,nu,_,_=kernel_data(potential(4,.8,.4),[0,1]);eps=1e-5
    d=-(nu_logz(nu,1+eps)-nu_logz(nu,1-eps))/(2*eps)
    assert d==pytest.approx(nu_entropy(nu),abs=1e-8)

def test_thermal_determinant_with_fixed_replica_spacing():
    omega=np.sqrt(np.linalg.eigvalsh(potential(4,.7,.8)))
    nt=32;beta=1.3;spacing=beta/nt
    effective=2*np.arcsinh(spacing*omega/2)/spacing
    for replica in (1,2,3):
        eig=4*np.sin(np.pi*np.arange(replica*nt)/(replica*nt))[:,None]**2+spacing**2*omega[None,:]**2
        determinant=-np.log(eig).sum()/2
        transfer=-np.log(2*np.sinh(replica*beta*effective/2)).sum()
        assert determinant==pytest.approx(transfer,abs=1e-10)

@pytest.fixture(scope='module')
def integrated():return integrated_run()

def test_common_model_coexistence(integrated):
    a=integrated
    assert a['preserved_algebra']['dimension']==5 and a['pointwise_fixed_dimension']==3
    assert a['logical_X_motion_norm']>1 and a['logical_pauli_error']<1e-12
    assert a['stationarity_residual']<1e-12 and min(a['state_eigenvalues'])>0
    assert a['central_record_disturbance']<1e-12
    assert a['common_GNS_cyclic_rank']==5<64

def test_accessible_vs_ambient_entropy(integrated):
    a=integrated;p=a['accessible_state_eigenvalues'][0]
    assert a['full_entropy']-a['accessible_entropy']==pytest.approx(p*np.log(4)+(1-p)*np.log(2))

def test_common_measure_replicas_and_response(integrated):
    assert max(x['error'] for x in integrated['replicas'])<1e-12
    assert integrated['source_hessian_error']<1e-6
    assert np.linalg.eigvalsh(integrated['collective_fluctuation_operator']).min()>0

def test_noncommuting_bkm_limit(integrated):
    rows=integrated['noncommuting_relative_entropy']
    errors=[abs(x['twice_D_over_eps2']-x['bkm_limit']) for x in rows]
    assert errors[-1]<errors[0]/10
    assert max(x['identity_residual'] for x in rows)<1e-12

def test_graded_tensor_convolution_and_sum():
    p=np.array([.57,.28,.15]);q=np.array([.7,.3])
    assert np.allclose(coefficients(np.kron(p,q)),np.convolve(coefficients(p),coefficients(q))[:5],atol=1e-13)
    assert np.allclose(coefficients(np.r_[p,q]),coefficients(p)+coefficients(q),atol=1e-13)
    for t in (.1,.4,.8):
        assert sum(np.kron(p,q)**(1-t))==pytest.approx(sum(p**(1-t))*sum(q**(1-t)))

def test_graded_coefficient_monotonicity_counterexample():
    p=np.array([.9,.1]);q=np.array([.5,.5])
    assert coefficients(p)[2]>coefficients(q)[2]
    assert coefficients(p)[1]<coefficients(q)[1]
    assert sum(p**.6)<sum(q**.6)

def test_mixedness_evaluation_under_unital_quantum_channel():
    rng=np.random.default_rng(2711);rho=np.diag([.61,.27,.12])
    ks=[haar(3,rng)/np.sqrt(3) for _ in range(3)];mixed=channel(ks,rho)
    eig=np.linalg.eigvalsh(mixed)
    for alpha in (.2,.6,.9):assert np.sum(eig**alpha)>=np.sum(np.diag(rho)**alpha)-1e-12
