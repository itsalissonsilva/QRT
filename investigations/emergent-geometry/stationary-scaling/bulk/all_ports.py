"""Leading planar half-MI when all four native unoriented rotor angles are read."""
import argparse
import json

import numpy as np
from threadpoolctl import threadpool_limits

from angle_bulk import (HERE, matrices, one_edge, PORTS, fourier_symbols, propagators,
                        weights_in_time, slab_coefficients)


def contractions(f):
    mats = matrices()*np.array([1.,1j,1j,1j,1.])[:,None,None]
    left = one_edge(PORTS[0]).reshape(2,4,2,4).transpose(0,2,1,3)
    right = one_edge(f).reshape(2,4,2,4).transpose(0,2,1,3)
    ay, az = (f[1]-1)//2, (f[2]-1)//2
    terms = {}
    for i,j,k,l in np.ndindex(2,2,2,2):
        for a,b in np.ndindex(5,5):
            # Multiplication of two scalar Fourier components is commutative.
            pair = tuple(sorted(((k-j,k*ay,k*az,a),(l-i,l*ay,l*az,b))))
            val = np.trace(left[i,j] @ mats[a].conj().T @ right[k,l] @ mats[b])
            terms[pair] = terms.get(pair,0.)+val*(1 if b==0 else -1)/4
    assert max(abs(v.imag) for v in terms.values())<1e-13
    return {pair:v.real for pair,v in terms.items() if abs(v.real)>1e-14}


def product_rule(green, stop, terms):
    # The physical Fourier correlations are antiperiodic before forming products.
    n = green[0].shape[1]-1
    def piece(key):
        x,y,z,a=key
        return green[a][x+1:x+1+stop,y+1:y+1+n,z+1:z+1+n]
    out = np.zeros((stop,n,n))
    for (left,right),weight in terms.items():
        out += weight*piece(left)*piece(right)
    return out


def all_orientations(side, mass, delta, order, widths):
    stop=max(3*max(widths)-2, side//2)
    assert stop < side-1
    energy, coeff, twist = fourier_symbols(side,mass)
    normals = [[1,1,1],[1,-1,1],[1,-1,-1]]
    terms = [contractions(f) for f in normals]
    # The three cases have relative transverse signs (++),(-+),(--).
    integrated = np.zeros((3,stop,side//2,side//2))
    first_moment_h = -float(energy.mean())/2 if mass==0 else None
    for t,w in weights_in_time(order,delta):
        green = propagators(energy,coeff,twist,t,stop+2)
        for i, g in enumerate(green):
            py = np.concatenate((-g[:,-1:,:],g),axis=1)
            green[i] = np.concatenate((-py[:,:,-1:],py),axis=2)
        for i,rule in enumerate(terms):
            integrated[i] += w*product_rule(green,stop,rule)
    partial = [slab_coefficients(k,widths) for k in integrated]
    # Number of edge origins per material x-layer per unit transverse area is 1/4.
    # Sum the four choices for the first direction and 1,2,1 orientations for the second.
    distances = sum(m*np.sum(kernel**2,axis=(1,2))
                    for m,kernel in zip((1,2,1),integrated))
    broad=[]
    for gap in widths:
        width = side//2-gap
        origins = np.arange(width-1)
        separations = width+gap+origins[:,None]-origins[None,:]
        # Exchanging e and f and translating gives identical all-orientation sums at d and N-d.
        d = np.minimum(separations,side-separations)
        val = .5*distances[d-1].sum()  # two equal interfaces in this periodic mask
        broad.append(dict(gap=gap,width=width,half_angle_mi_per_area_per_interface_g4=val,
                          u2_scaled=val*gap**2))
    rows=[]
    for idx,wide in enumerate(widths):
        components = [p[idx]["half_angle_mi_per_area_g4"] for p in partial]
        all_edges = 4*(components[0]+2*components[1]+components[2])
        rows.append(dict(width=wide,gap=wide,orientation_pair_values=components,
                         all_angle_half_mi_per_area_g4=all_edges,
                         u2_scaled=wide**2*all_edges,u12_scaled=wide**12*all_edges))
    return dict(side=side, physical_sites=side**3//4, mass=mass,rotor_gap=delta,
                time_order_per_panel=order, matter_mean_edge_at_zero_coupling=first_moment_h,
                rms_gain_coefficient=(.25-first_moment_h/delta if mass==0 else None),
                observed_ports=normals,slabs=rows,periodic_two_collar_slabs=broad)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--side",type=int,required=True)
    p.add_argument("--widths",type=int,nargs="+",required=True)
    p.add_argument("--mass",type=float,default=0.)
    p.add_argument("--order",type=int,default=8)
    p.add_argument("--out",required=True)
    args=p.parse_args()
    with threadpool_limits(1):
        result=all_orientations(args.side,args.mass,.125,args.order,args.widths)
    (HERE/args.out).write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print([(r["width"],r["all_angle_half_mi_per_area_g4"]) for r in result["slabs"]])
