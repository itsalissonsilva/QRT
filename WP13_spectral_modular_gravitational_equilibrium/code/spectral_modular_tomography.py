"""WP13 B/C: physically specified Kraus tomography of one fixed modular operator.

No old package is executed or overwritten. All shot data are simulated experiments,
with explicit success/failure records. hbar=1; natural logs unless marked bits.
"""
from pathlib import Path
from itertools import combinations
import json
import math
import numpy as np
from scipy.linalg import expm

OUT = Path(__file__).resolve().parents[1] / 'data'
RNG = np.random.default_rng(13013026)
CHECKS = {}


def check(name, residual, tolerance=1e-10):
    r = float(abs(residual))
    CHECKS[name] = dict(residual=r, tolerance=tolerance, passed=r <= tolerance)
    assert r <= tolerance, (name, r, tolerance)


def power(a, t, support=False):
    w, u = np.linalg.eigh((a+a.conj().T)/2)
    if support:
        good = w > 1e-12
        vals = np.zeros_like(w)
        vals[good] = w[good]**t
    else:
        assert w.min() > 0
        vals = w.astype(complex)**t
    return (u*vals)@u.conj().T


def logm(a):
    w, u = np.linalg.eigh(a)
    assert w.min() > 0
    return (u*np.log(w))@u.conj().T


def enc(a):
    a = np.asarray(a)
    return dict(real=a.real.tolist(), imag=a.imag.tolist())


def matrix_units(d, charges=None):
    pairs = [(i,j) for i in range(d) for j in range(d)
             if charges is None or charges[i] == charges[j]]
    basis=[]
    for i,j in pairs:
        a=np.zeros((d,d),complex); a[i,j]=1; basis.append(a)
    return pairs,basis


def probes(basis):
    ps=[(i,i,'diag',b) for i,b in enumerate(basis)]
    for i,j in combinations(range(len(basis)),2):
        ps += [(i,j,'real',(basis[i]+basis[j])/np.sqrt(2)),
               (i,j,'imag',(basis[i]+1j*basis[j])/np.sqrt(2))]
    return ps


def polarize(qs, ps, n):
    a=np.zeros((n,n),complex)
    for q,(i,j,kind,_) in zip(qs,ps):
        if kind=='diag': a[i,i]=q
    for q,(i,j,kind,_) in zip(qs,ps):
        diag=(a[i,i]+a[j,j]).real/2
        if kind=='real': a[i,j]+=q-diag
        elif kind=='imag': a[i,j]+=1j*(diag-q)
    for i,j in combinations(range(n),2): a[j,i]=a[i,j].conjugate()
    return a


def supermatrix(sig,rho,basis):
    ri=np.linalg.inv(rho)
    return np.array([[np.vdot(a,sig@b@ri) for b in basis] for a in basis])


def extract_pair_blocks(delta,charges):
    """Partial SUPERtraces use the known labelled left/right representation.
    Returns conditional block densities and centre likelihood ratios s_q/p_q.
    """
    pairs,_=matrix_units(len(charges),charges)
    out=[]
    for charge in sorted(set(charges)):
        inds=np.flatnonzero(charges==charge)
        hs=[k for k,(i,j) in enumerate(pairs) if i in inds and j in inds]
        n=len(inds)
        block=delta[np.ix_(hs,hs)].reshape(n,n,n,n)
        right=np.einsum('ijil->jl',block)
        left=np.einsum('ijkj->ik',block)
        inv=np.linalg.inv(right).T
        mass=1/np.trace(inv).real
        out.append(dict(charge=int(charge),inds=inds,hs=hs,
                        rho=inv/np.trace(inv),sigma=left/np.trace(left),ratio=mass))
    return out


def filtered_measurement(v,sig,rho,shots=None):
    """K=V^dagger on sigma; failure is outcome0, success eigen-outcome gives1/r_k."""
    k=v.conj().T
    tau=k@sig@k.conj().T
    r,u=np.linalg.eigh(rho)
    probs=np.maximum(np.diag(u.conj().T@tau@u).real,0)
    p=float(probs.sum())
    assert p <= 1+1e-12
    allp=np.r_[probs,max(0,1-p)];allp/=allp.sum()
    exact=float(probs@(1/r))
    if shots is None: return exact,p,None
    counts=RNG.multinomial(shots,allp)
    estimate=float(counts[:-1]@(1/r)/shots)
    return estimate,p,counts.tolist()


