"""Two flavors sharing the same spatial and clock frames, at zero hopping."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.special import logsumexp
from threadpoolctl import threadpool_limits

from regions import operators


def compare(gap2):
    n = np.diag([0., 0., 1.])
    pp = np.eye(3)
    x = np.zeros((3,3))
    x[2,:2] = x[:2,2] = 1/np.sqrt(2)
    a,b = np.kron(n,pp),np.kron(pp,n)
    latch = .35*a+.55*b-.4*np.kron(x,pp)-.3*np.kron(pp,x)
    clock = np.eye(9)+.30*b
    species1 = np.diag([0.,0.,1.,1.])
    species2 = np.diag([0.,1.,0.,1.])
    # This is the number in a normalized (|1>+|2>)/sqrt(2) orbital,
    # including its unit occupation in the doubly occupied sector.
    mix=(species1+species2)/2
    mix[1,2] = mix[2,1] = .5
    f1=np.kron(clock@(.70*np.eye(9)+.40*a),species1)
    f2=np.kron(clock@(gap2*np.eye(9)+.40*a),species2)
    energy=f1+f2
    h=np.kron(latch,np.eye(4))+energy
    na,nb=np.kron(a,np.eye(4)),np.kron(b,np.eye(4))
    # Projecting away flavor 2 returns the original 18-state cell identically.
    keep=np.where(np.tile(np.diag(species2)==0,9))[0]
    original=operators()[0]
    restriction_error=float(np.max(abs(h[np.ix_(keep,keep)]-original)))
    vals,vec=eigh(h)
    p=np.exp(-vals-logsumexp(-vals))
    rho=(vec*p)@vec.T
    pa,pb=np.sum(rho*na),np.sum(rho*nb)
    background_energy=float(np.sum(rho*energy))
    kernel=-(p[:,None]+p[None,:])/2
    diff=vals[:,None]-vals[None,:]
    np.divide(p[:,None]-p[None,:],diff,out=kernel,where=abs(diff)>1e-10)
    def tangent(o):
        oeig=vec.T@o@vec
        derivative=kernel*oeig
        derivative[np.diag_indices_from(derivative)]+=p*(p@np.diag(oeig))
        return vec@derivative@vec.T
    def gibbs(s,o):
        v,u=eigh(h+s*o)
        return (u*np.exp(-v-logsumexp(-v)))@u.T
    rows=[]
    sources={"flavor1":f1,"flavor2":f2}
    if gap2==.70:
        sources["rotated_flavor"]=np.kron(clock@(.70*np.eye(9)+.40*a),mix)
    for name,obs in sources.items():
        response=tangent(obs)
        de=float(np.sum(response*energy))
        dna=float(np.sum(response*na))
        dj=-dna/(2-pa)
        df1=float(np.sum(response*f1))
        df2=float(np.sum(response*f2))
        reverse=float(np.sum(tangent(na)*obs))
        step=.0001
        finite=(gibbs(step,obs)-gibbs(-step,obs))/(2*step)
        rows.append(dict(source=name, spatial_latch_slope=dna,reverse_source_energy=reverse,
                         total_retained_energy_slope=de, flavor_energy_slopes=[df1,df2],
                         total_native_energy_slope=float(np.sum(response*h)),
                         temporal_latch_slope=float(np.sum(response*nb)),
                         j_slope=float(dj),j_per_total_retained_energy=float(dj/de),
                         j_per_unsubtracted_proper_density=float(dj/(de+3*dj*background_energy)),
                         direct_finite_difference_max_matrix_error=float(np.max(abs(response-finite)))))
    return dict(gaps=[.70,gap2],p_spatial=float(pa),p_temporal=float(pb),mean_retained_energy=background_energy,p_flavors=[
                 float(np.sum(rho*np.kron(np.eye(9),m))) for m in (species1,species2)],
                 restriction_to_empty_second_flavor_error=restriction_error,
                 spin_rotation_commutator_norm=float(np.linalg.norm(h@np.kron(np.eye(9),mix)-np.kron(np.eye(9),mix)@h)),
                 rows=rows)


def run():
    with threadpool_limits(limits=1):
        data=[compare(.70),compare(1.40)]
    for rowset in data:
        assert rowset["restriction_to_empty_second_flavor_error"]<1e-13
        for row in rowset["rows"]:
            assert abs(row["spatial_latch_slope"]-row["reverse_source_energy"])<1e-13
            assert row["direct_finite_difference_max_matrix_error"]<1e-8
    equal=[r["j_per_total_retained_energy"] for r in data[0]["rows"]]
    distinct=[r["j_per_total_retained_energy"] for r in data[1]["rows"]]
    assert np.ptp(equal)<1e-10 and np.ptp(distinct)>1e-4
    return dict(beta=1.,hopping=0.,chemical_potentials=[0.,0.],systems=data)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    out=json.dumps(run(),indent=2,allow_nan=False)
    if args.write:
        Path(__file__).with_name("species.json").write_text(out+"\n",encoding="utf-8")
    print(out)

