"""Paired interval thinning and a bounded-in-degree encoding counterexample.

Different from the inherited experiment: hold original intervals fixed rather
than reselecting intervals with q-dependent size cuts after every thinning.
"""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'03-causal-rewriting'))
from common import causal as cz
from common.rewriting import run as rewrite, R_WOLFRAM2D


def encode_binary_fanin(C):
    """Replace predecessor fan-in by binary merge nodes; retain original markers."""
    parents=[]; markers=[]
    # C is indexed in topological order. Using all predecessors is deliberate:
    # the construction works for any DAG, not only its transitive reduction.
    for v in range(len(C)):
        layer=[markers[p] for p in np.flatnonzero(C[:,v])]
        while len(layer)>2:
            nxt=[]
            for k in range(0,len(layer),2):
                if k+1==len(layer): nxt.append(layer[k])
                else:
                    nxt.append(len(parents)); parents.append(layer[k:k+2])
            layer=nxt
        markers.append(len(parents)); parents.append(layer)
    return parents,np.array(markers)


def paired(C,rng):
    M=cz.interval_interiors(C)
    xs,ys=np.nonzero(C & (M>=40) & (M<=300))
    if not len(xs): return {'n_intervals':0}
    pick=rng.choice(len(xs),min(100,len(xs)),replace=False)
    intervals=[cz.interval_members(C,xs[k],ys[k]) for k in pick]
    result={'n_intervals':len(intervals),'interval_sizes':[min(map(len,intervals)),max(map(len,intervals))]}
    base_rs=[]
    for ids in intervals:
        n=len(ids); base_rs.append(float(C[np.ix_(ids,ids)].sum()/(n*(n-1)/2)))
    for q in (1.,.5,.25):
        rs=[]; ds=[]; sizes=[]; chains=[]; diff=[]
        for ids,r0 in zip(intervals,base_rs):
            for repeat in range(1 if q==1 else 4):
                k=max(2,round(q*len(ids)))
                subids=np.sort(rng.choice(ids,k,replace=False))
                r=float(C[np.ix_(subids,subids)].sum()/(k*(k-1)/2))
                rs.append(r);ds.append(cz.mm_dimension(r));diff.append(r-r0)
                sizes.append(k);chains.append(cz.longest_chain(C,subids))
        slope=np.polyfit(np.log(sizes),np.log(chains),1)[0]
        result[str(q)]={'mean_order_fraction':float(np.mean(rs)),
                       'mean_fraction_change_paired':float(np.mean(diff)),
                       'mm_median':float(np.median(ds)),
                       'mm_iqr':np.percentile(ds,[25,75]).tolist(),
                       'chain_dimension_fit':float(1/slope) if slope>0 else None}
    return result


def run():
    rng=np.random.default_rng(2771)
    H=rewrite([R_WOLFRAM2D],[(0,0),(0,0)],13,seed=1)
    C=cz.closure_from_edges(len(H.ev_gen),H.causal_parents())
    cases={'rewriting_same_seed':C,
           'Minkowski_2D':cz.sprinkle_diamond_md(1500,2,rng),
           'Minkowski_3D':cz.sprinkle_diamond_md(1500,3,rng)}
    n=900
    edges=np.triu(rng.random((n,n))<.008,1)
    par=[np.flatnonzero(edges[:,i]).tolist() for i in range(n)]
    cases['transitive_percolation_control']=cz.closure_from_edges(n,par)
    out={'method':'fixed original interval, fixed-cardinality thinning; four repeats for q<1',
         'seed':2771,'cases':{}}
    for name,order in cases.items():
        out['cases'][name]={'N':len(order),**paired(order,rng)}
        print(name,out['cases'][name],flush=True)
    late={}
    gens=np.array(H.ev_gen)
    for width in (4,6,8):
        ids=np.flatnonzero(gens>=gens.max()-width+1);sub=C[np.ix_(ids,ids)]
        M=cz.interval_interiors(sub)
        late[str(width)]={'N':len(ids),'max_interval_interior':int(M.max()),
                         'eligible_intervals_at_nmin10':int(np.sum(sub & (M>=10))),
                         'stats':cz.interval_statistics(sub,M,rng,n_samples=100,nmin=10,nmax=300)}
    out['late_windows']=late
    control=cz.sprinkle_diamond_md(80,3,rng)
    par,markers=encode_binary_fanin(control)
    encoded=cz.closure_from_edges(len(par),par)
    out['binary_fanin_counterexample']={'original_nodes':len(control),'encoded_nodes':len(par),
        'max_dependency_indegree':max(map(len,par)),
        'induced_marker_order_exact':bool(np.array_equal(encoded[np.ix_(markers,markers)],control))}
    return out

if __name__=='__main__':
    out=run(); dest=Path(__file__).parent/'results'
    (dest/'coarse_order_continuation.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
