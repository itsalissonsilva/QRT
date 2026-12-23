"""Regional charge blocks and shared-port controls for the half-filled cyclic BCC torus."""
import json
from itertools import product
from pathlib import Path
import sys
import warnings

import numpy as np
from scipy.linalg import eigh, expm
from scipy.sparse import csr_matrix, diags, eye, kron
from scipy.sparse.linalg import LinearOperator, eigsh, lobpcg
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "../statistical-mechanics/statistical-foundation" / "cyclic"))
import joint

C, D = joint.C, joint.D
OCC, IA, IB = joint.OCC, joint.IA, joint.IB
BONDS = [joint.fock(h, OCC.tolist()) for h in joint.bond_matrices()]
H0 = sum(BONDS)
E0, U0 = eigh(H0)
MASS = np.zeros((8, 8), complex)
MASS[:4, :4] = joint.BETA
M = joint.fock(MASS, OCC.tolist())
# Fock-space left four-bit Wilson mass, also serving as a local modular-flow probe.
LOCAL_M = np.diag([sum(joint.BETA[j,j].real * ((n >> j) & 1) for j in range(4))
                   for n in range(16)])
assert np.allclose(np.diag(M), np.diag(LOCAL_M)[IA])


def lift(op, index, count):
    return kron(eye(2**index), kron(csr_matrix(op), eye(2**(count-index-1))), format="csr")


def solve(groups, gamma, t):
    count = len(groups)
    words = np.array(list(product((0, 1), repeat=count)))
    n = len(words)
    cb = [lift(C, i, count) for i in range(count)]
    db = [lift(D, i, count) for i in range(count)]
    grouped = [sum(BONDS[e] for e in group) for group in groups]
    h = kron(eye(n), csr_matrix(H0), format="csr") + gamma * kron(
        diags(t*words.sum(axis=1)), eye(len(OCC)), format="csr")
    for c,b in zip(cb,grouped):
        h += gamma*kron(c, csr_matrix(b), format="csr")
    ref = U0[:,0]
    rotor_modes=[eigh(t*D+np.vdot(ref,b@ref).real*C) for b in grouped]
    fs = [v[:,0] for _,v in rotor_modes]
    rotor = np.prod([f[words[:,i]] for i,f in enumerate(fs)], axis=0)
    if n <= 4:
        en,vec = eigh(h.toarray(), subset_by_index=(0,1))
    else:
        f = fs[0]
        orth = np.array([-f[1],f[0]])
        basis = np.stack([np.outer(rotor,ref).ravel(),
                          np.outer(rotor*orth[words[:,0]]/f[words[:,0]],ref).ravel()],axis=1)
        # Resolve the small rotor gaps also in the occupied electronic sea block.
        inv = (U0[:,1:]*(1/(E0[1:]-E0[0]+gamma*.5)))@U0[:,1:].conj().T
        ru=np.ones((1,1))
        for _,basis_r in rotor_modes:
            ru=np.kron(ru,basis_r)
        gaps=sum(vals[words[:,i]]-vals[0] for i,(vals,_) in enumerate(rotor_modes))
        rinv=(ru*(1/(gamma*(gaps+.3))))@ru.T
        def pre(xs):
            src=xs.reshape(n,len(OCC),-1).transpose(0,2,1)
            y=src@inv.T+(rinv@(src@ref.conj()))[:,:,None]*ref
            return y.transpose(0,2,1).reshape(xs.shape)
        precon=LinearOperator(h.shape,matvec=pre,matmat=pre,dtype=complex)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)
            en,vec=lobpcg(h,basis,M=precon,largest=False,tol=8e-12,maxiter=450)
    psi=vec[:,0].reshape(n,len(OCC))
    res=np.linalg.norm(h@psi.ravel()-en[0]*psi.ravel())
    if res>1e-9:
        values,states=eigsh(h,k=1,which="SA",v0=psi.ravel(),tol=8e-13,maxiter=12000)
        en[0],psi=values[0],states[:,0].reshape(n,len(OCC))
        res=np.linalg.norm(h@psi.ravel()-en[0]*psi.ravel())
    assert res<4e-9 and abs(np.linalg.norm(psi)-1)<1e-10, (res,np.linalg.norm(psi))
    return words,cb,db,h,psi,dict(energy=en[0],second_ritz=en[1],residual=res,
                                  dimension=h.shape[0],product_overlap=abs(np.vdot(np.outer(rotor,ref),psi))**2)


