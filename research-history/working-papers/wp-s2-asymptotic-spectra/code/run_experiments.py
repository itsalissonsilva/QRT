"""WP-S2 decisive benchmarks. Python 3.11+, numpy, scipy, sympy, matplotlib.

Run from any directory. Writes only inside this work package.
All spectral 'exact' values below have analytic certificates in WPS2B/C.
Numerical entropy lower bounds are never labelled exact spectral evaluations.
"""
from pathlib import Path
import itertools as it
import json
import math
import platform
import numpy as np
import scipy
from scipy.spatial import ConvexHull
from scipy.optimize import linprog
import sympy as sp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'results'
FIG = ROOT / 'figures'
DATA = ROOT / 'benchmarks'
for folder in (OUT, FIG, DATA):
    folder.mkdir(exist_ok=True)
RNG = np.random.default_rng(20261128)
CHECKS = {}

def check(name, value, tol=1e-10):
    value = float(value)
    CHECKS[name] = {'residual': value, 'tolerance': tol, 'pass': abs(value) <= tol}
    assert abs(value) <= tol, (name, value, tol)

def dump(path, value):
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n', encoding='utf-8')

def subsets(n, minsize=1):
    return [s for r in range(minsize, n + 1) for s in it.combinations(range(n), r)]

def normalized(t):
    return t / np.linalg.norm(t)

def direct_sum(a,b):
    assert a.ndim==b.ndim
    t=np.zeros(tuple(x+y for x,y in zip(a.shape,b.shape)),dtype=complex)
    t[tuple(slice(0,x) for x in a.shape)]=a
    t[tuple(slice(x,x+y) for x,y in zip(a.shape,b.shape))]=b
    return t

def marginal_spectrum(t, s):
    n = t.ndim
    other = tuple(i for i in range(n) if i not in s)
    a = t.transpose(tuple(s) + other).reshape(math.prod(t.shape[i] for i in s), -1)
    p = np.linalg.svd(a, compute_uv=False)**2
    p = p[p > 1e-24]
    return np.sort(p / p.sum())[::-1]

def entropy(p):
    return float(-np.dot(p, np.log2(p)))

def ghz(n, p=.5):
    t = np.zeros((2,)*n, dtype=complex)
    t[(0,)*n], t[(1,)*n] = np.sqrt(p), np.sqrt(1-p)
    return t

def wstate(n):
    t = np.zeros((2,)*n, dtype=complex)
    for i in range(n):
        s = [0]*n
        s[i] = 1
        t[tuple(s)] = 1 / np.sqrt(n)
    return t

def graph(n, edges):
    t = np.ones((2,)*n, dtype=complex) / np.sqrt(2**n)
    for x in np.ndindex(t.shape):
        t[x] *= (-1)**sum(math.prod(x[i] for i in e) for e in edges)
    return t

def hypergraph_label(n, edges, q=2):
    degree = [sum(i in e for e in edges) for i in range(n)]
    shape = tuple(q**d for d in degree)
    t = np.zeros(shape, dtype=complex)
    for labels in it.product(range(q), repeat=len(edges)):
        idx = []
        for i in range(n):
            v = 0
            for e, label in zip(edges, labels):
                if i in e:
                    v = q*v + label
            idx.append(v)
        t[tuple(idx)] += 1
    return normalized(t)

def choi(u, dims):
    return (u.T / np.sqrt(u.shape[0])).reshape(tuple(dims) * 2)

