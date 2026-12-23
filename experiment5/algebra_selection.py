"""Nine discriminating channel/model classes, with analytic positive/negative controls."""
import numpy as np
from scipy.linalg import null_space, eigh, expm
from common import *

def collective_jumps(n=3):
    return [sum(kron(*[p/2 if i==j else I2 for i in range(n)]) for j in range(n)) for p in (X,Y,Z)]

def collective_basis():
    fn=lindblad_heis(collective_jumps())
    return kernel_basis(superop(fn,8),8),fn

def qec_control():
    v=np.zeros((8,2),complex);v[0,0]=1;v[7,1]=1
    errors=[np.eye(8)]+[kron(*[X if i==j else I2 for i in range(3)]) for j in range(3)]
    probs=np.array([.55,.15,.17,.13])
    recovery=[v.conj().T@e for e in errors]
    nk=[np.sqrt(p)*e for p,e in zip(probs,errors)]
    logical=lambda a: channel(recovery,channel(nk,v@a@v.conj().T))
    choi=np.zeros((4,4),complex); ident=np.zeros_like(choi)
    for i in range(2):
        for j in range(2):
            a=np.zeros((2,2));a[i,j]=1
            choi+=np.kron(a,logical(a))/2;ident+=np.kron(a,a)/2
    kl=max(np.linalg.norm(v.conj().T@a.conj().T@b@v-np.trace(v.conj().T@a.conj().T@b@v)*np.eye(2)/2) for a in errors for b in errors)
    plus=np.ones((2,2))/2
    bad=channel(recovery,kron(Z,I2,I2)@v@plus@v.conj().T@kron(Z,I2,I2))
    return dict(kl_residual=float(kl),normalized_choi_trace_distance=trace_distance(choi,ident),
                recovery_tp_error=float(np.linalg.norm(sum(r.conj().T@r for r in recovery)-np.eye(8))),
                uncorrected_phase_error_distance=trace_distance(bad,plus),level='1: prescribed code and noise')

def signalling_control(complete=False):
    local=lambda p,i:kron(*[p if k==i else I2 for k in range(3)])
    edges=[(0,1),(1,2)]+([(0,2)] if complete else [])
    h=sum((local(X,i)@local(X,j)+local(Y,i)@local(Y,j))/2 for i,j in edges)
    scores=[]
    for t in (.001,.002,.004):
        u=expm(-1j*t*h); a=u.conj().T@local(Z,0)@u
        scores.append(dict(t=t,near=float(np.linalg.norm(a@local(X,1)-local(X,1)@a)/np.sqrt(8)),
                           far=float(np.linalg.norm(a@local(X,2)-local(X,2)@a)/np.sqrt(8))))
    return scores