def state_tomography(a,charges=None):
    """Born probabilities of charge-allowed rank-one projectors; no matrix-log input."""
    d=len(a);out=np.diag(np.diag(a).real).astype(complex);records=[]
    for i in range(d): records.append(dict(kind='basis',i=i,probability=float(a[i,i].real)))
    for i,j in combinations(range(d),2):
        if charges is not None and charges[i]!=charges[j]:continue
        qs=[]
        for phase in (1,1j):
            v=np.eye(d,dtype=complex)[:,i]+phase*np.eye(d,dtype=complex)[:,j]
            v/=np.sqrt(2)
            qs.append(float(np.vdot(v,a@v).real))
        out[i,j]=qs[0]-(a[i,i]+a[j,j])/2+1j*((a[i,i]+a[j,j])/2-qs[1])
        out[j,i]=out[i,j].conjugate()
        records.append(dict(kind='coherent_projectors',i=i,j=j,probabilities=qs))
    return out,records


def two_site_chain():
    """Infinite half-filled nearest-neighbour free fermion vacuum, two adjacent modes.
    C_ij=sin(pi(i-j)/2)/(pi(i-j)); Fock basis00,01,10,11.
    """
    c=1/np.pi
    p=.25-c*c
    rho=np.array([[p,0,0,0],[0,.25+c*c,c,0],[0,c,.25+c*c,0],[0,0,0,p]],complex)
    charges=np.array([0,1,1,2])
    # Actual number-preserving phase kick and within-sector random phase twirl.
    u=np.diag([1,np.exp(.61j),np.exp(-.23j),1])
    phase=np.diag([1,1,-1,1])
    sector_twirl=(rho+phase@rho@phase)/2
    sig=.82*u@rho@u.conj().T+.18*sector_twirl
    return rho,sig,charges