def tensor_benchmarks():
    h = entropy(np.array([1/3, 2/3]))
    ame = np.zeros((3,)*4, dtype=complex)
    for i, j in it.product(range(3), repeat=2):
        ame[i,j,(i+j)%3,(i+2*j)%3] = 1/3
    cnot = np.eye(4, dtype=complex)[:, [0,1,3,2]]
    toffoli = np.eye(8, dtype=complex)[:, [0,1,2,3,4,5,7,6]]
    z = RNG.normal(size=(8,8)) + 1j*RNG.normal(size=(8,8))
    haar, qr_r = np.linalg.qr(z)
    # Correct the QR diagonal phases to obtain the Haar unitary distribution.
    phases = np.diag(qr_r)
    haar = haar * (phases / np.abs(phases))
    tensors = {
        'GHZ3': (ghz(3), 2., 'local marginals maximally mixed'),
        'GHZ3_entropy_matched': (ghz(3, 2/3), 2., 'invertible local filter to GHZ3'),
        'W3': (wstate(3), 2**h, 'W entanglement-polytope bound, saturated'),
        'Bell_pair_product': (hypergraph_label(4, [(0,1),(2,3)]), 2., 'local marginals maximally mixed'),
        'cluster4_path': (graph(4, [(0,1),(1,2),(2,3)]), 2., 'local marginals maximally mixed'),
        'graph5_cycle': (graph(5, [(i,(i+1)%5) for i in range(5)]), 2., 'local marginals maximally mixed'),
        'hypergraph_shared_labels': (hypergraph_label(4, [(0,1,2),(1,2,3)]), 2**1.5, 'product of padded GHZ labels'),
        'hypergraph_phase_CCZ': (graph(3, [(0,1,2)]), None, 'only fixed-state lower bound and rank upper bound'),
        'AME4_qutrit_perfect_tensor': (ame, 3., 'every two-party marginal is maximally mixed'),
        'random4': (normalized(RNG.normal(size=(2,)*4)+1j*RNG.normal(size=(2,)*4)), None, 'no certified orbit optimization'),
        'Choi_CNOT': (choi(cnot, [2,2]), 2., 'unitary Choi singleton marginals maximally mixed'),
        'Choi_Toffoli': (choi(toffoli, [2,2,2]), 2., 'unitary Choi singleton marginals maximally mixed'),
        'Choi_Haar3': (choi(haar, [2,2,2]), 2., 'unitary Choi singleton marginals maximally mixed'),
    }
    rows = []
    for name, (t, exact, certificate) in tensors.items():
        cuts = [s for s in subsets(t.ndim) if len(s) < t.ndim and 0 in s]
        profile = [{'cut': s, 'rank': len(marginal_spectrum(t,s)),
                    'entropy_bits': entropy(marginal_spectrum(t,s)),
                    'schmidt_weights': marginal_spectrum(t,s).tolist()} for s in cuts]
        single = [marginal_spectrum(t,(i,)) for i in range(t.ndim)]
        lb = 2**np.mean([entropy(p) for p in single])
        ub = 2**np.mean([np.log2(len(p)) for p in single])
        rows.append({'name':name,'shape':t.shape,'cuts':profile,'F_uniform_exact':exact,
                     'F_uniform_lower':lb,'F_uniform_upper':ub,'certificate':certificate})
        np.savez_compressed(DATA / (name+'.npz'), tensor=t)
        if exact is not None:
            assert lb-1e-10 <= exact <= ub+1e-10
    a, b = ghz(3,2/3), wstate(3)
    check('all_bipartite_spectra_matched_GHZ_W', max(np.max(abs(marginal_spectrum(a,s)-marginal_spectrum(b,s))) for s in [(0,),(1,),(2,)]))
    check('AME_two_party_flatness', max(np.max(abs(marginal_spectrum(ame,s)-np.ones(9)/9)) for s in it.combinations(range(4),2)))
    dump(OUT/'multipartite.json',rows)
    return rows

PAULI = [np.eye(2), np.array([[0,1],[1,0]]), np.array([[0,-1j],[1j,0]]), np.diag([1,-1])]
def kron_all(xs):
    ans = np.array([[1.]])
    for x in xs:
        ans = np.kron(ans,x)
    return ans

def isometry_weights(psi):
    v = np.kron(np.eye(2),psi.reshape(-1,1))
    rows = {}
    for s in subsets(4):
        weights = np.zeros(2)
        for pa in it.product(range(4), repeat=len(s)):
            ops = [np.eye(2,dtype=complex) for _ in range(4)]
            for site, p in zip(s, pa):
                ops[site] = PAULI[p]/np.sqrt(2)
            m = v.conj().T @ kron_all(ops) @ v
            coeff = np.array([np.trace(p.conj().T@m)/np.sqrt(2) for p in PAULI])
            weights += [abs(coeff[0])**2, np.sum(abs(coeff[1:])**2)]
        rows[','.join(map(str,s))] = weights.tolist()
    return rows

