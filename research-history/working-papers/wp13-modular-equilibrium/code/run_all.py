"""Reproduce WP13 only, in dependency order, without running older packages."""
from pathlib import Path
import json
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parents[1]
PROGRAMS=['operational_energy_calibration.py','spectral_modular_tomography.py',
          'modular_continuum.py','equilibrium_domains.py','modular_weight_experiment.py',
          'curvature_compatibility.py','make_figures.py']


def main():
    logs=ROOT/'logs';logs.mkdir(exist_ok=True)
    results=[]
    for name in PROGRAMS:
        start=time.perf_counter()
        process=subprocess.run([sys.executable,'-X','utf8',str(ROOT/'code'/name)],
                               cwd=ROOT.parent,capture_output=True,text=True,encoding='utf-8')
        (logs/(Path(name).stem+'.log')).write_text(process.stdout+process.stderr,encoding='utf-8')
        result={'script':name,'exit_code':process.returncode,'seconds':time.perf_counter()-start}
        results.append(result)
        print(f"{name}: {'PASS' if process.returncode==0 else 'FAIL'} ({result['seconds']:.1f}s)",flush=True)
        if process.returncode:
            (ROOT/'data'/'run_manifest.json').write_text(json.dumps({'programs':results,'complete':False},indent=2),encoding='utf-8')
            raise SystemExit(process.returncode)
    (ROOT/'data'/'run_manifest.json').write_text(json.dumps({'programs':results,'complete':True},indent=2),encoding='utf-8')
    subprocess.run([sys.executable,'-X','utf8',str(ROOT/'code'/'audit_package.py')],cwd=ROOT.parent,check=True)


if __name__=='__main__':main()
