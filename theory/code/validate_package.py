"""Read-only internal link, citation and required-deliverable validation."""
from pathlib import Path
import re,json,hashlib
ROOT=Path(__file__).resolve().parents[1]
reports=[
"WPFinal_A_canonical_theorem_inventory.md","WPFinal_B_foundations_and_physical_postulates.md",
"WPFinal_C_genuine_spectral_geometry.md","WPFinal_D_spectral_curvature_and_variational_geometry.md",
"WPFinal_E_operational_causality_and_boundaries.md","WPFinal_F_modular_relativity_and_compatibility.md",
"WPFinal_G_quantum_relational_statistical_mechanics.md","WPFinal_H_central_gravitational_theorem.md",
"WPFinal_I_realizations_and_obstructions.md","WPFinal_J_remaining_conjectures.md","WPFinal_definitive_synthesis.md"]
foundations=["canonical_definitions","physical_postulates","notation_and_conventions","principal_theorems","minimal_and_strong_formulations","common_model_compatibility_matrix","open_conjectures"]
required=reports+["QRT_"+s+".md" for s in foundations]
locations = {f.name: f.relative_to(ROOT).as_posix() for f in ROOT.glob("*/*.md")}
required = [locations.get(f, f) for f in required]
missing=[r for r in required if not (ROOT/r).is_file()]
broken=[];links=0
for p in ROOT.rglob("*.md"):
    if "tmp" in p.relative_to(ROOT).parts or p.name=="WPFinal_REQUEST.md": continue
    for value in re.findall(r"\[[^\]]*\]\(([^)]+)\)",p.read_text(encoding="utf-8")):
        target=value.split("#",1)[0].strip("<>")
        if not target or "://" in target or target.startswith("mailto:"): continue
        links+=1
        if not (p.parent/target).exists():broken.append([str(p.relative_to(ROOT)),target])
bib=(ROOT/"references"/"references.bib").read_text(encoding="utf-8")
keys=re.findall(r"@\w+\s*\{\s*([^,\s]+)",bib)
assert len(keys)==len(set(keys)),"Duplicate bibliography keys"
bad_citations=[]
for p in (ROOT/"manuscripts").glob("*.tex"):
    for group in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}",p.read_text(encoding="utf-8")):
        for key in group.split(","):
            if key.strip() not in keys:bad_citations.append([p.name,key])
synthesis=(ROOT/"foundations/WPFinal_definitive_synthesis.md").read_text(encoding="utf-8")
questions=re.findall(r"^## Q(\d+)\.",synthesis,re.M)
assert questions==[str(i) for i in range(1,26)],questions
report=dict(required_files=len(required),missing_required=missing,local_markdown_links=links,
broken_local_links=broken,bibliography_entries=len(keys),unresolved_citation_keys=bad_citations,
final_questions=len(questions))
(ROOT/"data"/"package_validation.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
assert not missing and not broken and not bad_citations,report
print(json.dumps(report,indent=2))