def process_witness():
    a, b = ghz(3,2/3), wstate(3)
    wa, wb = isometry_weights(a), isometry_weights(b)
    err = max(np.max(abs(np.array(wa[s])-wb[s])) for s in wa)
    check('all_isometry_operator_support_weights',err)
    ca = np.kron(ghz(2).reshape(-1), a.reshape(-1)).reshape((2,)*5)
    cb = np.kron(ghz(2).reshape(-1), b.reshape(-1)).reshape((2,)*5)
    check('all_process_Choi_bipartite_spectra',max(np.max(abs(marginal_spectrum(ca,s)-marginal_spectrum(cb,s))) for s in subsets(5) if len(s)<5))
    result = {'domain':'isometries V_psi: qubit -> transmitted qubit plus three prepared qubits; not fully exposed multi-input unitaries',
              'weight_convention':'HS-orthonormal output Pauli basis; input identity versus traceless support; raw sums, no unitary normalization assertion',
              'weights_GHZ':wa,'weights_W':wb,'max_error':err,
              'F_uniform_Choi_GHZ':2.,'F_uniform_Choi_W':2**(.4+.6*entropy(np.array([1/3,2/3])))}
    dump(OUT/'process_witness.json',result)
    return result

def v1(points):
    x = np.array(points,dtype=float)
    if len(x)<2:
        return 0.
    x -= x[0]
    _, s, vt = np.linalg.svd(x,full_matrices=False)
    d = np.sum(s>1e-10)
    if d==0:
        return 0.
    x = x@vt[:d].T
    if d==1:
        return float(np.ptp(x[:,0]))
    hull = ConvexHull(x)
    if d==2:
        return float(hull.area/2)
    assert d==3 and len(x)==4
    total = 0.
    for i,j in it.combinations(range(len(hull.simplices)),2):
        edge = set(hull.simplices[i]) & set(hull.simplices[j])
        if len(edge)==2:
            a,b = sorted(edge)
            angle = np.arccos(np.clip(np.dot(hull.equations[i,:3],hull.equations[j,:3]),-1,1))
            total += np.linalg.norm(x[a]-x[b])*angle
    return float(total/(2*np.pi))

def cuts(n):
    return [frozenset(i for i in range(n-1) if mask>>i & 1) for mask in range(1,2**(n-1))]

def split(c,s):
    return bool(c&set(s)) and bool(set(s)-c)

def cut_prices(n, weighted):
    return {s:sum(w for c,w in weighted if split(c,s)) for s in subsets(n)}

def feasibility(n, p):
    ss = subsets(n)
    cs = cuts(n)
    mat = np.array([[split(c,s) for c in cs] for s in ss],dtype=float)
    fit = linprog(np.zeros(len(cs)),A_eq=mat,b_eq=[p[s] for s in ss],bounds=(0,None),method='highs')
    dm = np.zeros((n,n))
    for i,j in it.combinations(range(n),2):
        dm[i,j]=dm[j,i]=p[(i,j)]
    cent = np.eye(n)-np.ones((n,n))/n
    eig = np.linalg.eigvalsh(-.5*cent@(dm**2)@cent)
    quad = []
    for a,b,c,d in it.permutations(range(n),4):
        gap = dm[a,c]**2+dm[b,d]**2-dm[a,b]**2-dm[b,c]**2-dm[c,d]**2-dm[d,a]**2
        quad.append((float(gap),(a,b,c,d)))
    qmax, order = max(quad,default=(0.,()))
    tri = max((2*p[tuple(sorted((i,j,k)))]-dm[i,j]-dm[j,k]-dm[i,k] for i,j,k in it.combinations(range(n),3)),default=0.)
    mono = max((p[s]-p[t] for s in ss for t in ss if set(s)<=set(t)),default=0.)
    return {'cut_LP_feasible':bool(fit.success),'cut_LP_residual':float(np.max(abs(mat@fit.x-[p[s] for s in ss]))) if fit.success else None,
            'cut_weights':[{'cut':sorted(c),'weight':float(w)} for c,w in zip(cs,fit.x)] if fit.success else None,
            'minimum_centered_Gram_eigenvalue':float(eig.min()),'maximum_four_point_violation':max(0.,qmax),'four_point_order':order,
            'triangle_GHZ_conversion_violation':max(0.,float(tri)),'subset_monotonicity_violation':max(0.,float(mono)),
            'prices':[{'subset':s,'price':p[s]} for s in ss]}

