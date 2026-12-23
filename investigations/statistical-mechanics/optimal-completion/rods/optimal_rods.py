"""Infer station-frame RMS rods from an independently measured two-station matter marginal."""
import argparse
import json
from pathlib import Path
import sys

import numpy as np
from scipy import sparse as sp
from scipy.linalg import eigh
from scipy.sparse.linalg import LinearOperator, cg, eigsh
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
FRAMES = HERE.parents[1] / "../gravitation/boundary-charges" / "frames"
sys.path.insert(0, str(FRAMES))
from station import CONFIGS, N, RW, SIGX, SIGZ, bundles, frame_space


def local_bases():
    blocks = []
    for i in range(16):
        a = np.zeros((16,16), complex)
        a[i,i] = 1
        blocks.append(a)
        for j in range(i):
            if j.bit_count() == i.bit_count():
                for x in (1., 1j):
                    a = np.zeros((16,16), complex)
                    a[i,j], a[j,i] = x / np.sqrt(2), np.conj(x) / np.sqrt(2)
                    blocks.append(a)
    assert len(blocks) == 70
    return np.stack(blocks)


def second(matrix):
    result = np.zeros((16,16), complex)
    for i,j in zip(*matrix.nonzero()):
        for n in range(16):
            if n >> j & 1:
                m = n ^ (1 << j)
                if not m >> i & 1:
                    sign = ((n % (1 << j)).bit_count() + (m % (1 << i)).bit_count()) % 2
                    result[m | (1 << i),n] += (-1)**sign * matrix[i,j]
    return result


def sources():
    one = {}
    for i in (0,1):
        for name,op in (("mass", SIGZ), ("number",np.eye(2)), ("orbital_x",SIGX)):
            h = np.zeros((4,4), complex)
            sl = slice(2*i,2*i+2)
            h[sl,sl] = op
            one[f"{name}{i}"] = h
    for name,op in (("vector_hop",1j*SIGX/2),("wilson_hop",-RW*SIGZ/2)):
        h = np.zeros((4,4), complex)
        h[:2,2:] = np.exp(1j*np.pi/N) * op
        h[2:,:2] = h[:2,2:].conj().T
        one[name] = h
    one["wilson_bond"] = one["vector_hop"] + one["wilson_hop"] + RW*(one["mass0"]+one["mass1"])/2
    for i in range(4):
        for j in range(i+1):
            for name, x in (("re",1.),("im",1j)):
                if i==j and name=="im":
                    continue
                h = np.zeros((4,4), complex)
                h[i,j] = x if i==j else x/np.sqrt(2)
                h[j,i] = h[i,j].conjugate()
                one[f"{name}{i}{j}"] = h
    return {k:second(v) for k,v in one.items()}


def gauge_check():
    """Gauge the real structure and exhibit the particle--hole grading on each bundle."""
    spingauge = np.diag([1,1j])
    gauge = np.kron(np.diag(np.exp(-1j*np.pi*np.arange(N)/N)),spingauge)
    chiral = np.kron(np.eye(N),SIGX)
    reality, grading = [],[]
    for x in range(N):
        y = (x+1)%N
        sx,sy = slice(2*x,2*x+2),slice(2*y,2*y+2)
        h = np.zeros((8,8),complex)
        h[sx,sx] = h[sy,sy] = RW*SIGZ/2
        h[sx,sy] = np.exp(1j*np.pi/N)*(1j*SIGX-RW*SIGZ)/2
        h[sy,sx] = h[sx,sy].conj().T
        real_h = gauge.conj().T@h@gauge
        reality.append(abs(real_h.imag).max())
        grading.append(np.linalg.norm(chiral@real_h+real_h@chiral))
    assert max(reality+grading)<1e-14
    return dict(max_imaginary_bundle=max(reality),max_anticommutator= max(grading))


IA = np.array(CONFIGS) % 16
IB = np.array(CONFIGS) // 16


def global_matter(local):
    return sp.csr_matrix(local[IA[:,None],IA[None,:]] * (IB[:,None]==IB[None,:]))


