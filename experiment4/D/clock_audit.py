"""Audit saved clock outputs and independently check the exact reduced channel."""
import json
from math import factorial
from pathlib import Path
import numpy as np


def run():
    root=Path(__file__).parent
    old=json.loads((root/'results'/'relational_clocks.json').read_text())
    n=24; levels=np.arange(n)
    spectra={'ladder':levels.astype(float),'anharmonic':levels+.02*levels**2,
             'shifted_spin':levels-(n-1)/2,'irregular':np.sqrt(levels+1)-1}
    rng=np.random.default_rng(411)
    v=rng.normal(size=n)+1j*rng.normal(size=n);v/=np.linalg.norm(v)
    r=np.outer(v,v.conj())
    Em=np.array([0.,1.,4.]);weights=np.array([.2,.5,.3]);m0=np.sqrt(weights)
    k=.05;t=.7
    channel_checks={}
    for name,Ec in spectra.items():
        energies=Ec[:,None]*(1+k*Em[None,:])+Em[None,:]
        psi=v[:,None]*m0[None,:]*np.exp(-1j*t*energies)
        exact=psi@psi.conj().T
        mix=sum(w*(np.exp(-1j*t*(1+k*e)*Ec)[:,None]*r*np.exp(1j*t*(1+k*e)*Ec)[None,:])
                for e,w in zip(Em,weights))
        channel_checks[name]=float(np.linalg.norm(exact-mix))
    osc={}
    for wanted in (1.,2.):
        a=wanted/.25
        probs=np.array([np.exp(-a)*a**j/factorial(j) for j in range(12)])
        retained=float(probs.sum());probs/=retained
        osc[str(wanted)]={'actual_mean_energy':float(probs@(.25*np.arange(12))),
                         'retained_untruncated_probability':retained,
                         'predicted_rate_using_actual_mean':float(1+k*(probs@(.25*np.arange(12))))}
    table=old['universal']['table']
    eig_rates=[x['rate'] for key,x in table.items() if key.startswith('E=2.0') and key.endswith('qubit eigenstate')]
    scaled={key:val['min_visibility']/n for key,val in table.items() if key.startswith('E=2.0')}
    return {'exact_reduced_channel_errors':channel_checks,
            'uniform_vs_shifted_spin_gap_difference':float(np.max(np.abs(np.diff(spectra['ladder'])-np.diff(spectra['shifted_spin'])))),
            'inherited_E2_eigenstate_rates':eig_rates,'predicted_eigenstate_rate':1.1,
            'inherited_E2_all_species_rate_spread':old['universal']['rate_spread_across_clocks_and_species_at_E=2'],
            'corrected_E2_normalized_peak_overlaps':scaled,'truncated_oscillator':osc,
            'measurement_caveat':'Equal-weight time-state overlaps on a finite arbitrary window are not automatically a normalized covariant time POVM for anharmonic spectra.'}

if __name__=='__main__':
    out=run(); (Path(__file__).parent/'results'/'clock_audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(out,indent=2))
