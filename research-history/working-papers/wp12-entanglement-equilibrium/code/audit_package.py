"""Cross-branch numerical/claim integrity checks on recorded WP12 outputs.

Individual source modules contain their model-specific assertions. This audit
adds shared-model agreement, independent analytic references, data integrity,
required artifacts and local-link validation. It does not rerun long simulations.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "research-history/audits"))
from historical_inputs import snapshot, archived_bytes
import json,re,sys,hashlib,ast,platform
import numpy as np
import scipy,sympy,mpmath,matplotlib

ROOT=Path(__file__).resolve().parents[1]
checks={}
def check(name,condition,detail=None):
    checks[name]={'passed':bool(condition),'detail':detail}
def read(name):return json.loads((ROOT/'data'/name).read_text(encoding='utf-8'))

def main():
    # These two audit artifacts are produced below; bootstrap links on a fresh run.
    for name in ('package_validation.json','file_manifest.json','baseline_implementation_inventory.json'):
        p=ROOT/'data'/name
        if not p.exists():p.write_text('{}\n',encoding='utf-8')
    required=['WP12A_kahler_geometry_and_strassen.md','WP12B_protected_collective_phase_space.md',
      'WP12C_quantum_relational_spin_networks.md','WP12D_spectral_reconstruction_of_spin_geometry.md',
      'WP12E_spectral_regge_curvature.md','WP12F_spectral_jacobson_entanglement_equilibrium.md',
      'WP12G_modular_geometry_and_holography.md','WP12H_canonical_gravity_and_collective_limits.md',
      'WP12I_induced_gravity_consistency.md','WP12_final_synthesis.md','WP12_REQUEST.md',
      'WP12_theorem_dependency_ledger.md','WP12_research_log.md',
      'WP12_negative_results_and_obstruction_certificates.md','WP12_literature_verification_ledger.md',
      'manuscript_spectral_regge_entanglement.md','README.md','requirements.txt']
    check('requested_and_supporting_reports',all((ROOT/x).is_file() for x in required),
          [x for x in required if not (ROOT/x).is_file()])
    parsed=[]
    for p in (ROOT/'data').glob('*.json'):
        obj=json.loads(p.read_text(encoding='utf-8'),parse_constant=lambda x:(_ for _ in ()).throw(ValueError(x)))
        parsed.append(p.name)
    check('strict_json_no_nan',True,len(parsed))
    for p in (ROOT/'code').glob('*.py'):ast.parse(p.read_text(encoding='utf-8'),filename=str(p))
    check('all_source_syntax',True)
    sv=read('spectral_validation.json')
    check('spectral_assertions',all(v['passed'] for v in sv['checks'].values()),len(sv['checks']))
    sp=read('spin_exact.json');mo=read('modular_finite_matter.json')
    for q in ('Q12','Q13'):
        check('same_quantum_model_'+q,np.allclose(sp[q]['real'],mo[q],atol=1e-13))
    check('same_positive_volume',np.allclose(sp['volume_eigenvalues'],mo['volume_eigenvalues'],atol=1e-13))
    check('volume_normalization',np.allclose(sp['volume_eigenvalues'],np.sqrt(np.sqrt(3)/18),atol=1e-13))
    check('protected_vs_physical_algebra',sp['protected_algebra_dimension']==14 and sp['physical_algebra_dimension']==4)
    check('nontrivial_exchange',sp['shape_dynamics']['Q12_range']>.4 and sp['shape_dynamics']['energy_drift']<1e-12)
    check('nonstationary_at_fixed_volume',abs(mo['entropy_derivative'])>.02 and max(abs(v['volume_change']) for v in mo['quench'])<1e-12)
    check('entropy_slope_independent_difference',abs(mo['entropy_derivative']-mo['finite_difference_derivative'])<1e-8)
    check('centre_entropy_convention',mo['extended_algebraic_identity_error']<1e-12)
    check('relative_entropy_identity',max(v['exact_identity_error'] for v in mo['quench'])<1e-12)
    cc=read('coherent_intertwiners.json')['benchmarks']
    check('coherent_berry_ranks',all(v['shape_berry_rank']==2 for v in cc))
    check('coherent_geometric_trend',cc[-1]['q12_error']<cc[0]['q12_error'])
    check('coherent_berry_trend',abs(cc[-1]['berry_over_j']-1)<abs(cc[0]['berry_over_j']-1))
    check('coherent_ansatz_error_retained',cc[-1]['tdvp_schrodinger_relative_residual']>1e-3)
    gl=read('coherent_glued_network.json')
    check('gluing_shape_rank',all(v['shape_berry_rank']==4 for v in gl))
    check('gluing_isometry',max(v['normalized_gluing_isometry_error'] for v in gl)<1e-12)
    check('gluing_flat_spectrum',all(np.allclose(v['schmidt_weights'],1/(2*v['j']+1)) for v in gl))
    check('area_matching_insufficient',sp['area_matching_negative_control']['unordered_edge_mismatch_norm']>2)
    rr=read('regge_balls.json');ss=read('regge_summary.json');lr=read('regge_linear_response.json')
    check('full_curvature_refinement',len(rr)==25 and max(v['n_tets'] for v in rr)==81920)
    check('regge_boundary_identity',max(abs(v['identity_error']) for v in rr)<2e-10)
    check('fixed_volume',max(abs(v['volume']-v['volume_target']) for v in rr)<1e-10)
    check('positive_tetrahedra',all(v['min_gram_eigenvalue']>0 and v['min_quality']>.2 for v in rr))
    check('zero_curvature_control',max(abs(v['qint']) for v in rr if v['k']==0)<1e-9)
    check('curvature_signs',all(v['qint']*v['k']>0 for v in rr if v['k']))
    pos=[v for v in rr if v['k']==.01]
    check('integrated_curvature_convergence_evidence',all(abs(b['curvature_relative_error'])<abs(a['curvature_relative_error']) for a,b in zip(pos,pos[1:])))
    check('weighted_bridge_accuracy',abs(pos[-1]['weighted_residual']/pos[-1]['delta_area'])<.001)
    check('unweighted_error_not_hidden',.07<abs(pos[-1]['relative_residual'])<.09)
    v=[r for r in lr if r['level']==4 and r['model']=='isotropic'][0]
    check('independent_smooth_area_response',abs(v['dA']/(-4*np.pi/5)-1)<.002)
    check('linear_weighted_accuracy',abs(v['weighted_residual']/v['dA'])<.002)
    check('symbolic_weighted_identity',read('bridge_identities.json')['weighted_identity_exact'])
    rc=read('regge_controls.json')
    check('independent_V1_directional_quadrature',max(abs(v['relative_error']) for v in rc['crofton_local_valuation'])<1e-4)
    check('topology_without_curvature',rc['flat_torus_four_point']['local_sectional_curvature']==0 and rc['flat_torus_four_point']['violation']==.25)
    chain=read('modular_chain_calibration.json')['rows']
    check('no_fit_chain_calibration',all(v['fitted_parameters']==0 for v in chain) and chain[-1]['low_mode_max_relative_error']<.00011)
    ind=read('modular_induced_calibration.json')
    check('common_measure_replica',max(abs(v['replica_with_counterterm']-v['action_with_counterterm']) for v in ind['replica']['rows'])<1e-10)
    check('hbar_action_entropy',max(v['action_entropy_residual'] for v in ind['hbar_restoration'])<1e-13)
    # Local links only; network citations are reviewed in source ledgers, not pinged.
    broken=[]
    for p in ROOT.rglob('*.md'):
        if p.name=='WP12_REQUEST.md':continue
        for target in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
            if '://' in target or target.startswith('#') or target.startswith('mailto:'):continue
            target=target.split('#')[0].strip('<>')
            if not target:continue
            if not (p.parent/target).exists():broken.append({'file':str(p.relative_to(ROOT)),'target':target})
    check('local_artifact_links',not broken,broken)
    check('figures_present',all((ROOT/'figures'/('regge_bridge_convergence.'+e)).is_file() for e in ('png','pdf')))
    prior = snapshot('experiment', 'WP-S2_', 'WP8_', 'WP9_', 'WP10_', 'WP11_', 'spectral_reconnection/')
    source_groups={
      'ledgers/spectral_baseline.md':['experiment1','spectral_reconnection','WP-S2_full_asymptotic_spectrum_and_spectral_equilibrium','WP8_spectral_relational_theory','WP9_spectral_relational_curvature'],
      'ledgers/spin_baseline.md':['experiment2','experiment3','WP11_constrained_quantum_relational_gravity'],
      'ledgers/modular_baseline.md':['experiment4','experiment5','experiment6','experiment7','WP10_emergent_geometry_and_gravity']}
    baseline=[]
    for ledger,dirs in source_groups.items():
        for directory in dirs:
            for p in sorted((prior/directory).rglob('*.py')):
                if 'archive' in p.parts or '__pycache__' in p.parts:continue
                # These two WP11 files were added after the WP12 inventory closed.
                if directory.startswith('WP11_') and p.name in ('plot_wp11.py', 'test_wp11.py'):continue
                baseline.append({'path':str(p.relative_to(prior)),
                    'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'review_ledger':ledger,
                    'review_status':'text reviewed; historical experiment not necessarily rerun'})
    (ROOT/'data'/'baseline_implementation_inventory.json').write_text(json.dumps(baseline,indent=2)+'\n')
    check('baseline_source_inventory',len(baseline)==126,len(baseline))
    hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in ROOT.rglob('*')
            if p.is_file() and p.suffix in ('.py','.md','.csv','.json') and '__pycache__' not in p.parts
            and p.name not in ('package_validation.json','file_manifest.json')}
    (ROOT/'data'/'file_manifest.json').write_text(json.dumps(hashes,indent=2)+'\n')
    result={'scope':'Recorded-output integration audit; source computations have separate assertions',
       'python':sys.version,'platform':platform.platform(),
       'versions':{k:v for k,v in [('numpy',np.__version__),('scipy',scipy.__version__),('sympy',sympy.__version__),('mpmath',mpmath.__version__),('matplotlib',matplotlib.__version__)]},
       'passed':all(v['passed'] for v in checks.values()),'check_count':len(checks),'checks':checks}
    (ROOT/'data'/'package_validation.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'passed':result['passed'],'check_count':len(checks),'failed':{k:v for k,v in checks.items() if not v['passed']}},indent=2))
    if not result['passed']:raise SystemExit(1)

if __name__=='__main__':main()
