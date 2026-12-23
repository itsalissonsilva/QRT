"""WP13F: constrained entropy, Gaussian tangents and exact finite QEC.

No geometry or area penalty is fitted. Natural logarithms, hbar=1, hopping=1.
Old packages are not imported or executed. Run this file to write equilibrium_*.json.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from scipy.linalg import block_diag, expm, null_space
from scipy.optimize import brentq
from scipy.special import expit

OUT = Path(__file__).resolve().parents[1] / "data"


def herm(a):
    return (a + a.conj().T) / 2


def mf(a, f):
    w, u = np.linalg.eigh(herm(a))
    return (u * f(w)) @ u.conj().T


def log_positive(a):
    w, u = np.linalg.eigh(herm(a))
    if w.min() <= 0:
        raise ValueError("Faithfulness failed; no spectral clipping permitted")
    return (u * np.log(w)) @ u.conj().T


def entropy(rho):
    w = np.linalg.eigvalsh(herm(rho))
    if w.min() <= 0:
        raise ValueError("Entropy test requires a faithful state")
    return float(-w @ np.log(w))


def relative(rho, sigma):
    return float(np.trace(rho @ (log_positive(rho) - log_positive(sigma))).real)


def chain(n):
    d = np.arange(n)[:, None] - np.arange(n)[None, :]
    c = .5 * np.sinc(d / 2)
    h = -np.eye(n, k=1) - np.eye(n, k=-1)
    return c, h


def modular(c):
    return log_positive(np.eye(len(c)) - c) - log_positive(c)


def gaussian_entropy(c):
    w = np.linalg.eigvalsh(herm(c))
    if w.min() <= 0 or w.max() >= 1:
        raise ValueError("Covariance left the faithful Gaussian domain")
    return float(-np.sum(w * np.log(w) + (1-w) * np.log1p(-w)))


def gaussian_relative(c, d):
    return float(np.trace(c @ (log_positive(c)-log_positive(d)) +
                         (np.eye(len(c))-c) @ (log_positive(np.eye(len(c))-c)-
                                              log_positive(np.eye(len(c))-d))).real)


def project_complement(a, constraints):
    gram = np.array([[np.vdot(x, y).real for y in constraints] for x in constraints])
    rhs = np.array([np.vdot(x, a).real for x in constraints])
    coeff = np.linalg.lstsq(gram, rhs, rcond=None)[0]
    return herm(a - sum(t*x for t, x in zip(coeff, constraints))), coeff


def positive_interval(a, x):
    """Exact open t interval for a+t*x>0, via a-whitening."""
    inv = mf(a, lambda w: 1/np.sqrt(w))
    v = np.linalg.eigvalsh(herm(inv @ x @ inv))
    lower = max([-np.inf] + [-1/t for t in v if t > 1e-14])
    upper = min([np.inf] + [-1/t for t in v if t < -1e-14])
    return float(lower), float(upper)


def covariance_interval(c, x):
    a, b = positive_interval(c, x)
    d, e = positive_interval(np.eye(len(c))-c, -x)
    return max(a, d), min(b, e)


def divided_log(w):
    ans = np.empty((len(w), len(w)))
    for i, a in enumerate(w):
        for j, b in enumerate(w):
            ans[i, j] = 1/((a+b)/2) if abs(a-b) < 1e-11*max(a, b) else (np.log(a)-np.log(b))/(a-b)
    return ans


def bkm(rho, x):
    w, u = np.linalg.eigh(herm(rho))
    xx = u.conj().T @ x @ u
    return float(np.sum(abs(xx)**2 * divided_log(w)).real)


def gaussian_bkm(c, x):
    w, u = np.linalg.eigh(c)
    xx = u.conj().T @ x @ u
    weight = divided_log(w) + divided_log(1-w)
    return float(np.sum(abs(xx)**2 * weight).real)


def annihilators(n):
    out = []
    for i in range(n):
        a = np.zeros((2**n, 2**n), complex)
        for state in range(2**n):
            if state >> i & 1:
                target = state ^ (1 << i)
                parity = (state & ((1 << i)-1)).bit_count()
                a[target, state] = (-1)**parity
        out.append(a)
    return out


def lift_onebody(h):
    ops = annihilators(len(h))
    return sum(h[i, j] * ops[i].conj().T @ ops[j]
               for i in range(len(h)) for j in range(len(h)))


def gaussian_density(c):
    k = lift_onebody(modular(c))
    rho = expm(-k)
    return herm(rho / np.trace(rho))


def gaussian_sweep():
    rows = []
    for n in (2, 3, 4, 6, 8, 10):
        c, h = chain(n)
        k = modular(c)
        residual, coef = project_complement(k, [np.eye(n), h])
        rnorm = np.linalg.norm(residual)
        beta = brentq(lambda b: np.trace(h @ mf(h, lambda w: expit(-b*w))).real-
                      np.trace(h @ c).real, 0., 100.)
        gibbs = mf(h, lambda w: expit(-beta*w))
        gres, _ = project_complement(modular(gibbs), [np.eye(n), h])
        row = dict(sites=n, covariance_min_eigenvalue=float(np.linalg.eigvalsh(c).min()),
                   vacuum_entropy=gaussian_entropy(c), modular_norm=float(np.linalg.norm(k)),
                   constrained_gradient_norm=float(rnorm), relative_gradient=float(rnorm/np.linalg.norm(k)),
                   constraint_fit_coefficients=coef.tolist(), fixed_volume=float(n), eta_demo=1.,
                   geometric_response=0., gibbs_beta_same_energy=float(beta),
                   gibbs_gradient_norm=float(np.linalg.norm(gres)),
                   gibbs_entropy=gaussian_entropy(gibbs),
                   vacuum_to_gibbs_relative_entropy=gaussian_relative(c, gibbs),
                   maximum_entropy_gap=gaussian_entropy(gibbs)-gaussian_entropy(c),
                   covariance_difference=float(np.linalg.norm(gibbs-c)))
        assert abs(row['vacuum_to_gibbs_relative_entropy']-row['maximum_entropy_gap']) < 2e-9
        if rnorm > 1e-8:
            x = residual/rnorm
            lo, hi = covariance_interval(c, x)
            dt = min(1e-4, .02*min(-lo, hi))
            fd = (gaussian_entropy(c+dt*x)-gaussian_entropy(c-dt*x))/(2*dt)
            row.update(positive_interval=[lo, hi], finite_difference_step=dt,
                       entropy_derivative=float(np.trace(k@x).real), entropy_derivative_fd=float(fd),
                       number_derivative=float(np.trace(x).real), energy_derivative=float(np.trace(h@x).real),
                       gaussian_BKM=gaussian_bkm(c, x),
                       relative_entropy_identity_error=float(abs(gaussian_relative(c+dt*x,c)-
                          (dt*np.trace(k@x).real-gaussian_entropy(c+dt*x)+gaussian_entropy(c)))))
            assert abs(fd-rnorm)/rnorm < .002
            assert abs(row['number_derivative']) < 1e-11
            assert abs(row['energy_derivative']) < 1e-11
        else:
            row['scope'] = 'Small-block accidental Gibbs reference; not a generic counterexample.'
        rows.append(row)
    return dict(rows=rows, tangent_space='All Hermitian covariance variations; no anomalous pairing. E and N fixed.',
                restriction='Local open-chain energy is fixed, not the total energy of the pure infinite vacuum.')


def overlap_test():
    c, h = chain(6)
    regions = (np.arange(4), np.arange(2, 6))
    grad = np.zeros_like(c)
    grad[:4, :4] = modular(c[:4, :4])
    x, _ = project_complement(grad, [np.eye(6), h])
    x /= np.linalg.norm(x)
    lo, hi = covariance_interval(c, x)
    t = .01*min(-lo, hi)
    cp = c+t*x
    aa, bb = [cp[np.ix_(r, r)] for r in regions]
    slopes = [float(np.trace(modular(c[np.ix_(r,r)]) @ x[np.ix_(r,r)]).real) for r in regions]
    result = dict(regions=[r.tolist() for r in regions], positive_interval=[lo,hi], step=t,
                  overlap_covariance_error=float(np.linalg.norm(aa[2:,2:]-bb[:2,:2])),
                  number_derivative=float(np.trace(x).real), energy_derivative=float(np.trace(h@x).real),
                  region_entropy_derivatives=slopes,
                  interpretation='One faithful six-site Gaussian family gives compatible overlapping marginals and nonzero regional entropy slope.')
    assert result['overlap_covariance_error'] < 1e-14 and abs(slopes[0]) > .1
    # Stronger consistency control: a genuine Gibbs state of the same closed
    # six-site Hamiltonian maximizes TOTAL entropy but not each regional entropy.
    beta=1.4
    thermal=mf(h,lambda w:expit(-beta*w))
    g=np.zeros_like(c);g[:4,:4]=modular(thermal[:4,:4])
    y,_=project_complement(g,[np.eye(6),h]);y/=np.linalg.norm(y)
    a,b=covariance_interval(thermal,y);dt=.01*min(-a,b)
    local_slope=float(np.trace(modular(thermal[:4,:4])@y[:4,:4]).real)
    total_slope=float(np.trace(modular(thermal)@y).real)
    result['global_Gibbs_control']=dict(beta=beta,positive_interval=[a,b],step=dt,
        total_entropy_derivative=total_slope,regional_entropy_derivative=local_slope,
        regional_entropy_derivative_fd=(gaussian_entropy((thermal+dt*y)[:4,:4])-
                                        gaussian_entropy((thermal-dt*y)[:4,:4]))/(2*dt),
        number_derivative=float(np.trace(y).real),total_energy_derivative=float(np.trace(h@y).real),
        interpretation='Total E,N constrained Gibbs maximum does not maximize each regional entropy.')
    assert abs(total_slope)<1e-12 and abs(local_slope)>.1
    return result


def number_basis(n, sectors=2):
    """HS orthonormal Hermitian block algebra commuting with N and sector projectors."""
    size = 2**n
    basis = []
    for z in range(sectors):
        for i in range(size):
            a = np.zeros((sectors*size, sectors*size), complex)
            a[z*size+i,z*size+i]=1
            basis.append(a)
            for j in range(i+1,size):
                if i.bit_count() != j.bit_count():
                    continue
                for value in (1,1j):
                    a = np.zeros((sectors*size,sectors*size),complex)
                    a[z*size+i,z*size+j]=value/np.sqrt(2)
                    a[z*size+j,z*size+i]=value.conjugate()/np.sqrt(2)
                    basis.append(a)
    return np.asarray(basis)


def encode_map(logical_dim, edges):
    da = logical_dim*sum(edges); db=sum(edges)
    v = np.zeros((da*db, logical_dim*len(edges)), complex)
    aoff=boff=0
    for z,d in enumerate(edges):
        for i in range(logical_dim):
            for e in range(d):
                ia=aoff+i*d+e; ib=boff+e
                v[ia*db+ib,z*logical_dim+i]=1/np.sqrt(d)
        aoff+=logical_dim*d; boff+=d
    return v,da,db


def edge_channel(blocks, edges):
    return block_diag(*[np.kron(r,np.eye(d)/d) for r,d in zip(blocks,edges)])


def code_experiment():
    n=4; size=2**n; edges=(2,3)
    c,h=chain(n); rho=gaussian_density(c)
    H=lift_onebody(h); N=lift_onebody(np.eye(n))
    pp=np.array(edges,dtype=float)/sum(edges)
    blocks=[p*rho for p in pp]; logical=block_diag(*blocks)
    physical=edge_channel(blocks,edges)
    L=block_diag(*[np.log(d)*np.eye(size) for d in edges])
    v,da,db=encode_map(size,edges)
    encoded=v@logical@v.conj().T
    reduced=np.einsum('abcb->ac',encoded.reshape(da,db,da,db))
    K=-log_positive(rho)
    x,_=project_complement(K,[np.eye(size),H,N]); x/=np.linalg.norm(x)
    lo,hi=positive_interval(rho,x); step=.02*min(-lo,hi)
    pert=[p*(rho+step*x) for p in pp]
    lp=block_diag(*pert); ph=edge_channel(pert,edges)
    X=block_diag(*[p*x for p in pp]); XP=edge_channel([p*x for p in pp],edges)
    slope=float(np.trace(((-log_positive(logical))+L)@X).real)
    fd=(entropy(edge_channel([p*(rho+step*x) for p in pp],edges))-
        entropy(edge_channel([p*(rho-step*x) for p in pp],edges)))/(2*step)
    out=dict(logical_dimension=2*size,physical_A_dimension=da,physical_B_dimension=db,
             edges=list(edges),sector_probabilities=pp.tolist(),
             isometry_error=float(np.linalg.norm(v.conj().T@v-np.eye(2*size))),
             partial_trace_error=float(np.linalg.norm(reduced-physical)),
             physical_entropy=entropy(physical),logical_entropy=entropy(logical),
             centre_entropy=float(-pp@np.log(pp)),conditional_logical_entropy=entropy(rho),
             edge_entropy=float(pp@np.log(edges)),
             decomposition_error=abs(entropy(physical)-entropy(logical)-pp@np.log(edges)),
             compressed_modular_error=float(np.linalg.norm(v.conj().T@np.kron(-log_positive(physical),np.eye(db))@v-
                                                          (-log_positive(logical)+L))),
             relative_entropy_physical=relative(ph,physical),relative_entropy_logical=relative(lp,logical),
             relative_entropy_equality_error=abs(relative(ph,physical)-relative(lp,logical)),
             fixed_sector_entropy_derivative=slope,entropy_derivative_fd=fd,
             number_derivative=float(np.trace(N@x).real),energy_derivative=float(np.trace(H@x).real),
             positive_interval=[lo,hi],step=step,
             BKM_logical=bkm(logical,X),BKM_physical=bkm(physical,XP))
    # Independent physical Gibbs ensemble: H and N are fixed before entropy/code.
    beta,mu=.8,.2
    rg=expm(-beta*H-mu*N);rg/=np.trace(rg)
    sigma=block_diag(*[p*rg for p in pp])
    hs=block_diag(H,H);ns=block_diag(N,N)
    basis=number_basis(n)
    constraints=np.array([[np.vdot(b,q).real for b in basis] for q in (np.eye(2*size),hs,ns)])
    null=null_space(constraints)
    tangent=np.einsum('ir,ijk->rjk',null,basis)
    grad=-log_positive(sigma)+L
    gradients=np.einsum('rij,ji->r',tangent,grad).real
    w,u=np.linalg.eigh(sigma); tb=np.einsum('ij,rjk,kl->ril',u.conj().T,tangent,u)
    weight=divided_log(w)
    metric=np.einsum('rij,sij,ij->rs',tb.conj(),tb,weight).real
    ew=np.linalg.eigvalsh(metric)
    tx=tangent[0]
    a,b=positive_interval(sigma,tx);dt=.01*min(-a,b)
    sp=sigma+dt*tx
    sgen=lambda rr: entropy(rr)+np.trace(rr@L).real
    deficit=sgen(sigma)-sgen(sp)
    out['independent_Gibbs_control']=dict(beta=beta,number_multiplier=mu,
         tangent_dimension=len(tangent),algebra_dimension=len(basis),
         maximal_stationarity_component=float(np.max(np.abs(gradients))),
         BKM_min_eigenvalue=float(ew.min()),BKM_max_eigenvalue=float(ew.max()),
         entropy_deficit=float(deficit),relative_entropy=relative(sp,sigma),
         deficit_identity_error=float(abs(deficit-relative(sp,sigma))),
         second_derivative_fd=float((sgen(sigma+dt*tx)+sgen(sigma-dt*tx)-2*sgen(sigma))/dt**2),
         second_derivative_exact=-bkm(sigma,tx),step=dt)
    # Centre-only negative control: charges identical in both sectors.
    out['centre_only_control']=dict(reference_p=[.5,.5],direction_dp=[1.,-1.],
         entropy_derivative=float(np.log(edges[0]/edges[1])),energy_derivative=0.,number_derivative=0.,
         volume_derivative=0.,edge_dimension_area_ratios=[float(np.log(2)),float(np.log(3)/2)],
         interpretation='Fixed edge dimensions do not define a common area density for assigned areas 1,2.')
    # Deliberately circular alternative, labelled negative control.
    out['manufactured_area_ensemble']=[]
    area=np.array([1.,2.])
    for eta in (.2,.9):
        p=expit(eta*(area[0]-area[1]))
        residual=np.log((1-p)/p)+eta*(area[0]-area[1])
        out['manufactured_area_ensemble'].append(dict(eta=eta,p0=float(p),residual=float(residual),
             status='Area reward inserted in ensemble; residual zero for arbitrary chosen eta, no evidence for gravity.'))
    assert out['isometry_error']<1e-13 and out['partial_trace_error']<1e-13
    # Dense logarithms of the vacuum block amplify eigensolver roundoff.
    assert out['decomposition_error']<1e-12 and out['compressed_modular_error']<1e-9
    assert out['relative_entropy_equality_error']<1e-12
    assert abs(out['BKM_logical']-out['BKM_physical'])<1e-7
    assert abs(fd-slope)/slope<.002 and slope>.1
    assert np.max(abs(gradients))<1e-11 and ew.min()>0
    assert out['independent_Gibbs_control']['deficit_identity_error']<1e-12
    return out


def main():
    OUT.mkdir(exist_ok=True)
    results={'equilibrium_gaussian_domains.json':gaussian_sweep(),
             'equilibrium_overlap_control.json':overlap_test(),
             'equilibrium_code_ensemble.json':code_experiment()}
    for name,data in results.items():
        (OUT/name).write_text(json.dumps(data,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print(json.dumps(dict(files=list(results),status='All assertions passed'),indent=2))


if __name__=='__main__':
    main()
