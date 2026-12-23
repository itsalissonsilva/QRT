"""Check physical pair-port tangents on a glued Euclidean time slab."""

import argparse
from itertools import permutations, product
import json
from pathlib import Path
import numpy as np


def run(n=4):
    sources = np.array([(np.cos(2*np.pi*x/n)+0.3*np.sin(2*np.pi*y/n))
                        for x,y,z in product(range(n),repeat=3)]).reshape((n,n,n))
    unit = np.eye(4,dtype=int)
    edges, struts = {}, {}
    min_gram = np.inf
    for x,y,z in product(range(n),repeat=3):
        for perm in permutations(range(4)):
            vertices = np.array([x,y,z,0])+np.vstack((np.zeros(4,dtype=int),
                                              np.cumsum(unit[list(perm)],axis=0)))
            lengths = np.zeros((5,5))
            for i,j in zip(*np.triu_indices(5,1)):
                a,b = vertices[i],vertices[j]
                p,q = tuple(a[:3]%n),tuple(b[:3]%n)
                key = tuple(sorted(((*p,int(a[3])),(*q,int(b[3])))))
                length = np.linalg.norm(a-b)
                slope = (b[3]-a[3])**2*(sources[p]+sources[q])/(2*length)
                if key in edges:
                    assert edges[key] == (length,slope)
                edges[key] = (length,slope)
                if p == q:
                    struts[p] = slope
                lengths[i,j] = lengths[j,i] = length+0.01*slope
            gram = (lengths[0,1:,None]**2+lengths[None,0,1:]**2-lengths[1:,1:]**2)/2
            min_gram = min(min_gram,float(np.linalg.eigvalsh(gram)[0]))
    spatial = [abs(v[1]) for k,v in edges.items() if k[0][3] == k[1][3]]
    err = max(abs(struts[p]-sources[p]) for p in struts)
    assert len(struts) == n**3 and err == 0 and max(spatial) == 0 and min_gram > 0
    return dict(spatial_vertices=n**3,four_simplices=24*n**3,unique_edges=len(edges),
                independent_vertical_struts=len(struts),max_vertical_profile_error=err,
                max_spatial_price_derivative=max(spatial),min_gram_after_perturbation=min_gram,
                nonzero_discrete_x_hessian_at_origin=float(sources[1,0,0]+sources[-1,0,0]-2*sources[0,0,0]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    out = json.dumps(run(),indent=2)
    if parser.parse_args().write:
        Path(__file__).with_name("normal.json").write_text(out+"\n",encoding="utf-8")
    print(out)
