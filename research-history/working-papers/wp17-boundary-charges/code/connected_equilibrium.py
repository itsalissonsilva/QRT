"""Frozen WP17 connected-interface tests. Run directly; imports do not write."""
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply
from common_model import (build_model, L, LAMBDA, REGIONS, ENDPOINTS, entropy,
                          log_matrix, hs_norm, quotient, local_map,
                          reduce_diagonal, reduce_matrix, exact_constraint_rank)

ROOT=Path(__file__).resolve().parents[1]
CHECKS=[]


def check(name,error,tolerance=1e-9):
    if any(c["name"]==name for c in CHECKS):
        raise AssertionError("Duplicate check name: "+name)
    error=float(abs(error))
    CHECKS.append({"name":name,"error":error,"tolerance":tolerance,"passed":error<=tolerance})
    if error>tolerance: raise AssertionError((name,error,tolerance))


def commutator(h,values):
    diagonal=sparse.diags(np.asarray(values,dtype=float))
    return 1j*(h@diagonal-diagonal@h)


def regional_data(model,region):
    pg,gl,gm=reduce_diagonal(model.pg,model.gslots,region)
    pm,ml,mm=reduce_diagonal(model.pm,model.mslots,region)
    ng=np.array([sum(c!=0 for c in w) for w in gl])
    nm=np.array([sum(w) for w in ml])
    kg=-np.log(pg);km=-np.log(pm)
    bg=model.pull_g(kg[gm]);bm=model.pull_m(km[mm])
    ar=model.tile_area*model.pull_g((model.gslots[:,region]!=0).sum(axis=1))
    exterior=[i for i in range(L) if i not in region]
    compat=[]
    for i in range(len(gl)):
        compat.append(frozenset(tuple(map(int,row[exterior])) for row in model.gslots[gm==i]))
    classes={}
    for i,c in enumerate(compat): classes.setdefault(c,[]).append(i)
    blocks=list(classes.values())
    # Membership of matrix units is decided by allowed exterior states, not weights.
    for block_id,block in enumerate(blocks):
        check(f"v{model.version} R{region} physical algebra compatibility block{block_id}",
              max(int(compat[i]!=compat[block[0]]) for i in block),0)
    completion=[]
    for i in range(len(gl)):
        completion.append(sum(np.exp(-LAMBDA*sum(c!=0 for c in e)) for e in compat[i]))
    completion=np.array(completion)
    zg=np.exp(-LAMBDA*model.ng).sum()
    check(f"v{model.version} R{region} completion formula",
          np.max(np.abs(kg-(LAMBDA*ng-np.log(completion)+np.log(zg)))))
    endpoints={}
    for i,w in enumerate(gl): endpoints.setdefault((w[0],w[-1]),[]).append(i)
    for endpoint,inds in endpoints.items():
        check(f"v{model.version} R{region} endpoint support suffices {endpoint}",
              max(int(compat[i]!=compat[inds[0]]) for i in inds),0)
    return {"pg":pg,"pm":pm,"glabels":gl,"mlabels":ml,"gmap":gm,"mmap":mm,
            "kg":kg,"km":km,"bg":bg,"bm":bm,"ar":ar,"ng":ng,"nm":nm,
            "compat":compat,"blocks":blocks,"endpoints":endpoints,
            "completion":completion}


def coherent_algebra_control(model,region,info):
    """A physical state can distinguish extension entropy from local algebra entropy."""
    for i in range(len(info["glabels"])):
        for j in range(i):
            shared=info["compat"][i]&info["compat"][j]
            if shared and info["compat"][i]!=info["compat"][j]:
                out=np.zeros((len(info["glabels"]),)*2)
                out[i,i]=out[j,j]=out[i,j]=out[j,i]=.5
                pinched=np.zeros_like(out)
                for block in info["blocks"]:
                    pinched[np.ix_(block,block)]=out[np.ix_(block,block)]
                check("literal regional versus physical algebra entropy gap",
                      entropy(pinched)-entropy(out)-np.log(2))
                return {"region":[i+1 for i in region],
                        "local_states":[info["glabels"][i],info["glabels"][j]],
                        "common_exterior":next(iter(shared)),
                        "extension_entropy":entropy(out),"algebra_entropy":entropy(pinched),
                        "interpretation":"Compression is an operator system; completion-support blocks form the constraint-preserving algebra."}
    raise AssertionError("Expected coherent algebra distinction")


