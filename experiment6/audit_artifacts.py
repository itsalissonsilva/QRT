"""Audit the WP6 delivery and preserve the previously manifested WP4/WP5 files."""
from pathlib import Path
import argparse
import hashlib
import json
import re

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'experiment6'
MANIFEST=BASE/'ARTIFACT_MANIFEST.json'
IGNORED={'__pycache__','.pytest_cache'}
REPORTS=sorted((ROOT/'reports').glob('WP6*.md'))

def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def verify_manifest(path):
    manifest=json.loads(path.read_text(encoding='utf-8'))
    failures=[]
    for entry in manifest['files']:
        target=ROOT/entry['path']
        if not target.is_file() or digest(target)!=entry['sha256']:
            failures.append(entry['path'])
    assert not failures,f'{path.parent.name}: changed/missing artifacts: {failures}'
    print(f"{path.parent.name}: {len(manifest['files'])} manifest hashes verified")
    return len(manifest['files'])

def inventory():
    return sorted([p for p in BASE.rglob('*') if p.is_file() and p!=MANIFEST
                   and not any(part in IGNORED for part in p.parts)]+REPORTS,
                  key=lambda p:p.relative_to(ROOT).as_posix())

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-manifest',action='store_true')
    args=parser.parse_args()
    assert len(REPORTS)==7
    docs=REPORTS+[p for p in BASE.glob('*.md') if p.name!='WP6_REQUEST.md']
    links=0
    for p in docs:
        s=p.read_text(encoding='utf-8')
        assert s.count('$$')%2==0,f'Unbalanced display math: {p.name}'
        assert s.count('$')%2==0,f'Unbalanced math: {p.name}'
        for target in re.findall(r'!?\[[^\]\n]*\]\(([^)\n]+)\)',s):
            if target.startswith(('http:','https:','mailto:','#')):continue
            target=target.split('#',1)[0].strip('<>')
            if not target:continue
            dest=p.parent/target
            if args.write_manifest and dest.resolve()==MANIFEST.resolve():continue
            assert dest.exists(),f'Broken local link in {p.name}: {target}'
            links+=1
    results=sorted((BASE/'results').glob('*.json'))
    assert len(results)==5
    for p in results:
        json.loads(p.read_text(encoding='utf-8'),
                   parse_constant=lambda token:(_ for _ in ()).throw(ValueError(token)))
    scripts=list(BASE.glob('*.py'))+list((BASE/'tests').glob('*.py'))
    for p in scripts:compile(p.read_text(encoding='utf-8'),str(p),'exec')
    print(f'{len(REPORTS)} reports; {len(results)} JSON results; {len(scripts)} Python files; {links} local links checked')
    priors=[]
    for name in ('experiment4','experiment5'):
        path=ROOT/name/'ARTIFACT_MANIFEST.json'
        priors.append(dict(path=path.relative_to(ROOT).as_posix(),
                           sha256=digest(path),verified_files=verify_manifest(path)))
    inherited=json.loads((ROOT/'experiment5'/'ARTIFACT_MANIFEST.json').read_text())
    assert inherited['prior_manifest']['sha256']==digest(ROOT/'experiment4'/'ARTIFACT_MANIFEST.json')
    print('WP5-recorded WP4 manifest digest verified')
    if args.write_manifest:
        entries=[dict(path=p.relative_to(ROOT).as_posix(),bytes=p.stat().st_size,sha256=digest(p)) for p in inventory()]
        out=dict(date='2026-11-28',timezone='America/Sao_Paulo',
            note='Exact WP6 delivery snapshot; excludes caches and this manifest. Earlier manifests are read-only. No historical-priority claim.',
            prior_manifests=priors,files=entries)
        MANIFEST.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    saved=json.loads(MANIFEST.read_text(encoding='utf-8'))
    for prior in saved['prior_manifests']:
        assert digest(ROOT/prior['path'])==prior['sha256']
    expected={entry['path'] for entry in saved['files']}
    actual={p.relative_to(ROOT).as_posix() for p in inventory()}
    assert actual==expected,f'WP6 inventory changed: {actual ^ expected}'
    verify_manifest(MANIFEST)

if __name__=='__main__':main()
