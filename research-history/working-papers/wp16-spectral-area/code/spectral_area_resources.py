"""WP16 B/C: actual erasure instruments, spectral triangle and counting controls.

Run from any directory. Only spectral_*.json in this package are written.
Analytic noncrossing completion is imported, not numerically inferred from tests.
"""
from __future__ import annotations
import json
import math
from pathlib import Path
import numpy as np
from scipy.special import gammaln, logsumexp
from scipy.stats import binom

ROOT = Path(__file__).resolve().parents[1]
CHECKS: list[dict] = []


def check(name, condition, **evidence):
    condition = bool(condition)
    CHECKS.append(dict(name=name, passed=condition, **evidence))
    if not condition:
        raise AssertionError(name)


def entropy(p):
    p = np.asarray(p, float)
    p = p[p > 0]
    return float(-np.dot(p, np.log(p)))


def geometry(p):
    p = np.asarray(p, float)
    if p.shape != (3,) or np.any(p < 0) or np.any(p > 1):
        raise ValueError("Three controller populations in [0,1] required")
    eta = 1 - p / 2
    r = 1 / eta
    s = r.sum()
    # Ordered edge coordinates: 12, 13, 23.
    l = np.array([r[0] + r[1], r[0] + r[2], r[1] + r[2]])
    gram = np.array([[l[0] ** 2, (l[0] ** 2 + l[1] ** 2 - l[2] ** 2) / 2],
                     [(l[0] ** 2 + l[1] ** 2 - l[2] ** 2) / 2, l[1] ** 2]])
    area = math.sqrt(s * np.prod(r))
    return dict(p=p.tolist(), eta=eta.tolist(), r=r.tolist(), scale=float(s),
                weights=(r / s).tolist(), edges=l.tolist(), gram=gram.tolist(),
                gram_eigenvalues=np.linalg.eigvalsh(gram).tolist(), area=area,
                area_gradient_p=(area / 4 * (r * r / s + r)).tolist())


def area_edges(l):
    a, b, c = np.asarray(l, float)
    s = (a + b + c) / 2
    return math.sqrt(s * (s-a) * (s-b) * (s-c))


def controlled_isometry():
    v = np.zeros((18, 4), complex)
    for z, eta in enumerate((1., .5)):
        for x in range(2):
            v[(z*3+x)*3+2, z*2+x] = math.sqrt(eta)
            v[(z*3+2)*3+x, z*2+x] = math.sqrt(1-eta)
    return v


def actual_channel(controller, signal):
    v = controlled_isometry()
    out = v @ np.kron(controller, signal) @ v.conj().T
    return np.einsum("abcaec->be", out.reshape(2, 3, 3, 2, 3, 3))


def target_channel(eta, signal):
    result = np.zeros((3, 3), complex)
    result[:2, :2] = eta * signal
    result[2, 2] = (1-eta) * np.trace(signal)
    return result


def generate_instrument_data():
    v = controlled_isometry()
    check("controlled Stinespring isometry", np.allclose(v.conj().T @ v, np.eye(4)))
    states = [np.array([1, 0]), np.array([0, 1]),
              np.array([1, 1])/math.sqrt(2), np.array([1, 1j])/math.sqrt(2)]
    rows = []
    for p in (0., .2, .5, .8, 1.):
        diagonal = np.diag([1-p, p])
        for phase in (0., .7, 2.):
            psi = np.array([math.sqrt(1-p), np.exp(1j*phase)*math.sqrt(p)])
            coherent = np.outer(psi, psi.conj())
            for k, signal_vector in enumerate(states):
                signal = np.outer(signal_vector, signal_vector.conj())
                expected = target_channel(1-p/2, signal)
                for label, controller in (("diagonal", diagonal), ("coherent", coherent)):
                    out = actual_channel(controller, signal)
                    error = float(np.linalg.norm(out-expected))
                    check(f"channel p={p} phase={phase} probe={k} {label}", error < 1e-13)
            rows.append(dict(p=p, phase=phase, eta=1-p/2,
                             coherent_and_diagonal_reduced_channels_equal=True))
    return dict(dimensions=dict(controller=2, input_signal=2, output=3, environment=3),
                branch_transmissions=[1., .5], rows=rows,
                scope="Controller and environment discarded; fresh independent controller per attempt")


