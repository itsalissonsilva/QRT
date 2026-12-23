"""Separate density-matrix and digital-boundary effects on the same interior probes."""
import json

import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits

from compare import RESULTS, pack, probes, tag
from vacuum import restrict


def compressed(C, points, R):
    e,U = eigh(C,driver='evd',check_finite=False)
    safe = np.clip(e,1e-12,1-1e-12)
    coeff = U.conj().T@probes(points,R,.93)
    return coeff.conj().T@((np.log1p(-safe)-np.log(safe))[:,None]*coeff)


def run(P):
    R = P/8
    amplitudes = [0.,-.3,-.15,.15,.3]
    data = {a: json.loads((RESULTS/(tag(P,P,a,R)+'.json')).read_text()) for a in amplitudes}
    points = {a:np.array(d['points']) for a,d in data.items()}
    union = np.array(sorted(set(tuple(p) for pts in points.values() for p in pts)))
    ids = {tuple(p): n for n,p in enumerate(union)}
    spin = {a:(4*np.array([ids[tuple(p)] for p in pts])[:,None]+np.arange(4)).ravel() for a,pts in points.items()}

    def observe(cov,a):
        return compressed(cov[np.ix_(spin[a],spin[a])], points[a], R)

    flat,_ = restrict(union,P,P,0)
    reference = observe(flat,0.)
    norm = np.linalg.norm(reference)
    cases = {}
    for a in amplitudes[1:]:
        cov,_ = restrict(union,P,P,a)
        matter = observe(cov,0.)-reference
        shape = observe(flat,a)-reference
        total = observe(cov,a)-reference
        inter = total-shape-matter
        observed = data[a]['main']['obs']
        independent = np.asarray(observed['real'])+1j*np.asarray(observed['imag'])
        check = np.linalg.norm(total+reference-independent)/norm
        assert check<0.001
        terms = dict(vacuum_fixed_cut=matter,cut_fixed_vacuum=shape,total=total,interaction=inter)
        cases[str(a)] = dict(stations=len(points[a]),reference_stations=len(points[0]),
                             relative_norms={name:float(np.linalg.norm(mat)/norm) for name,mat in terms.items()},
                             compressions={name:pack(mat) for name,mat in terms.items()},
                             union_consistency=float(check))
    return dict(P=P,R=R,flat_norm=float(norm),cases=cases)


if __name__=='__main__':
    with threadpool_limits(limits=1):
        data = run(32)
    (RESULTS/'shape_response.json').write_text(json.dumps(data,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8')
    print({a:r['relative_norms'] for a,r in data['cases'].items()})