def shared_path(model,color):
    """A common reservoir-compatible tangent for both specified overlaps."""
    x=np.zeros(model.dim)
    if model.version==2:
        for mi,m in enumerate(model.mslots):
            if m[2]: continue
            exterior_weight=np.exp(-LAMBDA*(m.sum()))/(1+np.exp(-LAMBDA))**4
            before=m.copy();before[2]=1
            for first in (0,1):
                a=model.index((first,0),before)
                b=model.index((first,0,color),m)
                x[b]+=.5*exterior_weight;x[a]-=.5*exterior_weight
    else:
        before=np.zeros(L,dtype=int);before[2]=1
        for first in (0,1):
            x[model.index((first,0,color),np.zeros(L,dtype=int))]+=.5
            x[model.index((first,0),before)]-=.5
    return x


def extension_certificate(model,region,info,paths):
    """Explicit diagonal action of CP seam-block reservoir Kraus maps.

    Each Kraus map appends one exterior configuration to a local basis vector,
    multiplied by sqrt(its conditional reservoir probability). Coherences within
    the same seam block are retained; different seam blocks are pinched.
    """
    if model.version!=2: raise ValueError("Product local matter reservoir only")
    ext=[i for i in range(L) if i not in region]
    gl=info["glabels"];ml=info["mlabels"]
    dg=len(gl);dm=len(ml)
    glo={tuple(w):i for i,w in enumerate(model.gslots)}
    mlo={tuple(w):i for i,w in enumerate(model.mslots)}
    def combine(local,outside):
        row=np.zeros(L,dtype=int)
        row[list(region)]=local;row[ext]=outside
        return tuple(row)
    m_ext=sorted(set(tuple(w[ext]) for w in model.mslots))
    zm=sum(np.exp(-LAMBDA*sum(w)) for w in m_ext)
    maps=[]
    for _,gis in info["endpoints"].items():
        compatible=info["compat"][gis[0]]
        zg=sum(np.exp(-LAMBDA*sum(c!=0 for c in e)) for e in compatible)
        for eg in compatible:
            for em in m_ext:
                weight=np.exp(-LAMBDA*(sum(c!=0 for c in eg)+sum(em)))/(zg*zm)
                rows=[];cols=[]
                for gi in gis:
                    gfull=glo[combine(gl[gi],eg)]
                    for mi in range(dm):
                        mfull=mlo[combine(ml[mi],em)]
                        rows.append(gfull*model.dm+mfull);cols.append(gi*dm+mi)
                maps.append((np.array(rows),np.array(cols),weight))
    trace_pres=np.zeros(dg*dm)
    ref=np.kron(info["pg"],info["pm"])
    extended=np.zeros(model.dim)
    pulled_k=np.zeros(dg*dm)
    global_k=-np.log(model.prob)
    for rows,cols,w in maps:
        trace_pres[cols]+=w
        extended[rows]+=w*ref[cols]
        pulled_k[cols]+=w*global_k[rows]
    check(f"R{region} Kraus trace preservation",np.max(abs(trace_pres-1)))
    check(f"R{region} extension returns same reference",np.max(abs(extended-model.prob)))
    path_errors=[]
    for color,x in enumerate(paths):
        xjoint=x.reshape(model.dg,model.dm)
        xr=np.zeros((dg,dm))
        for gi in range(model.dg):
            for mi in range(model.dm):
                xr[info["gmap"][gi],info["mmap"][mi]]+=xjoint[gi,mi]
        ex=np.zeros(model.dim)
        for rows,cols,w in maps: ex[rows]+=w*xr.ravel()[cols]
        error=float(np.max(abs(ex-x)))
        check(f"R{region} path{color} is same parent reservoir extension",error)
        path_errors.append(error)
    defect=pulled_k+np.log(ref)
    for endpoint,gis in info["endpoints"].items():
        ids=np.array([gi*dm+mi for gi in gis for mi in range(dm)])
        check(f"R{region} extension defect is physical seam function {endpoint}",np.ptp(defect[ids]))
    return {"kraus_count":len(maps),"regional_dimension":dg*dm,
            "trace_preservation_error":float(np.max(abs(trace_pres-1))),
            "reference_reconstruction_error":float(np.max(abs(extended-model.prob))),
            "same_parent_path_errors":path_errors,
            "defect_range":[float(defect.min()),float(defect.max())],
            "domain":"Endpoint-state block algebra; fixed external conditional reservoirs."}


