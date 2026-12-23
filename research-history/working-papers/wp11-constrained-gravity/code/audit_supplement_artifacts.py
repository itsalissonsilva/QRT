"""Validate supplementary links/data and record current WP11 file hashes."""
from pathlib import Path
import hashlib
import json
import re

root=Path(__file__).resolve().parents[1]
broken=[];count=0
for p in root.glob('*.md'):
    for link in re.findall(r'\[[^\]]*\]\(([^)]+)\)',p.read_text(encoding='utf-8-sig')):
        if re.match(r'^[a-z]+://',link) or link.startswith('#'):continue
        link=link.split('#')[0];count+=1
        target=(p.parent/link).resolve()
        if not target.exists() and target!=root/'SUPPLEMENT_MANIFEST.json':broken.append([p.name,link])
assert not broken,broken
for name in ('common_measure_audit.json','same_operator_comparison.json','thermo_consistency.json','constraint_dynamics.json'):
    json.loads((root/'code/results'/name).read_text(encoding='utf-8'),
               parse_constant=lambda x:(_ for _ in ()).throw(ValueError(x)))
hashes={}
for p in root.rglob('*'):
    if not p.is_file() or '__pycache__' in p.parts or '.pytest_cache' in p.parts or p.name=='SUPPLEMENT_MANIFEST.json':continue
    hashes[p.relative_to(root).as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
(root/'SUPPLEMENT_MANIFEST.json').write_text(json.dumps(dict(sha256=hashes,links_checked=count),indent=2)+'\n',encoding='utf-8')
print(json.dumps(dict(hashed_files=len(hashes),links_checked=count,broken_links=broken)))