def tomography_run():
    rho,sig,charges=two_site_chain()
    rt,rrecords=state_tomography(rho,charges)
    st,srecords=state_tomography(sig,charges)
    check('state_tomography_rho',np.linalg.norm(rt-rho))
    check('state_tomography_sigma',np.linalg.norm(st-sig))
    _,basis=matrix_units(4,charges);n=len(basis);ps=probes(basis)
    target=supermatrix(sig,rho,basis)
    vals=[];records=[];norm_errors=[];comm_errors=[]
    Q=np.diag(charges)
    for i,j,kind,v in ps:
        q,p,_=filtered_measurement(v,sig,rho)
        k=v.conj().T
        kfail=power(np.eye(4)-k.conj().T@k, .5, support=True)
        norm_errors.append(np.linalg.norm(k.conj().T@k+kfail.conj().T@kfail-np.eye(4)))
        comm_errors.append(np.linalg.norm(k@Q-Q@k))
        vals.append(q)
        records.append(dict(i=i,j=j,kind=kind,success_probability=p,quadratic_moment=q))
    rebuilt=polarize(vals,ps,n)
    check('kraus_instrument_completeness',max(norm_errors))
    check('kraus_charge_preservation',max(comm_errors))
    check('fixed_relative_modular_reconstruction',np.linalg.norm(rebuilt-target))
    recovered=extract_pair_blocks(rebuilt,charges)
    blockrecords=[]
    for b in recovered:
        ids=b['inds'];rblock=rho[np.ix_(ids,ids)];sblock=sig[np.ix_(ids,ids)]
        check(f'relative_to_conditional_rho_{b["charge"]}',np.linalg.norm(b['rho']-rblock/np.trace(rblock)))
        check(f'relative_to_conditional_sigma_{b["charge"]}',np.linalg.norm(b['sigma']-sblock/np.trace(sblock)))
        check(f'relative_to_centre_ratio_{b["charge"]}',b['ratio']-np.trace(sblock).real/np.trace(rblock).real)
        blockrecords.append(dict(charge=b['charge'],rho=enc(b['rho']),sigma=enc(b['sigma']),centre_ratio=b['ratio']))
    rmin=float(np.linalg.eigvalsh(rho).min())
    shotrows=[]
    for shots in (2000,20000,200000):
        qhat=[];counts=[]
        for *_,v in ps:
            q,p,c=filtered_measurement(v,sig,rho,shots)
            qhat.append(q);counts.append(c)
        rec=polarize(qhat,ps,n)
        eps=float(np.max(np.abs(np.array(qhat)-vals)))
        deterministic=math.sqrt(8*n*n-7*n)*eps
        error=float(np.linalg.norm(rec-target))
        check(f'polarization_error_bound_{shots}',max(0,error-deterministic))
        ev,vec=np.linalg.eigh(rec);et,vt=np.linalg.eigh(target)
        op_error=float(np.linalg.norm(rec-target,2))
        check(f'weyl_eigenvalue_bound_{shots}',max(0,np.max(abs(ev-et))-op_error))
        projector_error=float(np.linalg.norm(np.outer(vec[:,-1],vec[:,-1].conj())-np.outer(vt[:,-1],vt[:,-1].conj()),2))
        gap=float(et[-1]-et[-2])
        check(f'isolated_projector_bound_{shots}',max(0,projector_error-2*op_error/gap))
        failprob=.01
        qbound=math.sqrt(math.log(2*n*n/failprob)/(2*shots))/rmin
        shotrows.append(dict(shots_per_probe=shots,settings=n*n,total_sigma_preparations=shots*n*n,
             frobenius_error=error,max_quadratic_error=eps,deterministic_frobenius_bound=deterministic,
             probability_99_frobenius_bound=math.sqrt(8*n*n-7*n)*qbound,
             top_projector_error=projector_error,top_projector_gap=gap,
             smallest_reconstructed_eigenvalue=float(np.linalg.eigvalsh(rec).min()),
             outcome_counts=counts))
    # Physical modular operator and cocycle: independently reconstructed state densities.
    phys=supermatrix(rho,rho,basis);phys_t=supermatrix(rt,rt,basis)
    check('physical_modular_from_tomographic_density',np.linalg.norm(phys_t-phys))
    x=basis[2]+basis[3] # invariant matrix units, arbitrary test observable
    times=[-.4,.13,.7]
    flows=[]
    for t in times:
        flow=power(rho,1j*t)@x@power(rho,-1j*t)
        xc=np.array([np.vdot(e,x) for e in basis])
        v=power(phys,1j*t)@xc
        flow2=sum(z*e for z,e in zip(v,basis))
        check(f'physical_modular_flow_{t}',np.linalg.norm(flow-flow2))
        flows.append(dict(t=t,residual=float(np.linalg.norm(flow-flow2))))
    s,t=.17,.31
    coc=lambda q:power(sig,1j*q)@power(rho,-1j*q)
    residual=np.linalg.norm(coc(s+t)-coc(s)@power(rho,1j*s)@coc(t)@power(rho,-1j*s))
    check('connes_cocycle_identity',residual)
    coc_rec=np.zeros((4,4),complex)
    for b in recovered:
        ids=b['inds']
        coc_rec[np.ix_(ids,ids)]=b['ratio']**(1j*t)*power(b['sigma'],1j*t)@power(b['rho'],-1j*t)
    check('cocycle_from_one_relative_operator',np.linalg.norm(coc_rec-coc(t)))
    # Denominator calibration and matrix-log stability without assuming exact eigenvectors.
    dr=np.diag([.001,-.001,.001,-.001]);rh=rho+dr;delta=np.linalg.norm(dr,2)
    bound=np.linalg.norm(sig,2)*delta/(rmin*(rmin-delta))
    check('inverse_calibration_operator_bound',max(0,np.linalg.norm(supermatrix(sig,rh,basis)-target,2)-bound))
    logbound=delta/(rmin-delta)
    check('physical_log_stability_bound',max(0,np.linalg.norm(logm(rh)-logm(rho),2)-logbound))
    # Centre probabilities cancel from intrinsic flow but remain in the state/entropy.
    p0=rho[0,0].real;p2=rho[3,3].real
    altered=rho.copy();altered[0,0]+=p0*.3;altered[3,3]-=p0*.3
    check('centre_reweighting_same_physical_modular',np.linalg.norm(supermatrix(altered,altered,basis)-phys))
    entropy=lambda a:float(-np.trace(a@logm(a)).real)
    # No charge reference: coherence between00and11 is operationally invisible.
    forbidden=rho.copy();forbidden[0,3]=forbidden[3,0]=.02
    restricted,_=state_tomography(forbidden,charges)
    check('gauge_invisible_offblock_coherence',np.linalg.norm(restricted-rho))
    return dict(model='two adjacent modes of half-filled infinite critical chain',rho=enc(rho),sigma=enc(sig),
        charges=charges.tolist(),algebra='M1 directsum M2 directsum M1',HS_dimension=n,settings=n*n,
        rho_eigenvalues=np.linalg.eigvalsh(rho).tolist(),rho_min=rmin,
        sigma_eigenvalues=np.linalg.eigvalsh(sig).tolist(),rho_tomography=rrecords,sigma_tomography=srecords,
        target_relative=enc(target),reconstructed_relative=enc(rebuilt),physical_modular=enc(phys),
        densities_from_relative_operator=blockrecords,
        operational_physical_operator_gap=float(np.linalg.norm(target-phys)),probes=records,
        finite_shot_runs=shotrows,flows=flows,cocycle_residual=float(residual),
        center_reweight_entropy_difference=entropy(altered)-entropy(rho),
        gauge_control_full_density_difference=float(np.linalg.norm(forbidden-rho)),
        gauge_control_full_modular_difference=float(np.linalg.norm(supermatrix(forbidden,forbidden,matrix_units(4)[1])-supermatrix(rho,rho,matrix_units(4)[1]))))


