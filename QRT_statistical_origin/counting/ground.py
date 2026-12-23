"""Direct diagonalization of the label- and charge-conserving strip Hamiltonian."""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.special import entr
from threadpoolctl import threadpool_limits

from completions import TILE_AREA, flat_strip


def experiment(m=3, capacity=7):
    labels = [(x,w) for x in range(1<<m)
              for w in range(1<<(capacity-x.bit_count())) if not w&(w>>1)]
    lookup = {label:i for i,label in enumerate(labels)}
    dim = len(labels)
    graph = np.zeros((dim,dim))
    def join(i,label,weight):
        j = lookup[label]
        graph[i,i] += weight
        graph[j,j] += weight
        graph[i,j] -= weight
        graph[j,i] -= weight
    for i,(x,w) in enumerate(labels):
        q=x.bit_count()
        n=capacity-q
        for site in range(n):
            new=w^(1<<site)
            if new>w and not new&(new>>1):
                join(i,(x,new),1.)
        for site in range(m-1):
            if (x>>site)&3==1:
                join(i,(x^(3<<site),w),.7)
        port=m-q-1
        if port>=0 and not x&(1<<port):
            join(i,(x|(1<<port),w% (1<<(n-1))),1.3)
    x=np.array([j for j,_ in labels])
    n=np.array([capacity-j.bit_count() for j,_ in labels])
    _,outer=np.unique([(k,w) for k,(_,w) in zip(n,labels)],axis=0,return_inverse=True)
    def observe(psi):
        p=psi**2
        pd=np.bincount(x,p)
        py=np.bincount(outer,p)
        return np.array([entr(pd).sum(),entr(py).sum(),TILE_AREA*(p@n)])
    energy,u=eigh(graph)
    assert abs(energy[0])<1e-12 and energy[1]>0
    np.testing.assert_allclose(u[:,0]**2,1/dim,atol=1e-13)
    eta=(flat_strip(65,1.)[-1]-flat_strip(64,1.)[-1])/TILE_AREA
    density=np.bincount(x,u[:,0]**2)
    sy=np.bincount(outer,u[:,0]**2)
    record=[]
    for name,op in [("site",x&1),("adjacent_pair",(x&3)==3)]:
        # A conventional local potential, without compensating changes in any transition.
        du=u[:,1:]@((u[:,1:].T@(op*u[:,0]))/(energy[1:]-energy[0]))
        dweight=2*u[:,0]*du
        rate=[-np.dot(dweight,np.log(density[x])),-np.dot(dweight,np.log(sy[outer])),TILE_AREA*(dweight@n)]
        centered=[]
        for h in [1e-4,2.5e-5]:
            measurements=[observe(eigh(graph-sign*h*np.diag(op),subset_by_index=[0,0])[1][:,0])
                          for sign in (-1,1)]
            centered.append(((measurements[1]-measurements[0])/(2*h)).tolist())
        np.testing.assert_allclose(rate,centered[-1],atol=3e-7)
        record.append(dict(source=name,entropy_D_E_and_area=rate,centered= centered,
                           original_defect=rate[0]+eta*rate[2],full_entropy_slope=rate[0]+rate[1]))
    return dict(ports=m,capacity=capacity,states=dim,first_gap=energy[1],responses=record)


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        result=experiment()
    Path(__file__).with_name("ground.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