def rho_m(psi):
    a = np.zeros((psi.size//70,16,16),complex)
    a[:,IA,IB] = psi.reshape(-1,70)
    return np.einsum("fij,fkj->ik",a,a.conj())


def vacuum(h, start):
    ev,vec = eigsh(h,k=1,which="SA",v0=start,tol=2e-13)
    return ev[0], vec[:,0]


def rank_test(jac,krow,b,ref):
    # Orthonormalize the declared physical source span in the common HS
    # coordinates. Rod responses and K do not enter its construction.
    u,s,_ = np.linalg.svd(b,full_matrices=False)
    basis = u[:,s>max(s[0]*1e-11,1e-13)]
    a = jac @ basis
    _,s,vh = np.linalg.svd(a,full_matrices=True)
    rank = int(np.sum(s > max(s[0]*1e-8,1e-11)))
    k = krow @ basis
    resid = vh[rank:].T @ (vh[rank:] @ k)
    norm = np.linalg.norm(resid)
    out = dict(source_dimension=basis.shape[1],rod_rank=rank,singular_values=s.tolist(),
               modular_covector_norm=np.linalg.norm(k),nullspace_modular_norm=norm)
    witness = None
    if norm>1e-9:
        witness = basis@(resid/norm)
        out["rod_null_modular_slope"] = krow@witness
        out["rod_null_max_gain_slope"] = np.abs(jac@witness).max()
        out["area_at_station0"] = -(jac@witness)[[0,3]].sum()/ref**3
    return out,witness


def run(d):
    phases, kinetic, cosine = frame_space(d)
    gain = 1+.25*cosine
    nf = len(phases)
    bonds = [sp.kron(sp.diags(gain[:,i]),op,format="csr") for i,op in enumerate(bundles())]
    kin = [sp.kron(t,sp.eye(70),format="csr") for t in kinetic]
    h = sum(bonds)+sum(kin)
    eg,psi = vacuum(h,np.random.default_rng(117).normal(size=h.shape[0]))
    D = h-eg*sp.eye(h.shape[0],format="csr")
    def center(v):
        return v - psi*np.vdot(psi,v)
    system = LinearOperator(h.shape,matvec=lambda v:D@v+psi*np.vdot(psi,v),dtype=complex)
    q = local_bases()
    ops = [global_matter(a) for a in q]
    def applied(o):
        return (o@psi.reshape(nf,70).T).T.ravel()
    w = np.stack([center(applied(a)) for a in ops],axis=1)
    x = np.zeros_like(w)
    residuals = []
    for i in range(len(q)):
        y,info = cg(system,w[:,i],rtol=2e-11,atol=2e-14,maxiter=2500)
        assert not info
        x[:,i] = center(y)
        residuals.append(np.linalg.norm(D@x[:,i]-w[:,i]))
    chi = 2*(w.conj().T@x).real
    chi = (chi+chi.T)/2
    cv,cu = eigh(chi)
    alive = cv > cv[-1]*1e-11
    inv = (cu[:,alive]/cv[alive])@cu[:,alive].T
    def coeff(a):
        return np.einsum("aij,ij->a",q.conj(),a).real
    m0 = rho_m(psi)
    p,u = eigh(m0)
    assert min(p)>1e-11
    krow = coeff((u*(-np.log(p)))@u.conj().T) @ chi
    mean_gain = np.sqrt(np.sum(abs(psi.reshape(nf,70))**2,axis=1)@(gain**2))
    rodvectors = psi[:,None]*np.repeat(gain**2/(2*mean_gain),70,axis=0)
    jac = 2*(rodvectors.conj().T@x).real
    obs = sources()
    bs = {k:coeff(a) for k,a in obs.items()}
    ranks = {}
    witness = None
    for label,keys in (
        ("site_mass_and_complete_bond",["mass0","mass1","wilson_bond"]),
        ("resolved_wilson_terms",["mass0","mass1","wilson_hop","vector_hop"]),
        ("all_local_one_body",[k for k in obs if k[:2] in ("im","re")]),
        ("full_local_matter",None)):
        basis = np.stack([bs[k] for k in keys],axis=1) if keys else np.eye(len(q))
        test, candidate = rank_test(jac,krow,basis,mean_gain.mean())
        ranks[label] = test
        if witness is None and candidate is not None:
            witness = (label,candidate)
    wilson = ["mass0","mass1","wilson_hop","vector_hop"]
    columns = np.stack([bs[k] for k in wilson],axis=1)
    rods = jac@columns
    fields = np.linalg.solve(rods.T,-krow@columns)
    star = (jac+np.roll(jac,1,axis=0))/2
    refj = mean_gain.mean()
    derivative_v01 = -3*(star[0]+star[1])/refj**4
    derivative_a0 = -2*star[0]/refj**3
    # A unit alternating material bond profile is fixed a priori by the
    # kernel of station averaging. Normalization of the source uses only rods.
    alt_coeff = np.linalg.solve(rods,[1.,-1.,1.,-1.])
    alt_coeff /= np.linalg.norm(columns@alt_coeff)
    alt = columns@alt_coeff
    # Spatial source balancing only uses the inferred volume. Choose mass0
    # and the full link load independently, cancelling both with mass1.
    fixed_v = []
    for name in ("mass0","wilson_bond","vector_hop","wilson_hop"):
        other = bs["mass1"]
        weight = -(derivative_v01@bs[name])/(derivative_v01@other)
        trial = bs[name]+weight*other
        area = derivative_a0@trial
        fixed_v.append(dict(source=name,mass1_compensation=weight,dvolume=derivative_v01@trial,
                            station0_darea=area,completion_slope=-krow@trial))
    geometry = dict(rod_matrix=rods.tolist(),source_order=wilson,
                    condition_number=np.linalg.cond(rods),completion_per_rod=fields.tolist(),
                    holdout_one_body_defect=max(abs((fields@jac+krow)@bs[k]) for k in obs),
                    null_star_source=alt_coeff.tolist(),null_star_rods=(jac@alt).tolist(),
                    null_star_gains=(star@alt).tolist(),null_star_modular=krow@alt,
                    null_star_volume=derivative_v01@alt,volume_balanced_readings=fixed_v)
    assert geometry["holdout_one_body_defect"]<1e-7
    assert max(abs(star@alt))<1e-12 and abs(krow@alt)>1e-4
    def record(v):
        m = 2*(w.conj().T@v).real
        pred = x@(inv@m)
        diff = v-pred
        excess = np.vdot(v,D@v).real
        selected = np.vdot(pred,D@pred).real
        extra = np.vdot(diff,D@diff).real
        dj = 2*(rodvectors.conj().T@v).real
        inferred = 2*(rodvectors.conj().T@pred).real
        return dict(matter_record_norm=np.linalg.norm(m),actual_gain_slopes=dj.tolist(),
                    inferred_gain_slopes=inferred.tolist(),matter_entropy_slope=coeff((u*(-np.log(p)))@u.conj().T)@m,
                    energy_actual=excess,energy_minimum=selected,additional_energy=extra,
                    orthogonality_defect=abs(excess-selected-extra),
                    norm_lift_difference=np.linalg.norm(diff),
                    station0_transverse_area=-(inferred[0]+inferred[3])/mean_gain.mean()**3)
    diagnostics={}
    for tag in ("mass0","wilson_bond","vector_hop","wilson_hop"):
        diagnostics[tag]=record(x@bs[tag])
    mass0 = sp.kron(sp.eye(nf),global_matter(obs["mass0"]),format="csr")
    hf = kin[0]+(bonds[0]+bonds[-1])/2
    for tag,o in [("native_lapse_commutator",hf),("mass_commutator",mass0)]:
        diagnostics[tag] = record(center(D@(o@psi)))
    probes = [("mass0",bs["mass0"]),("wilson_bond",bs["wilson_bond"]),("alternating_rods",alt)]
    if witness:
        label,vec = witness
        probes.append(("rod_null_"+label,vec))
        ranks[label]["witness_HS_coefficients_by_local_basis"] = vec.tolist()
    finite = []
    for name,b in probes:
        op = sp.kron(sp.eye(nf),global_matter(np.einsum("k,kij->ij",b,q)),format="csr")
        for s in ((2e-3,1e-3) if d==3 else (1e-3,)):
            before,after = [vacuum(h-a*op,psi)[1] for a in (-s,s)]
            dm = (rho_m(after)-rho_m(before))/(2*s)
            m = coeff(dm)
            rod = lambda y:np.sqrt(np.sum(abs(y.reshape(nf,70))**2,axis=1)@(gain**2))
            measured = (rod(after)-rod(before))/(2*s)
            inferred = jac@inv@m
            entropy = lambda y: -sum(v*np.log(v) for v in np.linalg.eigvalsh(rho_m(y)))
            ds = (entropy(after)-entropy(before))/(2*s)
            exact = krow@b
            assert abs(ds-exact)<1e-5 and max(abs(measured-inferred))<1e-7
            finite.append(dict(source=name,step=s,actual_gain=measured.tolist(),inferred_gain=inferred.tolist(),
                               linear_gain=(jac@b).tolist(),max_gain_error=max(abs(measured-inferred)),
                               modular_slope=exact,entropy_finite_difference=ds))
    return dict(angles=d,dimension=h.shape[0],region=[0,1],ground_energy=eg,
                ground_residual=np.linalg.norm(D@psi),minimum_matter_eigenvalue=min(p),
                projected_solve_residual=max(residuals),susceptibility_rank=int(alive.sum()),
                susceptibility_min_active=min(cv[alive]),susceptibility_max=max(cv),
                reference_gains=mean_gain.tolist(),symmetries=gauge_check(),ranks=ranks,
                geometry=geometry,probes=diagnostics,
                finite_source_checks=finite)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--angles",type=int,default=3)
    d=ap.parse_args().angles
    with threadpool_limits(1):
        out=run(d)
    (HERE/f"rods_d{d}.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print("reference",out["ground_energy"],out["projected_solve_residual"],out["susceptibility_rank"])
    for k,v in out["ranks"].items(): print(k,v["rod_rank"],v["nullspace_modular_norm"],v.get("rod_null_max_gain_slope"))
    for k,v in out["probes"].items(): print(k,v["inferred_gain_slopes"],v["matter_entropy_slope"],v["energy_actual"],v["energy_minimum"])
    for r in out["finite_source_checks"]: print(r["source"],r["step"],r["max_gain_error"],r["entropy_finite_difference"])