def inverse_copy_route():
    """Moment identity checked without constructing a modular measurement oracle.
    Polynomial evaluation uses stable eigenspace evaluation; coefficient norm records
    the severe noise amplification of estimating the individual copy contractions.
    """
    rho,sig,_=two_site_chain();m=np.linalg.eigvalsh(rho).min()
    a=RNG.normal(size=(4,4))+1j*RNG.normal(size=(4,4));a/=np.linalg.norm(a)
    tau=a.conj().T@sig@a
    target=float(np.trace(tau@np.linalg.inv(rho)).real)
    r,u=np.linalg.eigh(rho)
    rows=[]
    for degree in (4,16,64,256,512):
        invapprox=(u*((1-(1-r)**(degree+1))/r))@u.conj().T
        q=float(np.trace(tau@invapprox).real)
        bound=float(np.linalg.norm(sig,2)*(1-m)**(degree+1)/m)
        check(f'inverse_polynomial_tail_{degree}',max(0,abs(q-target)-bound))
        rows.append(dict(degree=degree,target=target,estimate=q,error=abs(q-target),tail_bound=bound,
            log10_coefficient_l1=(degree+1)*math.log10(2),max_copies_per_setting=degree+1))
    # At small degree direct binomial/cyclic contraction matches polynomial identity.
    degree=5
    moments=[float(np.trace(tau@np.linalg.matrix_power(rho,k)).real) for k in range(degree+1)]
    qsum=sum((-1)**k*math.comb(degree+1,k+1)*moments[k] for k in range(degree+1))
    qstable=float(np.trace(tau@((u*((1-(1-r)**(degree+1))/r))@u.conj().T)).real)
    check('cyclic_copy_polynomial_identity',qsum-qstable)
    # Explicit two-copy SWAP primitive for k=1.
    swap=np.zeros((16,16))
    for i in range(4):
        for j in range(4):swap[4*j+i,4*i+j]=1
    check('filtered_swap_contraction',np.trace(swap@np.kron(tau,rho)).real-moments[1])
    # Exact FINITE route: Newton identities from copy moments, then Cayley-Hamilton.
    d=len(rho)
    traces=[float(d)]+[float(np.trace(np.linalg.matrix_power(rho,k)).real) for k in range(1,d+1)]
    es=[1.]
    for j in range(1,d+1):
        es.append(sum((-1)**(k-1)*es[j-k]*traces[k] for k in range(1,j+1))/j)
    coeff=np.array([(-1)**k*es[d-1-k]/es[d] for k in range(d)])
    inverse=sum(c*np.linalg.matrix_power(rho,k) for k,c in enumerate(coeff))
    check('finite_Newton_Cayley_inverse',np.linalg.norm(inverse-np.linalg.inv(rho)),1e-9)
    charges=np.array([0,1,1,2]);_,basis=matrix_units(d,charges);ps=probes(basis)
    qs=[];copy_records=[]
    for i,j,kind,v in ps:
        tau=v.conj().T@sig@v
        ms=[float(np.trace(tau@np.linalg.matrix_power(rho,k)).real) for k in range(d)]
        qs.append(float(coeff@ms))
        copy_records.append(dict(i=i,j=j,kind=kind,success_probability=float(np.trace(tau).real),moments=ms))
    reconstructed=polarize(qs,ps,len(basis))
    exact=supermatrix(sig,rho,basis)
    check('finite_copy_modular_reconstruction',np.linalg.norm(reconstructed-exact),1e-8)
    # Test the actual controlled-cycle observable for k=2 and3 (not just a trace formula).
    for k in (2,3):
        factors=[tau]+[rho]*k
        state=factors[0]
        for factor in factors[1:]:state=np.kron(state,factor)
        shift=np.zeros_like(state)
        for inds in np.ndindex(*([d]*(k+1))):
            col=np.ravel_multi_index(inds,[d]*(k+1))
            row=np.ravel_multi_index((inds[-1],)+inds[:-1],[d]*(k+1))
            shift[row,col]=1
        check(f'controlled_cycle_contraction_k{k}',np.trace(shift@state).real-np.trace(tau@np.linalg.matrix_power(rho,k)).real)
    # An illustrative independent moment-shot simulation; no eigenbasis measurement.
    finite=[]
    for shots in (2000000,200000000):
        trhat=[float(d),1.]+[2*RNG.binomial(shots,(1+traces[k])/2)/shots-1 for k in range(2,d+1)]
        eh=[1.]
        for j in range(1,d+1):eh.append(sum((-1)**(k-1)*eh[j-k]*trhat[k] for k in range(1,j+1))/j)
        if eh[-1]<=0:
            finite.append(dict(shots=shots,positive_determinant=False));continue
        ah=np.array([(-1)**k*eh[d-1-k]/eh[d] for k in range(d)])
        qhat=[]
        for rec in copy_records:
            p=rec['success_probability'];mh=[]
            for k,mu in enumerate(rec['moments']):
                if k==0:mh.append(RNG.binomial(shots,p)/shots)
                else:
                    probs=np.maximum([(p+mu)/2,(p-mu)/2,1-p],0);probs/=probs.sum()
                    cnt=RNG.multinomial(shots,probs);mh.append((cnt[0]-cnt[1])/shots)
            qhat.append(float(ah@mh))
        err=np.linalg.norm(polarize(qhat,ps,len(basis))-exact)
        finite.append(dict(shots_per_scalar_setting=shots,positive_determinant=True,
            estimated_determinant=eh[-1],frobenius_error=float(err),relative_frobenius_error=float(err/np.linalg.norm(exact)),
            max_copies_per_trial=d,settings=(d-1)+len(ps)*d))
    return dict(polynomial_tail_rows=rows,small_degree_moments=moments,
        finite_route=dict(power_traces=traces[1:],elementary_coefficients=es,inverse_coefficients=coeff.tolist(),
          inverse_coefficient_l1=float(np.abs(coeff).sum()),settings=(d-1)+len(ps)*d,max_copies=d,
          reconstructed_relative=enc(reconstructed),probe_moments=copy_records,finite_shot_runs=finite),
        scope='finite exact copy-moment route plus stable-evaluation truncation comparison; determinant conditioning limits efficiency')


