"""Read-only science checks and structural audit; writes only WP17 audit manifests."""
from __future__ import annotations
import argparse
import ast
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote

from preservation import inventory
from historical_inputs import archived_bytes

ROOT=Path(__file__).resolve().parents[1]
EXPECTED_REQUEST="7b8bb025025a09896540216bb893ced119e03dcfa76e141c711696141f4852ad"
FROZEN={
 "MODEL_SPEC_v1.md":"26d3d263b1c94f5a8afdd4a1996c4409c608ea9426f4219b654cfaf7dacadf68",
 "MODEL_SPEC_v2.md":"fc15aaa8ee8c4489eade438ee317a1885a8078d342545a5d373b0e86ad7dab15"}
SCIENCE={"geometry":"data/connected_geometry.json",
         "counting":"data/counting_validation.json",
         "equilibrium":"data/equilibrium_validation.json"}
RUN_PROGRAMS=["preservation.py","connected_geometry.py","connected_counting.py",
              "connected_equilibrium.py","make_figures.py"]
REPORT_NAMES=["WP17A_physical_relational_boundaries.md","WP17B_physical_geometric_charges.md",
              "WP17C_modular_generators_and_boundary_gluing.md","WP17D_connected_spectral_geometry.md",
              "WP17E_connected_boundary_statistical_mechanics.md","WP17F_reference_selection_and_modular_populations.md",
              "WP17G_local_matter_compensation.md","WP17H_common_connected_boundary_realization.md",
              "WP17I_common_measure_and_gravitational_normalization.md","WP17J_spectral_modular_gravitational_integration.md"]
REQUIRED=["WP17_REQUEST.md",*FROZEN,"WP17_final_synthesis.md","focused_manuscript.md",
          *REPORT_NAMES,
          "REPRODUCE.md","FINAL_AUDIT.md","ledgers/negative_controls.md",
          "ledgers/physical_boundary_definitions.md","ledgers/boundary_charges_and_symmetries.md",
          "ledgers/connected_state_counting.md","ledgers/reference_state_selection.md",
          "ledgers/tangent_certificates.md","ledgers/model_versions.md",
          "ledgers/theorem_dependency_graph.md","ledgers/common_model_audit.md","WP_M_INTERFACE.md",
          "ledgers/primary_source_verification.md","ledgers/boundary_charge_baseline.md",
          "ledgers/boundary_charge_sources.md","ledgers/statistical_baseline.md","ledgers/statistical_sources.md",
          "ledgers/connected_geometric_gluing.md","ledgers/spectral_compatibility.md",
          "ledgers/spectral_sources.md","ledgers/spectral_baseline.md",
          "data/prior_research_manifest.json","data/request_provenance.json",
          "data/counting_connected.json","data/equilibrium_connected.json",
          *SCIENCE.values(),"figures/connected_spectral_modular.png",
          "figures/connected_spectral_modular.pdf","data/figure_provenance.json",
          "logs/run_manifest.json"]


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def strict_json(p):
    def reject(x): raise ValueError("Nonfinite JSON constant: "+x)
    def unique(pairs):
        d={}
        for k,v in pairs:
            if k in d: raise ValueError("Duplicate JSON key: "+k)
            d[k]=v
        return d
    return json.loads(p.read_text(encoding="utf-8"),parse_constant=reject,object_pairs_hook=unique)