def geometry_benchmarks():
    reg = [[0,0,0],[1,0,0],[.5,np.sqrt(3)/2,0],[.5,np.sqrt(3)/6,np.sqrt(2/3)]]
    configs = {
        'segment':[[0],[2]],
        'triangle':[[0,0],[2,0],[.4,1.2]],
        'quadrilateral':[[0,0],[2,0],[2,1],[0,1]],
        'triangle_interior':[[0,0],[2,0],[.4,1.2],[.7,.3]],
        'regular_tetrahedron':reg,
        'irregular_tetrahedron':[[0,0,0],[1.2,0,0],[.3,1.1,0],[.2,.4,.9]],
    }
    out = {}
    for name, x in configs.items():
        x = np.array(x)
        width = v1(x)
        p = {s:v1(x[list(s)])/width for s in subsets(len(x))}
        out[name] = {'coordinates':x.tolist(),'width':width,'extension_status':'nonempty by EG Theorem 1.1','tests':feasibility(len(x),p)}
        check(name+'_cut_LP',out[name]['tests']['cut_LP_residual'],1e-8)
        check(name+'_four_point',out[name]['tests']['maximum_four_point_violation'],1e-8)
        check(name+'_triangle_conversion',out[name]['tests']['triangle_GHZ_conversion_violation'],1e-8)
        check(name+'_subset_monotonicity',out[name]['tests']['subset_monotonicity_violation'],1e-8)
    # Center with three leaves: laminar cut metric, not isometrically Hilbert embeddable.
    p = cut_prices(4,[(frozenset([i]),1/3) for i in [1,2,3]])
    out['non_Euclidean_laminar_star']={'extension_status':'explicit singleton quantum functional theta=(0,1/3,1/3,1/3)','tests':feasibility(4,p)}
    assert out['non_Euclidean_laminar_star']['tests']['minimum_centered_Gram_eigenvalue'] < -.01
    # Genuine nonsingleton laminar cut, from a five-site branching tree.
    p = cut_prices(5,[(frozenset([0]),.25),(frozenset([2]),.25),(frozenset([3,4]),.25),(frozenset([4]),.25)])
    out['five_site_laminar_tree']={'extension_status':'upper laminar quantum functional, VZ26 Theorem 1.9','tests':feasibility(5,p)}
    p = cut_prices(4,[(frozenset([0,1]),.5),(frozenset([0,3]),.5)])
    out['crossing_Hamming_square']={'extension_status':'EMPTY: EG four-point certificate','tests':feasibility(4,p)}
    check('Hamming_square_certificate',out['crossing_Hamming_square']['tests']['maximum_four_point_violation']-1.)
    check('regular_tetra_V1',out['regular_tetrahedron']['width']-3*np.arccos(-1/3)/np.pi)
    dump(OUT/'spectral_feasibility.json',out)
    return out