def scalar_obstructions():
    rho=np.diag([.65,.35]).astype(complex)
    s1=np.array([[.5,.2],[.2,.5]],complex)
    u=np.diag([1,1j]);s2=u@s1@u.conj().T
    alphas=[-1,.2,.5,1,1.7,2,3]
    rows=[]
    for a in alphas:
        qs=[float(np.trace(power(rho,a)@power(s,1-a)).real) for s in (s1,s2)]
        check(f'equal_scalar_measure_phase_{a}',qs[0]-qs[1])
        rows.append(dict(alpha=a,Q1=qs[0],Q2=qs[1]))
    basis=matrix_units(2)[1]
    ds=[supermatrix(s,rho,basis) for s in (s1,s2)]
    rec=[]
    for sig in (s1,s2):
        ps=probes(basis)
        qs=[filtered_measurement(v,sig,rho)[0] for *_,v in ps]
        rec.append(polarize(qs,ps,4))
    check('phase_control_reconstruction',max(np.linalg.norm(a-b) for a,b in zip(ds,rec)))
    # Stronger same-dimension scalar blindness: every equal pair has scalar delta_1.
    ra=np.eye(2)/2;rb=np.diag([.2,.8])
    for a in alphas:check(f'equal_pair_scalar_{a}',np.trace(power(rb,a)@power(rb,1-a)).real-1)
    return dict(fixed_denominator=enc(rho),numerators=[enc(s1),enc(s2)],petz=rows,
       fixed_basis_operator_difference=float(np.linalg.norm(ds[0]-ds[1])),
       identical_pair_physical_spectra=[np.linalg.eigvalsh(supermatrix(r,r,basis)).tolist() for r in (ra,rb)],
       statement='same scalar moments do not fix operator projectors in the labelled observable frame')


