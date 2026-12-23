"""Classical flags, probability-sensitive edge prices and adaptive erasure networks."""
import json
import math
from pathlib import Path
import sys
from itertools import combinations

import numpy as np

ln2 = math.log(2)


def length(p, s):
    if s == 0:
        return 1/p
    return math.log1p(math.expm1(ln2*s)/p)/(ln2*s)


def flagged(p, value, s):
    if s == 0:
        return p*value
    return math.log1p(p*math.expm1(ln2*s*value))/(ln2*s)


def state_price(d, kappa, weights):
    if kappa == 0:
        return d*math.log2(sum(x > 0 for x in weights))
    a = kappa/(d+kappa)
    return (d+kappa)*math.log2(sum(x**a for x in weights))


def triangle(ds):
    ab, ac, bc = ds
    weights = np.array([ab+ac-bc,ab+bc-ac,ac+bc-ab])/2
    assert min(weights) >= -1.e-12
    return weights


def charts():
    # Use the shared AB of two triangles with different perimeter and exponent.
    d = 3.
    out = []
    for kappa in (.01, .2, 1., 10., 100.):
        prices = []
        for ds in [(3.,4.,5.),(3.,2.,2.5)]:
            w = triangle(ds)
            scale = w.sum()+kappa
            a = kappa/scale
            theta = w/w.sum()
            for i,j in combinations(range(3),2):
                assert abs(scale*(1-a)*(theta[i]+theta[j])-(w[i]+w[j])) < 1.e-11
            # Direct maximization over the binary Schur fraction by its Gibbs solution.
            effective = scale*(1-a)*(theta[0]+theta[1])
            r = np.array([.9,.1])
            mu = r**(kappa/(effective+kappa))
            mu /= mu.sum()
            cost = -effective*(mu@np.log2(mu))-kappa*(mu@np.log2(mu/r))
            prices.append(float(cost))
        prediction = state_price(d,kappa,[.9,.1])
        np.testing.assert_allclose(prices,prediction,rtol=0,atol=1.e-12)
        shift = state_price(d,kappa,[.09,.01])-prediction
        assert abs(shift-kappa*math.log2(.1)) < 1.e-11
        out.append(dict(kappa=kappa,shared_edge_values=prices,
                        success_probability_01_shift=shift))
    return out


def graph_test(n, edges, pair, s):
    # Bellman recursion over all sets of successful links. Remove the failure self-loop.
    # At s=0 minimize the expected attempts. At s>0 maximize the discounted success.
    size = 1 << len(edges)
    values = np.zeros(size)
    lengths = [length(p,s) for _,_,p in edges]
    largest = 0.
    a,b = pair
    for mask in range(size-1,-1,-1):
        dist = np.full((n,n),np.inf)
        np.fill_diagonal(dist,0.)
        for i,(u,v,_) in enumerate(edges):
            dist[u,v]=dist[v,u]=0. if mask & (1<<i) else lengths[i]
        for v in range(n):
            dist = np.minimum(dist,dist[:,v,None]+dist[None,v,:])
        shortest = float(dist[a,b])
        if shortest == 0:
            values[mask] = 1. if s else 0.
        elif s:
            discount=2.**(-s)
            values[mask]=max(discount*p*values[mask | (1<<i)]/(1-discount*(1-p))
                             for i,(_,_,p) in enumerate(edges) if not mask & (1<<i))
        else:
            values[mask]=min(1/p+values[mask | (1<<i)]
                             for i,(_,_,p) in enumerate(edges) if not mask & (1<<i))
        opt = -math.log2(values[mask])/s if s else values[mask]
        largest=max(largest,abs(opt-shortest))
    assert largest < 2.e-10
    return dict(s=s,states=size,worst_error=float(largest),
                optimum=float(-math.log2(values[0])/s if s else values[0]))


def face(s):
    p = 2/3
    ell = length(p,s)
    derivative = -1/p**2 if s==0 else -math.expm1(ln2*s)/(ln2*s*p*(p+math.expm1(ln2*s)))
    eta = 6*math.sqrt(3)*math.log(3)/(-ell*derivative)
    # Change one of the six qubit populations on one face.
    def read(x):
        q = .25+x
        h = -q*math.log(q)-(1-q)*math.log(1-q)
        a = length(p-x/3,s)
        area = a*math.sqrt(4*ell**2-a**2)/4
        return h,area
    eps = 1.e-5
    dh,da=np.subtract(read(eps),read(-eps))
    assert abs(dh/da/eta-1) < 1.e-7
    return dict(s=s,edge=ell,eta=eta,eta_from_face=float(dh/da),
                four_point_excess=4*ell**2,triangle_spectral_ghz=1.5*ell,
                expected_single_ghz=2/p)


def run():
    octa = [(i,j,2/3) for i,j in combinations(range(6),2) if i//2 != j//2]
    varied = [(0,1,.82),(1,3,.69),(0,2,.4),(2,3,.97),(1,2,.7),(0,3,.24)]
    tests=[]
    for s in [0.,.1,1.,4.]:
        tests.append(graph_test(6,octa,(0,1),s))
        tests.append(graph_test(4,varied,(0,3),s))
    hub=[]
    for s in [0.,.1,1.,4.,16.]:
        radii = np.array([length(p,s) for p in [1.,.5,1/3]])
        distances = [float(radii[i]+radii[j]) for i,j in combinations(range(3),2)]
        np.testing.assert_allclose(triangle(distances),radii,atol=1.e-12)
        hub.append(dict(s=s,AB_AC_BC=distances))
    for p in [.05,.25,.5,2/3,.9,1.]:
        for s in [0.,.001,.3,1.,5.,30.]:
            d=length(p,s)
            assert abs(flagged(p,d,s)-1)<1.e-12
            if s:
                assert abs(2**(-s*d)-p/(2**s-1+p))<1.e-12
    return dict(charts=charts(),graph_checks=tests,hub=hub,
                faces=[face(s) for s in [0.,.1,1.,4.,16.]],
                fixed_mean_edge_flagged_price_at_s1=flagged(2/3,1.5,1.))


if __name__ == '__main__':
    data=run()
    path=Path(__file__).with_name('results.json')
    if '--verify' in sys.argv:
        def compare(a,b):
            if isinstance(a,dict):
                assert a.keys()==b.keys()
                for k in a:
                    compare(a[k],b[k])
            elif isinstance(a,list):
                assert len(a)==len(b)
                for x,y in zip(a,b):
                    compare(x,y)
            else:
                np.testing.assert_allclose(a,b,atol=1.e-8,rtol=1.e-6)
        compare(data,json.loads(path.read_text(encoding='utf-8')))
        print('Verified charts, adaptive routes, triangle prices and area responses.')
    else:
        path.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
        print('Maximum Bellman error',max(row['worst_error'] for row in data['graph_checks']))
        print(data['hub'])
        for row in data['faces']:
            print(row['s'],row['edge'],row['eta'])
        print(data['fixed_mean_edge_flagged_price_at_s1'])
