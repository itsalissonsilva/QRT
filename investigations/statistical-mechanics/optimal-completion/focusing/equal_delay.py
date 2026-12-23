"""Compare distinct compact ground-state sources with the same integrated inverse velocity."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits

from selected_cuts import entropy, flat_entropy, matrix_hopping, spectrum


def test(n,s=.25):
    center,w=3*n/8,n/8
    z=(np.arange(n)+1-center)/w
    bump=lambda x:np.maximum(1-x**2,0)**6
    sources=[bump(z),bump(2*z+1)+bump(2*z-1)]
    # The two inverse-velocity integrals agree at all s by substitution.
    delay=w*quad(lambda t:1/(1+s*(1-t*t)**6)-1,-1,1,epsabs=1e-13)[0]
    k,phi,en=spectrum(n)
    p0=phi[:,en<0]@phi[:,en<0].conj().T
    native = matrix_hopping(np.ones(n))
    native_vacuum_energy = en[en<0].sum()
    states=[]
    native_energy_slacks=[]
    biased_axial_gaps=[]
    for f in sources:
        energy,u=eigh(matrix_hopping(1+s*f))
        occupied = u[:,energy<0]
        state = occupied @ occupied.T
        assert occupied.shape[1] == n//2
        states.append(state)
        native_energy_slacks.append(float(np.sum(native*state.T) - native_vacuum_energy))
        biased_axial_gaps.append(float(np.min(np.abs(energy))))
    assert min(native_energy_slacks) > 0 and min(biased_axial_gaps) > 0
    central=(flat_entropy(n,n//2)-flat_entropy(n,n//4))/np.log(1/np.sin(np.pi/4))
    rows=[]
    for a,b in ((0,n//2),(n//8,5*n//8),(n//8,9*n//16),(3*n//16,9*n//16)):
        length=b-a
        ratio=(1+delay/n)*np.sin(np.pi*(length+delay)/(n+delay))/np.sin(np.pi*length/n)
        stat0=entropy(p0[a:b,a:b])
        completions=[]
        predicted=[]
        for p in states:
            completions.append(stat0-entropy(p[a:b,a:b]))
            pairs=[((a-1)%n,b%n),(a,(b-1)%n)]
            logd=sum(np.log(abs(p0[i,j]/p[i,j])) for i,j in pairs)/2
            predicted.append(-central*logd)
        rows.append(dict(interval=[a,b],measured=completions,chord_predictions=predicted,
                         continuum=-central*np.log(ratio),different_source_discrepancy=abs(completions[0]-completions[1])))
    return dict(length=n,bias=s,delay_per_length=delay/n,
                native_energy_slacks=native_energy_slacks,biased_axial_gaps=biased_axial_gaps,
                discrete_delays=[np.mean(1/(1+s*f)-1) for f in sources],
                local_state_difference_frobenius=np.linalg.norm((states[0]-states[1])[n//4:n//2,n//4:n//2]),
                flat_coefficient=central,intervals=rows)


if __name__=="__main__":
    with threadpool_limits(1):
        rows=[test(n) for n in (192,384,768)]
    errors=[max(t["different_source_discrepancy"] for t in r["intervals"]) for r in rows]
    assert errors[2]<errors[1]<errors[0]
    print([(r["length"],err,r["local_state_difference_frobenius"]) for r,err in zip(rows,errors)])
    Path(__file__).with_name("equal_delay.json").write_text(json.dumps(rows,indent=2)+"\n", encoding="utf-8")