def blocks(psi, words):
    amp=np.zeros((len(words),16,16),complex)
    amp[:,IA,IB]=psi
    rho=amp@amp.conj().transpose(0,2,1)
    p=np.trace(rho,axis1=1,axis2=2).real
    conditional=rho/p[:,None,None]
    d,u=np.linalg.eigh(conditional)
    dm,um=eigh(rho.sum(axis=0))
    assert np.min(d)>1e-12 and np.min(dm)>1e-12
    kc=(u*(-np.log(d))[:,None,:])@u.conj().transpose(0,2,1)
    km=(um*(-np.log(dm)))@um.conj().T
    kr=-np.log(p)+words.sum(axis=1)*np.log(2.)
    mats=[km@amp,kr[:,None,None]*amp,(kc-km)@amp]
    applied=[mat[:,IA,IB] for mat in mats]
    mean=[np.vdot(psi,v).real for v in applied]
    sr=-np.sum(xlogy(p,p))+np.dot(p,words.sum(axis=1))*np.log(2.)
    sm=-np.sum(xlogy(dm,dm))
    st=sr-np.sum(p[:,None]*xlogy(d,d))
    np.testing.assert_allclose(mean,[sm,sr,st-sm-sr],atol=8e-12)
    s=0.25
    obs=LOCAL_M
    def heisenberg(vals,basis):
        U=(basis*np.exp(-1j*s*np.log(vals))[...,None,:])@basis.conj().swapaxes(-2,-1)
        return U@obs@U.conj().swapaxes(-2,-1)
    diff=heisenberg(d,u)-heisenberg(dm,um)
    rms2=np.trace(
        rho@(diff.conj().swapaxes(-2,-1)@diff),axis1=1,axis2=2).sum().real
    m=rho.sum(axis=0)
    std=np.sqrt(np.trace(m@obs@obs).real-np.trace(m@obs).real**2)
    # At the bare antiperiodic twist the occupied covariance is (I-beta/sqrt(5))/2.
    bare_coefficient=2*np.arctanh(1/np.sqrt(5))
    residue=km-bare_coefficient*LOCAL_M
    residue-=np.trace(m@residue)*np.eye(16)
    kcenter=km-np.trace(m@km)*np.eye(16)
    rel_charge_error=np.sqrt(np.trace(m@residue@residue).real/np.trace(m@kcenter@kcenter).real)
    support=dict(min_conditional_eigenvalue=float(d.min()),min_matter_eigenvalue=float(dm.min()),
                 min_endpoint_word_probability=float(p.min()),sign_resolved_regional_dimension=3**words.shape[1]*16)
    return applied,dict(full=st,matter=sm,endpoints=sr,mutual_information=sm+sr-st,
                        modular_time=s,normalized_mass_flow_difference=np.sqrt(max(rms2,0))/std,
                        bare_mass_charge_coefficient=bare_coefficient,
                        bare_mass_marginal_charge_relative_error=rel_charge_error),support


def entropies(psi,words):
    # Independent singular-value implementation, including matter purification by the right site and words.
    a=np.zeros((len(words),16,16),complex)
    a[:,IA,IB]=psi
    sq=np.linalg.svd(a,compute_uv=False)**2
    p=sq.sum(axis=1)
    sign=float(np.dot(p,words.sum(axis=1))*np.log(2.))
    regional=-np.sum(xlogy(sq,sq))+sign
    endpoints=-np.sum(xlogy(p,p))+sign
    e=np.linalg.svd(a.transpose(1,0,2).reshape(16,-1),compute_uv=False)**2
    matter=-np.sum(xlogy(e,e))
    return np.array([matter,endpoints,regional-matter-endpoints])