def averaging_defect():
    a=np.array([2.,1.]); b=np.array([1.,2.]); mu=np.array([.5,.5])
    u=hypergraph_label(3,[(0,1)])
    v=hypergraph_label(3,[(0,2)])
    uv=direct_sum(u,v)
    actual_a=[len(marginal_spectrum(u,(i,))) for i in (1,2)]
    actual_b=[len(marginal_spectrum(v,(i,))) for i in (1,2)]
    actual_sum=[len(marginal_spectrum(uv,(i,))) for i in (1,2)]
    check('explicit_tensor_cut_profile_U',np.max(abs(np.array(actual_a)-a)))
    check('explicit_tensor_cut_profile_V',np.max(abs(np.array(actual_b)-b)))
    check('explicit_tensor_direct_sum_profile',np.max(abs(np.array(actual_sum)-3)))
    np.savez_compressed(DATA/'direct_sum_counterexample.npz',U=u,V=v,direct_sum=uv)
    def identity(a,b,mu):
        A=np.exp(mu@np.log(a)); B=np.exp(mu@np.log(b))
        t=A/(A+B); q=a/(a+b)
        gap=mu@np.log(a+b)-np.log(A+B)
        kl=mu@(t*np.log(t/q)+(1-t)*np.log((1-t)/(1-q)))
        return float(gap),float(kl)
    gap,kl=identity(a,b,mu)
    check('cut_defect_KL',gap-kl)
    residual=[]
    for _ in range(100):
        aa=np.exp(RNG.normal(size=7)); bb=np.exp(RNG.normal(size=7)); mm=RNG.dirichlet(np.ones(7))
        g,k=identity(aa,bb,mm); residual.append(abs(g-k)); assert g>=-1e-12
    check('random_cut_defect_KL',max(residual))
    check('cut_defect_equality',identity(np.array([2.,5.]),np.array([6.,15.]),mu)[0])
    result={'ranks_U':a.tolist(),'ranks_V':b.tolist(),'F_U':np.sqrt(2.),'F_V':np.sqrt(2.),
            'spectral_extension_on_direct_sum':2*np.sqrt(2.),'geometric_mean_on_direct_sum':3.,
            'log_defect':gap,'mean_Bernoulli_reverse_KL':kl}
    dump(OUT/'averaging_defect.json',result)
    return result

def edge_star(m,beta):
    h=.5; radius=np.sqrt(.75)
    local=np.array([[0,0,-h],[0,0,h],[radius,0,0],[radius*np.cos(beta),radius*np.sin(beta),0]])
    all_faces={}; incidence={}
    for i in range(m):
        ids=[0,1,2+i,2+(i+1)%m]
        for count in [2,3,4]:
            for sub in it.combinations(range(4),count):
                key=tuple(sorted(ids[j] for j in sub))
                val=v1(local[list(sub)])
                if key in all_faces:
                    check('overlap_'+str(m)+'_'+str(round(beta,6))+'_'+str(key),val-all_faces[key])
                all_faces[key]=val
        hull=ConvexHull(local)
        for i1,i2 in it.combinations(range(4),2):
            edge=set(hull.simplices[i1])&set(hull.simplices[i2])
            if len(edge)==2:
                ext=np.arccos(np.clip(hull.equations[i1,:3]@hull.equations[i2,:3],-1,1))
                key=tuple(sorted(ids[j] for j in edge))
                incidence.setdefault(key,[]).append(float(np.pi-ext))
    s3=sum((1 if len(s) in [2,4] else -1)*v for s,v in all_faces.items())
    regge=sum(all_faces[e]*((2*np.pi if e==(0,1) else np.pi)-sum(angles)) for e,angles in incidence.items())
    check('Regge_identity_'+str(m)+'_'+str(round(beta,6)),2*np.pi*s3-regge)
    return {'tetrahedra':m,'local_dihedral':beta,'interior_deficit':2*np.pi-m*beta,'S3':s3,'Regge_with_boundary':regge,
            'local_V1':v1(local),'local_extension':'EG nonempty in each tetrahedron','full_overlap_extension':'not certified'}

def symbolic():
    a,b,t=sp.symbols('a b t', positive=True)
    segment_product=sp.expand((1+a*t)*(1+b*t))
    p=sp.symbols('p',positive=True)
    h=-(p*sp.log(p)+(1-p)*sp.log(1-p))
    output={'Wills_segment_product':str(segment_product),'V2_coefficient':str(segment_product.coeff(t,2)),
            'binary_entropy_derivative_nats':str(sp.simplify(sp.diff(h,p))),
            'spectral_GHZ_log_derivative':0,'entropy_derivative_at_2_over_3':str(sp.simplify(sp.diff(h,p).subs(p,sp.Rational(2,3))))}
    r,ell=sp.symbols('r ell',positive=True)
    ball=sp.integrate(2*sp.pi*4*sp.pi*r**2*(ell**2-r**2)/(2*ell),(r,0,ell))
    check('symbolic_modular_ball_coefficient',float(sp.simplify(ball/(sp.pi**2*ell**4)-sp.Rational(8,15))))
    output['modular_ball_coefficient_hbar_1']=str(ball)
    output['spectral_first_derivative_D12']=str(sp.diff(2**(sp.Rational(2,3)+t),t).subs(t,0))
    output['spectral_first_derivative_D23']=str(sp.diff(2**(sp.Rational(2,3)-t),t).subs(t,0))
    dump(OUT/'symbolic.json',output)
    return output

