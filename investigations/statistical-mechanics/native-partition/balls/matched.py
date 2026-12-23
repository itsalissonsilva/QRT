"""One fixed local matter readout for the thermal comparison and the vacuum band."""
import argparse
import json
from itertools import product
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits

from regions import operators, local_data, bond_table, local_coeff, compare_region


def dress():
    h=operators()[0]
    u0=eigh(h[0::2,0::2],subset_by_index=[0,0])[1][:,0]
    u1=eigh(h[1::2,1::2],subset_by_index=[0,0])[1][:,0]
    if u0@u1<0:
        u1=-u1
    delta=u1-u0
    reflection=np.eye(9)
    if np.linalg.norm(delta)>1e-12:
        direction=delta/np.linalg.norm(delta)
        reflection-=2*np.outer(direction,direction)
    readout=np.kron(np.eye(9),np.diag([1.,0.]))+np.kron(reflection,np.diag([0.,1.]))
    dark=np.array([1.,-1.,0.])/np.sqrt(2)
    dark=np.outer(dark,dark)
    darks=[np.kron(dark,np.eye(3)),np.kron(np.eye(3),dark)]
    return readout,dict(cloud_overlap=float(u0@u1),unitarity_error=float(np.linalg.norm(readout.T@readout-np.eye(18))),
                        cloud_decode_error=float(np.linalg.norm(reflection@u1-u0)),
                        dark_commutator_error=float(max(np.linalg.norm(reflection@p-p@reflection) for p in darks)))


def evaluate():
    with threadpool_limits(limits=1):
        decoder,checks=dress()
        mono=local_data(decoder=decoder)
        original=local_data()
        bare,_,bare_odd=bond_table(.04)
        linked,_,odd=bond_table(.04,decoder)
        finer,_,_=bond_table(.02,decoder)
        t=.05
        coeff=local_coeff(mono,linked,t)
        deltas=[]
        for b,src in product(range(3),repeat=2):
            row=compare_region(12,b,src,t,mono,linked,coeff)
            other=compare_region(12,b,src,t,original,bare,local_coeff(original,bare,t))
            deltas.append(dict(ball=b+1,source=src+1,modular_decoded=row["modular"],modular_bare=other["modular"],
                               completion_decoded=row["optimized_conditional"],eta_area=row["eta_area"],
                               defect_decoded=row["absolute_first_order_defect"],
                               retained_energy_with_lapse=row["retained_energy_with_lapse"]))
        zero_diff=max(abs(mono[k][op]-original[k][op]) for k in original for op in original[k])
        linked_diff=max(abs(finer[k][op]-linked[k][op]) for k in finer for op in finer[k])
        assert zero_diff<2e-13 and linked_diff<1e-6
        assert max(checks[key] for key in ("unitarity_error","cloud_decode_error","dark_commutator_error"))<5e-13
        return dict(beta=1.,hopping=t,size_scale=12,decoder_checks=checks,
                    zero_hopping_data_difference=zero_diff,t2_step_halving_error=linked_diff,
                    two_site_modular_offdiag_over_t_at_002=dict(bare=bare_odd,decoded=odd),
                    decoded_linked=linked,results=deltas)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    output=json.dumps(evaluate(),allow_nan=False,indent=2)
    if args.write:
        Path(__file__).with_name("matched.json").write_text(output+"\n",encoding="utf-8")
    print(output)

