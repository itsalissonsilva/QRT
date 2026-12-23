"""Read-only hash snapshot of prior work; WP7 is concurrently evolving."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "research-history/audits"))
from historical_inputs import snapshot, archived_bytes
import hashlib,json
ROOT=Path(__file__).resolve().parents[2]
DEST=ROOT/'wp-s-process-spectra'/'sources'/'CONTEXT_MANIFEST.json'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
if not DEST.exists():
    paths=[ROOT/'../proposal.md']
    for folder in ('../experiments/reports','../experiments/04-locality','../experiments/05-algebra-selection','../experiments/06-information-flow','../experiments/07-continuum','../../manuscripts/foundations'):
        paths.extend(p for p in (ROOT/folder).rglob('*') if p.is_file() and p.suffix in ('.md','.tex','.py','.json') and '__pycache__' not in str(p))
    DEST.write_text(json.dumps({'note':'Observed source snapshot during WP-S; WP7 is being written independently. No WP-S operation modifies these paths.',
        'files':{str(p.relative_to(ROOT)).replace('\\','/'):digest(p) for p in paths}},indent=2)+'\n',encoding='utf-8')
    print('Saved context snapshot',len(paths))
else:
    files=json.loads(DEST.read_text(encoding='utf-8'))['files']
    changed=[s for s,h in files.items() if hashlib.sha256(archived_bytes(s)).hexdigest()!=h]
    print(json.dumps({'observed_changes':changed,'stable_prior_work':not any(not s.startswith(('paper/','experiment7/')) for s in changed)},indent=2))
