"""Regression checks of identities against independent analytic controls."""
import importlib.util
import sys
from itertools import combinations
from math import pi, sqrt, acos, factorial
from pathlib import Path
import numpy as np
import pytest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from geometry import (curvature, content, dihedrals, intrinsic_codim2,
                      kuhn_cube, regular_closed, replica_join)


def module(relative):
    spec=importlib.util.spec_from_file_location(Path(relative).stem,ROOT/relative)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.mark.parametrize('d',[3,4])
def test_regular_simplex_independent_angle_and_volume(d):
    s=tuple(range(d+1)); lengths={e:1. for e in combinations(s,2)}
    assert content(s,lengths)==pytest.approx(sqrt(d+1)/(sqrt(2**d)*factorial(d)))
    assert list(dihedrals(s,lengths).values())==pytest.approx([acos(1/d)]*(d*(d+1)//2))
    if d==4:
        assert intrinsic_codim2(s,lengths)==pytest.approx(10*sqrt(3)/4*(pi-acos(.25))/(2*pi))


@pytest.mark.parametrize('d',[3,4])
def test_flat_cube_boundary_and_intrinsic_volume(d):
    ss,ll=kuhn_cube(d); z=curvature(ss,ll)
    # V_(d-2) of the unit d-cube = binomial(d,2), independent Steiner formula.
    assert z['alternating']==pytest.approx(d*(d-1)/2,abs=2e-12)
    assert z['identity_error']<2e-12
    assert z['interior_max_defect']<2e-12


@pytest.mark.parametrize('d',[3,4])
def test_closed_sphere_deficits(d):
    ss,ll=regular_closed(d);z=curvature(ss,ll)
    assert all(not r['boundary'] for r in z['hinge_data'])
    assert all(r['link_chi']==0 for r in z['hinge_data'])
    assert [r['defect'] for r in z['hinge_data']]==pytest.approx([2*pi-3*acos(1/d)]*z['hinges'])
    assert z['identity_error']<2e-12


def test_nonmanifold_requires_link_euler_correction():
    ss=[(0,1,2,3,4),(0,1,2,5,6)]
    ll={e:1. for s in ss for e in combinations(s,2)};z=curvature(ss,ll)
    assert z['identity_error']==pytest.approx(pi*sqrt(3)/4)
    assert z['euler_identity_error']<2e-12
    shared=next(r for r in z['hinge_data'] if r['hinge']==[0,1,2])
    assert shared['link_chi']==2


@pytest.mark.parametrize('scale',[.3,2.,7.])
def test_curved_four_dimensional_scaling(scale):
    ss,ll=regular_closed(4)
    assert curvature(ss,{e:scale*l for e,l in ll.items()})['regge']==pytest.approx(scale**2*curvature(ss,ll)['regge'])


def test_schlaefli_and_action_variation_converge():
    rows=module('C/curvature_valuation.py').run()['variation']
    for key in ('max_simplex_schlaefli_residual','absolute_error'):
        assert rows[-1][key]<5e-8
        assert rows[-1][key]<rows[0][key]/1000


@pytest.mark.parametrize('d',[3,4])
@pytest.mark.parametrize('n',[2,3,4])
def test_integer_replica_bulk_and_boundary(d,n):
    ss,ll,h=replica_join(d,1);z1=curvature(ss,ll)
    ssn,lln,hn=replica_join(d,n);zn=curvature(ssn,lln)
    measure=content(h,ll)
    assert zn['regge']-n*z1['regge']==pytest.approx(2*pi*(1-n)*measure,abs=2e-12)
    boundary=lambda z:sum(r['measure']*r['defect'] for r in z['hinge_data'] if r['boundary'])
    assert boundary(zn)==pytest.approx(n*boundary(z1),abs=2e-12)
    central=next(r for r in zn['hinge_data'] if r['hinge']==list(hn))
    assert central['defect']==pytest.approx(2*pi*(1-n))
    assert not central['boundary']


def test_microscopic_and_geometric_replica_derivatives():
    z=module('E/replica_bridge.py').run()
    assert z['3']['derivative_error']<2e-10
    assert z['4']['derivative_error']<2e-10
    assert z['microscopic_example']['error']<2e-10
    assert z['microscopic_example']['log_Z_second_derivative']==pytest.approx(z['microscopic_example']['modular_variance'],abs=5e-6)


def test_passivity_signalling_and_relative_entropy_counterexamples():
    z=module('A/foundational_checks.py').run()
    assert z['passivity']['one_copy_ergotropy']==pytest.approx(0)
    assert z['passivity']['two_copy_work_by_explicit_swap']==pytest.approx(.01)
    assert min(z['thermal_GNS_generator']['eigenvalues'])<0
    assert z['CNOT_signalling_counterexample']['control_to_target_mixed_background_score']==0
    assert z['CNOT_signalling_counterexample']['full_Heisenberg_commutator_norm']==pytest.approx(4)
    z=z['relative_entropy']
    assert max(r['identity_error'] for r in z['rows'])<1e-12
    assert all(r['relative_entropy']>0 for r in z['rows'])
    assert abs(z['rows'][-1]['2D_over_epsilon2']-z['BKM_hessian'])<3e-5


def test_two_null_directions_massive_packet_convergence():
    rows=module('B/multiple_modular.py').run()['rows']
    keys=('BH_residual','Bp_residual','translated_wedge_cross_residual','null_boost_covariance_residual')
    assert max(rows[2][key] for key in keys)<1e-8
    assert max(rows[1][key] for key in keys)<1e-4
    assert all(row['translation_commutator_norm']<1e-12 for row in rows)


def test_uniform_thinning_order_fraction_unbiased_exact_enumeration():
    # Diamond poset, with transitive edge (0,3); compare ALL k-subsets.
    C=np.zeros((4,4),dtype=bool)
    for i,j in [(0,1),(0,2),(0,3),(1,3),(2,3)]:C[i,j]=True
    for k in (2,3):
        rs=[C[np.ix_(ids,ids)].sum()/(k*(k-1)/2) for ids in combinations(range(4),k)]
        assert np.mean(rs)==pytest.approx(C.sum()/6)


def test_bounded_fanin_preserves_original_order():
    mod=module('B/coarse_order_continuation.py')
    rng=np.random.default_rng(199)
    A=np.triu(rng.random((20,20))<.35,1)
    par=[np.flatnonzero(A[:,j]).tolist() for j in range(20)]
    C=mod.cz.closure_from_edges(20,par)
    encoded,markers=mod.encode_binary_fanin(C)
    closure=mod.cz.closure_from_edges(len(encoded),encoded)
    assert max(map(len,encoded))<=2
    assert np.array_equal(C,closure[np.ix_(markers,markers)])


def test_clock_reduced_channel_and_truncation_audit():
    z=module('D/clock_audit.py').run()
    assert max(z['exact_reduced_channel_errors'].values())<2e-12
    assert z['uniform_vs_shifted_spin_gap_difference']==0
    assert z['truncated_oscillator']['2.0']['actual_mean_energy']<1.85
    assert all(0<=x<=1+1e-12 for x in z['corrected_E2_normalized_peak_overlaps'].values())


def test_wills_product_and_heat_boundary_control():
    z=module('C/valuation_hierarchy.py').run()
    assert z['wills_integral_product']==pytest.approx(z['wills_polynomial'])
    assert z['box_intrinsic_volumes']==pytest.approx([1,3.4,2.73])
    assert max(r['error'] for r in z['dirichlet_rectangle'])<1e-10
