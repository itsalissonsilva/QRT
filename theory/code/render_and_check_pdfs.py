"""Render every deliverable with Poppler; make contact sheets and inspect text bounds.
Visual approval is recorded separately by the human-facing agent reviews.
"""
from pathlib import Path
import json, re, subprocess, shutil, sys
from PIL import Image, ImageOps, ImageDraw
import pymupdf

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"output"/"pdf"
RENDER=ROOT/"tmp"/"rendered"
RENDER.mkdir(parents=True,exist_ok=True)
selected=set(sys.argv[1:])
previous=ROOT/"data"/"pdf_layout_checks.json"
records=json.loads(previous.read_text(encoding="utf-8")) if selected and previous.exists() else []
records=[r for r in records if Path(r["document"]).stem not in selected]
for pdf in sorted(OUT.glob("*.pdf")):
    if selected and pdf.stem not in selected: continue
    target=RENDER/pdf.stem
    target.mkdir(exist_ok=True)
    assert target.resolve().is_relative_to(RENDER.resolve())
    for old in list(target.glob("page-*.png"))+list(target.glob("contact-*.png")):
        old.unlink()
    subprocess.run([shutil.which("pdftoppm"),"-r","115","-png",str(pdf),str(target/"page")],check=True,capture_output=True)
    images=sorted(target.glob("page-*.png"),key=lambda p:int(p.stem.split("-")[-1]))
    doc=pymupdf.open(pdf)
    assert len(images)==len(doc), (pdf.name,len(images),len(doc))
    pages=[]
    for i,page in enumerate(doc):
        text=page.get_text()
        spans=[s for b in page.get_text("dict")["blocks"] if "lines" in b for l in b["lines"] for s in l["spans"] if s["text"].strip()]
        outside=[s["text"] for s in spans if s["bbox"][0]<-0.5 or s["bbox"][1]<-0.5 or s["bbox"][2]>page.rect.width+0.5 or s["bbox"][3]>page.rect.height+0.5]
        pages.append(dict(page=i+1,text_characters=len(text),out_of_page_text=outside,unresolved_markers=bool(re.search(r"\[\?\]|\?\?",text)),image=str(images[i].relative_to(ROOT))))
    for start in range(0,len(images),4):
        canvas=Image.new("RGB",(1050,1500),"#dddddd")
        draw=ImageDraw.Draw(canvas)
        for offset,png in enumerate(images[start:start+4]):
            im=Image.open(png).convert("RGB")
            im.thumbnail((500,710))
            x=15+(offset%2)*525
            y=30+(offset//2)*750
            canvas.paste(im,(x,y))
            draw.text((x,y-18),f"{pdf.stem} / {start+offset+1}",fill="black")
        canvas.save(target/f"contact-{start//4+1:02d}.png")
    records.append(dict(document=pdf.name,pages=len(doc),page_details=pages))
    print(pdf.name,len(doc),"pages rendered",flush=True)
expected={"executive_summary.pdf":2,"theoretical_architecture.pdf":1}
assert all(r["pages"]==expected.get(r["document"],r["pages"]) for r in records)
assert all(not p["out_of_page_text"] and not p["unresolved_markers"] for r in records for p in r["page_details"])
(ROOT/"data"/"pdf_layout_checks.json").write_text(json.dumps(records,indent=2),encoding="utf-8")

