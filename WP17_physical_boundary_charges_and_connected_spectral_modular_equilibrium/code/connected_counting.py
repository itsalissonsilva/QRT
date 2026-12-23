"""Physical legal-word counting for frozen WP17; no output on import."""
from pathlib import Path
from math import sqrt,log,exp,floor,ceil
import json
import numpy as np
from common_model import legal_words,L,LAMBDA
from connected_geometry import strip_geometry

ROOT=Path(__file__).resolve().parents[1]
CHECKS=[]


def check(name,error,tol=1e-9):
    error=float(abs(error))
    CHECKS.append({"name":name,"error":error,"tolerance":tol,"passed":error<=tol})
    if error>tol: raise AssertionError((name,error,tol))


def counts(nmax):
    g=[1,2]
    for n in range(2,nmax+1): g.append(g[-1]+g[-2])
    return g[:nmax+1]


def resolved_shell(center,a,g,width):
    ns=np.arange(max(0,ceil((center-width)/a)),min(len(g)-1,floor((center+width)/a))+1)
    areas=a*ns;y=areas-center
    inside=abs(y)<width
    ns=ns[inside];areas=areas[inside];y=y[inside]
    u=y/width
    psi=(1-u*u)**3
    dpsi=-6*u*(1-u*u)**2/width
    multiplicities=np.array([g[n] for n in ns],dtype=float)
    w=multiplicities*psi
    wp=-multiplicities*dpsi
    total=w.sum();totalp=wp.sum()
    v=(w*np.log(psi)).sum()
    vp=(wp*(np.log(psi)+1)).sum()
    s=log(total)-v/total
    sp=totalp/total-vp/total+v*totalp/total**2
    mean=(w*areas).sum()/total
    meanp=(wp*areas).sum()/total-mean*totalp/total
    return {"entropy":float(s),"mean_area":float(mean),"entropy_slope":float(sp),
            "mean_area_slope":float(meanp),"ratio":float(sp/meanp)}