def generate_geometry_data():
    rows = []
    for p in ([0,0,0], [1,0,0], [.5,0,0], [.2,.4,.7], [.8,.1,.3]):
        g = geometry(p)
        r = np.array(g['r']); mu = np.array(g['weights']); s = g['scale']
        l = np.array(g['edges']); gram = np.array(g['gram'])
        check(f"Heron-Gram agreement {p}", abs(g['area']-.5*math.sqrt(np.linalg.det(gram)))<1e-12)
        check(f"positive Gram {p}", np.linalg.eigvalsh(gram)[0] > 0)
        check(f"V1 equals independently counted full service {p}", abs(l.sum()/2-s)<1e-12)
        generators = []
        for subset in ((0,1), (0,2), (1,2), (0,1,2)):
            price = float(mu[list(subset)].sum())
            for q in (2,3,5):
                f = q**price
                counted = math.log2(q)*r[list(subset)].sum()
                check(f"genuine generator/service agreement {p} S={subset} q={q}",
                      abs(s*math.log2(f)-counted)<1e-12)
                generators.append(dict(S=[i+1 for i in subset], q=q, spectral_value=f,
                                       calibrated_log=s*math.log2(f), counted_cost=float(counted)))
        if all(0 < x < 1 for x in p):
            h = 1e-6
            for i in range(3):
                plus=np.array(p,float); minus=np.array(p,float); plus[i]+=h; minus[i]-=h
                numerical=(geometry(plus)['area']-geometry(minus)['area'])/(2*h)
                check(f"area gradient {p} i={i}", abs(numerical-g['area_gradient_p'][i])<1e-8)
        g['generators']=generators; rows.append(g)
    g0=geometry([0,0,0]); g1=geometry([1,0,0]); gm=geometry([.5,0,0])
    mean_branch_area=(g0['area']+g1['area'])/2
    mean_edges=(np.array(g0['edges'])+g1['edges'])/2
    mixed=dict(mean_branch_area=mean_branch_area, area_of_mean_edges=area_edges(mean_edges),
               area_from_pooled_attempts=gm['area'], mean_edges=mean_edges.tolist(),
               pooled_edges=gm['edges'])
    check("three area prescriptions differ", len({round(mixed[k],10) for k in
          ('mean_branch_area','area_of_mean_edges','area_from_pooled_attempts')})==3)
    check("changed side ratios exclude mere scale", not np.allclose(np.array(g0['edges'])/g0['edges'][0],
                                                                    np.array(g1['edges'])/g1['edges'][0]))
    # For a pair subregion, e_U = mu_i+mu_j and lambda_U=lambda_V e_U.
    e=sum(rows[3]['weights'][:2]); lam=rows[3]['scale']; q=5
    check("overlap normalized restriction retains physical length", abs(lam*e*math.log2(q)-
          lam*math.log2(q**e))<1e-12)
    geometric_rank_sum=36**(1/3); sum_geometric_ranks=2*4**(1/3)
    check("rank geometric mean is not additive", geometric_rank_sum > sum_geometric_ranks+0.1)
    tetra_v1=6*math.acos(-1/3)/math.pi
    check("four-leaf completion is not Euclidean full-subset completion", abs(tetra_v1-4)>.3)
    return dict(models=rows, mixture=mixed,
                rank_mean_nonadditivity=dict(on_sum=geometric_rank_sum, sum_of_values=sum_geometric_ranks),
                four_leaf_control=dict(pair_edges=2,star_full_price=4,regular_tetrahedron_V1=tetra_v1),
                completion="Analytic singleton upper quantum functional; no full-spectrum numerical claim")


def generate_reliability_data():
    rows=[]
    target=200
    for eta in (.5,.75,1.):
        for slack in (.02,.1,.25):
            attempts=math.ceil(target*(1+slack)/eta)
            failure=float(binom.cdf(target-1, attempts, eta))
            bound=math.exp(-2*(attempts*eta-target)**2/attempts)
            check(f"Hoeffding success bound eta={eta} slack={slack}", failure<=bound+1e-14)
            rows.append(dict(target_bell_pairs=target, eta=eta, slack=slack, attempts=attempts,
                             exact_failure_probability=failure, hoeffding_failure_bound=bound))
    # A one-attempt success branch exists at every positive eta; probability must be charged.
    return dict(reliable_rows=rows, asymptotic_cost="1/eta attempted qubit uses per reliable Bell pair",
                exact_retry_expected_cost=[dict(eta=e, expected_attempts=1/e) for e in (.5,.75,1.)],
                free_nonzero_postselection=dict(one_copy_success_probabilities=[.5,.75,1.],
                                                branch_resource_identical=True))


