"""Finite-torus gap bound including every electronic filling and every cyclic charge sector."""
from itertools import product
from pathlib import Path
import json
import sys
import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits

root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/"cyclic"))
from joint import D,C,OCC,bond_matrices,fock


def certify():
    edges=bond_matrices()
    many=np.array([fock(h,OCC.tolist()) for h in edges])
    energy,basis=eigh(sum(many))
    ground=basis[:,0]; excited=basis[:,1:]
    v=-np.vdot(ground,many[0]@ground).real
    # All cosines commute. These corner eigenvalues exhaust their joint spectrum.
    momenta=np.array(list(product([-.5,1.],repeat=8)))
    data=[]
    for gamma,t in [(.25,.3),(.08,.3),(.025,.3),(.008,.3),(.08,.7)]:
        er=np.linalg.eigvalsh(t*D-v*C)
        a1=energy[0]+8*gamma*er[0]
        gap_a=gamma*(er[1]-er[0])
        a2=a1+gap_a
        bnorm=0.; qmin=np.inf
        for c in momenta:
            hop=np.einsum("a,aij->ij",c,many)
            bnorm=max(bnorm,np.linalg.norm(excited.conj().T@hop@ground))
            effective=excited.conj().T@(sum(many)+gamma*hop)@excited
            qmin=min(qmin,eigh(effective,subset_by_index=[0,0],eigvals_only=True)[0])
            levels=np.linalg.eigvalsh(np.einsum("a,aij->ij",1+gamma*c,edges))
            fillings=np.r_[0,np.cumsum(levels)]
            qmin=min(qmin,np.delete(fillings,4).min())
        assert qmin>a2
        loss=(gamma*bnorm)**2/(qmin-a2)
        lower=gap_a-loss
        assert lower>0
        data.append(dict(gamma=gamma,t=t,torus_band_energy=energy[0],single_edge_lock=v,
                         variational_ground_upper=a1,second_in_P=a2,min_excited_electron_block=qmin,
                         offdiagonal_norm_before_gamma=bnorm,schur_eigenvalue_loss_bound=loss,
                         zero_charge_even_gap_lower=lower,odd_parity_energy_penalty=2*gamma*t/3))
    return data


if __name__=='__main__':
    with threadpool_limits(1):
        data=certify()
    (root/'gap_bounds.json').write_text(json.dumps(data,indent=2)+'\n')
    for r in data:
        print(r['gamma'],r['zero_charge_even_gap_lower'])

