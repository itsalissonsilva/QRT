"""Cross-report/data audit, required controls, links and preserved WP12 hashes."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "research-history/audits"))
from historical_inputs import snapshot, archived_bytes
import hashlib
import json
import math
import platform
import re
import numpy as np
import scipy
import sympy
import mpmath
import matplotlib

ROOT=Path(__file__).resolve().parents[1]
CHECKS={}


def check(name,condition,detail=None):
    CHECKS[name]={'passed':bool(condition),'detail':detail}


def read(name):
    return json.loads((ROOT/'data'/name).read_text(encoding='utf-8'))


def main():
    required=['WP13A_minimal_spectral_modular_foundations.md','WP13B_physical_spectral_realization.md',
      'WP13C_operational_modular_reconstruction.md','WP13D_emergent_relativistic_modular_geometry.md',
      'WP13E_modularly_weighted_spectral_curvature.md','WP13F_microscopic_entanglement_equilibrium.md',
      'WP13G_spectral_modular_einstein_equilibrium.md','WP13H_common_physical_model_and_tests.md',
      'WP13I_induced_gravity_and_consistency.md','WP13_final_synthesis.md','README.md',
      'WP13_theorem_dependency_ledger.md','WP13_literature_verification_ledger.md','WP13_research_log.md',
      'WP13_negative_controls.md','manuscript_operational_modular_reconstruction.md','WP13_REQUEST.md']
    for name in required:check('artifact_'+name,(ROOT/name).exists() and (ROOT/name).stat().st_size>300)
    for name in ('spectral','modular','equilibrium','root'):
        for suffix in ('sources','baseline'):
            p=ROOT/'ledgers'/f'{name}_{suffix}.md'
            check('ledger_'+p.stem,p.exists() and p.stat().st_size>100)
    spec=read('spectral_validation.json')
    check('spectral_assertions',spec['all_passed'] and spec['count']>=126,spec['count'])
    mod=read('modular_continuum.json')
    check('modular_assertions',mod['checks_passed']>=14,mod['checks_passed'])
    for field in ('covariance_defect','cocycle_defect','derived_translation_defect'):
        vals=[max(z[field] for z in r['relation_rows']) for r in mod['rows']]
        check('continuum_'+field,vals[-1]<vals[0]/100,vals)
    eq=read('equilibrium_code_ensemble.json')
    for key in ('isometry_error','decomposition_error','relative_entropy_equality_error'):
        check('qec_'+key,eq[key]<1e-10,eq[key])
    check('qec_modular_identity',eq['compressed_modular_error']<1e-8,eq['compressed_modular_error'])
    check('qec_nonstationarity_retained',eq['fixed_sector_entropy_derivative']>1.,eq['fixed_sector_entropy_derivative'])
    check('qec_fd_derivative',abs(eq['fixed_sector_entropy_derivative']-eq['entropy_derivative_fd'])<1e-4)
    gauss=read('equilibrium_gaussian_domains.json')['rows']
    check('gaussian_small_block_exception',gauss[0]['constrained_gradient_norm']<1e-10)
    check('gaussian_failure_retained',max(r['constrained_gradient_norm'] for r in gauss)>8.)
    weight=read('weight_reconstruction.json')
    check('no_covariance_clipping',weight['no_eigenvalue_clipping'])
    check('all_reconstruction_designs_full_rank',all(r['design_rank']==3 for r in weight['runs']))
    check('all_reference_covariances_faithful',all(r['min_faithfulness_gap']>0 for r in weight['runs']))
    check('all_equilibrium_failures_retained',all(r['equilibrium']['residual']>0 for r in weight['runs']))
    check('number_energy_constraints',all(abs(r['equilibrium']['dN'])<1e-8 and abs(r['equilibrium']['dE'])<1e-8 for r in weight['runs']))
    check('independent_geometric_counts',all(r['geometry']['cell_count_volume']==r['sites'] for r in weight['runs']))
    chain=[r for r in weight['runs'] if r['model']=='chain' and r['state']=='vacuum']
    check('chain_heldout_convergence',chain[-1]['heldout_response_relative_error']<.002)
    check('chain_full_matrix_failure_retained',chain[-1]['full_matrix_relative_error']>.04)
    dirac=[r for r in weight['runs'] if r['dimension']==3 and r['state']=='vacuum']
    check('3d_adjoint_failure_retained',all(r['adjoint_3d_relative_rms']>1 for r in dirac))
    small=next(r for r in weight['stability_controls'] if r.get('low_modes')==12)
    check('good_fit_nonidentifiable_geometry_control',small['heldout_error']<1e-8 and small['adjoint_defect']>.9 and small['design_rank']==2 and not small['identifiable'])
    check('graph_spectral_obstruction',not weight['graph_metric_negative_control']['euclidean_CAT0_pass'])
    curv=read('curvature_compatibility.json')
    check('curvature_control_count',len(curv['geometric_controls'])==14)
    check('fixed_radius_blind_mode',5.7<curv['fixed_radius_plane_wave_blind_wavenumber']<5.8)
    proc=read('operational_energy_calibration.json')
    check('energy_independent_of_modular_state',not proc['modular_data_used'] and not proc['state_data_used'])
    check('process_tomography_accuracy',proc['tomography_max_frobenius_error']<1e-12)
    check('all_requested_questions_answered',all(f'Q{i}.' in (ROOT/'WP13_final_synthesis.md').read_text(encoding='utf-8') for i in range(1,26)))
    for ext in ('png','pdf'):check('figure_'+ext,(ROOT/'figures'/f'spectral_modular_diagnostics.{ext}').stat().st_size>10000)
    missing=[]
    for path in ROOT.rglob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf-8')):
            if '://' in link or link.startswith('#') or link.startswith('mailto:'):continue
            link=link.split('#')[0]
            target=(path.parent/link).resolve()
            # This audit writes its own report after evaluating the checks.
            self_generated={ (ROOT/'data'/'package_validation.json').resolve(),
                             (ROOT/'data'/'file_manifest.json').resolve() }
            if link and not target.exists() and target not in self_generated:missing.append([str(path.relative_to(ROOT)),link])
    check('local_markdown_links',not missing,missing)
    nonfinite=[]
    def finite(obj,path):
        if isinstance(obj,float) and not math.isfinite(obj):nonfinite.append(path)
        elif isinstance(obj,dict):
            for k,v in obj.items():finite(v,path+'/'+str(k))
        elif isinstance(obj,list):
            for k,v in enumerate(obj):finite(v,path+'/'+str(k))
    for p in (ROOT/'data').glob('*.json'):
        if p.name not in ('package_validation.json','file_manifest.json'):finite(json.loads(p.read_text(encoding='utf-8')),p.name)
    check('finite_serialized_numbers',not nonfinite,nonfinite)
    old=next(snapshot('WP12_').glob('WP12_*'))
    old_manifest=json.loads((old/'data'/'file_manifest.json').read_text(encoding='utf-8'))
    changed=[name for name,digest in old_manifest.items() if not (old/name).exists() or hashlib.sha256((old/name).read_bytes()).hexdigest()!=digest]
    check('preserved_WP12_manifest',not changed,{'files':len(old_manifest),'changed':changed})
    result={'all_passed':all(v['passed'] for v in CHECKS.values()),'count':len(CHECKS),'checks':CHECKS,
            'versions':{'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,
                        'sympy':sympy.__version__,'mpmath':mpmath.__version__,'matplotlib':matplotlib.__version__}}
    (ROOT/'data'/'package_validation.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    manifest={str(p.relative_to(ROOT)).replace('\\','/'):hashlib.sha256(p.read_bytes()).hexdigest()
              for p in sorted(ROOT.rglob('*')) if p.is_file() and '__pycache__' not in p.parts
              and p.name not in ('file_manifest.json','package_validation.json')}
    (ROOT/'data'/'file_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    failed={k:v for k,v in CHECKS.items() if not v['passed']}
    print(json.dumps({'checks':len(CHECKS),'all_passed':result['all_passed'],'failed':failed}))
    if failed:raise SystemExit(1)


if __name__=='__main__':main()
