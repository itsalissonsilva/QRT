"""Read-only source retrieval; writes only this investigation's source cache."""
from pathlib import Path
import urllib.request
import hashlib
import json
from pypdf import PdfReader

BASE=Path(__file__).resolve().parent
URLS={
 'openai_euclidean_spectrum':'https://raw.githubusercontent.com/openai/math/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf',
 'jensen_vrana_locc':'https://arxiv.org/pdf/1807.05130'
}
def main():
    records=[]
    for name,url in URLS.items():
        path=BASE/f'{name}.pdf'
        if not path.exists():
            request=urllib.request.Request(url,headers={'User-Agent':'Research source verification'})
            path.write_bytes(urllib.request.urlopen(request,timeout=60).read())
        reader=PdfReader(path)
        pages=[page.extract_text(extraction_mode='layout') for page in reader.pages]
        (BASE/f'{name}.txt').write_text('\n\n'.join(f'=== PDF PAGE {i+1} ===\n{p}' for i,p in enumerate(pages)),encoding='utf-8')
        records.append(dict(name=name,url=url,pages=len(pages),sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    (BASE/'SOURCE_MANIFEST.json').write_text(json.dumps(records,indent=2)+'\n')
    print(json.dumps(records,indent=2))
if __name__=='__main__':main()
