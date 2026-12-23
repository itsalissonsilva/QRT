"""One-time read-only baseline; no previous research is changed."""
from pathlib import Path
import os, json, hashlib
from datetime import datetime, timezone
ROOT=Path(__file__).resolve().parents[1]
WORKSPACE=ROOT.parent
out=ROOT/'data'/'prior_research_manifest.json'
if out.exists():
    raise RuntimeError('Baseline already exists; never recapture it.')
excluded={'.git','.codex','.agents','.aws','node_modules','.venv','venv',ROOT.name}
files={}; links=[]
for directory,dirs,names in os.walk(WORKSPACE):
    dirs[:]=sorted(d for d in dirs if d not in excluded and not (Path(directory)/d).is_symlink())
    for name in sorted(names):
        p=Path(directory)/name
        relative=p.relative_to(WORKSPACE).as_posix()
        if p.is_symlink():
            links.append(relative); continue
        h=hashlib.sha256()
        with p.open('rb') as stream:
            for block in iter(lambda:stream.read(1048576),b''): h.update(block)
        files[relative]={'size_bytes':p.stat().st_size,'sha256':h.hexdigest()}
result={'captured_utc':datetime.now(timezone.utc).isoformat(),'workspace':str(WORKSPACE),
        'excluded_directory_names':sorted(excluded),'files':files,'symlinks':links,
        'file_count':len(files),'total_bytes':sum(v['size_bytes'] for v in files.values())}
out.write_text(json.dumps(result,indent=2),encoding='utf-8')
source=Path(r'C:\Users\Lenovo\.codex\attachments\833f1bdd-b123-4795-bd7a-4c184f85d5e5\Texto colado.txt')
request={'source':str(source),'size_bytes':source.stat().st_size,'sha256':hashlib.sha256(source.read_bytes()).hexdigest()}
(ROOT/'data'/'request_provenance.json').write_text(json.dumps(request,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k not in ('files',)},indent=2))
