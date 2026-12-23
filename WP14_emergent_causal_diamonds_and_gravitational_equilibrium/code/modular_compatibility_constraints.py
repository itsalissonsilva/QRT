"""WP14G: actual modular covariance constraints and their entropy kernel.

Independent finite regulator of the selected checkerboard QCA component.
No WP13 implementation is imported or rerun. No area reward is introduced.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from scipy.linalg import block_diag, expm, svd

OUT = Path(__file__).resolve().parents[1] / "data"


def herm(a):
    return (a + a.conj().T) / 2


def log_positive(a):
    w, u = np.linalg.eigh(herm(a))
    if w.min() <= 0:
        raise ValueError("Nonfaithful matrix: no clipping is permitted")
    return (u * np.log(w)) @ u.conj().T


def modular(c):
    return log_positive(np.eye(len(c))-c)-log_positive(c)


def entropy(c):
    w = np.linalg.eigvalsh(herm(c))
    if w.min() <= 0 or w.max() >= 1:
        raise ValueError("Covariance is outside the faithful regional domain")
    return float(-np.sum(w*np.log(w)+(1-w)*np.log1p(-w)))


def divided_log(w):
    out = np.empty((len(w), len(w)))
    for i, a in enumerate(w):
        for j, b in enumerate(w):
            out[i, j] = (1/((a+b)/2) if abs(a-b) < 1e-10*max(a,b)
                         else (np.log(a)-np.log(b))/(a-b))
    return out


def modular_derivative(c):
    """Return the Frechet derivative X -> D[log(1-C)-log C](X)."""
    w,u=np.linalg.eigh(herm(c))
    weight=-(divided_log(w)+divided_log(1-w))
    return lambda x: herm(u@(weight*(u.conj().T@x@u))@u.conj().T)


def real_vector(a):
    return np.concatenate((a.real.ravel(),a.imag.ravel()))


def block_hermitian_basis(n, blocks):
    """Declared flavor/chirality preserving preparation algebra, HS normalized."""
    basis=[]
    for z in range(blocks):
        for i in range(n):
            a=np.zeros((n*blocks,n*blocks),complex)
            a[z*n+i,z*n+i]=1
            basis.append(a)
            for j in range(i+1,n):
                for val in (1,1j):
                    a=np.zeros((n*blocks,n*blocks),complex)
                    a[z*n+i,z*n+j]=val/np.sqrt(2)
                    a[z*n+j,z*n+i]=complex(val).conjugate()/np.sqrt(2)
                    basis.append(a)
    return np.asarray(basis)


def selected_component(n, flavors=2):
    """Antiperiodic coarse ring. Two-step original QCA translates a coarse site."""
    k=2*np.pi*(np.arange(n)+.5-n/2)/n
    fourier=np.exp(1j*np.outer(np.arange(n),k))/np.sqrt(n)
    shift=np.zeros((n,n),complex)
    for i in range(n-1):
        shift[i+1,i]=1
    shift[0,-1]=-1
    right=herm((fourier*(k<0))@fourier.conj().T)
    left=np.eye(n)-right
    p=block_diag(*([right,left]*flavors))
    u=block_diag(*([shift,shift.conj().T]*flavors))
    spatial=block_diag(*([shift]*(2*flavors)))
    # Supplied positive-energy branch used ONLY to expose the vacuum level set.
    h=block_diag(*([herm((fourier*k)@fourier.conj().T),
                    herm((fourier*(-k))@fourier.conj().T)]*flavors))
    return p,u,spatial,h


def regions(n,m,spatial,flavors):
    base=block_diag(*([np.eye(n,dtype=complex)[:,:m]]*(2*flavors)))
    return [np.linalg.matrix_power(spatial,x)@base for x in range(n)]


def compatibility(c,u,embeddings,times=(-.31,.17,.43)):
    ks=[modular(e.conj().T@c@e) for e in embeddings]
    # In translated local frames the actual CAR modular action is exp(+it k).
    return dict(process_covariance=float(np.linalg.norm(u@c@u.conj().T-c)),
        regional_generator_covariance=max(float(np.linalg.norm(k-ks[0])) for k in ks),
        regional_unitary_covariance=max(float(np.linalg.norm(expm(1j*t*k)-
                 expm(1j*t*ks[0]))) for k in ks for t in times))


def positive_interval(c,x):
    def interval(a,y):
        w,v=np.linalg.eigh(herm(a))
        if w.min()<=0:
            raise ValueError("A two-sided global interval requires faithfulness")
        inv=(v*(1/np.sqrt(w)))@v.conj().T
        ev=np.linalg.eigvalsh(herm(inv@y@inv))
        lo=max([-np.inf]+[-1/z for z in ev if z>1e-13])
        hi=min([np.inf]+[-1/z for z in ev if z< -1e-13])
        return lo,hi
    a,b=interval(c,x);d,e=interval(np.eye(len(c))-c,-x)
    return float(max(a,d)),float(min(b,e))


def kernel_test(n,m,flavors=2,epsilon=.08):
    p,u,spatial,h=selected_component(n,flavors)
    c=(1-epsilon)*p+epsilon*np.eye(len(p))/2
    es=regions(n,m,spatial,flavors);e0=es[0]
    cr=herm(e0.conj().T@c@e0);kr=modular(cr)
    derivs=[modular_derivative(herm(e.conj().T@c@e)) for e in es]
    basis=block_hermitian_basis(n,2*flavors)
    def constraint_derivative(x):
        d0=derivs[0](e0.conj().T@x@e0)
        parts=[real_vector(u@x@u.conj().T-x)]
        parts.extend(real_vector(df(e.conj().T@x@e)-d0)
                     for e,df in zip(es[1:],derivs[1:]))
        parts.append(np.array([np.trace(x).real]))
        return np.concatenate(parts)
    jac=np.column_stack([constraint_derivative(b) for b in basis])
    norms=np.linalg.norm(jac,axis=1)
    active=norms>1e-12
    scaled=jac[active]/norms[active,None]
    _,s,vh=svd(scaled,full_matrices=False,check_finite=False)
    rank=int(np.sum(s>1e-9*s[0]))
    null=vh[rank:].T
    grad=np.array([np.trace(kr@(e0.conj().T@b@e0)).real for b in basis])
    residual=null@(null.T@grad)
    residual_norm=np.linalg.norm(residual)
    x=np.einsum('i,ijk->jk',residual/residual_norm,basis)
    a,b=positive_interval(c,x);dt=min(1e-5,.01*min(-a,b))
    slope=float(np.trace(kr@(e0.conj().T@x@e0)).real)
    fd=(entropy(e0.conj().T@(c+dt*x)@e0)-
        entropy(e0.conj().T@(c-dt*x)@e0))/(2*dt)
    tested=compatibility(c+dt*x,u,es)
    # Independent finite-difference check of the full operator-valued Jacobian.
    rng=np.random.default_rng(1400+n)
    coeff=rng.normal(size=len(basis));coeff/=np.linalg.norm(coeff)
    y=np.einsum('i,ijk->jk',coeff,basis);jt=1e-6
    def nonlinear(z):
        kk=[modular(e.conj().T@z@e) for e in es]
        parts=[real_vector(u@z@u.conj().T-z)]
        parts.extend(real_vector(k-kk[0]) for k in kk[1:])
        parts.append(np.array([np.trace(z).real]))
        return np.concatenate(parts)
    fdj=(nonlinear(c+jt*y)-nonlinear(c-jt*y))/(2*jt)
    expected=jac@coeff
    fdj_error=np.linalg.norm(fdj-expected)/np.linalg.norm(expected)
    # Same eigenbasis proves these kernel vectors integrate exactly.
    exact_kernel_error=float(np.linalg.norm(u@x@u.conj().T-x))
    ans=dict(coarse_sites=n,region_coarse_sites=m,flavors=flavors,
         one_particle_dimension=len(c),declared_real_tangent_dimension=len(basis),
         epsilon_reference=epsilon,Jacobian_rank=rank,kernel_dimension=null.shape[1],
         expected_kernel_dimension=2*flavors*n-1,
         smallest_nonzero_singular_value=float(s[rank-1]),
         largest_null_singular_value=float(s[rank]) if rank<len(s) else 0.,
         entropy_covector_kernel_norm=float(residual_norm),
         entropy_derivative=slope,entropy_derivative_fd=float(fd),
         number_derivative=float(np.trace(x).real),
         physical_branch_energy_derivative=float(np.trace(h@x).real),
         exact_process_kernel_error=exact_kernel_error,
         Jacobian_annihilation_error=float(np.linalg.norm(jac@(residual/residual_norm))),
         Jacobian_finite_difference_relative_error=float(fdj_error),
         positive_global_interval=[a,b],step=dt,post_perturbation_compatibility=tested,
         volume_derivative=0.,spectral_geometry_response=0.,
         eta_dependence="none: geometric derivative zero")
    assert null.shape[1]==2*flavors*n-1
    assert abs(fd-slope)/slope<1e-5 and residual_norm>.1
    assert fdj_error<1e-6 and abs(ans['number_derivative'])<1e-11
    assert exact_kernel_error<1e-10
    assert max(tested.values())<1e-9
    return ans


def vacuum_path(n,m,flavors=2):
    p,u,spatial,h=selected_component(n,flavors)
    es=regions(n,m,spatial,flavors);e=es[0]
    cr=herm(e.conj().T@p@e);x=np.eye(len(p))/2-p;xr=e.conj().T@x@e
    k=modular(cr)
    slope=float(np.trace(k@xr).real)
    vals=np.linalg.eigvalsh(cr)
    positive_formula=float(np.sum((.5-vals)*np.log((1-vals)/vals)))
    dt=1e-6
    fd=(-3*entropy(cr)+4*entropy(cr+dt*xr)-entropy(cr+2*dt*xr))/(2*dt)
    rows=[dict(epsilon=z,**compatibility((1-z)*p+z*np.eye(len(p))/2,u,es))
          for z in (0.,.001,.08,.3)]
    ans=dict(coarse_sites=n,region_coarse_sites=m,flavors=flavors,
        vacuum_projector_error=float(np.linalg.norm(p@p-p)),
        regional_covariance_gap=float(min(vals.min(),1-vals.max())),
        entropy_derivative=slope,positive_spectral_formula=positive_formula,
        right_derivative_fd=float(fd),number_derivative=float(np.trace(x).real),
        physical_branch_energy_derivative=float(np.trace(h@x).real),
        physical_global_epsilon_domain=[0.,2.],compatibility_along_path=rows,
        geometry_response=0.,domain="At epsilon=0 this is a one-sided physical tangent cone; negative epsilon is forbidden.")
    assert slope>0 and abs(positive_formula-slope)<1e-9
    assert abs(fd-slope)/slope<1e-4
    assert max(max(r[k] for k in ('process_covariance','regional_generator_covariance',
                                 'regional_unitary_covariance')) for r in rows)<1e-8
    return ans


def nesting_and_frames():
    n,m,flavors=8,4,2
    p,u,spatial,h=selected_component(n,flavors)
    c=.92*p+.04*np.eye(len(p))
    es=regions(n,m,spatial,flavors);e=es[0]
    cb=e.conj().T@c@e;kb=modular(cb)
    # A proper two-site subregion, with the same field embedding in each block.
    j=block_diag(*([np.eye(m,dtype=complex)[:,:2]]*(2*flavors)))
    cc=j.conj().T@cb@j;kc=modular(cc)
    generator_defect=np.linalg.norm(kb@j-j@kc)
    unitary_defect=np.linalg.norm(expm(.23j*kb)@j-j@expm(.23j*kc))
    coupling_defect=np.linalg.norm((np.eye(len(cb))-j@j.conj().T)@kb@j)
    # A genuine common ambient change transports state, ports, and process.
    rng=np.random.default_rng(142)
    a=rng.normal(size=c.shape)+1j*rng.normal(size=c.shape)
    a=herm(a);a/=np.linalg.norm(a)
    w=expm(.23j*a);ct=w@c@w.conj().T;et=w@e;ut=w@u@w.conj().T
    dc=1j*(a@c-c@a);de=1j*a@e
    regional_tangent=de.conj().T@c@e+e.conj().T@dc@e+e.conj().T@c@de
    out=dict(nesting_generator_intertwining_defect=float(generator_defect),
        nesting_unitary_intertwining_defect=float(unitary_defect),
        nesting_cross_block_generator=float(coupling_defect),
        transported_regional_covariance_error=float(np.linalg.norm(et.conj().T@ct@et-cb)),
        transported_regional_entropy_change=float(entropy(et.conj().T@ct@et)-entropy(cb)),
        transported_regional_tangent_norm=float(np.linalg.norm(regional_tangent)),
        transported_process_state_error=float(np.linalg.norm(ut@ct@ut.conj().T-ct)),
        interpretation="Outer common-unitary diagram equivalence preserves abstract localization but is not a change of measured geometry at fixed ports.")
    assert generator_defect>.1 and unitary_defect>.01 and coupling_defect>.1
    assert abs(out['transported_regional_entropy_change'])<1e-11
    assert out['transported_regional_tangent_norm']<1e-13
    return out


def full_modular_and_centre():
    p=np.array([.2,.3,.5]);dp=np.array([.1,-.1,0.])
    ka=np.diag(-np.log(p))
    full=np.kron(ka,np.eye(3))-np.kron(np.eye(3),ka)
    omega=np.diag(np.sqrt(p)).ravel()
    domega=np.diag(dp/(2*np.sqrt(p))).ravel()
    local_slope=float(-np.log(p)@dp)
    # Charge matching is exact sectorwise and leaves smooth sector probabilities.
    weights=np.array([1/3,2/3]);dw=np.array([1.,-1.]);dims=np.array([2,3])
    conditional=np.array([.7,.3])
    log_cond=np.diag(np.log(conditional))
    probe=np.array([[0,1],[1,0]],complex)
    def flow(weights,t):
        # Intrinsic modular action in the fixed direct-sum regional diagram.
        return block_diag(*[expm(1j*t*(np.log(q)*np.eye(2)+log_cond))@probe@
            expm(-1j*t*(np.log(q)*np.eye(2)+log_cond)) for q in weights])
    central_flow_error=float(np.linalg.norm(flow(weights,.37)-flow(weights+.01*dw,.37)))
    charges=np.repeat(np.array([1.,2.]),dims)
    q=np.diag(charges);identity=np.eye(sum(dims))
    matching=np.kron(q,identity)-np.kron(identity,q)
    def glued_state(probabilities):
        return np.diag(np.concatenate([np.full(d,np.sqrt(prob/d))
                    for prob,d in zip(probabilities,dims)])).ravel()
    gluing_error=max(np.linalg.norm(matching@glued_state(pp))
                    for pp in (weights,weights+.01*dw))
    out=dict(full_modular_annihilation=float(np.linalg.norm(full@omega)),
        fixed_full_generator_tangent_expectation=float(2*np.vdot(domega,full@omega).real),
        regional_entropy_derivative=local_slope,complement_entropy_derivative=local_slope,
        centre_weight_reference=weights.tolist(),centre_weight_direction=dw.tolist(),
        central_flow_change=central_flow_error,charge_gluing_residual=float(gluing_error),
        centre_entropy_derivative=float(-np.log(weights)@dw),
        edge_entropy_derivative=float(np.log(dims)@dw),
        total_centre_edge_derivative=float((-np.log(weights)+np.log(dims))@dw),
        supplied_edge_dimensions=dims.tolist(),
        interpretation="Matching charges and all sector-preserving modular/embedding relations leave p free; no spectral area is identified with log d.")
    assert out['full_modular_annihilation']<1e-14 and local_slope>.01
    assert central_flow_error<1e-13 and gluing_error<1e-13
    assert out['total_centre_edge_derivative']>.2
    return out


def markov_control():
    # Nonproduct faithful classical Markov chain a <- b -> c.
    ab=np.array([[.8,.2],[.3,.7]])
    cb=np.array([[.6,.4],[.1,.9]])
    def distribution(t):
        pb=np.array([.4+t,.6-t])
        return np.einsum('b,ba,bc->abc',pb,ab,cb)
    def ent(x):
        return float(-np.sum(x*np.log(x)))
    def values(t):
        p=distribution(t);pa=p.sum(axis=2);pc=p.sum(axis=0);pb=p.sum(axis=(0,2))
        ident=-np.log(pa)[:,:,None]-np.log(pc)[None,:,:]+np.log(pb)[None,:,None]+np.log(p)
        return np.array([ent(pa),ent(pc),ent(pb),ent(p)]),np.linalg.norm(ident)
    base,err=values(0);dt=1e-5
    slopes=(values(dt)[0]-values(-dt)[0])/(2*dt)
    out=dict(reference_entropies=base.tolist(),entropy_derivatives=slopes.tolist(),
        conditional_mutual_information=float(base[0]+base[1]-base[2]-base[3]),
        modular_operator_identity_error=float(err),
        entropy_derivative_combination=float(slopes[0]+slopes[1]-slopes[2]-slopes[3]),
        domain_t_interval=[-.4,.6],
        interpretation="A Markov modular identity controls an entropy combination, not each regional entropy.")
    assert err<1e-13 and abs(out['entropy_derivative_combination'])<1e-9
    assert abs(slopes[0])>.01
    return out


def main():
    OUT.mkdir(exist_ok=True)
    files={
        'equilibrium_compatibility_kernel.json':dict(
            model="Two flavors, each with R/L chiral coarse checkerboard wires; fixed antiperiodic regulator and ports.",
            vacuum_paths=[vacuum_path(n,n//2) for n in (6,8,10)],
            regular_kernel_tests=[kernel_test(n,n//2) for n in (6,8,10)],
            constraint_scope="Actual process stationarity and translated regional modular unitary covariance, with fixed mean number; not conformal/HSMI persistence."),
        'equilibrium_modular_controls.json':dict(nesting_and_frames=nesting_and_frames(),
              full_modular_and_centre=full_modular_and_centre(),markov=markov_control())}
    for name,data in files.items():
        (OUT/name).write_text(json.dumps(data,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print(json.dumps(dict(status="All assertions passed",files=list(files)),indent=2))


if __name__=='__main__':
    main()
