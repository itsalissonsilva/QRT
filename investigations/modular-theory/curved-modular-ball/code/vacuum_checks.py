"""Independent direct-space check and fixed-mask interband modular susceptibility."""
from itertools import product
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits

from vacuum import (covariance_derivative, half_box_layers, modular, restrict,
                    restricted_hamiltonian)
from compare import probes


OUT = Path(__file__).resolve().parents[1]/"results"


def direct_check():
    # The complete connected component on the 6-by-6-by-6 coordinate torus.
    pts = np.asarray([p for p in product(half_box_layers(6), repeat=3)
                      if p[0]%2==p[1]%2==p[2]%2])
    C,H,info = restrict(pts,6,6,.3,return_info=True)
    vals,U = eigh(H)
    occupied = U[:,vals<0]
    projector = occupied@occupied.conj().T
    err = np.max(abs(projector-C))
    mask = (np.linalg.norm(pts,axis=1)<2.7) & (pts[:,0]<=1)
    subset, restricted = restrict(pts[mask],6,6,.3)
    ids = np.flatnonzero(np.repeat(mask,4))
    expected = projector[np.ix_(ids,ids)]
    kdiff = np.linalg.norm(modular(expected)-modular(subset))/np.linalg.norm(modular(expected))
    # Exponentiating the modular spectrum must return the reduced covariance.
    vals,U=eigh(modular(subset))
    inv = (U*(1/(1+np.exp(vals))))@U.conj().T
    result = dict(full_covariance_max_error=float(err),full_volume_info=info,
                  interior_stations=int(mask.sum()),regional_covariance_max_error=float(np.max(abs(subset-expected))),
                  regional_hamiltonian_error=float(np.max(abs(restricted-H[np.ix_(ids,ids)]))),
                  regional_modular_relative_frobenius_error=float(kdiff),
                  recovered_occupations_max_error=float(np.max(abs(inv-subset))))
    assert err<1e-12 and kdiff<1e-7
    return result


def logit_derivative(C, dC, clip):
    """Spectral Fréchet derivative for f(t)=log[(1-t)/t] with clipped endpoints."""
    occ,U=eigh(C,driver="evd",check_finite=False)
    nu=np.clip(occ,clip,1-clip)
    logs=np.log1p(-nu)-np.log(nu)
    lo,hi=occ[:,None],occ[None,:]
    dlo=lo-hi
    near=np.abs(dlo)<1e-6*np.minimum(np.minimum(nu,1-nu)[:,None],np.minimum(nu,1-nu)[None,:])
    with np.errstate(divide='ignore',invalid='ignore'):
        divided=(logs[:,None]-logs[None,:])/dlo
    mid=(lo+hi)/2
    slope=np.zeros_like(mid)
    interior=(mid>clip)&(mid<1-clip)
    slope[interior]=-1/(mid[interior]*(1-mid[interior]))
    # Near an actual regulator crossing the quotient of the clipped values
    # must be kept. Ordinary degeneracies use the common analytic derivative.
    crosses=((lo<clip)!=(hi<clip))|((lo>1-clip)!=(hi>1-clip))
    divided=np.where(near & ~crosses,slope,divided)
    dK=U@(divided*(U.conj().T@dC@U))@U.conj().T
    return (dK+dK.conj().T)/2,occ


def linear_response():
    P,T,R=32,32,4.
    pts=np.array([p for p in product(range(-6,7),repeat=3)
                  if p[0]%2==p[1]%2==p[2]%2 and np.dot(p,p)<(1.3*R)**2])
    C,dC=covariance_derivative(pts,P,T,0.)
    B=probes(pts,R,.93)
    clip=1e-12
    dK,occ=logit_derivative(C,dC,clip)
    dK_obs=B.conj().T@dK@B
    dC_obs=B.conj().T@dC@B
    hm=restricted_hamiltonian(pts,P,T,0.)
    dh=restricted_hamiltonian(pts,P,T,1.)-hm
    data=dict(P=P,T=T,R=R,sites=len(pts),clip=clip,min_occupation=float(occ.min()),
              max_occupation=float(occ.max()),num_clipped=int(np.sum((occ<clip)|(occ>1-clip))),
              dC_norm=float(np.linalg.norm(dC)),dK_norm=float(np.linalg.norm(dK)),
              compressed_dK_norm=float(np.linalg.norm(dK_obs)),compression_width=.93)
    separations=np.max(abs(pts[:,None,:]-pts[None,:,:]),axis=2)
    outside = separations>1
    squared=np.sum(abs(dK.reshape(len(pts),4,len(pts),4))**2,axis=(1,3))
    data['derivative_beyond_onsite_nearest_weight_fraction']=float(squared[outside].sum()/squared.sum())
    rows=[]
    for step in (.03,.01):
        Cplus,_=restrict(pts,P,T,step); Cminus,_=restrict(pts,P,T,-step)
        numerical_C=(Cplus-Cminus)/(2*step)
        numerical_K=(modular(Cplus,clip)-modular(Cminus,clip))/(2*step)
        rows.append(dict(step=step,dC_relative_error=float(np.linalg.norm(numerical_C-dC)/np.linalg.norm(dC)),
                         dK_relative_error=float(np.linalg.norm(numerical_K-dK)/np.linalg.norm(dK)),
                         compressed_dK_relative_error=float(np.linalg.norm(B.conj().T@numerical_K@B-dK_obs)/
                                                            np.linalg.norm(dK_obs))))
    assert rows[-1]['dC_relative_error']<.001 and rows[-1]['compressed_dK_relative_error']<.02
    from geometry import geometry_field
    geos=[]
    arrays={}
    for step in (.01,.005):
        vals=[]
        for s in (1,-1):
            field=geometry_field(P,R,s*step)
            _,w=field.evaluate(pts)
            w=np.repeat(w,4)
            Kg=np.pi*(w[:,None]+w[None,:])*(hm+s*step*dh)
            proj=B.conj().T@Kg@B
            vals.append((proj,proj/field.boundary_slope_mean))
        trace,unit=(np.array(vals[0])-np.array(vals[1]))/(2*step)
        geos.append(dict(step=step,trace_norm=float(np.linalg.norm(trace)),unit_slope_norm=float(np.linalg.norm(unit)),
                    trace_error_relative_to_observed=float(np.linalg.norm(dK_obs-trace)/np.linalg.norm(dK_obs)),
                    slope_error_relative_to_observed=float(np.linalg.norm(dK_obs-unit)/np.linalg.norm(dK_obs)),
                    trace_cosine=float(np.vdot(trace,dK_obs).real/np.linalg.norm(trace)/np.linalg.norm(dK_obs)),
                    unit_slope_cosine=float(np.vdot(unit,dK_obs).real/np.linalg.norm(unit)/np.linalg.norm(dK_obs))))
        arrays=dict(trace_geometric_dK_compressed=trace,unit_slope_geometric_dK_compressed=unit)
    data.update(centered_difference_checks=rows,geometric_trace_comparisons=geos)
    np.savez_compressed(OUT/'vacuum_linear_response_P32.npz',points=pts,dC=dC,dK=dK,occupations=occ,
                        probe_basis=B,compressed_dK=dK_obs,compressed_dC=dC_obs,**arrays)
    return data


def main():
    OUT.mkdir(exist_ok=True,parents=True)
    with threadpool_limits(limits=1):
        result=dict(direct=direct_check(),fixed_mask_derivative=linear_response())
    (OUT/'vacuum_checks.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n',encoding='utf8')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
