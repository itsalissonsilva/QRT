"""A direct sum over microscopic configurations checks the reduced formulas."""
import json
from pathlib import Path

import numpy as np
from scipy.special import entr
from threadpoolctl import threadpool_limits

from completions import TILE_AREA, all_cases, calculate
from ground import experiment


HERE=Path(__file__).resolve().parent


def direct_check(z):
    m, capacity = 4, 7
    labels = [(x,w) for x in range(2**m) for w in range(2**(capacity-x.bit_count()))
              if not (w & (w>>1))]
    x = np.array([v for v,_ in labels])
    n = np.array([capacity-v.bit_count() for v,_ in labels])
    k = np.array([w.bit_count() for _,w in labels])
    _, y = np.unique([(size,w) for size,(_,w) in zip(n,labels)],axis=0,return_inverse=True)
    grouped = np.bincount(x)
    def observe(t):
        b=z**k*np.exp(t*((x&3)==3))
        b/=b.sum()
        p=np.bincount(x,b)
        if z==1:
            p0=grouped/len(x)
            np.testing.assert_allclose(entr(p).sum()+p@np.log(grouped),
                                       np.log(len(x))-p@np.log(p/p0),atol=3e-15)
            # After physical dephasing, X labels (x,w) completely, and Y
            # repeats (n,w). Reconstruct the classical joint distribution.
            joint=np.zeros((len(labels),int(y.max())+1))
            joint[np.arange(len(labels)),y]=b
            sy=entr(joint.sum(axis=0)).sum()
            information=entr(joint.sum(axis=1)).sum()+sy-entr(joint).sum()
            np.testing.assert_allclose(information,sy,atol=2e-14)
        return np.array([entr(p).sum(),entr(np.bincount(y,b)).sum(),TILE_AREA*(b@n)])
    h=1e-4
    slopes=(observe(h)-observe(-h))/(2*h)
    row=calculate(m,capacity-m,z,"adjacent_pair")
    np.testing.assert_allclose(slopes,[row[k] for k in ("matter_entropy_rate","boundary_information_rate","area_rate")],atol=1e-9)


if __name__=="__main__":
    for z in (1.,2.):
        direct_check(z)
    saved=json.loads((HERE/"results.json").read_text(encoding="utf-8"))
    recalculated=all_cases()
    for new,old in zip(recalculated["cases"],saved["cases"],strict=True):
        assert new["source"]==old["source"]
        for key in ("matter_entropy_rate","boundary_information_rate","original_defect","full_entropy_rate","eta"):
            np.testing.assert_allclose(new[key],old[key],atol=3e-10)
    with threadpool_limits(limits=1):
        small=experiment()
    stored=json.loads((HERE/"ground.json").read_text(encoding="utf-8"))
    for new,old in zip(small["responses"],stored["responses"],strict=True):
        np.testing.assert_allclose(new["entropy_D_E_and_area"],old["entropy_D_E_and_area"],atol=1e-11)
    print("Verified strip relative entropy, microscopic marginals, local fields and both thermodynamic calibrations.")