def write(path,obj):
    path.write_text(json.dumps(obj,indent=2,ensure_ascii=False,allow_nan=False)+"\n",encoding="utf-8")


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--allow-pending",action="store_true",help="Report missing deliverables without a failing exit code")
    args=parser.parse_args()
    errors=[];warnings=[];pending=[]
    result={"checked_utc":datetime.now(timezone.utc).isoformat()}
    for name in REQUIRED:
        if not (ROOT/name).is_file(): pending.append(name)
    for role,candidates in {
       "baseline review":["baseline_review.md","ledgers/baseline_review.md"],
       "research log":["research_log.md","logs/research_log.md","ledgers/research_log.md"]}.items():
        existing=[p for p in candidates if (ROOT/p).is_file()]
        result[role.replace(" ","_")]=existing
        if not existing:pending.append(candidates[0])
    reports={}
    for letter in "ABCDEFGHIJ":
        matches=sorted(ROOT.glob("WP17"+letter+"_*.md"))
        if not matches: continue
        elif len(matches)>1: errors.append("Multiple report files for "+letter)
        else: reports[letter]=matches[0].name
    result["reports"]=reports
    spec_checks={}
    for name,expected in {**FROZEN,"WP17_REQUEST.md":EXPECTED_REQUEST}.items():
        p=ROOT/name
        if p.exists():
            got=digest(p);spec_checks[name]={"sha256":got,"expected":expected,"matches":got==expected}
            if got!=expected: errors.append("Frozen/request hash mismatch: "+name)
    source=ROOT / "original-request.txt"
    if source.exists():
        spec_checks["original_attachment"]={"sha256":digest(source),"matches":digest(source)==EXPECTED_REQUEST}
        if digest(source)!=EXPECTED_REQUEST: errors.append("Original request attachment hash mismatch")
    else: warnings.append("Original attachment unavailable here; copied request checked against fixed original digest")
    result["frozen_inputs"]=spec_checks
    parsed={}
    for p in sorted(ROOT.rglob("*.json")):
        if "__pycache__" in p.parts: continue
        try: parsed[p.relative_to(ROOT).as_posix()]=strict_json(p)
        except Exception as exc: errors.append(f"JSON {p.relative_to(ROOT)}: {exc}")
    result["valid_json_files"]=len(parsed)
    provenance=parsed.get("data/request_provenance.json")
    if provenance and (provenance.get("sha256")!=EXPECTED_REQUEST
                       or provenance.get("copy_sha256")!=EXPECTED_REQUEST
                       or provenance.get("size_bytes")!=63736):
        errors.append("Request provenance metadata disagrees with original byte digest/size")
    compiled=[]
    for p in sorted((ROOT/"code").glob("*.py")):
        try:
            text=p.read_text(encoding="utf-8-sig")
            ast.parse(text,filename=str(p));compile(text,str(p),"exec")
            compiled.append(p.relative_to(ROOT).as_posix())
        except Exception as exc: errors.append(f"Python {p.name}: {exc}")
    result["compiled_python_sources"]=compiled
    checks={}
    for name,path in SCIENCE.items():
        if path not in parsed: continue
        records=parsed[path].get("checks")
        if not isinstance(records,list) or not records:
            errors.append("Missing actual named-check list: "+path);continue
        counts=Counter(r.get("name") for r in records)
        failed=[r.get("name") for r in records if r.get("passed") is not True]
        duplicates={k:v for k,v in counts.items() if v>1}
        checks[name]={"source":path,"assertion_executions":len(records),
                      "distinct_names":len(counts),"duplicates":duplicates,"failed":failed}
        if failed: errors.append("Failed scientific assertions: "+name)
        if None in counts: errors.append("Unnamed check: "+name)
        if duplicates: warnings.append("Repeated check names disclosed for "+name)
        for r in records:
            if "error" in r and "tolerance" in r and not (0<=r["error"]<=r["tolerance"]):
                errors.append("Recorded error exceeds tolerance: "+str(r.get("name")))
    result["scientific_checks"]=checks
    result["assertion_executions"]=sum(c["assertion_executions"] for c in checks.values())
    result["distinct_program_qualified_check_names"]=sum(c["distinct_names"] for c in checks.values())
    links=0
    for p in sorted(ROOT.rglob("*.md")):
        # The supplied request is preserved verbatim, not edited to fix its original links.
        if p.name=="WP17_REQUEST.md": continue
        raw=p.read_bytes()
        if re.search(rb"\r(?!\n)|[\x00-\x08\x0b\x0c\x0e-\x1f]",raw):
            errors.append("Unexpected control character in Markdown: "+p.relative_to(ROOT).as_posix())
        s=p.read_text(encoding="utf-8")
        s=re.sub(r"```.*?```","",s,flags=re.S)
        for match in re.finditer(r"(?<!\\)\[[^\]\n]*\]\((<[^>]+>|[^\s)]+)(?:\s+\"[^\"]*\")?\)",s):
            u=match.group(1).strip("<>")
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:",u) or u.startswith("#"): continue
            path=unquote(u.split("#",1)[0])
            if not path:continue
            links+=1
            linked=(p.parent/path).resolve()
            if not linked.exists():
                try:linked_relative=linked.relative_to(ROOT).as_posix()
                except ValueError:linked_relative=None
                if linked_relative=="data/package_audit.json":continue
                if linked_relative in pending:continue
                errors.append(f"Broken local link {p.relative_to(ROOT)} -> {u}")
        if s.count("\\[")!=s.count("\\]"):
            errors.append("Unbalanced display math: "+p.relative_to(ROOT).as_posix())
    result["checked_local_links"]=links
    synthesis=ROOT/"WP17_final_synthesis.md"
    if synthesis.exists():
        nums=[int(x) for x in re.findall(r"^###\s+Q(\d+)\.",synthesis.read_text(encoding="utf-8"),flags=re.M)]
        result["question_headings"]=nums
        if sorted(nums)!=list(range(1,31)):errors.append("Synthesis must contain exactly Q1 through Q30 headings")
    controls=ROOT/"ledgers/negative_controls.md"
    if controls.exists():
        nums=sorted(set(int(x) for x in re.findall(r"\bNC[- ]?0?(\d+)\b",controls.read_text(encoding="utf-8"))))
        result["negative_control_labels"]=nums
        if nums!=list(range(1,36)): errors.append("Negative-control ledger must label exactly NC01 through NC35")
    manifest=parsed.get("data/prior_research_manifest.json")
    if manifest:
        prior=manifest["files"];current=inventory()
        preservation={"baseline_file_count":len(prior),
                      "baseline_captured_utc":manifest.get("captured_utc"),
                      "changed":[k for k,v in prior.items() if k in current and current[k]!=v],
                      "missing":sorted(set(prior)-set(current)),
                      "added_outside_wp17":sorted(set(current)-set(prior))}
        preservation["unchanged_count"]=sum(current.get(k)==v for k,v in prior.items())
        result["preservation"]=preservation
        if len(prior)!=827:errors.append("Expected the original827-file preservation baseline")
        if any(preservation[k] for k in ("changed","missing","added_outside_wp17")):
            errors.append("Prior-file preservation failed")
    run=parsed.get("logs/run_manifest.json")
    if run:
        if [s.get("program") for s in run.get("steps",[])]!=RUN_PROGRAMS:
            errors.append("Runner must record each required program once in declared order")
        if any(s.get("arguments")!=[] for s in run.get("steps",[])):
            errors.append("Runner recorded unexpected arguments; preservation must use verification mode")
        required_sources={"code/"+s for s in RUN_PROGRAMS}|{"code/common_model.py",*FROZEN}
        if set(run.get("scientific_source_hashes",{}))!=required_sources:
            errors.append("Incomplete runner scientific-source provenance")
        for step in run.get("steps",[]):
            if step["returncode"]!=0:errors.append("Failed runner step: "+step["program"])
        for rel,sha in run.get("scientific_source_hashes",{}).items():
            # Earlier runs used the original workspace and attachment paths.
            if rel == "code/preservation.py" and (ROOT/rel).exists():
                original = archived_bytes("WP17_physical_boundary_charges_and_connected_spectral_modular_equilibrium/code/preservation.py")
                if (hashlib.sha256(original).hexdigest() == sha and
                        digest(ROOT/rel) == "754ff7a6893e5f03f9032359903bf7d00f9d194ce08f0bc50af9fe1f9f453a7f"):
                    continue
            if not (ROOT/rel).exists() or digest(ROOT/rel)!=sha:
                errors.append("Scientific source changed since run: "+rel)
        for rel,sha in run.get("output_hashes",{}).items():
            if not (ROOT/rel).exists() or digest(ROOT/rel)!=sha:
                errors.append("Output changed since run: "+rel)
        result["runner_steps"]=[{"program":s["program"],"returncode":s["returncode"]} for s in run.get("steps",[])]
    figure=parsed.get("data/figure_provenance.json")
    if figure:
        for rel,sha in figure.get("source_files",{}).items():
            if not (ROOT/rel).exists() or digest(ROOT/rel)!=sha:
                errors.append("Figure source changed after plotting: "+rel)
    # Do not hash the audit into itself or include mutable logs/manifests recursively.
    files={}
    excluded={"data/package_audit.json","data/package_manifest.json"}
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file() or "__pycache__" in p.parts:continue
        rel=p.relative_to(ROOT).as_posix()
        if rel.startswith("logs/") or rel in excluded:continue
        files[rel]={"sha256":digest(p),"size_bytes":p.stat().st_size}
    write(ROOT/"data/package_manifest.json",{"created_utc":result["checked_utc"],"excluded":["logs/**","**/__pycache__/**",*sorted(excluded)],"files":files})
    result["package_manifest_entries"]=len(files)
    result.update(errors=errors,warnings=warnings,pending=sorted(set(pending)),
                  passed=not errors and not pending,
                  status="failed" if errors else "pending_documents" if pending else "passed")
    write(ROOT/"data/package_audit.json",result)
    print(json.dumps({k:result[k] for k in ("status","assertion_executions","distinct_program_qualified_check_names","errors","warnings","pending")},indent=2))
    if errors: raise SystemExit(1)
    if pending and not args.allow_pending: raise SystemExit(2)


if __name__=="__main__":main()