def physical_gibbs(model):
    """Exact block evaluation of exp(-H), distinct from exp(-Q)."""
    tau=np.zeros((model.dim,model.dim))
    eigenweights=[]
    for charge in sorted(set(model.q)):
        inds=np.flatnonzero(model.q==charge)
        block=model.h[inds][:,inds].toarray()
        vals,vecs=np.linalg.eigh(block)
        tau[np.ix_(inds,inds)]=(vecs*np.exp(-vals))@vecs.T
        eigenweights.extend(np.exp(-vals))
    partition=np.trace(tau)
    tau/=partition
    ag,am=model.marginals(tau)
    bg=sparse.kron(sparse.csr_matrix(-log_matrix(ag)),sparse.eye(model.dm),format="csr")
    bm=sparse.kron(sparse.eye(model.dg),sparse.csr_matrix(-log_matrix(am)),format="csr")
    residual,_=quotient(bg+bm,model.constraints())
    area_residual,_=quotient(bg-(LAMBDA/model.tile_area)*model.diagonal(model.pull_g(model.area)),
                             model.constraints())
    mutual=entropy(ag)+entropy(am)-entropy(np.array(eigenweights)/partition)
    check("true Gibbs joint gradient in physical H span",
          max(np.max(abs(-log_matrix(tau[np.ix_(inds,inds)])-
                         model.h[inds][:,inds].toarray()-np.log(partition)*np.eye(len(inds))))
              for charge in sorted(set(model.q))
              for inds in [np.flatnonzero(model.q==charge)]),1e-7)
    norm=hs_norm(residual)
    if norm<1e-5: raise AssertionError("Expected interacting reference defect")
    tangent=residual.toarray()/norm
    positive_radius=float(min(eigenweights)/partition/2)
    # ||tangent||op <= ||tangent||HS = 1, so this interval is conservative.
    dxg,dxm=model.marginals(tangent)
    step=positive_radius/10
    fd=(entropy(ag+step*dxg)+entropy(am+step*dxm)-
        entropy(ag-step*dxg)-entropy(am-step*dxm))/(2*step)
    check("true Gibbs positive tangent marginal derivative",fd-norm,3e-6)
    for i,c in enumerate(model.constraints()):
        check("true Gibbs tangent independent budget "+str(i),
              float(c.multiply(tangent.T).sum().real),2e-8)
    return {"state":"actual exp(-H)/Tr exp(-H)","mutual_information":mutual,
            "marginal_sum_quotient_residual":norm,
            "area_coefficient_one_over_a_residual":hs_norm(area_residual),
            "positive_tangent_radius":positive_radius,"marginal_derivative_finite_difference":fd}


def trajectory(model):
    before=np.zeros(L,dtype=int);before[2]=1
    a=model.index((0,0),before);b=model.index((0,0,0),np.zeros(L,dtype=int))
    tprep=.2*min(model.prob[a],model.prob[b])
    vectors=np.zeros((model.dim,2),complex);vectors[a,0]=1;vectors[b,1]=1
    evol=expm_multiply(-1j*model.h,vectors,start=0,stop=8,num=33,endpoint=True,traceA=-1j*model.q.sum())
    rows=[]
    for time,uv in zip(np.linspace(0,8,33),evol):
        populations=model.prob+tprep*(abs(uv[:,1])**2-abs(uv[:,0])**2)
        energy=float(model.prob@model.q+tprep*
                     (np.vdot(uv[:,1],model.h@uv[:,1])-np.vdot(uv[:,0],model.h@uv[:,0])).real)
        rows.append({"time":float(time),"mean_area":float(populations@model.pull_g(model.area)),
                     "mean_NG":float(populations@model.pull_g(model.ng)),
                     "mean_Q":float(populations@model.q),"mean_H":energy})
    amplitude=np.ptp([row["mean_area"] for row in rows])
    if amplitude<1e-7: raise AssertionError("No physical area exchange")
    check("unitary trajectory conserved total charge",np.ptp([row["mean_Q"] for row in rows]))
    check("unitary trajectory conserved physical Hamiltonian",np.ptp([row["mean_H"] for row in rows]))
    return {"preparation_step":float(tprep),"area_amplitude":float(amplitude),"rows":rows,
            "scope":"Off-equilibrium motion demonstrates exchange; the equilibrium reference is stationary."}