def analyze(name, groups, gamma, t=0.3):
    words,cs,ds,h,psi,diag=solve(groups,gamma,t)
    k,stats,support=blocks(psi,words)
    group_index={e:i for i,g in enumerate(groups) for e in g}
    n=len(groups)
    assisted=lift(joint.COMM,0,n)@psi@BONDS[0].T
    squeeze=lift(joint.COMM,0,n)@psi
    matdir=(h@(psi@M.T).ravel()).reshape(psi.shape)-(h@psi.ravel()).reshape(psi.shape)@M.T
    def density(x,e):
        i=group_index[e]
        return (x+gamma*(cs[i]@x))@BONDS[e].T + gamma*t*(ds[i]@x)/len(groups[i])
    hpsi=(h@psi.ravel()).reshape(psi.shape)
    times=[(h@density(psi,e).ravel()).reshape(psi.shape)-density(hpsi,e) for e in range(8)]
    def measure(x):
        assert abs(np.vdot(psi,x).real)<1e-10
        slopes=[2*np.vdot(x,y).real for y in k]
        cos=np.array([2*np.vdot(x,c@psi).real for c in cs])
        gsq=np.array([1+gamma**2/2+(2*gamma+gamma**2/2)*np.vdot(psi,c@psi).real for c in cs])
        gain=(gamma+gamma**2/4)*cos/gsq
        return dict(matter=slopes[0],endpoints=slopes[1],correlation=slopes[2],full=sum(slopes),
                    dmean_cos=cos.tolist(),dlog_rms_gain=gain.tolist(),tangent_norm=np.linalg.norm(x))
    measures={key:measure(x) for key,x in [("single_frame_squeeze",squeeze),("assisted_edge_0",assisted),
                                            ("hamiltonian_mass_commutator",matdir)]}
    tm=[measure(x) for x in times]
    price_time=np.array([r["dmean_cos"] for r in tm]).T
    regional_time=np.array([r["full"] for r in tm])
    _,sing,right=np.linalg.svd(price_time,full_matrices=True)
    rank=np.count_nonzero(sing>max(1e-11,1e-7*sing[0]))
    null=right[rank:]
    blind=null.T@(null@regional_time)
    magnitude=np.linalg.norm(blind)
    if magnitude>1e-9:
        normal=blind/magnitude
        blind_row=measure(sum(f*x for f,x in zip(normal,times)))
    else:
        normal=None
        blind_row=None
    # Independent entropy central differences along an exactly unitary assisted pulse.
    vals,V=eigh(BONDS[0])
    def moved(eps):
        out=psi@V.conj()
        for j,z in enumerate(vals):
            out[:,j]=lift(expm(eps*z*joint.COMM),0,n)@out[:,j]
        return entropies(out@V.T,words)
    def fd(step):
        return (moved(step)-moved(-step))/(2*step)
    extrap=(4*fd(4e-4)-fd(8e-4))/3
    row=measures["assisted_edge_0"]
    error=max(abs(extrap[j]-row[key]) for j,key in enumerate(["matter","endpoints","correlation"]))
    assert error<3e-9
    # Evaluate [[H,H[e]],C_g] on psi independently of the expectation.
    def y(x,e):
        hx=(h@x.ravel()).reshape(x.shape)
        return (h@density(x,e).ravel()).reshape(x.shape)-density(hx,e)
    e=0
    i=group_index[e]
    op_action=y(cs[i]@psi,e)-cs[i]@times[e]
    grouped=sum(BONDS[j] for j in groups[i])
    double=joint.COMM@C-C@joint.COMM
    formula=gamma**2*t*lift(double,i,n)@psi@(BONDS[e]-grouped/len(groups[i])).T
    cerr=np.linalg.norm(op_action-formula)
    assert cerr<1e-10
    out=dict(representation=name,groups=groups,gamma=gamma,t=t,ground=diag,entropies=stats,support=support,
             sources=measures,normal_edge_charges=tm,max_normal_price_slope=np.max(abs(price_time)),
             normal_response_rank=int(rank),normal_price_singular_values=sing.tolist(),
             normal_price_null_modular_norm=magnitude,normal_price_null_profile=normal.tolist() if normal is not None else None,
             normal_price_null_recomputed=blind_row,
             price_commutator_on_vacuum_norm=np.linalg.norm(formula),price_commutator_audit_error=cerr,
             charge_slopes_assisted_finite_difference=extrap.tolist(),finite_difference_max_error=error)
    if n==8:
        archived=json.loads((HERE.parents[1]/"../statistical-mechanics/statistical-foundation"/"cyclic"/"joint.json").read_text())
        match=next(r for r in archived if r["gamma"]==gamma and r["t"]==t)
        err=max(abs(row["full"]-match["rows"][1]["regional_modular_slope"]),
                abs(measures["hamiltonian_mass_commutator"]["full"]-match["rows"][5]["regional_modular_slope"]),
                abs(stats["full"]+match["full_site_conditional"]))
        assert err<3e-8
        out["previous_full_charge_max_error"]=err
    if n==1:
        assert abs(stats["mutual_information"])<1e-11
        assert stats["normalized_mass_flow_difference"]<1e-10
    return out


def main():
    cases=[("single_shared_frame",[list(range(8))]),("opposite_ports",[[i,i+4] for i in range(4)]),
           ("three_five_banks",[[0,1,2],[3,4,5,6,7]]),("three_three_two_banks",[[0,1,4],[2,3,5],[6,7]]),
           ("asymmetric_four_four",[[0,1,2,4],[3,5,6,7]]),("independent",[[i] for i in range(8)])]
    result=[]
    for name,groups in cases:
        for g in (.25,.08,.025,.008):
            r=analyze(name,groups,g)
            result.append(r)
            print(name,g,r["entropies"]["mutual_information"],r["finite_difference_max_error"],flush=True)
    (HERE/"charges.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")


if __name__=="__main__":
    with threadpool_limits(1):
        main()