def generate_counting_data():
    area=geometry([.2,.4,.7])['area']
    counts=[dict(d=d, patches=n, physical_count=d**n, log_count=n*math.log(d), same_area=area)
            for d in (2,5) for n in (1,4,10)]
    for n in (1,4,10):
        check(f"independent boundary count differs at fixed geometry N={n}", 2**n != 5**n)
    spectra=[]
    for d in (2,8,128):
        for eps in (.5,.1,.001):
            p=np.r_[1-eps, np.full(d-1,eps/(d-1))]
            ent=entropy(p); capacity=math.log(d)
            gap=float(np.dot(p,np.log(p*d)))
            check(f"entropy capacity and exact deficit d={d} eps={eps}",
                  ent <= capacity+1e-13 and abs(capacity-ent-gap)<1e-12)
            # Procrustean filter to uniform Schmidt coefficients; a valid contraction.
            filt=np.sqrt(p.min()/p)
            success=float(np.dot(p, filt*filt))
            after=p*filt*filt/success
            check(f"physical filter d={d} eps={eps}", np.max(filt)<=1+1e-14 and
                  np.allclose(after,np.ones(d)/d) and abs(success-d*p.min())<1e-14)
            spectra.append(dict(d=d, epsilon=eps, entropy=ent, log_rank=capacity,
                                deficit=gap, exact_filter_success=success,
                                ordinary_bipartite_tensor_class="full Schmidt rank d"))
    check("maximal mixed state saturates capacity", abs(entropy(np.ones(8)/8)-math.log(8))<1e-13)
    typical=[]
    p=.2; h=entropy([p,1-p]); delta=.15
    for n in (50,200,1000):
        ks=np.arange(n+1)
        logmult=gammaln(n+1)-gammaln(ks+1)-gammaln(n-ks+1)
        logprob_sequence=ks*math.log(p)+(n-ks)*math.log(1-p)
        mask=np.abs(-logprob_sequence/n-h)<=delta
        logrank=float(logsumexp(logmult[mask])); mass=float(np.exp(logsumexp((logmult+logprob_sequence)[mask])))
        check(f"iid typical rank upper N={n}", logrank<=n*(h+delta)+1e-11)
        check(f"iid typical rank lower N={n}", logrank>=math.log(mass)+n*(h-delta)-1e-11)
        typical.append(dict(n=n,p=p,delta=delta,entropy=h,typical_mass=mass,log_typical_rank=logrank,
                            per_copy_log_typical_rank=logrank/n))
    return dict(boundary_counts=counts, equal_rank_controls=spectra, iid_typical_subspaces=typical,
                fixed_count_variable_area=[dict(d=2,area=geometry(p)['area'],p=p)
                                          for p in ([0,0,0],[1,0,0])])


def generate_stability_data():
    rng=np.random.default_rng(1603); rows=[]
    g=geometry([.2,.4,.7]); gram=np.array(g['gram']); w,u=np.linalg.eigh(gram)
    root=(u*np.sqrt(w))@u.T
    for k in range(10):
        raw=rng.normal(size=(2,2)); e=(raw+raw.T)/2
        e*=.03/max(abs(np.linalg.eigvalsh(e)))
        changed=gram+root@e@root
        ratio=math.sqrt(np.linalg.det(changed)/np.linalg.det(gram))
        eps=float(np.linalg.norm(e,2))
        check(f"area determinant stability {k}", 1-eps-1e-13<=ratio<=1+eps+1e-13)
        rows.append(dict(relative_gram_norm=eps, area_ratio=ratio))
    return dict(seed=1603, rows=rows,
                scope="Relative Gram error; degeneration requires separate eigenvalue control")


def main():
    data={"spectral_instrument.json":generate_instrument_data(),
          "spectral_geometry.json":generate_geometry_data(),
          "spectral_reliability.json":generate_reliability_data(),
          "spectral_counting.json":generate_counting_data(),
          "spectral_stability.json":generate_stability_data()}
    data['spectral_validation.json']=dict(check_count=len(CHECKS),passed=all(x['passed'] for x in CHECKS),
                                         checks=CHECKS, scope="Finite analytic controls; not a numerical proof of spectral extension")
    (ROOT/'data').mkdir(exist_ok=True)
    for name,value in data.items():
        (ROOT/'data'/name).write_text(json.dumps(value,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print(json.dumps(dict(passed=True,checks=len(CHECKS),outputs=list(data))))


if __name__ == '__main__':
    main()