def figures(rows,geo,proc,defect,stars):
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'savefig.dpi':200,'font.family':'DejaVu Sans'})
    fig,ax=plt.subplots(1,2,figsize=(9,3.6),layout='constrained')
    x=np.arange(2)
    h=entropy(np.array([1/3,2/3]))
    ax[0].bar(x-.16,[h,h],.32,label='Every cut entropy (bits)',color='#4c78a8')
    ax[0].bar(x+.16,[1,h],.32,label='log₂ uniform quantum functional',color='#e1812c')
    ax[0].set_xticks(x,['Filtered GHZ','W']);ax[0].set_ylim(0,1.18);ax[0].legend(fontsize=8);ax[0].set_title('Equal bipartite spectra; unequal spectral values')
    ax[1].bar(x,[proc['F_uniform_Choi_GHZ'],proc['F_uniform_Choi_W']],color=['#4c78a8','#e1812c'])
    ax[1].set_xticks(x,['Identity ⊗ GHZ preparation','Identity ⊗ W preparation'],rotation=12);ax[1].set_ylabel('Uniform Choi quantum functional');ax[1].set_ylim(0,2.2)
    ax[1].set_title('Equal complete HS support-weight profiles')
    for ext in ['png','svg']:
        fig.savefig(FIG/('multipartite_separation.'+ext))
    plt.close(fig)
    fig,ax=plt.subplots(1,2,figsize=(9,3.6),layout='constrained')
    z=np.linspace(-3,3,301)
    gap=np.log(2*np.cosh(z/2))-np.log(2)
    ax[0].plot(z,gap,color='#4c78a8');ax[0].set_xlabel('Opposite log rank-profile contrast');ax[0].set_ylabel('log direct-sum defect');ax[0].set_title('Exact KL defect; zero only at proportionality')
    labels=['Euclidean square','Laminar star','Crossing square']
    keys=['quadrilateral','non_Euclidean_laminar_star','crossing_Hamming_square']
    ax[1].bar(labels,[geo[k]['tests']['maximum_four_point_violation'] for k in keys],color=['#54a24b','#54a24b','#e45756']);ax[1].set_ylabel('Maximum four-point violation');ax[1].tick_params(axis='x',rotation=15)
    ax[1].set_title('Necessary extension test; zero is not a proof')
    for ext in ['png','svg']:
        fig.savefig(FIG/('extension_and_defect.'+ext))
    plt.close(fig)
    fig,ax=plt.subplots(figsize=(6.4,3.3),layout='constrained')
    ax.bar(list(stars),[v['interior_deficit'] for v in stars.values()],color=['#e1812c','#54a24b','#4c78a8']);ax.axhline(0,color='black',lw=.6);ax.set_ylabel('Interior deficit (radians)');ax.set_title('Genuine local extensions exist at every curvature sign')
    for ext in ['png','svg']:
        fig.savefig(FIG/('local_curvature.'+ext))
    plt.close(fig)

def main():
    rows=tensor_benchmarks(); proc=process_witness(); geo=geometry_benchmarks(); defect=averaging_defect()
    stars={'Positive':edge_star(5,np.arccos(1/3)),'Zero':edge_star(5,2*np.pi/5),'Negative':edge_star(6,np.arccos(1/3))}
    dump(OUT/'local_curvature.json',stars);symbolic();figures(rows,geo,proc,defect,stars)
    dump(OUT/'validation.json',{'checks':CHECKS,'count':len(CHECKS),'all_passed':all(c['pass'] for c in CHECKS.values()),
         'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'sympy':sp.__version__,'matplotlib':matplotlib.__version__,'seed':20261128})
    print(json.dumps({'checks':len(CHECKS),'all_passed':True,'process_error':proc['max_error'],
                      'F_GHZ':2,'F_W':2**entropy(np.array([1/3,2/3])),'local_deficits':{k:v['interior_deficit'] for k,v in stars.items()}}))

if __name__=='__main__':
    main()
