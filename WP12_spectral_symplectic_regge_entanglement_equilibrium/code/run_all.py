"""Reproduce WP12 outputs sequentially; preserve previous work packages.

Run from any directory. Stdout/stderr from each computation is saved for review.
The curvature sweep is the longest step. No network or service is used.
"""
from pathlib import Path
import sys,subprocess,time,json

ROOT=Path(__file__).resolve().parents[1]
SCRIPTS=['spectral_foundations.py','spin_geometry.py','coherent_intertwiners.py',
         'bridge_identities.py','regge_ball.py','regge_controls.py','modular_matter.py']

def main():
    logs=ROOT/'logs';logs.mkdir(exist_ok=True)
    records=[]
    for name in SCRIPTS:
        print('Running',name,flush=True)
        start=time.monotonic()
        with (logs/(name+'.log')).open('w',encoding='utf-8') as out:
            result=subprocess.run([sys.executable,'-X','utf8',str(ROOT/'code'/name)],
                                  cwd=ROOT,stdout=out,stderr=subprocess.STDOUT)
        records.append(dict(script=name,exit_code=result.returncode,seconds=time.monotonic()-start))
        (ROOT/'data'/'run_manifest.json').write_text(json.dumps(records,indent=2)+'\n')
        if result.returncode:
            print('Failed; inspect',logs/(name+'.log'),flush=True)
            raise SystemExit(result.returncode)
    subprocess.run([sys.executable,'-X','utf8',str(ROOT/'code'/'audit_package.py')],check=True,cwd=ROOT)

if __name__=='__main__':main()
