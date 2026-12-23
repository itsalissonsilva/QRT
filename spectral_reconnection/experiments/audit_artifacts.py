"""Check deliverables/local links and write a reproducibility hash manifest."""
from pathlib import Path
import hashlib,json,re
ROOT=Path(__file__).resolve().parents[1]
reports=sorted(ROOT.glob('WPS[1-6]_*.md'))
assert len(reports)==6
broken=[]; checked=0
for p in list(ROOT.glob('*.md'))+[ROOT/'experiments/README.md']:
    for link in re.findall(r'\[[^\]]*\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
        if re.match(r'^[a-z]+://',link) or link.startswith('#'):continue
        link=link.split('#')[0]
        if not link:continue
        checked+=1
        target=(p.parent/link).resolve()
        # This invocation creates the manifest after validating its inputs.
        if not target.exists() and target!=ROOT/'ARTIFACT_MANIFEST.json':
            broken.append([str(p.relative_to(ROOT)),link])
assert not broken,broken
for p in (ROOT/'experiments/results').glob('*.json'):
    json.loads(p.read_text(encoding='utf-8'),parse_constant=lambda x:(_ for _ in ()).throw(ValueError(x)))
assert (ROOT/'technical_note.pdf').stat().st_size>1000
assert all('**Q'+str(i)+' ' in (ROOT/'WPS6_synthesis_and_publication_recommendation.md').read_text(encoding='utf-8') for i in range(1,13))
files={}
for p in ROOT.rglob('*'):
    if not p.is_file() or '__pycache__' in p.parts or 'rendered' in p.parts or 'visual_check' in p.parts:continue
    if p.name=='ARTIFACT_MANIFEST.json' or p.suffix in ('.log','.aux','.out'):continue
    files[str(p.relative_to(ROOT)).replace('\\','/')]=hashlib.sha256(p.read_bytes()).hexdigest()
(ROOT/'ARTIFACT_MANIFEST.json').write_text(json.dumps({'sha256':files,'local_links_checked':checked,'reports':len(reports)},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'reports':len(reports),'local_links_checked':checked,'hashed_files':len(files),'broken_links':broken},indent=2))
