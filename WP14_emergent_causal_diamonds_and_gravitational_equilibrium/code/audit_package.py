"""Structural/data audit and preservation check; not an automated theorem prover."""
from pathlib import Path
import hashlib
import json
import re

ROOT=Path(__file__).resolve().parents[1]
REPORTS=[
    "WP14A_operational_causal_intervals.md",
    "WP14B_spectral_geometry_of_operational_regions.md",
    "WP14C_operational_modular_localization.md",
    "WP14D_spectral_modular_geometric_rigidity.md",
    "WP14E_emergent_causal_diamond_generators.md",
    "WP14F_modularly_weighted_spectral_curvature.md",
    "WP14G_microscopic_gravitational_equilibrium.md",
    "WP14H_common_model_and_scaling_experiments.md",
    "WP14I_gravitational_implications_and_consistency.md",
    "WP14_final_synthesis.md",
    "README.md","manuscript_operational_intervals_and_modular_limits.md",
    "ledgers/negative_controls.md","ledgers/theorem_dependencies.md",
    "ledgers/literature_verification.md","logs/research_log.md"]


def main():
    checks=[]
    def check(name,condition):
        checks.append(dict(name=name,passed=bool(condition)))
    for name in REPORTS:
        p=ROOT/name
        check("required:"+name,p.exists() and p.stat().st_size>100)
    get=lambda f:json.loads((ROOT/"data"/f).read_text(encoding="utf-8"))
    o=get("operational_validation.json")
    check("operational assertions",o["all_passed"] and o["count"]>=395)
    m=get("modular_microscopic_scaling.json")
    check("modular assertions",m["checks_passed"]>=8)
    flow=[max(z["relative_flow_error"] for z in r["flow_records"]) for r in m["rows"]]
    leak=[max(z["microscopic_leakage"] for z in r["localization"]
              if z["allowed_negative_halfside"]) for r in m["rows"]]
    check("reported flow trend",all(a>b for a,b in zip(flow,flow[1:])))
    check("reported allowed localization trend",all(a>b for a,b in zip(leak,leak[1:])))
    g=get("equilibrium_compatibility_kernel.json")
    check("equilibrium kernel dimensions",[r["kernel_dimension"] for r in
          g["regular_kernel_tests"]]==[23,31,39])
    check("equilibrium counterexample entropy",all(r["entropy_covector_kernel_norm"]>1
          for r in g["regular_kernel_tests"]))
    check("integrable kernel Jacobian",all(r["Jacobian_annihilation_error"]<1e-10
          for r in g["regular_kernel_tests"]))
    d=get("geometric_rigidity.json")
    check("geometry checks",len(d["checks"])==4)
    for r in d["ellipsoids"]:
        if r["proven_bound"] is not None:
            check("rigidity bound:"+str(r["shape"]),
                  r["actual_radial_deviation"]<=r["proven_bound"]+1e-12)
    f=get("nested_curvature.json")
    check("signed layer cake",abs(f["direct_weighted_integral"]-f["nested_integral"])<1e-9)
    check("boundary contamination detected",abs(f["boundary_contaminated_value"]-
          f["direct_weighted_integral"])>.01)
    checks_text=(ROOT/"ledgers/negative_controls.md").read_text(encoding="utf-8")
    check("all 22 required controls",all(f"NC{i:02d}" in checks_text for i in range(1,23)))
    synth=(ROOT/"WP14_final_synthesis.md").read_text(encoding="utf-8")
    check("all 30 questions",all(re.search(r"\bQ"+str(i)+r"\.",synth) for i in range(1,31)))
    check("run manifest",get("run_manifest.json")["all_passed"])
    for ext in ("png","pdf"):
        check("figure:"+ext,(ROOT/f"figures/WP14_diagnostics.{ext}").stat().st_size>1000)
    # Generated audit outputs do not exist during the first audit.
    generated={"data/package_validation.json","data/file_manifest.json",
               "data/prior_package_preservation.json"}
    broken=[]
    for path in ROOT.rglob("*.md"):
        if path.name=="WP14_REQUEST.md":
            continue
        prose=path.read_text(encoding="utf-8")
        # Mathematical functional application [w](X) is not a Markdown link.
        prose=re.sub(r"\\\[.*?\\\]","",prose,flags=re.S)
        prose=re.sub(r"\\\(.*?\\\)","",prose,flags=re.S)
        for target in re.findall(r"\]\(([^)]+)\)",prose):
            target=target.strip("<>").split("#",1)[0]
            if not target or re.match(r"[a-zA-Z]+://",target) or target.startswith("mailto:"):
                continue
            if target in generated:
                continue
            if not (path.parent/target).exists():
                broken.append(dict(file=str(path.relative_to(ROOT)),target=target))
    check("local links",not broken)
    prior=[]
    for folder in ("WP12_spectral_symplectic_quantum_geometry",
                   "WP13_spectral_modular_gravitational_equilibrium"):
        p=ROOT.parent/folder
        # WP12's actual name is discovered from its preserved manifest if different.
        if not p.exists() and folder.startswith("WP12"):
            candidates=[q for q in ROOT.parent.glob("WP12*") if
                        (q/"data/file_manifest.json").exists()]
            if len(candidates)==1:
                p=candidates[0]
        manifest=p/"data/file_manifest.json"
        if not manifest.exists():
            prior.append(dict(package=folder,manifest_found=False))
            check("prior manifest:"+folder,False)
            continue
        expected=json.loads(manifest.read_text(encoding="utf-8"))
        mismatches=[]
        for rel,digest in expected.items():
            q=p/rel
            actual=hashlib.sha256(q.read_bytes()).hexdigest() if q.exists() else None
            if actual!=digest:
                mismatches.append(rel)
        prior.append(dict(package=p.name,manifest_found=True,files_checked=len(expected),
                          mismatches=mismatches,all_unchanged=not mismatches))
        check("preserved:"+p.name,not mismatches)
    (ROOT/"data/prior_package_preservation.json").write_text(json.dumps(prior,indent=2)+"\n")
    result=dict(all_passed=all(c["passed"] for c in checks),check_count=len(checks),
                checks=checks,broken_links=broken,
                scope="Structural and numerical audit; proofs reviewed by independent agents, not formally verified.")
    (ROOT/"data/package_validation.json").write_text(json.dumps(result,indent=2)+"\n")
    hashes={str(p.relative_to(ROOT)).replace("\\","/"):hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(ROOT.rglob("*")) if p.is_file()
            and p.name!="file_manifest.json" and "__pycache__" not in p.parts}
    (ROOT/"data/file_manifest.json").write_text(json.dumps(hashes,indent=2)+"\n")
    print(json.dumps(dict(all_passed=result["all_passed"],checks=len(checks),
                          failed=[c["name"] for c in checks if not c["passed"]],
                          broken_links=broken,prior=prior)))
    if not result["all_passed"]:
        raise SystemExit(1)


if __name__=="__main__":
    main()