def run():
    rng=np.random.default_rng(20261128); out={}
    us=[haar(6,rng) for _ in range(3)]; ks=[u/np.sqrt(3) for u in us]
    out['random_unitary']=algebra_audit(fixed_basis(lambda a:channel(ks,a,True),6))
    q,_=np.linalg.qr(rng.normal(size=(12,4))+1j*rng.normal(size=(12,4)))
    ks2=[q[4*i:4*(i+1)] for i in range(3)]
    b=fixed_basis(lambda a:channel(ks2,a,True),4)
    rho=np.eye(4)/4
    for _ in range(1000):rho=channel(ks2,rho)
    out['generic_cptp']={**algebra_audit(b),'stationary_min_eigenvalue':float(np.linalg.eigvalsh(rho).min()),
                         'stationarity_error':float(np.linalg.norm(channel(ks2,rho)-rho))}
    dep=lambda a:depolarize_factor(a,(2,3),1)
    b=fixed_basis(dep,6);out['noiseless_M2']=algebra_audit(b)
    u=haar(4,rng); diag=lambda a:np.diag(np.diag(a))
    scr=lambda a:u@diag(u.conj().T@a@u)@u.conj().T
    bs=fixed_basis(scr,4)
    out['scrambled_local_dephasing']={**algebra_audit(bs),
      'covariance_error':float(np.linalg.norm(projector(bs)-np.kron(u.conj(),u)@projector(fixed_basis(diag,4))@np.kron(u.T,u.conj().T)))}
    cb,lf=collective_basis();out['collective_su2']=algebra_audit(cb)
    ug=haar(8,rng);cg=lambda a:ug@lf(ug.conj().T@a@ug)@ug.conj().T
    cgb=kernel_basis(superop(cg,8),8)
    out['collective_su2']['global_conjugation_error']=float(np.linalg.norm(projector(cgb)-np.kron(ug.conj(),ug)@projector(cb)@np.kron(ug.T,ug.conj().T)))
    out['competing_decoherence']={'Z_only':algebra_audit(kernel_basis(superop(lindblad_heis([Z]),2),2)),
                                 'Z_and_X':algebra_audit(kernel_basis(superop(lindblad_heis([Z,X]),2),2))}
    # Global spectral degeneracy selects blocks, not a spatial tensor factorization.
    # One global Hermitian matrix; its degeneracies are supplied, not emergent.
    u6=haar(6,rng);a=u6@np.diag([0,0,1,1,1,2])@u6.conj().T
    out['global_degenerate_observable']=algebra_audit(kernel_basis(superop(lindblad_heis([a]),6),6))
    eps=.01
    l=lambda a:depolarize_factor(a,(2,2),1)-a+eps*(depolarize_factor(a,(2,2),0)-a)
    ls=superop(l,4);ev,uv=eigh(-ls)
    slow=basis_from_columns(uv[:,ev<.02],4)
    out['metastable']={**algebra_audit(slow),'exact_dimension':len(kernel_basis(ls,4)),
                       'rates':ev.round(12).tolist(),'slow_retention_t5':float(np.exp(-eps*5)),
                       'fast_retention_t5':float(np.exp(-5))}
    # A weak generic Hamiltonian perturbation tests stability of the isolated slow space.
    h=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4));h=(h+h.conj().T)/2;h/=np.linalg.norm(h)
    pert=[]
    for delta in (0.,.001,.01,.05):
        lp=ls+superop(lambda a:1j*delta*(h@a-a@h),4)
        w,v=np.linalg.eig(lp);idx=np.argsort(np.abs(w))[:4];qp,_=np.linalg.qr(v[:,idx])
        bp=basis_from_columns(qp,4)
        pert.append(dict(delta=delta,projector_distance=float(np.linalg.norm(projector(bp)-projector(slow),2)),**algebra_audit(bp)))
    out['metastable']['perturbations']=pert
    # Slow eigenvectors need not be closed: E01 E12 = E02.
    aa=np.diag([0.,1.,2.]); fn=lindblad_heis([aa]); ew,eu=eigh(-superop(fn,3))
    sb=basis_from_columns(eu[:,ew<.51],3); e01=np.zeros((3,3));e01[0,1]=1;e12=np.zeros((3,3));e12[1,2]=1
    prod=vec(e01@e12)
    out['slow_non_algebra']={**algebra_audit(sb),'rates':ew.tolist(),
                             'explicit_product_leakage':float(np.linalg.norm(prod-projector(sb)@prod))}
    # UCP idempotent fixed operator system without a faithful stationary state.
    def badfix(a):return np.diag([a[0,0],a[1,1],(a[0,0]+a[1,1])/2])
    d=np.diag([1.,-1.,0.])
    out['nonfaithful_counterexample']={**algebra_audit(fixed_basis(badfix,3)),
      'D_fixed_error':float(np.linalg.norm(badfix(d)-d)),
      'D_squared_fixed_error':float(np.linalg.norm(badfix(d@d)-d@d))}
    out['qec']=qec_control()
    out['locality_chain_positive_control']=signalling_control(False)
    out['locality_complete_negative_control']=signalling_control(True)
    # Noise alone does not supply control over its fixed observables.
    out['accessibility_warning']='All recovery and record channels must be independently admitted operational transformations; fixedness alone does not authorize them.'
    out['seed']=20261128
    return out

if __name__=='__main__':save('algebra_selection',run())