def reduced(v,ds,keep):
    rest=[i for i in range(len(ds)) if i not in keep]
    x=v.reshape(ds).transpose(keep+rest).reshape(math.prod(ds[i] for i in keep),-1)
    return x@x.conj().T


def choi_identity():
    rows=[]
    for dims in ([2,2],[2,3]):
        d=math.prod(dims)
        a=RNG.normal(size=(d,d))+1j*RNG.normal(size=(d,d));q,r=np.linalg.qr(a)
        w=q@np.diag(np.diag(r)/np.abs(np.diag(r)))
        # Input R0,R1 then output K0,K1.
        v=w.T.reshape(-1)/np.sqrt(d)
        ds=list(dims)*2
        J=reduced(v,ds,[0,1,3])
        tau=reduced(v,ds,[1,3]);sig=np.kron(np.eye(dims[0])/dims[0],tau)
        factor=dims[0]*dims[1]/d
        check(f'flat_choi_{dims}',np.linalg.norm(J@J-dims[1]/d*J))
        err=[]
        for alpha in [-.5,0,.4,1,1.4,2,2.5]:
            lhs=np.trace(power(J,alpha,True)@power(sig,1-alpha,True)).real
            rhs=factor**(alpha-1)*np.trace(power(tau,2-alpha,True)).real
            check(f'choi_petz_identity_{dims}_{alpha}',lhs-rhs,1e-8)
            err.append(dict(alpha=alpha,lhs=float(lhs),rhs=float(rhs)))
        rows.append(dict(dims=dims,cut='R1 K1 | R0 K0',rows=err))
    # Non-flat general channel: a replacer state gives a direct failure control.
    z=np.diag([.8,.2]);J=np.kron(np.eye(2)/2,z);sig=J.copy()
    lhs=float(np.trace(J@J@np.linalg.inv(sig)).real)
    return dict(unitary_cases=rows,nonflat_replacer_Q2=lhs,incorrect_flat_substitution_Q2=4,
        nonflat_control='replacer erasure pair has J=sigma, Q2=1; square-unitary flat substitution gives4')


