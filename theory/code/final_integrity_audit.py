"""Verify the immutable baseline; never recapture or repair old artifacts."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "research-history/audits"))
from historical_inputs import snapshot, archived_bytes
import os, json, hashlib, datetime, platform, subprocess
ROOT=Path(__file__).resolve().parents[1]
WORKSPACE=snapshot(exclude=('WP-Final_', 'WP-X_', 'WPX2_'))
DATA=ROOT/"data"
baseline=json.loads((DATA/"prior_research_manifest.json").read_text(encoding="utf-8"))
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
missing=[]; changed=[]
for rel,old in baseline["files"].items():
    path=WORKSPACE/rel
    if not path.is_file(): missing.append(rel); continue
    digest=sha(path)
    if path.stat().st_size!=old["size_bytes"] or digest!=old["sha256"]:
        changed.append(dict(path=rel,old_sha256=old["sha256"],new_sha256=digest))
excluded=set(baseline["excluded_directory_names"])
current=set()
for directory,dirs,names in os.walk(WORKSPACE):
    dirs[:]=[d for d in dirs if d not in excluded]
    for name in names:
        p=Path(directory)/name
        if p.is_file() and not p.is_symlink():
            current.add(p.relative_to(WORKSPACE).as_posix())
old_normalized={Path(p).as_posix() for p in baseline["files"]}
added=sorted(current-old_normalized)
parallel=[dict(path=r,size_bytes=(WORKSPACE/r).stat().st_size,sha256=sha(WORKSPACE/r)) for r in added]
(DATA/"parallel_added_files.json").write_text(json.dumps(parallel,indent=2),encoding="utf-8")
checks=[]
for name in ("spectral_geometry_reproduction","statistical_reproduction","gravity_normalization_reproduction"):
    obj=json.loads((DATA/(name+".json")).read_text(encoding="utf-8"))
    rows=obj.get("validation",obj)["checks"]
    assert len({r["name"] for r in rows})==len(rows), name
    assert all(r["passed"] for r in rows),name
    checks.append(dict(dataset=name,passed=len(rows)))
pdfs=json.loads((DATA/"pdf_layout_checks.json").read_text(encoding="utf-8"))
assert len(pdfs)==6
assert all(not p["out_of_page_text"] and not p["unresolved_markers"] for d in pdfs for p in d["page_details"])
logs=[]
for path in (ROOT/"output"/"pdf").glob("*.log"):
    txt=path.read_text(encoding="utf-8",errors="replace")
    defects=[line for line in txt.splitlines() if "Overfull" in line or "Missing character:" in line or "undefined references" in line or "undefined citations" in line]
    if defects: logs.append(dict(file=path.name,defects=defects))
report=dict(audited_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
 baseline_captured_utc=baseline["captured_utc"],baseline_files=baseline["file_count"],
 baseline_total_bytes=baseline["total_bytes"],unchanged_files=baseline["file_count"]-len(missing)-len(changed),
 missing=missing,changed=changed,independently_added_outside_final=parallel,
 selected_reproduction=checks,total_selected_checks=sum(c["passed"] for c in checks),
 pdf_pages={d["document"]:d["pages"] for d in pdfs},build_log_defects=logs,
 preserved=not missing and not changed,
 final_source_manifest_exclusions=["tmp/**","**/__pycache__/**","data/final_artifact_manifest.json"])
(DATA/"final_integrity_audit.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
summary=f"""# Final integrity audit

Audit time (UTC): {report['audited_utc']}.

- Original immutable baseline: {baseline['file_count']} regular files, {baseline['total_bytes']:,} bytes.
- Unchanged: {report['unchanged_files']}; missing: {len(missing)}; changed: {len(changed)}.
- Independently added files outside Final: {len(parallel)} (listed separately in data/parallel_added_files.json).
- Selected scientific checks: {report['total_selected_checks']} passed across three datasets.
- Final compiled deliverables: six PDFs; executive summary two pages; architecture one page.
- Remaining overfull/missing-glyph/unresolved-reference build defects: {len(logs)}.

Machine-readable details: data/final_integrity_audit.json.
Every prior baseline file was compared by size and SHA-256. Hash preservation does not claim that every historical file was reread or every numerical run repeated.
The final artifact manifest excludes temporary cache/render files, bytecode and its own self-entry. No earlier source was repaired or rewritten by this audit.
"""
(ROOT/"FINAL_INTEGRITY_AUDIT.md").write_text(summary,encoding="utf-8")
assert not missing and not changed and not logs
manifest={}
for path in sorted(ROOT.rglob("*")):
    if not path.is_file() or path.is_symlink(): continue
    rel=path.relative_to(ROOT)
    if "tmp" in rel.parts or "__pycache__" in rel.parts or rel.as_posix()=="data/final_artifact_manifest.json": continue
    manifest[rel.as_posix()]=dict(size_bytes=path.stat().st_size,sha256=sha(path))
(DATA/"final_artifact_manifest.json").write_text(json.dumps(dict(created_utc=report["audited_utc"],files=manifest,file_count=len(manifest),exclusions=report["final_source_manifest_exclusions"]),indent=2),encoding="utf-8")
print(json.dumps({k:report[k] for k in ("unchanged_files","missing","changed","total_selected_checks","pdf_pages")},indent=2))
print("Final artifacts:",len(manifest))

