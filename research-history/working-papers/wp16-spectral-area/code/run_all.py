"""Run four WP16 scientific programs, render figures, and audit the package.

--allow-incomplete reports authoring omissions as pending; integrity and numerical
failures remain fatal. Named-check executions are counted only in their declared
validation datasets, never by recursively recounting run manifests.
"""
from pathlib import Path
import argparse
from datetime import datetime,timezone
import hashlib
import importlib.metadata
import json
import os
import platform
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parents[1]
PROGRAMS={
 'entropy_fiber_obstruction.py':['entropy_controls.json'],
 'spectral_area_resources.py':['spectral_instrument.json','spectral_geometry.json','spectral_reliability.json','spectral_counting.json','spectral_stability.json','spectral_validation.json'],
 'boundary_counting.py':['counting_statistics.json','counting_replica.json','counting_validation.json'],
 'general_sector_equilibrium.py':['equilibrium_general_sectors.json','equilibrium_thermal_spectral_hub.json','equilibrium_asymptotic_controls.json','equilibrium_validation.json'],
 'make_figures.py':['figure_manifest.json'],
}


def now():return datetime.now(timezone.utc).isoformat()
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,data):path.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n',encoding='utf-8')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--allow-incomplete',action='store_true')
    args=parser.parse_args()
    if sys.flags.optimize:raise RuntimeError('Run without -O; scientific assertions must remain active')
    data=ROOT/'data';logs=ROOT/'logs';logs.mkdir(exist_ok=True);data.mkdir(exist_ok=True)
    baseline=data/'prior_package_manifest.json'
    if not baseline.exists():raise RuntimeError('Preservation snapshot missing; refusing to fabricate a new baseline')
    manifest={'started_utc':now(),'python':sys.version,'platform':platform.platform(),
              'versions':{p:importlib.metadata.version(p) for p in ('numpy','scipy','matplotlib')},
              'prior_snapshot_sha256':sha(baseline),'programs':[],
              'execution_order':list(PROGRAMS),'audit_status':'not_started',
              'counting_policy':'Read only four declared named-check datasets; repeated cases are executions, not independent theorems.'}
    mp=data/'run_manifest.json';write(mp,manifest)
    env=os.environ.copy();env.update(PYTHONHASHSEED='0',MPLBACKEND='Agg',PYTHONDONTWRITEBYTECODE='1')
    failed=False
    for program,names in PROGRAMS.items():
        source=ROOT/'code'/program;log=logs/(source.stem+'.log')
        print('Running '+program+' ...',flush=True);start=time.perf_counter()
        with log.open('w',encoding='utf-8') as stream:
            proc=subprocess.run([sys.executable,'-X','utf8',str(source)],cwd=ROOT.parent,env=env,
                                stdout=stream,stderr=subprocess.STDOUT)
        expected=[data/n for n in names]
        if program=='make_figures.py':expected += [ROOT/'figures'/('wp16_results.'+x) for x in ('png','pdf')]
        row={'program':program,'returncode':proc.returncode,'source_sha256':sha(source),
             'elapsed_seconds':time.perf_counter()-start,'log':log.relative_to(ROOT).as_posix(),
             'log_sha256':sha(log),'outputs':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'size_bytes':p.stat().st_size}
                                              for p in expected if p.is_file()],
             'missing_outputs':[p.relative_to(ROOT).as_posix() for p in expected if not p.is_file()]}
        manifest['programs'].append(row);write(mp,manifest)
        print(f"  exit={proc.returncode}; {row['elapsed_seconds']:.2f}s",flush=True)
        if proc.returncode or row['missing_outputs']:failed=True;break
    manifest.update(all_programs_succeeded=not failed and len(manifest['programs'])==len(PROGRAMS),
                    programs_finished_utc=now(),audit_status='running');write(mp,manifest)
    cmd=[sys.executable,'-X','utf8',str(ROOT/'code'/'audit_package.py')]
    if args.allow_incomplete:cmd.append('--allow-incomplete')
    audit=subprocess.run(cmd,cwd=ROOT.parent,env=env,text=True,capture_output=True,encoding='utf-8')
    (logs/'package_audit.log').write_text(audit.stdout+audit.stderr,encoding='utf-8')
    print(audit.stdout,end='')
    if audit.stderr:print(audit.stderr,file=sys.stderr,end='')
    complete=False
    if (data/'package_audit.json').exists():complete=json.loads((data/'package_audit.json').read_text())['complete']
    manifest.update(audit_status='completed',audit_returncode=audit.returncode,package_complete=complete,
                    all_passed=not failed and audit.returncode==0 and complete,finished_utc=now());write(mp,manifest)
    return 1 if failed or audit.returncode else 0


if __name__=='__main__':raise SystemExit(main())