def evaluate(version):
    model=build_model(version)
    prefix=f"v{version}"
    check(prefix+" geometry charge area identity",np.max(abs(model.area-model.tile_area*model.ng)))
    check(prefix+" total U1 conservation",hs_norm(commutator(model.h,model.q)))
    check(prefix+" reference stationarity",hs_norm(model.h@model.diagonal(model.prob)-model.diagonal(model.prob)@model.h))
    bg=model.pull_g(-np.log(model.pg));bm=model.pull_m(-np.log(model.pm))
    ra,rank=quotient(model.diagonal(bg-(LAMBDA/model.tile_area)*model.pull_g(model.area)),model.constraints())
    rs,_=quotient(model.diagonal(bg+bm),model.constraints())
    check(prefix+" complete global area quotient",hs_norm(ra),1e-8)
    check(prefix+" complete global compensation quotient",hs_norm(rs),1e-8)
    check(prefix+" global constraint rank exact integer elimination",
          rank-exact_constraint_rank(model,"global"),0)
    infos=[regional_data(model,list(r)) for r in REGIONS]
    regional=[]
    for r,info in zip(REGIONS,infos):
        flux=commutator(model.h,model.regional_q(list(r)))
        mean_flux=float(np.dot(model.prob,flux.diagonal()).real)
        check(prefix+f" R{r} reference mean flux",mean_flux)
        entry={"region":[i+1 for i in r],"physical_algebra_block_dimensions":[len(b) for b in info["blocks"]],
               "slot_extension_dimension":len(info["glabels"]),
               "geometric_completion_values":info["completion"].tolist(),
               "matter_excitation_modular_coefficient":float(np.mean(info["km"][info["nm"]==1])-info["km"][info["nm"]==0][0]),
               "flux_operator_HS_norm":hs_norm(flux),
               "reference_mean_flux":mean_flux,"quotients":{}}
        if entry["flux_operator_HS_norm"]<1e-8: raise AssertionError("Flux was incorrectly frozen")
        for domain in ("global","charges","common"):
            cons=model.constraints(domain)
            ar,crank=quotient(model.diagonal(info["bg"]-LAMBDA/model.tile_area*info["ar"]),cons)
            sr,_=quotient(model.diagonal(info["bg"]+info["bm"]),cons)
            check(prefix+f" R{r} {domain} exact constraint rank",
                  crank-exact_constraint_rank(model,domain),0)
            entry["quotients"][domain]={"area":hs_norm(ar),"compensation":hs_norm(sr),
                                        "constraint_rank":crank,"real_quantum_tangent_dimension":model.dim**2-crank}
            if domain=="common":
                check(prefix+f" R{r} common-domain area",hs_norm(ar),1e-8)
                if version==2: check(prefix+f" R{r} common-domain compensation",hs_norm(sr),1e-8)
        regional.append(entry)
    paths=[]
    for color in (0,1):
        x=shared_path(model,color)
        for ci,c in enumerate(model.constraints("common")):
            check(prefix+f" path{color} independent budget {ci}",abs(c.diagonal()@x),1e-9)
        nonzero=abs(x)>0
        tmax=float(np.min(model.prob[nonzero]/abs(x[nonzero])))
        step=min(1e-5,tmax/100)
        plus=model.prob+step*x;minus=model.prob-step*x
        dg=model.dg;dm=model.dm
        fdg=(entropy(plus.reshape(dg,dm).sum(axis=1))-entropy(minus.reshape(dg,dm).sum(axis=1)))/(2*step)
        fdm=(entropy(plus.reshape(dg,dm).sum(axis=0))-entropy(minus.reshape(dg,dm).sum(axis=0)))/(2*step)
        check(prefix+f" path{color} global geometric entropy first law",fdg-LAMBDA,1e-7)
        check(prefix+f" path{color} global matter compensation",fdm+LAMBDA,1e-7)
        item={"color":color,"positivity_radius":tmax,"dS_G":float(bg@x),"dS_M":float(bm@x),
              "dA":float(model.pull_g(model.area)@x),"local":[]}
        for r,info in zip(REGIONS,infos):
            xp=x.reshape(model.dg,model.dm)
            xg=xp.sum(axis=1);xm=xp.sum(axis=0)
            dxgr=np.bincount(info["gmap"],weights=xg,minlength=len(info["pg"]))
            dxmr=np.bincount(info["mmap"],weights=xm,minlength=len(info["pm"]))
            fdgr=(entropy(info["pg"]+step*dxgr)-entropy(info["pg"]-step*dxgr))/(2*step)
            fdmr=(entropy(info["pm"]+step*dxmr)-entropy(info["pm"]-step*dxmr))/(2*step)
            check(prefix+f" path{color} R{r} geometry finite difference",fdgr-float(info["bg"]@x),1e-7)
            check(prefix+f" path{color} R{r} matter finite difference",fdmr-float(info["bm"]@x),1e-7)
            item["local"].append({"region":[i+1 for i in r],"dS_G":float(info["bg"]@x),
                                  "dS_M":float(info["bm"]@x),"dA":float(info["ar"]@x),
                                  "compensation_residual":float((info["bg"]+info["bm"])@x)})
            if version==1:
                expected=-np.log1p((L-len(r))*np.exp(-LAMBDA))
                check(prefix+f" path{color} R{r} exact capacity obstruction",float((info["bg"]+info["bm"])@x)-expected)
        paths.append(item)
    x0=shared_path(model,0);x1=shared_path(model,1)
    if np.linalg.matrix_rank(np.stack([x0,x1]))!=2: raise AssertionError("Paths are not independent")
    result={"version":version,"dimensions":{"G":model.dg,"M":model.dm,"joint":model.dim},
            "reference":"exp(-Q)/Z; lambda=1 independently frozen","tile_area":model.tile_area,
            "global_area_quotient":hs_norm(ra),"global_compensation_quotient":hs_norm(rs),
            "global_constraint_rank":rank,"global_quantum_tangent_dimension":model.dim**2-rank,
            "regions":regional,"common_parent_paths":paths,
            "physical_region_convention":"Literal slot extension and independently derived completion-support local algebra; first derivatives coincide at diagonal reference."}
    seam_controls=[]
    for ri,(before_word,after_word,expected) in enumerate([
            ((0,0,0,0),(0,0,0,1),np.log((1+2*np.exp(-LAMBDA))/(1+np.exp(-LAMBDA)))),
            ((0,0),(0,1),np.log(2.0))]):
        witness=np.zeros(model.dim)
        witness[model.index(after_word,np.zeros(L,dtype=int))]=1
        witness[model.index(before_word,np.zeros(L,dtype=int))]=-1
        for ci,c in enumerate(model.constraints("charges")):
            check(prefix+f" seam witness R{ri+1} charge budget {ci}",float(c.diagonal()@witness))
        slope=float(infos[ri]["bg"]@witness)
        check(prefix+f" seam witness R{ri+1} exact entropy defect",slope-expected)
        check(prefix+f" seam witness R{ri+1} fixed area",float(infos[ri]["ar"]@witness),1e-12)
        seam_controls.append({"region":[i+1 for i in REGIONS[ri]],"before_word":before_word,
                              "after_word":after_word,"dS_G":slope,"dA":0.0,
                              "exact_expression":"log((1+2e^-lambda)/(1+e^-lambda))" if ri==0 else "log(2)",
                              "scope":"Preserves global and regional charges and mean H; changes physical seam flavor."})
    result["seam_negative_controls"]=seam_controls
    if version==2:
        result["coherent_algebra_control"]=coherent_algebra_control(model,list(REGIONS[0]),infos[0])
        result["extensions"]=[extension_certificate(model,list(r),info,[x0,x1]) for r,info in zip(REGIONS,infos)]
        result["true_interacting_Gibbs"]=physical_gibbs(model)
        result["actual_exchange"]=trajectory(model)
    return result


def main():
    out=ROOT/"data";out.mkdir(exist_ok=True)
    result={"principal_v2":evaluate(2),"capacity_comparison_v1":evaluate(1)}
    (out/"equilibrium_connected.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    (out/"equilibrium_validation.json").write_text(json.dumps({"checks":CHECKS,"passed":all(c["passed"] for c in CHECKS)},indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"named_checks":len(CHECKS),"all_passed":True,
                      "v2_common_quotients":[r["quotients"]["common"] for r in result["principal_v2"]["regions"]],
                      "v1_local_path_residuals":[r["compensation_residual"] for r in result["capacity_comparison_v1"]["common_parent_paths"][0]["local"]]},indent=2))


if __name__=="__main__": main()
