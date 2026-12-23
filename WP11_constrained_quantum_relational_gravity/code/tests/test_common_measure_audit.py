from pathlib import Path
import sys
import numpy as np
import pytest
from threadpoolctl import threadpool_limits

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import common_measure_audit as cm


def test_same_finite_operator_with_degeneracy_grouping():
    import covariant_regulator as cr
    with threadpool_limits(limits=1):
        for sector in ('conformal','TT'):
            for xi in (0.,1/3):
                small=cr.spectrum(sector,.02,2*np.pi/12,12,8,xi)
                eig,weights=cm.spatial_spectrum(sector,.02,2*np.pi/12,12,8,xi)
                grouped=np.repeat(eig,weights.astype(int))
                np.testing.assert_allclose(np.sort(grouped),np.sort(small),atol=2e-13)


def test_noncommuting_variation_includes_regulator_response():
    r=cm.variation_audit()['noncommuting']
    assert abs(r['full']-r['finite_difference'])<1e-8
    assert abs(r['naive']-r['finite_difference'])>.01
    assert abs(r['PT']-r['PT_finite_difference'])<1e-8


def test_mass_response_and_ultrastatic_reduction():
    d=cm.variation_audit()
    for r in d['flat_mass_variation']:
        assert r['ordinary_mass_derivative']>0
        assert r['full_mass_derivative']<0
        assert abs(r['full_mass_derivative']-r['independent_integration_by_parts'])<1e-10
    for r in d['ultrastatic_eigenvalue_integrals']:
        assert abs(r['integral']-r['closed_form'])<1e-12


def test_replica_contact_counterterm_and_shell():
    d=cm.replica_audit()
    for r in d['rows']:
        assert abs(r['replica_with_counterterm']-r['action_with_counterterm'])<1e-11
        if r['xi']==1/6:
            assert abs(r['ordinary_entropy']+r['contact'])<1e-14
            assert r['ordinary_entropy']>0
    assert abs(d['shell_integral']-d['shell_difference'])<1e-12


def test_loop_temporal_spatial_and_all_component_ward_identity():
    for r in cm.four_dimensional_audit()['rows']:
        assert abs(r['TT_temporal']-r['TT_expected'])<1e-12
        assert abs(r['TT_spatial']-r['TT_expected'])<1e-12
        assert r['maximum_EH_coefficient_error']<1e-12
        assert r['maximum_mixed_Ward_residual']<1e-12
        assert r['Hessian_rank']==(0 if r['xi']==1/6 else 6)


def ricci_one_coordinate(g,gp,gpp,n):
    """Independent Christoffel evaluation, no EH expansion as input."""
    gi=np.linalg.inv(g);gip=-gi@gp@gi
    gam=np.zeros((4,4,4));dg=np.zeros_like(gam)
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    vertex=n[c]*gp[d,b]+n[b]*gp[d,c]-n[d]*gp[b,c]
                    dv=n[c]*gpp[d,b]+n[b]*gpp[d,c]-n[d]*gpp[b,c]
                    gam[a,b,c]+=.5*gi[a,d]*vertex
                    dg[a,b,c]+=.5*(gip[a,d]*vertex+gi[a,d]*dv)
    ric=np.zeros((4,4))
    for b in range(4):
        for c in range(4):
            for a in range(4):
                ric[b,c]+=n[a]*dg[a,b,c]-n[c]*dg[a,b,a]
                for d in range(4):
                    ric[b,c]+=gam[a,a,d]*gam[d,b,c]-gam[a,c,d]*gam[d,b,a]
    return np.sum(gi*ric)


def test_nonminimal_second_vertex_from_christoffels():
    rng=np.random.default_rng(2026);n=rng.normal(size=4);n/=np.linalg.norm(n)
    for e in (np.diag([0.,1.,-1.,0.]),2*np.eye(4),rng.normal(size=(4,4))):
        e=(e+e.T)/2; amp=1e-4;values=[]
        for theta in np.arange(24)*2*np.pi/24:
            f=amp*np.cos(theta);fp=-amp*np.sin(theta);fpp=-f
            values.append(ricci_one_coordinate(np.eye(4)+f*e,fp*e,fpp*e,n))
        actual=np.mean(values)/amp**2
        expected=(2*np.linalg.norm(e@n)**2-np.trace(e@e)-np.trace(e)**2)/8
        assert abs(actual-expected)<2e-6


def test_spectral_vs_proper_time_massless_ratio():
    for r in cm.coefficient_table():
        if r['m2']==0 and r['xi']!=1/6:
            assert r['B_PT']/r['B_F']==pytest.approx(-.5)