def line_fiber():
    """Independent pulse-clock calibration of standardized logical Bell services.
    A logical qubit can be dual-rail encoded in a fixed local charge sector.
    """
    couplings=np.array([.7,1.1,.9,1.6]);clock=.30;shots=200000
    Z=np.diag([1,-1]);X=np.array([[0,1],[1,0]]);plus=np.ones(4)/2
    rows=[];costs=[]
    for j,g in enumerate(couplings):
        v=expm(-1j*g*np.kron(Z,Z)*clock)@plus
        mean=float(np.vdot(v,np.kron(X,np.eye(2))@v).real)
        nplus=RNG.binomial(shots,(1+mean)/2);estimated_mean=2*nplus/shots-1
        gest=math.acos(np.clip(estimated_mean,-1,1))/(2*clock)
        c=math.pi/(4*g);costs.append(c)
        bell=expm(-1j*g*np.kron(Z,Z)*c)@plus
        check(f'calibrated_Bell_service_{j}',np.linalg.norm(reduced(bell,[2,2],[0])-np.eye(2)/2))
        rows.append(dict(edge=[j,j+1],g=float(g),clock_time=clock,shots=shots,plus_count=int(nplus),
             estimated_g=gest,source_cost=c,estimated_cost=math.pi/(4*gest)))
    costs=np.array(costs);width=float(costs.sum());coords=np.r_[0,np.cumsum(costs)]
    mu=costs/width;subsetrows=[]
    for mask in range(1,32):
        S=[i for i in range(5) if mask>>i&1]
        cut=[int(min(S)<=i<max(S)) for i in range(4)]
        price=float(costs@cut);span=float(coords[max(S)]-coords[min(S)])
        check(f'line_shared_label_{mask}',price-span)
        subsetrows.append(dict(sites=S,cut_flags=cut,price_per_bit=price,p=price/width))
    overlap=[]
    for U in ([0,1,2,3],[1,2,3,4],[1,2,3]):
        wu=coords[max(U)]-coords[min(U)];eu=wu/width
        for i,j in combinations(U,2):
            globalp=(coords[j]-coords[i])/width
            localp=(coords[j]-coords[i])/wu
            check(f'normalized_overlap_{U}_{i}_{j}',globalp/eu-localp)
        overlap.append(dict(region=U,width=float(wu),restriction_exponent=float(eu)))
    # Ordinary restriction loses probability: arbitrarily short pulse has rank2.
    collapse=[]
    for t in (.1,.03,.01,.003):
        v=expm(-1j*np.kron(Z,Z)*t)@plus
        lam=np.linalg.eigvalsh(reduced(v,[2,2],[0]))
        p=float(2*lam.min())
        collapse.append(dict(time=t,Schmidt_rank=int(np.sum(lam>1e-14)),Bell_success_probability=p,
             expected_retry_time=t/p))
    # Square shortest-path costs are a positive cut metric but fail EG four-point.
    side=1.;diagonal=2.;violation=2*diagonal**2-4*side**2
    check('square_four_point_violation',violation-4)
    return dict(service_calibrations=rows,line_coordinates_in_source_time_units=coords.tolist(),
        laminar_weights=mu.tolist(),width=width,shared_label_costs=subsetrows,normalized_overlaps=overlap,
        free_postselection_collapse=collapse,square_four_point_violation=violation,
        interpretation='line costs select geometric generator fiber under standardized-source resource model; not unique spectral point or vacuum selection')


def run():
    OUT.mkdir(parents=True,exist_ok=True)
    results=dict(seed=13013026,hbar=1,tomography=tomography_run(),copy_route=inverse_copy_route(),
                 scalar_controls=scalar_obstructions(),choi=choi_identity(),line=line_fiber())
    (OUT/'spectral_modular_results.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
    validation=dict(count=len(CHECKS),all_passed=all(v['passed'] for v in CHECKS.values()),checks=CHECKS)
    (OUT/'spectral_validation.json').write_text(json.dumps(validation,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(checks=len(CHECKS),all_passed=validation['all_passed'],
        tomography_error=CHECKS['fixed_relative_modular_reconstruction']['residual'],
        finite_shot_errors=[v['frobenius_error'] for v in results['tomography']['finite_shot_runs']]),indent=2))
    return results


if __name__=='__main__':run()