def main():
    a=strip_geometry(1)["area"]
    nu=(1+sqrt(5))/2;other=(1-sqrt(5))/2
    eta=log(nu)/a
    g=counts(200)
    enumerated=[sum(len(w)==n for w in legal_words()) for n in range(L+1)]
    check("frozen physical interlock enumeration",np.max(abs(np.array(enumerated)-g[:L+1])),0)
    transfer=np.array([[1,1],[1,0]],dtype=object)
    for n in range(1,13):
        value=int((np.ones(2,dtype=object)@np.linalg.matrix_power(transfer,n-1)@np.ones(2,dtype=object)))
        check("physical transfer count N"+str(n),value-g[n],0)
    c=nu**2/sqrt(5)
    large=[]
    for n in (5,10,20,40,80,160):
        closed=(nu**(n+2)-other**(n+2))/sqrt(5)
        check("Binet relative count N"+str(n),closed/g[n]-1,1e-12)
        slope=log(g[n+1]/g[n])/a
        large.append({"N":n,"count":str(g[n]),"entropy":log(g[n]),
                      "entropy_per_area":log(g[n])/(a*n),"adjacent_shell_slope":slope,
                      "perron_relative_error":g[n]/(c*nu**n)-1})
    check("sharp shell adjacent entropy slope",large[-1]["adjacent_shell_slope"]-eta,1e-12)
    z=exp(-LAMBDA)
    capweights=np.array([g[n]*z**n for n in range(L+1)])
    zcap=capweights.sum();pop=capweights/zcap
    k=np.log(np.array(g[:L+1]))-np.log(pop)
    check("physical sector populations give lambda charge",np.max(abs(k-(LAMBDA*np.arange(L+1)+log(zcap)))))
    uniform_micro=np.array(g[:L+1])/sum(g[:L+1])
    ku=np.log(np.array(g[:L+1]))-np.log(uniform_micro)
    check("uniform microstate population cancellation",np.ptp(ku))
    mean=float(np.dot(pop,np.arange(L+1)))
    sg=LAMBDA*mean+log(zcap)
    near=[]
    for delta in (.5,.2,.1,.03,.01,.003):
        lam=log(nu)+delta
        zz=exp(-lam)
        partition=(1+zz)/(1-zz-zz*zz)
        nmean=zz/(1+zz)+zz*(1+2*zz)/(1-zz-zz*zz)
        ent=lam*nmean+log(partition)
        near.append({"lambda_minus_critical":delta,"lambda":lam,
                     "partition":partition,"mean_N":nmean,"entropy_per_mean_area":ent/(a*nmean),
                     "charge_first_law_density":lam/a,"count_density":eta})
    critical=[]
    for cap in (5,20,80,160):
        zz=np.array([g[n]*nu**(-n) for n in range(cap+1)])
        critical.append({"cap":cap,"partition_at_critical":float(zz.sum()),
                         "partition_over_cap_plus_one":float(zz.sum()/(cap+1)),
                         "mean_N":float(zz@np.arange(cap+1)/zz.sum())})
    if not critical[-1]["partition_at_critical"]>critical[-2]["partition_at_critical"]:
        raise AssertionError("Critical divergence diagnostic failed")
    arithmetic=[]
    for phase in (.07,.23,.41,.63,.87):
        center=a*(40+phase);width=2.3*a
        row=resolved_shell(center,a,g,width)
        h=1e-5
        plus=resolved_shell(center+h,a,g,width);minus=resolved_shell(center-h,a,g,width)
        check("arithmetic shell entropy derivative phase"+str(phase),
              (plus["entropy"]-minus["entropy"])/(2*h)-row["entropy_slope"],2e-7)
        check("arithmetic shell mean area derivative phase"+str(phase),
              (plus["mean_area"]-minus["mean_area"])/(2*h)-row["mean_area_slope"],2e-7)
        row.update({"phase":phase,"count_law_derivative_defect":row["entropy_slope"]-eta*row["mean_area_slope"]})
        arithmetic.append(row)
    if max(abs(r["count_law_derivative_defect"]) for r in arithmetic)<1e-5:
        raise AssertionError("Expected arithmetic phase correction")
    replicas={}
    for version in (1,2):
        def zn(n):
            zg=sum(g[k]*exp(-n*LAMBDA*k) for k in range(L+1))
            zm=(1+exp(-n*LAMBDA))**L if version==2 else 1+L*exp(-n*LAMBDA)
            return zg*zm
        zm=(1+z)**L if version==2 else 1+L*z
        nm=L*z/(1+z) if version==2 else L*z/(1+L*z)
        expected=sg+LAMBDA*nm+log(zm)
        step=1e-5
        derivative=-(log(zn(1+step))-log(zn(1-step)))/(2*step)+log(zn(1))
        check("v"+str(version)+" same trace replica entropy",derivative-expected,2e-8)
        replicas[str(version)]={"Z1":zn(1),"Z2":zn(2),"entropy":expected,
                                "replica_entropy_derivative":derivative}
    result={"physical_model":"frozen connected five-slot interlocked boundary",
            "physical_counts":enumerated,"geometry_dimension":sum(enumerated),
            "compatibility_matrix":[[1,1],[1,0]],"single_tile_area":a,"perron_root":nu,
            "count_density":eta,"charge_density_lambda_one":LAMBDA/a,
            "sharp_shell_asymptotics":large,
            "frozen_reference":{"lambda":LAMBDA,"ZG":zcap,"mean_N":mean,"entropy_G":sg,
                                "sector_probabilities":pop.tolist(),"modular_eigenvalues_by_sector":k.tolist()},
            "uniform_microstate_control":{"sector_probabilities":uniform_micro.tolist(),"modular_by_sector":ku.tolist()},
            "nearcritical_formal_uncapped_geometry":near,"finite_cap_critical_controls":critical,
            "arithmetic_fixed_resolution_control":arithmetic,"same_model_replicas":replicas,
            "scope":"Only geometry counting is continued beyond L=5; no infinite matter dynamics or continuum region is asserted."}
    out=ROOT/"data";out.mkdir(exist_ok=True)
    (out/"counting_connected.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    (out/"counting_validation.json").write_text(json.dumps({"checks":CHECKS,"passed":all(c["passed"] for c in CHECKS)},indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"checks":len(CHECKS),"passed":True,"physical_counts":enumerated,
                      "eta_count":eta,"eta_charge":LAMBDA/a,
                      "max_arithmetic_derivative_defect":max(abs(r["count_law_derivative_defect"]) for r in arithmetic)},indent=2))


if __name__=="__main__": main()
