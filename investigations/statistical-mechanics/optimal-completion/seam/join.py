"""Maximize the two-station conditional entropy on the previously measured BCC seam."""
from pathlib import Path
from math import comb
import json
import sys

import numpy as np
from scipy import sparse
from scipy.linalg import eigh
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
sys.path.insert(0, str(BASE / "../gravitation/boundary-charges" / "frames"))
from station import Region, bundles, frame_space, TAU, RW, SIGZ, SIGX
sys.path.insert(0, str(BASE / "regional-composition"))
from sewing_check import joint_density, marginal, distance, entropy

D = 3
G = .25


def herm_basis(numbers):
    """Real-orthonormal Hermitian basis of number-preserving operators."""
    out = []
    n = len(numbers)
    for i in range(n):
        u = np.zeros((n,n),complex)
        u[i,i] = 1
        out.append(u)
        for j in range(i):
            if numbers[j] == numbers[i]:
                a = np.zeros_like(u)
                a[i,j] = a[j,i] = 1/np.sqrt(2)
                b = np.zeros_like(u)
                b[i,j], b[j,i] = 1j/np.sqrt(2), -1j/np.sqrt(2)
                out.extend((a,b))
    return np.array(out)


def moments(ops,x):
    return np.einsum("ijk,kj->i",ops,x,optimize=True).real


def sqrtmat(x, power):
    e,t = eigh(x)
    assert min(e)>0
    return (t*e**power)@t.conj().T


def stat(blocks):
    return -float(sum(xlogy(e,e).sum() for e in np.maximum(np.linalg.eigvalsh(blocks),0)))


def optimize(blocks, r, init=None):
    # frame-momentum labels a,b can be dephased with no change to constraints.
    a = np.array([marginal(sum(row),(4,4),(0,)) for row in blocks])
    b = np.array([marginal(sum(row),(4,4),(1,)) for row in blocks.swapaxes(0,1)])
    p = [i.bit_count() for i in range(4)]
    ob = herm_basis([x+y for x in p for y in p])
    local = herm_basis(p)
    la = np.array([np.kron(t,np.eye(4)) for t in local])
    lb = np.array([np.kron(np.eye(4),t) for t in local])
    # Unnormalised Gibbs dual removes the additive scalar gauge, no singular direction.
    n=len(ob); h=len(la)
    # a,b gamma=2 are implied by r and the first two conditional frame marginals.
    target = np.concatenate([moments(ob,r), *[moments(local,t) for t in a[:-1]],
                             *[moments(local,t) for t in b[:-1]]])

    def value(v, payload=False):
        common = v[:n]@ob.reshape(n,-1)
        left = np.vstack((v[n:n+2*h].reshape(2,h),np.zeros(h)))@la.reshape(h,-1)
        right = np.vstack((v[n+2*h:].reshape(2,h),np.zeros(h)))@lb.reshape(h,-1)
        k = (common+left[:,None,:]+right[None,:,:]).reshape(3,3,16,16)
        w,u = np.linalg.eigh(k)
        ex = np.exp(w)
        x = (u*ex[...,None,:])@u.conj().swapaxes(-1,-2)
        av = np.array([marginal(t,(4,4),(0,)) for t in x.sum(axis=1)])
        bv = np.array([marginal(t,(4,4),(1,)) for t in x.sum(axis=0)])
        grad = np.concatenate([moments(ob,x.sum(axis=(0,1))),
                               *[moments(local,t) for t in av[:-1]],*[moments(local,t) for t in bv[:-1]]])-target
        upper = ex.sum()-v@target-1.
        return (upper,grad,x,av,bv) if payload else (upper,grad)
    er,ur = np.linalg.eigh(r)
    v = np.zeros_like(target)
    v[:n] = moments(ob,(ur*np.log(er/9))@ur.conj().T)
    if init is not None:
        v = init
    sol = minimize(value,v,method="BFGS",jac=True,options={"gtol":8e-12,"maxiter":1800})
    dual,grad,x,av,bv = value(sol.x,True)
    # Affine correction gives a genuinely feasible primal (up to floating point).
    err_r = r-x.sum(axis=(0,1))
    x += err_r/9
    av = np.array([marginal(t,(4,4),(0,)) for t in x.sum(axis=1)])
    bv = np.array([marginal(t,(4,4),(1,)) for t in x.sum(axis=0)])
    for i in range(3):
        for j in range(3):
            x[i,j] += (np.kron(a[i]-av[i],np.eye(4)/4)
                       +np.kron(np.eye(4)/4,b[j]-bv[j]))/3
    # Round-off affects only Hermiticity at machine precision.
    x = (x+x.conj().swapaxes(-1,-2))/2
    mine = np.linalg.eigvalsh(x).min()
    assert mine>1e-6
    residual = max(np.abs(x.sum(axis=(0,1))-r).max(),
                   max(np.abs(marginal(t,(4,4),(0,))-s).max() for t,s in zip(x.sum(axis=1),a)),
                   max(np.abs(marginal(t,(4,4),(1,))-s).max() for t,s in zip(x.sum(axis=0),b)))
    lower = stat(x)
    assert residual<5e-13 and -1e-12<dual-lower<1e-9
    # Projected K has exactly the constrained Gibbs form, hence dual bounds the optimum.
    return x,dict(primal_entropy=lower,dual_entropy=float(dual),gap=float(dual-lower),
                  min_primal_eigenvalue=float(mine),max_marginal_error=float(residual),
                  iterations=sol.nit,raw_gradient=float(np.max(abs(grad)))),sol.x


