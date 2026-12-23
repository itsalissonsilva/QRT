"""Test the Wilson regional modular charge against the native affine time generator."""
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh, eigvalsh
from threadpoolctl import threadpool_limits

from event import B, rotor


HERE = Path(__file__).resolve().parent
WORKSPACE = HERE.parents[1]
sys.path.insert(0,str(WORKSPACE/"../statistical-mechanics/relative-information/native"))
sys.path.insert(0,str(WORKSPACE/"../emergent-geometry/common-state-sector/code"))
from stationarity import coefficients, restrict
from controller import one_edge, PORTS


def check(spacing,period,thermal_floor):
    reference = json.loads((HERE/"results.json").read_text())["cases"][2]
    (mu,nu,_,_),_ = rotor(reference["inertia"],reference["mixing"])
    offset=1+B*reference["bias"]
    translation=np.array([.314,.237,.437])
    ball=[p for p in product(range(-7,8),repeat=3)
          if p[0]%2==p[1]%2==p[2]%2 and np.linalg.norm(spacing*(np.array(p)+translation))<1]
    dirs=np.concatenate((PORTS,-PORTS))
    neighbors={tuple(np.array(p)+d) for p in ball for d in dirs}
    points=np.array(ball+sorted(neighbors-set(ball)))
    index={tuple(p):i for i,p in enumerate(points)}
    # Only D rows of h are needed. Include all external neighbors.
    hs=np.zeros((len(ball),4,len(points),4),complex)
    for i,p in enumerate(points[:len(ball)]):
        for d in dirs:
            x=spacing*(p[0]+translation[0]+d[0]/2)
            j=offset+B*x
            amp=(j*j-1)/(mu+np.sqrt(mu*mu+nu*(j*j-1)))
            edge=one_edge(d)*(1+mu*amp)/spacing
            hs[i,:,i,:]+=edge[:4,:4]
            hs[i,:,index[tuple(p+d)],:]+=edge[:4,4:]
    n=4*len(ball)
    h=hs.reshape(n,-1)
    # On the finite antiperiodic mesh the low-temperature Fermi function
    # rounds to the occupied projector. Verify that fact before using it.
    field,_,e,_=coefficients(period,1e6)
    assert e.min()>1e-4
    cov=restrict(field,points,True)
    cov=(1-thermal_floor)*cov+thermal_floor*.5*np.eye(len(cov))
    c=cov[:n,:n]
    ev,u=eigh(c)
    assert 0<ev[0]<=ev[-1]<1
    k=(u*(np.log1p(-ev)-np.log(ev)))@u.conj().T
    interior=1j*(h[:,:n]@k-k@h[:,:n])
    amplitude=eigvalsh(interior)
    assert amplitude[-1]>.01 and amplitude[0]<-.01
    product_dc=h@cov[:,:n]
    dc=-1j*(product_dc-product_dc.conj().T)
    flux=np.trace(k@dc).real
    assert abs(flux)<1e-9
    return dict(spacing=spacing,period=period,sites=len(ball),occupation_floor=thermal_floor,
                min_occupation=ev[0],max_occupation=ev[-1],modular_slope=flux,
                compressed_generator_commutator_min=amplitude[0],
                compressed_generator_commutator_max=amplitude[-1],
                rms_compressed_generator_commutator=np.linalg.norm(interior)/np.sqrt(n))


if __name__=="__main__":
    with threadpool_limits(limits=1):
        data=[check(a,p,r) for a,p,r in
              [(.40,20,1e-5),(.30,28,1e-5),(.25,32,1e-5),(.30,28,1e-7),(.30,28,0.)]]
    (HERE/"operator.json").write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print([(r["sites"],r["compressed_generator_commutator_max"],r["modular_slope"]) for r in data])
