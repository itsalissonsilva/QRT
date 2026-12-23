"""Audit WP16 deliverables, declared scientific checks and preservation hashes.

--allow-incomplete waives only unfinished authoring deliverables; it never waives
failed scientific cases, invalid JSON, broken existing links or changed baselines.
The audit writes only data/package_audit.json and data/package_file_manifest.json.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "research-history/audits"))
from historical_inputs import snapshot, archived_bytes
import argparse
import ast
from collections import Counter
from datetime import datetime,timezone
import hashlib
import json
import re
import sys
from urllib.parse import unquote

ROOT=Path(__file__).resolve().parents[1]
EXPECTED_REQUEST_SHA='1d5f0ae4a3458a9a5c5caee0a86804862b52ba4a899c365d65db29e1e1e627c2'
REPORTS=['WP16A_physical_geometric_entropy.md','WP16B_genuine_spectral_area.md',
 'WP16C_asymptotic_resource_state_counting.md','WP16D_boundary_statistical_area_laws.md',
 'WP16E_general_relational_statistical_equilibrium.md','WP16F_spectral_area_modular_charges.md',
 'WP16G_local_and_asymptotic_equilibrium.md','WP16H_common_measure_and_gravitational_normalization.md',
 'WP16I_substrate_independent_realizations.md','WP16J_spectral_modular_gravitational_integration.md']
LEDGERS=['entropy_definitions','spectral_area_reconstruction','state_counting_measures',
 'equilibrium_theorems','theorem_dependencies','negative_controls','primary_source_verification',
 'common_model_compatibility','spectral_sources','spectral_baseline']
REQUIRED=REPORTS+['WP16_REQUEST.md','WP16_final_synthesis.md','focused_manuscript.md',
 'mathematical_proofs.md','WP_M_interface_report.md','research_log.md','README.md','requirements.txt']+[
 'ledgers/'+name+'.md' for name in LEDGERS]+[
 'code/entropy_fiber_obstruction.py','code/spectral_area_resources.py','code/boundary_counting.py',
 'code/general_sector_equilibrium.py','code/make_figures.py','code/run_all.py','code/audit_package.py',
 'data/prior_package_manifest.json','data/request_provenance.json',
 'figures/wp16_results.png','figures/wp16_results.pdf']
CHECK_FILES=['entropy_controls.json','spectral_validation.json','counting_validation.json','equilibrium_validation.json']
SELF_EXCLUDED={'data/package_audit.json','data/package_file_manifest.json','data/run_manifest.json'}


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def reject_constant(value):raise ValueError('Non-finite JSON constant '+value)
def read(path):return json.loads(path.read_text(encoding='utf-8-sig'),parse_constant=reject_constant)
def write(path,value):path.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n',encoding='utf-8')


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--allow-incomplete',action='store_true')
    args=parser.parse_args();errors=[];pending=[];warnings=[]
    for name in REQUIRED:
        path=ROOT/name
        if not path.is_file():pending.append('Missing required file: '+name)
        elif path.stat().st_size==0:errors.append('Empty required file: '+name)
    parsed={};json_count=0
    for path in sorted((ROOT/'data').glob('*.json')):
        if path.name in ('package_audit.json','package_file_manifest.json'):continue
        try:parsed[path.name]=read(path);json_count+=1
        except Exception as exc:errors.append(f'Invalid JSON {path.name}: {exc}')
    source_rows=[]
    for path in sorted((ROOT/'code').glob('*.py')):
        try:
            tree=ast.parse(path.read_text(encoding='utf-8-sig'),filename=str(path))
            compile(tree,str(path),'exec',dont_inherit=True,optimize=0)
            source_rows.append({'path':path.relative_to(ROOT).as_posix(),'compiled':True,
                                'python_assert_source_sites':sum(isinstance(n,ast.Assert) for n in ast.walk(tree))})
        except Exception as exc:errors.append(f'Python syntax/compile failure {path.name}: {exc}')
    named=[]
    for name in CHECK_FILES:
        if name not in parsed:pending.append('Missing scientific validation: data/'+name);continue
        value=parsed[name];checks=value.get('checks')
        if isinstance(checks,dict):rows=[{'name':k,'passed':v} for k,v in checks.items()]
        elif isinstance(checks,list):rows=checks
        else:errors.append('Invalid checks schema: '+name);continue
        if not rows:errors.append('Empty checks: '+name)
        bad=[r.get('name','unnamed') for r in rows if r.get('passed') is not True]
        if bad:errors.append(f'Failed named cases {name}: {bad}')
        if value.get('passed',True) is not True:errors.append('Overall scientific failure: '+name)
        for key in ('check_count','assertion_count','named_check_count'):
            if key in value and value[key]!=len(rows):errors.append(f'Incorrect declared {key}: {name}')
        names=Counter(r.get('name','unnamed') for r in rows)
        named.append({'file':'data/'+name,'case_executions':len(rows),'distinct_case_names':len(names),
                      'repeated_names':{k:v for k,v in names.items() if v>1},'all_passed':not bad})
    # Verify every captured old file and detect added/deleted files as well.
    preservation={'verified':False}
    snap=parsed.get('prior_package_manifest.json')
    if snap:
        baseline={row['path']:row for row in snap['files']};current=set();changed=[]
        prior = snapshot(*snap["packages"])
        for package in snap['packages']:
            folder=prior/package
            if not folder.is_dir():errors.append('Missing old package: '+package);continue
            for path in folder.rglob('*'):
                if path.is_file():current.add(path.relative_to(prior).as_posix())
        for name,row in baseline.items():
            path=prior/name
            if not path.is_file() or sha(path)!=row['sha256']:changed.append(name)
        added=sorted(current-set(baseline));deleted=sorted(set(baseline)-current)
        if changed or added or deleted:errors.append('Prior-package preservation failed')
        preservation={'verified':not(changed or added or deleted),'snapshot_utc':snap['snapshot_utc'],
                      'baseline_scope':snap['scope'],'file_count':len(baseline),'changed':changed,
                      'added':added,'deleted':deleted}
    else:errors.append('Prior-package baseline missing or invalid')
    request={'expected_sha256':EXPECTED_REQUEST_SHA}
    request_path=ROOT/'WP16_REQUEST.md'
    if request_path.exists():
        request['copied_sha256']=sha(request_path);request['copy_matches_original_digest']=sha(request_path)==EXPECTED_REQUEST_SHA
        if not request['copy_matches_original_digest']:errors.append('Request copy does not match original attachment digest')
    provenance=parsed.get('request_provenance.json')
    if provenance:
        if provenance.get('original_sha256')!=EXPECTED_REQUEST_SHA or provenance.get('byte_identical') is not True:
            errors.append('Invalid recorded request provenance')
        original=Path(provenance['original_attachment']);request['original_available']=original.is_file()
        if original.is_file():
            request['original_sha256']=sha(original)
            if sha(original)!=EXPECTED_REQUEST_SHA:errors.append('Original attachment changed')
        else:warnings.append('Original attachment unavailable in this location; copied request still checked against recorded original digest')
    # Headings/labels are checked in their intended documents only.
    qpath=ROOT/'WP16_final_synthesis.md';questions=[]
    if qpath.exists():
        questions=[int(x) for x in re.findall(r'^###\s+Q(\d+)\b',qpath.read_text(encoding='utf-8-sig'),re.M)]
        if sorted(questions)!=list(range(1,31)):pending.append('Synthesis must contain exactly Q1–Q30 headings')
    ncpath=ROOT/'ledgers/negative_controls.md';controls=[]
    if ncpath.exists():
        controls=[int(x) for x in re.findall(r'^\|\s*(?:\*\*)?NC(\d{2})(?:\*\*)?\s*\|',ncpath.read_text(encoding='utf-8-sig'),re.M)]
        if sorted(controls)!=list(range(1,29)):pending.append('Negative-control table must contain exactly NC01–NC28')
    # Ignore fenced examples and escaped LaTex \[...\]/\(...\); inspect actual Markdown destinations.
    links=[]
    for path in sorted(ROOT.rglob('*.md')):
        content=re.sub(r'```.*?```','',path.read_text(encoding='utf-8-sig'),flags=re.S)
        content=re.sub(r'\\\[.*?\\\]','',content,flags=re.S)
        content=re.sub(r'\\\(.*?\\\)','',content,flags=re.S)
        content=re.sub(r'`[^`\n]*`','',content)
        for match in re.finditer(r'(?<!\\)!?\[[^\]\n]+\]\(([^\n]+?)\)',content):
            target=match.group(1).strip()
            if target.startswith('<') and '>' in target:target=target[1:target.index('>')]
            else:target=re.split(r'\s+[\"\']',target,maxsplit=1)[0]
            if re.match(r'^[A-Za-z][A-Za-z0-9+.-]*:',target) or target.startswith('#'):continue
            target=unquote(target.split('#',1)[0].split('?',1)[0])
            if not target:continue
            resolved=(path.parent/target).resolve()
            # Both outputs are written before this audit completes; this avoids
            # a false first-run missing-link failure for its own deliverables.
            audit_outputs={(ROOT/'data/package_audit.json').resolve(),
                           (ROOT/'data/package_file_manifest.json').resolve()}
            exists=resolved.exists() or resolved in audit_outputs
            links.append({'source':path.relative_to(ROOT).as_posix(),'target':target,'exists':exists})
            if not exists:
                message=f'Broken local link: {path.relative_to(ROOT)} -> {target}'
                if any(resolved==(ROOT/n).resolve() for n in REQUIRED):pending.append(message)
                else:errors.append(message)
    run=parsed.get('run_manifest.json');run_verified=False
    if not run or not run.get('all_programs_succeeded'):pending.append('Successful complete run manifest not yet available')
    else:
        run_verified=True
        for row in run.get('programs',[]):
            path=ROOT/'code'/row['program']
            if not path.is_file() or sha(path)!=row['source_sha256']:
                errors.append('Run source changed: '+row['program']);run_verified=False
            for output in row.get('outputs',[]):
                p=ROOT/output['path']
                if not p.is_file() or sha(p)!=output['sha256']:
                    errors.append('Run output changed: '+output['path']);run_verified=False
    # Manifest intentionally excludes its own files, run metadata, bytecode and logs.
    files=[]
    for path in sorted(ROOT.rglob('*')):
        if not path.is_file():continue
        relative=path.relative_to(ROOT).as_posix()
        if relative in SELF_EXCLUDED or relative.startswith('logs/') or '__pycache__' in path.parts:continue
        files.append({'path':relative,'size_bytes':path.stat().st_size,'sha256':sha(path)})
    write(ROOT/'data/package_file_manifest.json',{'scope':'Current scientific/delivery artifacts, excluding self-recursive manifests, execution logs and bytecode',
                                               'excluded':sorted(SELF_EXCLUDED)+['logs/**','**/__pycache__/**'],
                                               'file_count':len(files),'files':files})
    pending=sorted(set(pending));errors=sorted(set(errors));complete=not errors and not pending
    result={'audited_utc':datetime.now(timezone.utc).isoformat(),'complete':complete,
            'integrity_and_scientific_checks_passed':not errors,'errors':errors,'pending':pending,'warnings':warnings,
            'required_file_count':len(REQUIRED),'json_files_checked':json_count,'python_sources':source_rows,
            'named_scientific_checks':named,'counting_note':'Per-file named-case executions and distinct names; no independent-theorem total. Bare Python assert counts above are static source sites only.',
            'prior_preservation':preservation,'request':request,'question_numbers':questions,
            'negative_control_numbers':controls,'local_links_checked':len(links),'local_links':links,
            'successful_run_sources_and_outputs_verified':run_verified,'file_manifest_entries':len(files)}
    write(ROOT/'data/package_audit.json',result)
    print(json.dumps({k:result[k] for k in ('complete','integrity_and_scientific_checks_passed','errors','pending','named_scientific_checks','file_manifest_entries')},indent=2))
    return 1 if errors or (pending and not args.allow_incomplete) else 0


if __name__=='__main__':raise SystemExit(main())