def to_blocks(rho):
    # Input region order (frame0,matter0,frame1,matter1); reorder to frame pair and matter pair.
    z = rho.reshape(3,4,3,4,3,4,3,4).transpose(0,2,1,3,4,6,5,7).reshape(9,16,9,16)
    k = np.arange(3)
    f = np.kron(np.exp(2j*np.pi*k[:,None]*k/3)/np.sqrt(3),
                np.exp(2j*np.pi*k[:,None]*k/3)/np.sqrt(3))
    out=np.einsum("ia,imjn,jb->ambn",f.conj(),z,f,optimize=True).reshape(144,144)
    parts=np.stack([out[i*16:(i+1)*16,i*16:(i+1)*16] for i in range(9)]).reshape(3,3,16,16)
    return out,parts


def relative_shift(j):
    return np.diag(np.repeat(np.exp(2j*np.pi*j*np.repeat(np.arange(3),3)/3),16))


def filtered_twirl(region, psi, h, blocks, opt):
    k = np.arange(3)
    f1 = np.exp(2j*np.pi*k[:,None]*k/3)/np.sqrt(3)
    f = np.kron(f1,f1)
    amp = region.expand(psi).reshape(3,3,4,4,-1).transpose(0,1,3,2,4).reshape(9,-1)
    momentum = (f.conj().T @ amp).reshape(144,-1)
    filters = [sqrtmat(dst,.5) @ sqrtmat(src,-.5)
               for dst,src in zip(opt.reshape(9,16,16),blocks.reshape(9,16,16))]
    op = sparse.block_diag(filters).toarray()
    joined = np.zeros((144,144),complex)
    energy = 0.
    checks = []
    for j in range(3):
        w = op @ relative_shift(j) @ momentum
        joined += w @ w.conj().T/3
        # Repack all four physical stations in the original neutral charge basis.
        angle = (f @ w.reshape(9,-1)).reshape(3,3,4,4,-1)
        arr = angle.transpose(0,1,3,2,4).reshape(region.shape)
        v = (arr[region.coords]*region.signs.conj()).reshape(3,-1).sum(axis=0)
        checks.append(abs(np.vdot(v,v)-1))
        energy += np.vdot(v,h@v).real/3
    error = distance(joined,sparse.block_diag(opt.reshape(9,16,16)).toarray())
    assert max(checks)<2e-10 and error<2e-10
    return dict(global_energy=energy,marginal_trace_error=error,
                herald_success=1/np.linalg.norm(op,ord=2)**2)


def matter_energy(m):
    # Regional state in the physical occupation order n0+4*n1, but with tensor-product
    # indices (n0,n1). The bare on-sites contain both adjacent half-bonds.
    h=np.zeros((4,4),complex)
    h[:2,:2] = h[2:,2:] = RW*SIGZ
    h[:2,2:] = np.exp(1j*np.pi/4)*(1j*SIGX-RW*SIGZ)/2
    h[2:,:2] = h[:2,2:].conj().T
    masks=[a+4*b for a in range(4) for b in range(4)]
    hf = np.zeros((16,16),complex)
    for i,j in zip(*np.nonzero(h)):
        for s,c in enumerate(masks):
            if c & (1<<j):
                rest=c^(1<<j)
                if not rest & (1<<i):
                    sign=(-1)**((rest&((1<<i)-1)).bit_count()+(c&((1<<j)-1)).bit_count())
                    hf[masks.index(rest|(1<<i)),s]=h[i,j]*sign+hf[masks.index(rest|(1<<i)),s]
    return np.trace(hf@m).real


