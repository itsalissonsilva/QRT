"""WP16 E/F/G: general sectors and the SAME physical hub controllers as B/C.

Outputs only equilibrium_*.json in this package. No preceding script imported.
Thermal preparation uses bare H0; resonant exchange preserves H0 and pair charges.
True interacting Gibbs states are explicitly distinguished and tested separately.
"""
from pathlib import Path
from math import log, isqrt
from fractions import Fraction
import itertools
import json
import numpy as np
from scipy.linalg import expm

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"data"
CHECKS=[]


def check(name,a,b,tol=1e-9):
    error=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    CHECKS.append({"name":name,"error":error,"tolerance":tol,"passed":error<=tol})
    if error>tol:
        raise AssertionError((name,error,tol))


def exact_ratio_certificate():
    """Rational enclosures prove the two path ratios differ, without floats.

    exp(x) lies between its degree-N Taylor sum and that sum plus
    t_(N+1)/(1-x/(N+2)): successive positive tail ratios are bounded by
    x/(N+2). Rational outward rounding retains this rigorous enclosure.
    Integer square roots give bounds for the independently reconstructed A.
    """
    def point(a):
        a=Fraction(a)
        return (a,a)
    def add(a,b):
        return (a[0]+b[0],a[1]+b[1])
    def neg(a):
        return (-a[1],-a[0])
    def sub(a,b):
        return add(a,neg(b))
    def mul(a,b):
        values=[x*y for x in a for y in b]
        return (min(values),max(values))
    def div(a,b):
        assert b[1]<0 or b[0]>0
        return mul(a,(1/b[1],1/b[0]))
    def outward(a,places):
        scale=10**places
        lo=(a[0]*scale).__floor__()
        hi=(a[1]*scale).__ceil__()
        return (Fraction(lo,scale),Fraction(hi,scale))
    def exp_bounds(x,degree=40):
        term=Fraction(1);total=term
        for k in range(1,degree+1):
            term=term*x/k
            total+=term
        next_term=term*x/(degree+1)
        assert 0<=x<Fraction(degree+2)
        upper=total+next_term/(1-x/Fraction(degree+2))
        return outward((total,upper),18)
    def sqrt_bounds(a,places=14):
        scale=10**places
        assert a[0]>0
        lo=isqrt((a[0].numerator*scale*scale)//a[0].denominator)
        hi=isqrt((a[1].numerator*scale*scale)//a[1].denominator)+1
        result=(Fraction(lo,scale),Fraction(hi,scale))
        assert result[0]**2<=a[0] and result[1]**2>=a[1]
        return result
    def serialize(a):
        return [str(x) for x in a]
    def exact_check(name,condition):
        CHECKS.append({"name":name,"error":0 if condition else 1,
                       "tolerance":0,"passed":bool(condition),
                       "arithmetic":"exact rational comparisons"})
        if not condition:
            raise AssertionError(name)

    xs=[Fraction(12,25),Fraction(22,25),Fraction(34,25)]
    exponentials=[exp_bounds(x) for x in xs]
    one=point(1);two=point(2)
    # p=1/(1+exp(x)), r=1/(1-p/2)=2(1+exp(x))/(1+2exp(x)).
    rs=[div(mul(two,add(one,e)),add(one,mul(two,e))) for e in exponentials]
    ss=add(add(rs[0],rs[1]),rs[2])
    area=sqrt_bounds(mul(mul(ss,rs[0]),mul(rs[1],rs[2])))
    inverses=[div(one,r) for r in rs]
    ratios=[]
    for first in [0,1]:
        # Fixed-s paths v=e_first-e_2; x_i=beta epsilon_i.
        entropy_numerator=sub(mul(point(xs[first]),mul(inverses[first],inverses[first])),
                              mul(point(xs[2]),mul(inverses[2],inverses[2])))
        ratio=div(mul(point(4),entropy_numerator),
                  mul(area,sub(inverses[first],inverses[2])))
        ratios.append(outward(ratio,10))
    broad=[(Fraction(1474,100),Fraction(1476,100)),
           (Fraction(1718,100),Fraction(1720,100))]
    for j,(actual,target) in enumerate(zip(ratios,broad),1):
        exact_check("rational path ratio enclosure "+str(j),
                    target[0]<actual[0] and actual[1]<target[1])
    exact_check("rational path ratios strictly separated",ratios[0][1]<ratios[1][0])
    return {"method":"Fraction arithmetic; positive exponential Taylor remainder and integer square-root bounds",
            "taylor_degree":40,"beta_times_gaps":[str(x) for x in xs],
            "exp_bounds":list(map(serialize,exponentials)),
            "service_r_bounds":list(map(serialize,rs)),"area_bounds":serialize(area),
            "ratio_enclosures":list(map(serialize,ratios)),
            "broad_certified_intervals":list(map(serialize,broad)),
            "strict_separation":True,
            "scope":"Exact analytic path slopes at t=0; excludes every scalar eta on the common domain."}


def matrix_log(a):
    w,u=np.linalg.eigh((a+a.conj().T)/2)
    if w.min()<=0:
        raise ValueError("Faithful fixed-support state required")
    return (u*np.log(w))@u.conj().T


def entropy(a):
    w=np.linalg.eigvalsh((a+a.conj().T)/2)
    if w.min()<-1e-11:
        raise ValueError("Nonpositive state")
    w=w[w>1e-14]
    return float(-np.dot(w,np.log(w)))


def gibbs(h,beta):
    w,u=np.linalg.eigh(h)
    p=np.exp(-beta*(w-w.min()))
    return (u*(p/p.sum()))@u.conj().T


def kron(items):
    result=np.array([[1.]])
    for item in items:
        result=np.kron(result,item)
    return result


def product_state(p):
    return kron([np.diag([1-x,x]) for x in p])


def partial(a,keep,n):
    keep=tuple(keep)
    rest=tuple(i for i in range(n) if i not in keep)
    order=keep+rest+tuple(i+n for i in keep+rest)
    b=a.reshape([2]*(2*n)).transpose(order).reshape(2**len(keep),2**len(rest),
                                                  2**len(keep),2**len(rest))
    return np.einsum("abcb->ac",b)


def project(a,constraints):
    """HS projection onto tangent annihilating independently specified charges."""
    gram=np.array([[np.vdot(c,d).real for d in constraints] for c in constraints])
    rhs=np.array([np.vdot(c,a).real for c in constraints])
    coeff=np.linalg.pinv(gram,rcond=1e-12)@rhs
    return a-sum(x*c for x,c in zip(coeff,constraints))


def sectors(g,m):
    """Literal tensor-product embedding; physical copies counted exactly once."""
    go=np.cumsum([0]+g); mo=np.cumsum([0]+m)
    labels=[]
    branch=[]
    for q,(gg,mm) in enumerate(zip(g,m)):
        for i in range(gg):
            for j in range(mm):
                labels.append((go[q]+i,mo[q]+j))
                branch.append(q)
    e=np.zeros((sum(g)*sum(m),len(labels)))
    for k,(i,j) in enumerate(labels):
        e[i*sum(m)+j,k]=1.
    return e,np.array(branch)


def reduced_sector(rho,e,dg,dm):
    full=(e@rho@e.T).reshape(dg,dm,dg,dm)
    return np.einsum("abcb->ac",full),np.einsum("abad->bd",full)


def sector_tests():
    rows=[]
    for name,g,m in [
        ("constant_products_unequal_dimensions",[1,2,3],[6,3,2]),
        ("affine_log_products",[1,2,4],[2,2,2]),
        ("nonaffine_control",[1,2,3],[2,3,4]),
        ("WP15_unequal_count_control",[4,12],[2,1])]:
        e,q=sectors(g,m); d=e.shape[1]
        sigma=np.eye(d)/d
        rg,rm=reduced_sector(sigma,e,sum(g),sum(m))
        ksum=e.T@(np.kron(-matrix_log(rg),np.eye(sum(m)))+
                   np.kron(np.eye(sum(g)),-matrix_log(rm)))@e
        expected=np.diag([np.log(d*d/(g[i]*m[i])) for i in q])
        check(name+" modular sum",ksum,expected)
        c=np.diag(q.astype(float))
        off=np.zeros((d,d)); off[0,-1]=off[-1,0]=1.
        un=np.linalg.norm(project(ksum,[np.eye(d)]))
        constrained=np.linalg.norm(project(ksum,[np.eye(d),c,off]))
        if name=="constant_products_unequal_dimensions":
            check(name+" full stationarity",un,0.)
        if name=="affine_log_products":
            check(name+" noncommuting constraints stationarity",constrained,0.)
        if name=="nonaffine_control":
            assert constrained>.05
        rows.append({"name":name,"g":g,"m":m,"dimension":d,
                     "products":(np.array(g)*np.array(m)).tolist(),
                     "unconstrained_HS_residual":float(un),
                     "Q_and_offdiagonal_constraint_residual":float(constrained),
                     "charge_commutator_norm":float(np.linalg.norm(c@off-off@c))})
    # Nonuniform product blocks and genuinely correlated conditional blocks.
    g=[2,2];m=[2,3];e,q=sectors(g,m);d=len(q)
    p=[.31,.69]
    block_data=[]
    rng=np.random.default_rng(1601)
    for correlated in [False,True]:
        rho=np.zeros((d,d),complex); expected=np.zeros((d,d),complex)
        offset=0
        within_information=[]
        for z,(gg,mm) in enumerate(zip(g,m)):
            raw=rng.normal(size=(gg*mm,gg*mm))+1j*rng.normal(size=(gg*mm,gg*mm))
            if correlated:
                tau=raw@raw.conj().T+.4*np.eye(gg*mm)
                tau/=np.trace(tau)
            else:
                aa=gibbs(np.diag(np.arange(gg))+.13*np.ones((gg,gg)),.8)
                bb=gibbs(np.diag(np.arange(mm))+.09*np.ones((mm,mm)),.6)
                tau=np.kron(aa,bb)
            t=tau.reshape(gg,mm,gg,mm)
            aa=np.einsum("abcb->ac",t);bb=np.einsum("abad->bd",t)
            ell=matrix_log(tau)-np.kron(matrix_log(aa),np.eye(mm))-np.kron(np.eye(gg),matrix_log(bb))
            within_information.append(float(np.trace(tau@ell).real))
            sl=slice(offset,offset+gg*mm)
            rho[sl,sl]=p[z]*tau
            expected[sl,sl]=-log(p[z])*np.eye(gg*mm)+ell
            offset+=gg*mm
        rg,rm=reduced_sector(rho,e,sum(g),sum(m))
        ks=e.T@(np.kron(-matrix_log(rg),np.eye(sum(m)))+
                 np.kron(np.eye(sum(g)),-matrix_log(rm)))@e
        defect=ks+matrix_log(rho)
        check("conditional block identity "+str(correlated),defect,expected)
        mi=entropy(rg)+entropy(rm)-entropy(rho)
        check("MI decomposition "+str(correlated),mi,-np.dot(p,np.log(p))+np.dot(p,within_information))
        block_data.append({"correlated":correlated,"sector_probabilities":p,
                           "within_sector_mutual_information":within_information,
                           "total_mutual_information":mi})
    return {"uniform_shells":rows,"nonuniform_blocks":block_data}


def hub_area(p):
    eta=1-np.asarray(p)/2
    r=1/eta;s=r.sum()
    area=float(np.sqrt(s*np.prod(r)))
    return area,r,s,area/4*(r*r/s+r),r*r/2


def hub_tests():
    n=7;dg=8;dm=16;d=2**n
    eps=np.array([.6,1.1,1.7]); beta=.8; spectator=.9
    gaps=np.r_[eps,eps,spectator]
    p=1/(1+np.exp(beta*gaps))
    number=[kron([np.diag([0.,1.]) if j==i else np.eye(2) for j in range(n)]) for i in range(n)]
    raising=np.array([[0.,0.],[1.,0.]])
    lowering=raising.T
    charges=[number[i]+number[i+3] for i in range(3)]+[number[6]]
    h0=sum(gaps[i]*number[i] for i in range(n))
    hx=np.zeros((d,d));couplings=[.21,.29,.37]
    for i,jj in enumerate(couplings):
        op=kron([raising if j==i else lowering if j==i+3 else np.eye(2) for j in range(n)])
        hx+=jj*(op+op.T)
    h=h0+hx
    sigma=product_state(p)
    check("physical bare Gibbs reference",sigma,gibbs(h0,beta))
    check("resonant bare energy conserved",h0@hx-hx@h0,0.)
    check("reference stationary under exchange",h@sigma-sigma@h,0.)
    for i,c in enumerate(charges):
        check("independent pair charge conserved "+str(i),h@c-c@h,0.)
    rg=partial(sigma,[0,1,2],n);rm=partial(sigma,[3,4,5,6],n)
    kg=np.kron(-matrix_log(rg),np.eye(dm))
    km=np.kron(np.eye(dg),-matrix_log(rm))
    common=[np.eye(d)]+charges+[h]
    residual=project(kg+km,common)
    check("finite temperature full tangent compensation",residual,0.)
    area,r,s,a_grad,s_grad=hub_area(p[:3])
    for i in range(3):
        pp=p[:3].copy();pm=p[:3].copy();pp[i]+=1e-6;pm[i]-=1e-6
        check("independent area gradient "+str(i),(hub_area(pp)[0]-hub_area(pm)[0])/2e-6,a_grad[i],1e-8)
    area_op=sum(a_grad[i]*number[i] for i in range(3))
    perimeter_op=sum(s_grad[i]*number[i] for i in range(3))
    constraints=common+[perimeter_op]
    kg_t=project(kg,constraints);area_t=project(area_op,constraints)
    eta_best=float(np.vdot(area_t,kg_t).real/np.vdot(area_t,area_t).real)
    difference=kg_t-eta_best*area_t
    relative=float(np.linalg.norm(difference)/np.linalg.norm(kg_t))
    assert relative>1e-3
    # Two genuinely integrable paths preserving the same physical pair budgets
    # and measured perimeter exactly. No new regional budget is introduced.
    paths=[]
    for direction in [np.array([1.,0.,-1.]),np.array([0.,1.,-1.])]:
        def state_at(t):
            rr=r+t*direction
            pg=2*(1-1/rr)
            pm=2*p[:3]-pg
            pp=np.r_[pg,pm,p[6]]
            assert pp.min()>0 and pp.max()<1
            return product_state(pp),pg
        drho=(state_at(1e-6)[0]-state_at(-1e-6)[0])/(2e-6)
        dpg=2*direction/(r*r)
        ds_g=float(beta*np.dot(eps,dpg))
        ds_m=-ds_g
        da=float(np.dot(a_grad,dpg))
        check("path KG first law "+str(direction),np.trace(drho@kg).real,ds_g,1e-8)
        check("path energy constraint "+str(direction),np.trace(drho@h).real,0.,1e-8)
        for c in charges:
            check("path pair constraint "+str(direction),np.trace(drho@c).real,0.,1e-8)
        samples=[]
        for t in [-.02,-.01,0.,.01,.02]:
            rho,pg=state_at(t)
            aa,_,ss,_,_=hub_area(pg)
            check("exact perimeter "+str((direction,t)),ss,s)
            check("exact energy "+str((direction,t)),np.trace(rho@h).real,np.trace(sigma@h).real)
            samples.append({"t":t,"controller_p":pg.tolist(),"area":aa,
                            "entropy_G":entropy(partial(rho,[0,1,2],n)),
                            "entropy_M":entropy(partial(rho,[3,4,5,6],n)),
                            "entropy_joint":entropy(rho)})
        dsfd=(samples[3]["entropy_G"]-samples[1]["entropy_G"])/.02
        # Independent much smaller entropy derivative, not the plotting step.
        fd=(entropy(partial(state_at(1e-5)[0],[0,1,2],n))-
            entropy(partial(state_at(-1e-5)[0],[0,1,2],n)))/2e-5
        check("entropy derivative "+str(direction),fd,ds_g,1e-7)
        paths.append({"r_direction":direction.tolist(),"dS_G":ds_g,"dS_M":ds_m,
                      "dA_spec":da,"single_path_ratio_dS_over_dA":ds_g/da,
                      "dI":0.,"samples":samples})
    # A common family of regions: every union of complete resonant pairs.
    regional=[]
    for size in [1,2,3]:
        keep=list(range(size))+list(range(3,3+size))
        sr=partial(sigma,keep,n)
        qr=sum(charges[:size])
        flux=np.linalg.norm(1j*(h@qr-qr@h))
        check("zero pair-union flux "+str(size),flux,0.)
        regional.append({"pairs":size,"sites":keep,"charge_flux_operator_norm":float(flux),
                         "entropy":entropy(sr)})
    single_flux=float(np.linalg.norm(1j*(h@number[0]-number[0]@h)))
    assert single_flux>.1
    # True Gibbs of an interacting detuned Hamiltonian: a separate reference
    # in the same controller/matter architecture, not the product preparation.
    h_int=h+.35*number[0]
    tau=gibbs(h_int,beta)
    ag=partial(tau,[0,1,2],n);am=partial(tau,[3,4,5,6],n)
    ksum=np.kron(-matrix_log(ag),np.eye(dm))+np.kron(np.eye(dg),-matrix_log(am))
    jconstraints=[np.eye(d)]+charges+[h_int]
    defect=project(ksum,jconstraints)
    defect_norm=float(np.linalg.norm(defect))
    assert defect_norm>.01
    x=defect/defect_norm
    mineig=float(np.linalg.eigvalsh(tau).min())
    tmax=mineig/(2*np.linalg.norm(x,2))
    step=min(1e-5,tmax/10)
    def sum_entropy(a):
        return entropy(partial(a,[0,1,2],n))+entropy(partial(a,[3,4,5,6],n))
    fd=(sum_entropy(tau+step*x)-sum_entropy(tau-step*x))/(2*step)
    check("interacting Gibbs admissible derivative",fd,defect_norm,2e-6)
    check("interacting global entropy first law",np.trace(x@(-matrix_log(tau))).real,0.,1e-8)
    correlation=matrix_log(tau)-np.kron(matrix_log(ag),np.eye(dm))-np.kron(np.eye(dg),matrix_log(am))
    mi=entropy(ag)+entropy(am)-entropy(tau)
    check("correlation-operator expectation is MI",np.trace(tau@correlation).real,mi)
    # Actual transport from a non-equilibrium physical preparation.
    direction=np.array([1.,0.,-1.])
    pg=2*(1-1/(r+.02*direction))
    initial=product_state(np.r_[pg,2*p[:3]-pg,p[6]])
    w,u=np.linalg.eigh(h)
    trajectory=[]
    for time in np.linspace(0,5,26):
        evol=(u*np.exp(-1j*time*w))@u.conj().T
        rho=evol@initial@evol.conj().T
        pp=np.array([np.trace(rho@number[i]).real for i in range(3)])
        aa,_,ss,_,_=hub_area(pp)
        trajectory.append({"time":float(time),"controller_p":pp.tolist(),"area_spec":aa,
                           "perimeter_half":ss,"bare_energy":float(np.trace(rho@h0).real)})
    assert np.ptp([row["area_spec"] for row in trajectory])>1e-6
    return {
        "shared_model":"B/C physical program-controlled heralded erasure hub",
        "service_copy_convention":"One independent global controller copy per single-link attempt; unused controllers discarded.",
        "beta":beta,"controller_gaps":eps.tolist(),"spectator_gap":spectator,
        "dimensions":{"geometry_controller":dg,"matter":dm,"joint":d},
        "reference_p":p.tolist(),"service_success":(1-p[:3]/2).tolist(),
        "service_r":r.tolist(),"service_area":area,"perimeter_half":s,
        "volume_status":"No independently reconstructed 3D volume; perimeter is not volume.",
        "area_gradient_p":a_grad.tolist(),"perimeter_gradient_p":s_grad.tolist(),
        "full_equilibrium_HS_residual":float(np.linalg.norm(residual)),
        "area_quotient":{"best_eta_diagnostic_only":eta_best,
                         "absolute_HS_residual":float(np.linalg.norm(difference)),
                         "relative_HS_residual":relative,
                         "norm_projected_KG":float(np.linalg.norm(kg_t)),
                         "norm_projected_area_gradient":float(np.linalg.norm(area_t)),
                         "interpretation":"No scalar eta matches all allowed first variations."},
        "integrable_paths":paths,"pair_union_regions":regional,
        "exact_path_ratio_certificate":exact_ratio_certificate(),
        "single_controller_flux_norm":single_flux,
        "interacting_Gibbs":{"detuning":.35,"MI":mi,"full_tangent_residual":defect_norm,
                             "entropy_derivative_fd":fd,"positive_step_guarantee":tmax,
                             "minimum_reference_eigenvalue":mineig},
        "trajectory":trajectory,
        "status":"Finite-temperature statistical compensation; area identification fails."}


def asymptotic_and_count_controls():
    rows=[]
    c0=.3;amplitude=.1
    def mi(c):
        return .5*((1+c)*np.log1p(c)+(1-c)*np.log1p(-c))
    for size in [10,30,100,300]:
        slope=amplitude*size**2*np.arctanh(c0)
        step=1e-5/(size*size)
        fd=(mi(c0+amplitude*np.sin(size*size*step))-
            mi(c0+amplitude*np.sin(-size*size*step)))/(2*step)
        check("bounded MI derivative control "+str(size),fd,slope,2e-5)
        rows.append({"N":size,"MI_at_zero":float(mi(c0)),
                     "MI_over_N":float(mi(c0)/size),
                     "dMI_dx":float(slope),"dMI_dx_over_N":float(slope/size)})
    # A literal count law cannot by itself fix sector probabilities.
    dims=np.array([2,4,8]);areas=np.array([1.,2.,3.]);eta=np.log(2.)
    uniform_micro=dims/dims.sum()
    uniform_sector=np.ones(3)/3
    k_micro=np.log(dims)-np.log(uniform_micro)
    k_sector=np.log(dims)-np.log(uniform_sector)
    check("exact count area law",np.log(dims),eta*areas)
    check("uniform microstates cancel modular area",k_micro,np.log(dims.sum())*np.ones(3))
    check("uniform sector weights retain modular area",k_sector-eta*areas,np.log(3)*np.ones(3))
    return {"bounded_mutual_information_uncontrolled_derivative":rows,
            "count_probability_control":{"dimensions":dims.tolist(),
                "independent_example_areas":areas.tolist(),"count_slope":float(eta),
                "microstate_uniform_probabilities":uniform_micro.tolist(),
                "microstate_uniform_modular_eigenvalues":k_micro.tolist(),
                "sector_uniform_modular_eigenvalues":k_sector.tolist(),
                "scope":"Algebraic control, not a derived spectral-area law."}}


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    results={"equilibrium_general_sectors.json":sector_tests(),
             "equilibrium_thermal_spectral_hub.json":hub_tests(),
             "equilibrium_asymptotic_controls.json":asymptotic_and_count_controls()}
    for name,data in results.items():
        (OUT/name).write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    (OUT/"equilibrium_validation.json").write_text(
        json.dumps({"checks":CHECKS,"passed":all(c["passed"] for c in CHECKS)},indent=2)+"\n",
        encoding="utf-8")
    hub=results["equilibrium_thermal_spectral_hub.json"]
    print(json.dumps({"checks":len(CHECKS),"all_passed":True,
          "thermal_equilibrium_residual":hub["full_equilibrium_HS_residual"],
          "area_quotient":hub["area_quotient"],
          "path_slopes":[[p["dS_G"],p["dA_spec"]] for p in hub["integrable_paths"]],
          "interacting_Gibbs_residual":hub["interacting_Gibbs"]["full_tangent_residual"]},indent=2))


if __name__=="__main__":
    main()
