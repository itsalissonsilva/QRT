"""Selected Final-only statistical reproduction; no preceding program is executed.
Run from any directory: python code/reproduce_statistical.py
Dependencies: numpy, scipy. Fixtures and their SHA-256 values are shipped locally.
"""
from pathlib import Path
import hashlib
import importlib.util
import json
import sys
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
FIX=ROOT/"code"/"fixtures"
CHECKS=[]

def check(name,value,tol=1e-9):
    if name in {c["name"] for c in CHECKS}: raise AssertionError(name)
    error=float(abs(value))
    CHECKS.append(dict(name=name,error=error,tolerance=tol,passed=error<=tol))
    if error>tol: raise AssertionError((name,error,tol))

def main():
    for item in json.loads((ROOT/"data"/"statistical_fixture_manifest.json").read_text()):
        path=ROOT/Path(item["fixture"].replace("\\","/"))
        digest=hashlib.sha256(path.read_bytes()).hexdigest()
        check("fixture hash "+path.name,int(digest!=item["sha256"]),0)
    sys.path.insert(0,str(FIX/"wp17"))
    from common_model import build_model,reduce_diagonal,quotient,hs_norm,exact_constraint_rank,REGIONS
    models=[]
    for version in [2,1]:
        m=build_model(version)
        bg=m.pull_g(-np.log(m.pg)); bm=m.pull_m(-np.log(m.pm))
        area=m.pull_g(m.area)
        r,_=quotient(m.diagonal(bg-area/m.tile_area),m.constraints())
        s,_=quotient(m.diagonal(bg+bm),m.constraints())
        check(f"v{version} global area quotient",hs_norm(r),1e-8)
        check(f"v{version} global compensation quotient",hs_norm(s),1e-8)
        check(f"v{version} charge area identity",max(abs(m.area-m.tile_area*m.ng)))
        rows=[]
        for region in REGIONS:
            pg,gl,gi=reduce_diagonal(m.pg,m.gslots,region)
            pm,ml,mi=reduce_diagonal(m.pm,m.mslots,region)
            bgr=m.pull_g(-np.log(pg)[gi]); bmr=m.pull_m(-np.log(pm)[mi])
            ar=m.tile_area*m.pull_g((m.gslots[:,list(region)]!=0).sum(axis=1))
            row={"region":[i+1 for i in region],"domains":{}}
            for domain in ["global","charges","common"]:
                cons=m.constraints(domain)
                ra,rank=quotient(m.diagonal(bgr-ar/m.tile_area),cons)
                rc,_=quotient(m.diagonal(bgr+bmr),cons)
                row["domains"][domain]={"area":hs_norm(ra),"compensation":hs_norm(rc),
                    "rank":rank,"tangent_dimension":m.dim**2-rank}
                check(f"v{version} R{region} {domain} exact rank",rank-exact_constraint_rank(m,domain),0)
                if domain=="common":
                    check(f"v{version} R{region} common area",hs_norm(ra),1e-8)
                    if version==2: check(f"v{version} R{region} common compensation",hs_norm(rc),1e-8)
                if domain=="charges":
                    check(f"v{version} R{region} omitted seams leave defect",int(hs_norm(ra)<1),0)
            # Explicit normalized diagonal growth tangent, selected independently of entropy.
            x=np.zeros(m.dim)
            if version==2:
                for k,bits in enumerate(m.mslots):
                    if bits[2]: continue
                    source=bits.copy(); source[2]=1
                    otherweight=m.pm[k]/(1/(1+np.exp(-1)))
                    for first in (0,1):
                        x[m.index((first,0,0),bits)]+=otherweight/2
                        x[m.index((first,0),source)]-=otherweight/2
            else:
                empty=np.zeros(5,dtype=int); particle=empty.copy();particle[2]=1
                for first in (0,1):
                    x[m.index((first,0,0),empty)]+=.5
                    x[m.index((first,0),particle)]-=.5
            for ci,c in enumerate(m.constraints("common")):
                check(f"v{version} R{region} path budget{ci}",c.diagonal()@x)
            expected=0 if version==2 else -np.log1p(np.exp(-1))
            slope=float((bgr+bmr)@x)
            check(f"v{version} R{region} exact path compensation",slope-expected)
            check(f"v{version} R{region} positive area response",ar@x-m.tile_area)
            radius=float(np.min(m.prob[abs(x)>0]/abs(x[abs(x)>0])))
            row["growth_path"]={"dS_G":float(bgr@x),"dS_M":float(bmr@x),
                "dA":float(ar@x),"compensation":slope,"positive_radius":radius}
            rows.append(row)
        models.append({"version":version,"dimension":m.dim,"global_area_residual":hs_norm(r),
            "global_compensation_residual":hs_norm(s),"regions":rows})
    spec=importlib.util.spec_from_file_location("final_wp16_exact",FIX/"wp16_exact.py")
    exact=importlib.util.module_from_spec(spec);spec.loader.exec_module(exact)
    certificate=exact.exact_ratio_certificate()
    for c in exact.CHECKS:
        check("WP16 "+c["name"],c["error"],c["tolerance"])
    # Elementary actual-replica counterexample, independent of numerical fitting.
    d=3;w=2;n=2
    check("same ordinary Z1",d*w-sum([w]*d),0)
    check("different replica Z2",int((d*w)**n==d*w**n),0)
    result={"scope":"Selected decisive reproductions, not rerun of all historical diagnostics",
        "WP17":models,"WP16_exact_area_obstruction":certificate,
        "replica_control":{"dimension":d,"weight":w,"Z1":d*w,
            "scalar_Z2":(d*w)**2,"multiplicity_Z2":d*w*w,
            "scalar_entropy":0,"multiplicity_entropy":float(np.log(d))},
        "checks":CHECKS,"passed":True}
    out=ROOT/"data"/"statistical_reproduction.json"
    out.write_text(json.dumps(result,indent=2),encoding="utf-8")
    print(json.dumps({"passed":True,"distinct_checks":len(CHECKS),"output":str(out)}))

if __name__=="__main__": main()

