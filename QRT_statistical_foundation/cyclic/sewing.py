"""Replica and ordinary-response derivatives from the same native three-level vacuum."""
import json
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from joint import C,D,local


def test(t,v,n):
    analytic,_=local(t,v)
    def measure(x):
        energy,states=eigh(t*D-x*C)
        f=states[:,0]
        # Measured closed contraction in the endpoint momentum basis. Includes both signs.
        weights=np.array([f[0]**2,f[1]**2/2,f[1]**2/2])
        return energy[0],f@C@f,np.log(np.sum(weights**n)),-np.dot(weights,np.log(weights))
    step=.0001
    en,c,logZ,S=measure(v)
    minus,plus=measure(v-step),measure(v+step)
    dc=(plus[1]-minus[1])/(2*step)
    chi_from_energy=-(plus[0]+minus[0]-2*en)/step**2
    p=np.array(analytic['prob'])
    replica_per_cos=n*(p[1]**(n-1)-p[0]**(n-1))*v/(np.sum(p**n)*t)
    return dict(t=t,v=v,n=n,logZ=logZ,ordinary_chi_energy=chi_from_energy,ordinary_chi_gain=dc,
                chi_from_states=analytic['dc_dv'],replica_slope=(plus[2]-minus[2])/(2*step),
                replica_slope_predicted_from_ordinary=replica_per_cos*chi_from_energy,
                entropy_slope=(plus[3]-minus[3])/(2*step),
                entropy_slope_predicted_from_ordinary=analytic['schmidt_per_cosine']*chi_from_energy)


if __name__=='__main__':
    rows=[test(t,v,n) for t in [.3,.7] for v in [.25,.3942560652266446,.55] for n in [2,3,4]]
    assert max(abs(r['replica_slope']-r['replica_slope_predicted_from_ordinary']) for r in rows)<2e-6
    Path(__file__).with_name('sewing.json').write_text(json.dumps(rows,indent=2)+'\n')
    print(rows[4])