def main():
    phases,kin,cos=frame_space(D)
    eye=sparse.eye(70)
    bonds=bundles()
    vx=[sparse.kron(sparse.diags(G*cos[:,k]),b,format="csr") for k,b in enumerate(bonds)]
    h=sum(sparse.kron(t,eye,format="csr") for t in kin)+sum(vx)+sparse.kron(sparse.eye(len(phases)),sum(bonds),format="csr")
    e,u=eigsh(h,k=2,which="SA",tol=1e-13,v0=np.random.default_rng(2026).normal(size=h.shape[0]))
    idx=np.argsort(e); psi=u[:,idx[0]]; e0=e[idx[0]]; gap=e[idx[1]]-e0
    rho=joint_density(Region(phases,3,[0,1]),psi,3)
    z,blocks=to_blocks(rho)
    r=blocks.sum(axis=(0,1))
    opt,certificate,dual_parameters=optimize(blocks,r)
    opt_matrix=sparse.block_diag(opt.reshape(9,16,16)).toarray()
    loc=[marginal(rho,(3,4,3,4),ax) for ax in ((0,1),(2,3))]
    rm=[marginal(r,(4,4),(i,)) for i in (0,1)]
    s_ceiling=sum(entropy(s)-entropy(m) for s,m in zip(loc,rm))+entropy(r)
    loss0=s_ceiling-entropy(z)
    loss_opt=s_ceiling-certificate["primal_entropy"]
    assert loss_opt>1e-10
    # True sector extension attaining the relaxed endpoint at a finite energy.
    # Two unobserved sites are uniform at charge (4-n,-s mod 3) conditional on
    # the measured two-site total sector. Their mean rotor kinetic energy is 2*2τ/3.
    weights=np.trace(opt,axis1=-2,axis2=-1).real
    kinetic_levels=TAU*np.array([0.,1.,1.])
    kin_local=np.sum(weights*(kinetic_levels[:,None]+kinetic_levels[None,:]))
    e_witness=matter_energy(r)+kin_local+4*TAU/3
    filtered=filtered_twirl(Region(phases,3,[0,1]),psi,h,blocks,opt)
    filtered["sufficient_budget"]=filtered["global_energy"]-e0
    # The entropy-maximizing exterior at fixed seam state fills all complementary
    # symmetry-sector states uniformly. Its log dimension depends on pair number only.
    n_pair=np.array([a.bit_count()+b.bit_count() for a in range(4) for b in range(4)])
    outside_log_dimension=sum(np.diag(r).real[i]*np.log(3*comb(4,4-int(n))) for i,n in enumerate(n_pair))
    # Offdiagonal transfers across the boundary vanish in the sector-conditioned lift.
    true_c=np.sum(np.abs(psi.reshape(len(phases),70))**2*cos[:,0,None])
    rod=lambda c: np.sqrt(1+G**2/2+(2*G+G**2/2)*c)
    one_shift_cost=-1.5*np.vdot(psi,vx[0]@psi).real
    double=2*one_shift_cost
    assert max(abs(np.vdot(psi,op@psi).real+one_shift_cost/1.5) for op in vx)<1e-10
    plus,minus=(relative_shift(j) for j in (1,2))
    shifted=(plus@z@plus.conj().T+minus@z@minus.conj().T)/2
    rows=[]
    for t in (0.,.02,.1,.3,2/3):
        trial=(1-t)*z+t*shifted
        rows.append(dict(nonzero_translation_probability=t,energy_slack=double*t,
                         best_orbit_conditional=entropy(trial)-entropy(r),
                         orbit_join_deficit=s_ceiling-entropy(trial),
                         rod_rms=float(rod(true_c*(1-1.5*t)))))
    dist=distance(z,opt_matrix)
    # Independently specified number-parity phase at one station respects every
    # measured single-station record. Dephase a fraction of the nonlocal matter
    # coherence and reoptimize at fixed records. The signed neighborhood exists
    # because the relaxed optimizer is interior.
    flip=np.diag(np.repeat([(-1)**a.bit_count() for a in range(4)],4))
    dr=flip@r@flip-r
    ob=herm_basis(n_pair.tolist())
    km=(dual_parameters[:len(ob)]@ob.reshape(len(ob),-1)).reshape(16,16)
    er,ur=eigh(r); logr=(ur*np.log(er))@ur.conj().T
    ds_m=-np.trace(logr@dr).real
    dual_slope=-np.trace((km-logr)@dr).real
    slopes=[]
    slope_bounds=[]
    # The optimizer only depends on the joint matter state and the one-station
    # blocks; the auxiliary blocks are a feasible interior input to their extraction.
    variations=flip@opt@flip-opt
    radius=min(1/np.linalg.norm(sqrtmat(x,-.5)@dv@sqrtmat(x,-.5),ord=2)
               for x,dv in zip(opt.reshape(9,16,16),variations.reshape(9,16,16)))
    check_step=min(4e-5,radius/20)
    for dt in (check_step,check_step/2):
        vals=[]
        for t in (-dt,dt):
            source=opt+t*dr[None,None,:,:]/9
            mt=r+t*dr
            valid_witness=opt+t*(flip@opt@flip-opt)
            assert np.linalg.eigvalsh(valid_witness).min()>0
            _,crt,_=optimize(source,mt,dual_parameters)
            vals.append(crt["primal_entropy"]-entropy(mt))
        slopes.append((vals[1]-vals[0])/(2*dt))
        # Conditional entropy is concave; optimising over an affine fibre
        # preserves concavity of its value as a function of the matter record.
        # Secants using feasible lower and dual upper bounds enclose the derivative.
        central_upper=certificate["dual_entropy"]-entropy(r)+2e-12
        slope_bounds.append([(vals[1]-2e-12-central_upper)/dt,
                             (central_upper-vals[0]+2e-12)/dt])
    assert abs(slopes[-1]-slopes[0])<1e-5
    assert all(lo>0 and lo<hi for lo,hi in slope_bounds)
    # An exactly feasible primal and the dual certificate enclose its trace
    # distance to the true maximum by Pinsker (natural logs).
    certified_gap=certificate["gap"]+2e-12
    opt_distance_lower=dist-np.sqrt(certified_gap/2)
    for row in rows:
        dmin=max(0,opt_distance_lower-np.sqrt(row["energy_slack"]/gap))
        row["all_extensions_deficit_lower"]=max(0,loss_opt-certified_gap)+2*dmin*dmin
    # Every nearly optimal relaxed feasible state is close to the Gibbs candidate via
    # its entropy deficit. This weaker lower bound is for the exact relaxed optimum.
    # Check conjugation inversion amounts to same entropy and shift-phase factors.
    assert abs(rows[0]["orbit_join_deficit"]-loss0)<1e-12
    out=dict(d=D,g=G,energy_ground=e0,gap_restricted=gap,
             true_receiver_matter_entropy=entropy(r),initial_pair_entropy=entropy(z),
             vacuum_join_deficit=loss0,local_conditional_ceiling=s_ceiling-entropy(r),
             station_record_fixed=dict(certificate=certificate,
                min_join_deficit=loss_opt,optimal_conditional=certificate["primal_entropy"]-entropy(r),
                trace_distance_to_ground_reduction=dist,
                original_rod=float(rod(true_c)),optimal_rod=float(rod(0)),
                minimum_budget_for_optimizer_lower=gap*opt_distance_lower**2,
                filtered_seam_witness=filtered,
                maximum_global_conditional_entropy=certificate["primal_entropy"]-entropy(r)+outside_log_dimension,
                entropy_maximizing_global_energy=e_witness,max_global_entropy_sufficient_budget=e_witness-e0),
             matter_record_only=dict(exact_conditional=2*np.log(3.),exact_join_deficit=0.,
                                     optimal_rod=float(rod(0)),
                                     max_global_conditional_entropy=2*np.log(3.)+outside_log_dimension,
                                     entropy_maximizing_global_energy=matter_energy(r)+8*TAU/3),
             vacuum_global_conditional_entropy=-entropy(r),
             complement_log_dimension_mean=outside_log_dimension,
             matter_parity_randomization=dict(matter_entropy_derivative=ds_m,
                   conditional_derivative_dual=dual_slope,conditional_derivative_differences=slopes,
                   steps=[check_step,check_step/2],concave_secant_enclosures=slope_bounds,optimal_rod_slope=0.0),
             native_translation_orbit=rows,energy_per_frustrated_bond=one_shift_cost)
    print(json.dumps(out,indent=2))
    (HERE/"join.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":
    with threadpool_limits(1):
        main()

