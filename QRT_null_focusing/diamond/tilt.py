"""Tilted unequal-time receiver on the occupied band and a transverse stress control."""
import json
from pathlib import Path

import numpy as np
from diamond import orbitals, ring, source, weight


def tilted(model, beta, chirality):
    length, radius, center, v, mu = (model[s] for s in ('L','radius','center','v','mu'))
    k = 2*np.pi*(np.arange(-length//2,length//2)+.5)/length
    x = model['xs'][model['mask']]
    times = beta*(x-center)/v
    eps = -2*np.cos(k)-mu
    w = orbitals(k,x,length)*np.exp(-1j*np.outer(times,eps))
    gram, u = np.linalg.eigh(w@w.conj().T)
    w = ((u / np.sqrt(gram)) @ u.conj().T) @ w
    ks, d, _ = source(model,center,'stress_tangent',chirality)
    index = np.argmin(abs(ks[:,None]-k),axis=1)
    dw = w[:,index] @ d @ w[:,index].conj().T
    occupied = abs(k) < model['kf']
    terms = []
    tiny = []
    count = 0
    for band, sign in [(occupied,1),(~occupied,-1)]:
        vec, s, _ = np.linalg.svd(w[:,band],full_matrices=False)
        take = s*s < .5
        probs = s[take]**2
        vec = vec[:,take]
        count += len(probs)
        values = sign*(np.log1p(-probs)-np.log(probs))*np.sum(vec.conj()*(dw@vec),axis=0).real
        terms.extend(values)
        tiny.extend(abs(values[probs<1e-15]))
    assert count == len(x)
    # Null coordinate on the chosen chiral envelope resolves the two end events.
    rch = radius*(1-chirality*beta)
    nodes, weights = np.polynomial.legendre.leggauss(100)
    pos = center+rch*nodes
    f = orbitals(ks,pos,length)
    vertex = -2*np.cos((ks[:,None]+ks[None,:])/2)-mu
    e = np.sum((f@(d*vertex))*f.conj(),axis=1).real
    prediction = 2*np.pi/v * rch*np.dot(weights*weight(pos,center,rch,length),e)
    return dict(length=length,beta=beta,chirality=chirality,coordinate_halfwidth=radius,
                chiral_halfwidth=rch,gram_min=float(min(gram)),gram_max=float(max(gram)),
                delta_K=float(sum(terms)),conformal_charge_prediction=float(prediction),
                abs_contribution_below_1e_15=float(sum(tiny)))


def main():
    rows = []
    for length in (128,256,512):
        model = ring(length,.5,length//8,length//2)
        for beta, sign in [(0,1),(.35,1),(-.35,1),(.35,-1)]:
            rows.append(tilted(model,beta,sign))
    shift = np.roll(np.eye(3),1,axis=0)
    lap = 2*np.eye(3)-shift-shift.T
    ly,lz = np.kron(lap,np.eye(3)),np.kron(np.eye(3),lap)
    w = np.exp(2j*np.pi*np.arange(3)/3)/np.sqrt(3)
    u = np.ones(3)/np.sqrt(3)
    y,z = np.kron(w,u),np.kron(u,w)
    direction = [float((np.vdot(y,op@y)-np.vdot(z,op@z)).real) for op in [ly,lz,ly+lz]]
    output=dict(tilted=rows,transverse_stress=dict(axes=['y','z','energy_difference'],
                differences=direction,reference_support="vacuum has zero particles in both compared transverse modes"))
    Path(__file__).with_name('tilt.json').write_text(json.dumps(output,indent=2)+'\n')
    for row in rows:
        print(row['length'],row['beta'],row['chirality'],row['delta_K'],row['conformal_charge_prediction'])


if __name__=='__main__':
    main()
