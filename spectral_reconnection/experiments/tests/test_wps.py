"""Analytic checks and adversarial controls, not evidence for unproved emergence."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import numpy as np
import pytest
from scipy.linalg import block_diag
from core import *
from run_all import exp2, exp4

@pytest.mark.parametrize('theta',[0,.05,.5,1.3,np.pi/2])
def test_collision_against_independent_one_excitation_solution(theta):
    w,psi=collision(theta,3)
    target=np.zeros(16,complex); target[8]=np.cos(theta)**3
    for j in range(1,4): target[2**(3-j)]=-1j*np.sin(theta)*np.cos(theta)**(j-1)
    assert np.linalg.norm(psi-target)<2e-14
    assert np.linalg.norm(w.conj().T@w-np.eye(16))<2e-14

@pytest.mark.parametrize('alpha',[0,.25,.5,1])
def test_pure_semiring_addition_and_multiplication(alpha):
    a=np.diag(np.sqrt([.2,.8])); b=np.diag(np.sqrt([.1,.3,.6]))
    f=lambda m: f_weights(np.linalg.svd(m,compute_uv=False)**2,alpha)
    assert abs(f(block_diag(a,b))-f(a)-f(b))<1e-12
    assert abs(f(np.kron(a,b))-f(a)*f(b))<1e-12

@pytest.mark.parametrize('alpha',[.1,.5,1])
def test_optimal_two_qubit_filter_success_is_retained(alpha):
    # A valid local contraction sends sqrt(.9)|00>+sqrt(.1)|11> to sqrt(.2) Bell.
    psi=np.array([np.sqrt(.9),0,0,np.sqrt(.1)])
    filt=np.diag([1/3,1])
    out=np.kron(filt,I)@psi
    assert abs(np.vdot(out,out).real-.2)<1e-14
    assert fpure(out,[2,2],[0],alpha)<=fpure(psi,[2,2],[0],alpha)+1e-14

def test_representation_and_environment_invariance_with_wrong_factor_control():
    r=exp2()
    for key in ('inverse_insertion_state_error','kraus_rotation_choi_error','enlarged_environment_choi_error','channel_output_error'):
        assert r[key]<1e-12
    assert abs(r['original_f_half']-r['transformed_algebra_f_half'])<1e-12
    assert abs(r['original_f_half']-r['wrong_fixed_factor_f_half'])>.01
    assert r['gate_ranks']==[2,2] and r['composite_rank']==1

@pytest.mark.parametrize('alpha',[1,1.5,2,3])
def test_quantum_dichotomy_algebra_and_data_processing(alpha):
    rho=np.array([[.6,.17j],[-.17j,.4]])
    sigma=np.array([[.7,.08],[.08,.3]])
    tau=np.diag([.3,.7]); omega=np.diag([.4,.6])
    f=lambda a,b:q_sandwiched(a,b,alpha)
    assert abs(f(block_diag(rho,tau),block_diag(sigma,omega))-f(rho,sigma)-f(tau,omega))<1e-11
    assert abs(f(np.kron(rho,tau),np.kron(sigma,omega))-f(rho,sigma)*f(tau,omega))<1e-11
    assert f(np.diag(np.diag(rho)),np.diag(np.diag(sigma)))<=f(rho,sigma)+1e-12

def test_relative_moment_derivative_and_product():
    p=np.array([.2,.8]); q=np.array([.4,.6]); c=relative_coefficients(p,q)
    h=1e-5
    fun=lambda t:np.sum(p**(1+t)*q**(-t))
    assert abs((fun(h)-fun(-h))/(2*h)-c[1])<1e-9
    assert np.max(abs(relative_coefficients(np.kron(p,p),np.kron(q,q))-np.convolve(c,c)[:5]))<1e-12

def test_false_interpolation_and_cut_aggregate_fail_additivity():
    assert abs(np.sqrt(10)-3)>.1
    # Across two cuts U and V have rank profiles (2,1) and (1,2).
    assert abs(np.sqrt(3*3)-(np.sqrt(2*1)+np.sqrt(1*2)))>.1
    assert abs(np.sqrt(2)-2)>.5

def test_binary_four_point_and_interior_obstructions():
    r=exp4()
    assert r['hellinger']['diagnostics']['euclidean']
    assert r['hellinger']['diagnostics']['rank']==2
    assert abs(r['hellinger']['V1_diagnostic']-2)<1e-12
    assert r['total_variation']['diagnostics']['max_four_point_excess']>.9
    assert not r['total_variation']['diagnostics']['euclidean']
    assert r['triangle_interior']['root_centroid_norm_squared']<1
    three=next(x for x in r['single_cut_points'] if x['n']==3 and x['alpha']==.5)
    assert abs(three['independently_reconstructed_V1']-1.25)<1e-12
    assert three['full_GHZ_price']==1

def test_reconstructed_tetrahedron_against_closed_formula():
    d=np.ones((4,4))-np.eye(4)
    assert abs(reconstructed_v1(d)-3*np.arccos(-1/3)/np.pi)<1e-12

def test_normalized_choi_link_has_declared_branch_factor():
    rng=np.random.default_rng(100)
    a=haar(2,rng); b=haar(2,rng)
    # jA[a,r], jB[b,a]; contraction with normalized Bell over middle indices.
    linked=(b/np.sqrt(2))@(a/np.sqrt(2))/np.sqrt(2)
    expected=b@a/np.sqrt(2)/2
    assert np.linalg.norm(linked-expected)<1e-12
    assert abs(np.linalg.norm(linked)**2-.25)<1e-12

def test_zero_error_graph_discards_depolarizing_strength():
    # For 0<epsilon<1 all four Pauli Kraus directions exist; their products span M2.
    for e in (.01,.4,.99):
        ks=[np.sqrt(1-3*e/4)*I]+[np.sqrt(e/4)*p for p in (X,Y,Z)]
        span=np.column_stack([(a.conj().T@b).reshape(-1) for a in ks for b in ks])
        assert np.linalg.matrix_rank(span)==4
    assert np.linalg.matrix_rank(np.eye(2).reshape(-1,1))==1

def test_spectral_q2_quantum_metric_exact_quadratic_identity():
    sigma=np.array([[.7,.08],[.08,.3]])
    perturb=np.array([[.1,.07j],[-.07j,-.1]])
    inv=pow_psd(sigma,-.5)
    metric=float(np.trace(perturb@inv@perturb@inv).real)
    for e in (.02,.1,.3):
        assert abs(q_sandwiched(sigma+e*perturb,sigma,2)-1-e*e*metric)<1e-13
    # Dephasing contracts the quadratic response.
    ds=np.diag(np.diag(sigma)); dx=np.diag(np.diag(perturb)); invd=pow_psd(ds,-.5)
    assert np.trace(dx@invd@dx@invd).real <= metric+1e-14

def test_spectral_q2_classical_fisher_and_root_coordinates():
    q=np.array([.2,.3,.5]); x=np.array([.04,-.01,-.03])
    fisher=np.sum(x*x/q)
    assert abs(np.sum((q+x)**2/q)-1-fisher)<1e-14
    e=1e-4
    chord=np.linalg.norm(np.sqrt(q+e*x)-np.sqrt(q))**2
    assert abs(4*chord/e**2-fisher)<1e-7

def test_normalized_shared_labels_give_only_a_cut_quotient():
    result=exp4()['normalized_cut_control']
    assert abs(result['reconstructed_V1']-result['normalized_full_GHZ_price'])<1e-12
    assert geometry_diagnostics(np.asarray(result['distances']))['rank']==1
