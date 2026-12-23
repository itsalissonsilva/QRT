"""Audit WP5 local links, data, syntax and exact delivered hashes; preserve WP4."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "research-history/audits"))
from historical_inputs import snapshot, archived_bytes
import argparse
import hashlib
import json
import re

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'05-algebra-selection'
MANIFEST=BASE/'ARTIFACT_MANIFEST.json'
IGNORED={'__pycache__','.pytest_cache'}
REPORTS=sorted((ROOT/'reports').glob('WP5*.md'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def verify_manifest(path):
    manifest=json.loads(path.read_text(encoding='utf-8'))
    entries=manifest['files']
    failures=[]
    for entry in entries:
        target=ROOT/entry['path']
        if entry['path'].startswith(('experiment', 'reports/', 'emergent_spacetime')):
            actual = hashlib.sha256(archived_bytes(entry['path'])).hexdigest()
        else:
            actual = digest(target)
        if actual != entry['sha256']:
            failures.append(entry['path'])
    if failures:
        raise AssertionError(f'{path.name}: changed/missing files: {failures}')
    print(f'{path.parent.name}: {len(entries)} manifest hashes verified')
    return len(entries)

def inventory():
    paths=[p for p in BASE.rglob('*') if p.is_file()
           and not any(part in IGNORED for part in p.parts)
           and p!=MANIFEST]+REPORTS
    return sorted(paths,key=lambda p:p.relative_to(ROOT).as_posix())

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-manifest',action='store_true',
                        help='Create a new WP5 snapshot after intentional edits; never changes WP4.')
    args=parser.parse_args()
    assert len(REPORTS)==7
    docs=REPORTS+[p for p in BASE.glob('*.md') if p.name!='WP5_REQUEST.md']
    links=0
    for p in docs:
        s=p.read_text(encoding='utf-8')
        assert s.count('$$')%2==0,f'Unbalanced display math: {p.name}'
        assert s.count('$')%2==0,f'Unbalanced math: {p.name}'
        for target in re.findall(r'!?\[[^\]\n]*\]\(([^)\n]+)\)',s):
            if target.startswith(('http:','https:','mailto:','#')):
                continue
            target=target.split('#',1)[0].strip('<>')
            if not target:continue
            dest=p.parent/target
            # First snapshot creates the manifest after checking other files.
            if args.write_manifest and dest.resolve()==MANIFEST.resolve():continue
            assert dest.exists(),f'Broken local link in {p.name}: {target}'
            links+=1
    files=sorted((BASE/'results').glob('*.json'))
    assert len(files)==7
    for p in files:json.loads(p.read_text(encoding='utf-8'))
    scripts=list(BASE.glob('*.py'))+list((BASE/'tests').glob('*.py'))
    for p in scripts:compile(p.read_text(encoding='utf-8'),str(p),'exec')
    print(f'{len(REPORTS)} reports; {len(files)} JSON results; {len(scripts)} Python files; {links} local links checked')
    previous=verify_manifest(ROOT/'04-locality'/'ARTIFACT_MANIFEST.json')
    if args.write_manifest:
        entries=[dict(path=p.relative_to(ROOT).as_posix(),bytes=p.stat().st_size,sha256=digest(p)) for p in inventory()]
        out=dict(date='2026-11-27',timezone='America/Sao_Paulo',
                 note='Exact WP5 delivery snapshot. Excludes caches and this manifest itself; no historical priority claim.',
                 prior_manifest=dict(path='04-locality/ARTIFACT_MANIFEST.json',sha256=digest(ROOT/'04-locality'/'ARTIFACT_MANIFEST.json'),verified_files=previous),
                 files=entries)
        MANIFEST.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    verify_manifest(MANIFEST)

if __name__=='__main__':main()
