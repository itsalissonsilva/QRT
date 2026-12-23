"""Read-only verification of the archived curved-ball measurement and its controls."""
import ast
import json
from pathlib import Path
import re

import numpy as np
from scipy.linalg import eigh
from scipy.special import expit, xlogy
from scipy.integrate import quad
from threadpoolctl import threadpool_limits


ROOT=Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((ROOT/'results'/name).read_text(encoding='utf-8'))


def main():
    for f in (ROOT/'code').glob('*.py'):
        ast.parse(f.read_text(encoding='utf-8'))
    for f in ROOT.rglob('*.md'):
        for link in re.findall(r'\]\(([^)\s]+)\)',f.read_text(encoding='utf-8')):
            if '://' not in link and not (f.parent/link.split('#',1)[0]).exists():
                raise FileNotFoundError(f'{f.name}: {link}')
    cov=read('vacuum_checks.json'); assert cov['direct']['regional_covariance_max_error']<1e-12
    assert cov['fixed_mask_derivative']['num_clipped']==0
    balls=read('rod_balls.json'); assert len(balls)==20
    summary=read('comparison.json')
    assert len(summary['cases'])==23 and len(summary['signed'])==18
    for B in balls:
        name = f"P{B['P']}_T{B['P']}_R{B['R']:g}_A{B['A']:+g}"
        d=read(name+'.json')
        assert d['points']==B['points'] and summary['cases'][name]['stations']==B['station_count']
        assert d['vacuum_diagnostics']['one_particle_gap']>0 and d['negative_lapse_sites']==0
    ext=read('exterior_P32_T32_Nx1.json')
    assert ext['restricted_H_difference']==0 and ext['Cplus_minus_C0_norm']>1e-4
    assert ext['plus_minus_original_observables']['x_K']>1e-3
    shape=read('shape_response.json')['cases']; assert shape['0.3']['relative_norms']['cut_fixed_vacuum']>.07
    for name in ('radius_average.json','radius_average_P40.json'):
        avg=read(name)
        assert avg['P']==avg['T'] and (avg['P']//8)==avg['R0']
        for step in ('0.01','0.02'):
            test=avg['slopes'][step]['1e-12']['symmetric']
            assert test['fixed_lambda']['observed_norm']>0 and test['unit_slope']['predicted_norm']>0
    # Directly exponentiate the stored modular Hamiltonian to recover its input.
    with np.load(ROOT/'results/P32_T32_R4_A+0.3.npz',allow_pickle=False) as record:
        C,K=record['C'],record['K']; assert C.shape==K.shape==(548,548)
        ev,V=eigh(K,check_finite=False)
        recovery = np.max(abs((V*expit(-ev))@V.conj().T-C))
        assert recovery<1e-10
        logZ = float(np.logaddexp(0,-ev).sum())
        e=expit(-ev)
        entropy = float(-np.sum(xlogy(e,e)+xlogy(1-e,1-e)))
        np.testing.assert_allclose(np.trace(C@K).real+logZ,entropy,atol=1e-8)
    # Independent continuum susceptibility integral at unit spatial separation.
    integral=quad(lambda u:((1-2*u*u/(1+u*u))**2-.25)/(1+u*u)**4,-np.inf,np.inf)[0]
    np.testing.assert_allclose(integral,np.pi/8,atol=1e-12)
    print(f'{len(balls)} rod masks, {len(summary["cases"])} modular comparisons; archived dimension {len(K)}, covariance recovery {recovery:.3g}, logZ {logZ:.9f}, S {entropy:.9f} nats.')


if __name__=='__main__':
    with threadpool_limits(limits=1):
        main()
