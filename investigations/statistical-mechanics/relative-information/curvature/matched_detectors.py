"""Compare two collar apertures in one scalar vacuum, with identical central geometry."""
import json

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.special import roots_legendre
from threadpoolctl import threadpool_limits

from response import HERE, entropy, test_profiles


def stencil_masks(cuts):
    masks = {tuple(cuts)}
    for i in range(len(cuts)):
        for s in (-2,-1,1,2):
            copy = cuts.copy()
            copy[i] += s
            masks.add(tuple(copy))
    return sorted(masks)


def calculate(center, gap, size, lmax):
    radius = center+.5
    grid = np.arange(1., size+1)
    boundaries = [center + np.array([-1,1])*gap//2, center + np.array([-3,-1,1,3])*gap//2]
    masks = [mask for cuts in boundaries for mask in stencil_masks(cuts)]
    largest = max(v[-1] for v in masks)
    partial = np.zeros((lmax+1,len(masks)))
    ranges = {}
    for mask in masks:
        if len(mask)==2:
            a,b = mask
            ranges[mask] = (tuple(range(a)),tuple(range(b)),tuple(range(a,b)))
        else:
            a,b,c,d = mask
            left,right = tuple(range(a,b)),tuple(range(c,d))
            ranges[mask] = (left,right,left+right)
    observed = {v for masks_ranges in ranges.values() for v in masks_ranges}
    for ell in range(lmax+1):
        if ell:
            vals,v = eigh_tridiagonal(2+ell*(ell+1)/grid**2,-np.ones(size-1),lapack_driver="stemr")
            v = v[:largest]
            omega = np.sqrt(vals)
            x,p = (v*(.5/omega))@v.T, (v*(.5*omega))@v.T
        else:
            nodes,w = roots_legendre(4*largest+40)
            k = (nodes+1)*np.pi/2
            v = np.sin(grid[:largest,None]*k)
            omega = 2*np.sin(k/2)
            x,p = (v*(w/(2*omega)))@v.T, (v*(w*omega/2))@v.T
        entropies = {}
        for region in observed:
            idx = np.ix_(region,region)
            entropies[region] = entropy(x[idx],p[idx])
        for i,mask in enumerate(masks):
            left,right,whole = ranges[mask]
            partial[ell,i] = (2*ell+1)*(entropies[left]+entropies[right]-entropies[whole])/2
    totals = dict(zip(masks,partial.sum(0)))
    readings = {}
    for name,cuts in zip(("inner_exterior","finite_shells"),boundaries):
        g = []
        for i in range(len(cuts)):
            raw = []
            for s in (-2,-1,1,2):
                mask = cuts.copy()
                mask[i] += s
                raw.append(totals[tuple(mask)])
            g.append(np.dot([1,-8,8,-1],raw)/12)
        slopes = {}
        for profile,(f,_,_) in test_profiles().items():
            v = [radius*quad(f,1,(boundary+.5)/radius)[0] for boundary in cuts]
            slopes[profile] = dict(velocities=v, entropy_slope_nats=float(np.dot(v,g)))
        readings[name] = dict(flat_interface_slopes=g,material_boundaries=(cuts+.5).tolist(),
                              flat_information=totals[tuple(cuts)],
                              dilation_residual=np.dot(cuts+.5,g), profiles=slopes)
    return dict(radius=radius,gap=gap,box=size,lmax=lmax,
                last_six_mode_maximum=np.max(abs(partial[-6:].sum(0))),
                detectors=readings, mask_measurements=[dict(cuts=list(map(int,v)),half_mi=e)
                                                       for v,e in totals.items()])


def main():
    rows = []
    with threadpool_limits(limits=1):
        for center,gap,n,l in ((48,12,384,90),(64,16,512,110),(64,16,768,135)):
            row = calculate(center,gap,n,l)
            rows.append(row)
            print(center,gap,n,l, [(k,r["profiles"]["zero_area_zero_boundary_scalar"]["entropy_slope_nats"])
                                    for k,r in row["detectors"].items()], flush=True)
    (HERE/"matched_detectors.json").write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n")


if __name__ == "__main__":
    main()
