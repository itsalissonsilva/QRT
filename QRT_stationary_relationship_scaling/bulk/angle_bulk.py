"""Weak-coupling coefficient of angle-readout mutual information in the BCC rotor sea."""
import argparse
import json
from pathlib import Path
import sys

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.fft import ifftn
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]/"QRT_common_state_sector"/"code"))
from controller import one_edge, PORTS, WILSON


def matrices():
    sx = np.array([[0, 1], [1, 0]])
    sy = np.array([[0, -1j], [1j, 0]])
    sz = np.diag([1, -1])
    gammas = [np.eye(4), *(np.kron(sx, p) for p in (sx,sy,sz)), np.kron(sz,np.eye(2))]
    return np.array(gammas)


def trace_kernel():
    # Real Fourier coefficients multiply i*alpha at noncoincident displacements.
    gammas = matrices() * np.array([1., 1j, 1j, 1j, 1.])[:,None,None]
    edge = one_edge(PORTS[0]).reshape(2,4,2,4).transpose(0,2,1,3)
    weights = np.zeros((3,3,5,5), dtype=complex)
    for i,j,k,l in np.ndindex(2,2,2,2):
        # H_ij G+_(j,k+R) H_kl G-_(l+R,i). Positive displacement for G+† is R+k-j.
        for a,b in np.ndindex(5,5):
            weights[1+k-j,1+l-i,a,b] += np.trace(
                edge[i,j] @ gammas[a].conj().T @ edge[k,l] @ gammas[b]
            ) * (1 if b==0 else -1)/4
    assert np.max(abs(weights.imag)) < 1e-14
    return weights.real


def fourier_symbols(size, mass):
    # BCC primitive vectors (1,1,1),(0,2,0),(0,0,2); a Cartesian cube of side size.
    ny = size//2
    q1 = 2*np.pi*(np.arange(size)+.5)/size
    q2 = 2*np.pi*(np.arange(ny)+.5)/ny
    y = .5*q2[None,:,None]
    z = .5*q2[None,None,:]
    x = q1[:,None,None]-y-z
    cx,sx = np.cos(x),np.sin(x)
    cy,sy = np.cos(y),np.sin(y)
    cz,sz = np.cos(z),np.sin(z)
    coeff = [-sx*cy*cz, -cx*sy*cz, -cx*cy*sz, mass+WILSON*(1-cx*cy*cz)]
    energy = np.sqrt(sum(d*d for d in coeff))
    twist = np.exp(1j*np.pi*(np.arange(size)[:,None,None]/size
                              +np.arange(ny)[None,:,None]/ny+np.arange(ny)[None,None,:]/ny))
    return energy, [d/energy for d in coeff], twist


def propagators(energy, coeff, twist, time, stop):
    exp = np.exp(-time*energy)
    parts = []
    for a in range(5):
        fk = exp if a==0 else exp*coeff[a-1]
        block = ifftn(fk)[:stop]*twist[:stop]
        parts.append(np.ascontiguousarray(block.imag if a in (1,2,3) else block.real))
    return parts


def wick(green, weights, stop):
    # R_x=1,...,stop. Products are symmetric under exchange of shifted scalar factors.
    total = np.zeros((stop,*green[0].shape[1:]))
    for i,a in np.ndindex(3,5):
        left = green[a][i:i+stop]
        for j,b in np.ndindex(3,5):
            if (i,a)>(j,b):
                continue
            w = weights[i,j,a,b]
            if (i,a)!=(j,b):
                w += weights[j,i,b,a]
            if w:
                total += w * left * green[b][j:j+stop]
    return total


def weights_in_time(order, delta):
    # Split near zero to keep high-energy local and large-distance contributions resolved.
    x,w=leggauss(order)
    for lo,hi in [(0., 1.),(1., 4.),(4., 12.),(12.,40.)]:
        for s,wt in zip((lo+hi)/2+x*((hi-lo)/2),w*((hi-lo)/2)):
            yield s/delta, wt*np.exp(-s)*(s+1)/(2*delta**2)


def slab_coefficients(kernel, widths, gaps=None):
    # One [111] edge per station. Each retained bond has both endpoints inside its slab.
    sums = np.sum(kernel**2,axis=(1,2))/4
    if gaps is None:
        gaps = widths
    rows = []
    for width, gap in zip(widths,gaps):
        b = np.arange(width-1)
        distances = width+gap+b[:,None]-b[None,:]
        angle = float(sums[distances-1].sum())
        rows.append(dict(width=width, gap=gap, half_angle_mi_per_area_g4=angle,
                         u2_scaled=gap**2*angle, u12_scaled=gap**12*angle))
    return rows


def calculate(size, mass, delta, order, widths, test_gaps=()):
    max_width = max(widths)
    stop = max(3*max_width-2, 2*max_width+max(test_gaps,default=0)-2)
    if stop >= size-1:
        raise ValueError("Slabs wrap around the torus.")
    energy, coeff, twist = fourier_symbols(size, mass)
    weights = trace_kernel()
    integrated = np.zeros((stop,size//2,size//2))
    for t,w in weights_in_time(order,delta):
        green = propagators(energy,coeff,twist,t,stop+2)
        integrated += w*wick(green,weights,stop)
    index = [i for i in (2,3,4,6,8,12,16,20,24,32,40) if i<=stop and i<size//2]
    witness = [dict(bond_steps=i,material_distance=float(np.sqrt(3)*i),
                    cov_g2=float(integrated[i-1,0,0])) for i in index]
    return dict(side=size, native_sites=size**3//4, mass=mass, rotor_gap=delta,
                time_order_per_panel=order, minimum_matter_energy=float(energy.min()),
                slabs=slab_coefficients(integrated,widths), witnesses=witness,
                fixed_width_gap_control=slab_coefficients(
                    integrated,[max_width]*len(test_gaps),test_gaps))


def direct_spectral_check():
    # Independent double sum over occupied-to-empty matrix elements on a 4^3 cube.
    size = 4
    nsite = size**3//4
    delta = .5
    n=2
    energy,coeff,twist = fourier_symbols(size,0.)
    p24 = np.einsum("aijk,abc->ijkbc",np.array(coeff),matrices()[1:])
    proj = .5*(np.eye(4)+p24)
    energies = energy.ravel()
    pars = (2*np.pi*(np.arange(size)+.5)/size)[:,None,None]+np.zeros_like(energy)
    shift = np.exp(1j*pars.ravel())
    eigen = [np.linalg.eigh(p) for p in proj.reshape(-1,4,4)]
    eplus = np.stack([w[:,2:] for _,w in eigen])
    eminus = np.stack([w[:,:2] for _,w in eigen])
    plus = np.concatenate((eplus,eplus*shift[:,None,None]),axis=1)
    minus = np.concatenate((eminus,eminus*shift[:,None,None]),axis=1)
    matrix = np.einsum("kxa,xy,lyb->klab",minus.conj(),one_edge(PORTS[0]),plus)
    amp2 = np.sum(abs(matrix)**2,axis=(-1,-2))
    phase = (shift[:,None]*shift.conj()[None,:])**n
    den = delta+energies[:,None]+energies[None,:]
    coeff_spec = np.sum(amp2*phase*(den**-2+1/(delta*den))).real/(2*nsite**2)
    weights = trace_kernel()
    numerical = 0.
    for t,w in weights_in_time(14,delta):
        green = propagators(energy,coeff,twist,t,4)
        numerical += w*wick(green,weights,2)[n-1,0,0]
    assert abs(numerical-coeff_spec)<1e-13,(numerical,coeff_spec)
    return dict(side=size, separation_steps=n, spectral_sum=coeff_spec, fft_quadrature=numerical)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", type=int, default=64)
    parser.add_argument("--mass", type=float, default=0.)
    parser.add_argument("--delta", type=float, default=.125)
    parser.add_argument("--order", type=int, default=6)
    parser.add_argument("--widths", type=int, nargs="+", default=[3,4,6,8])
    parser.add_argument("--extra-gaps", type=int, nargs="*", default=[])
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    with threadpool_limits(1):
        check = direct_spectral_check()
        result = calculate(args.side,args.mass,args.delta,args.order,args.widths,args.extra_gaps)
    result["independent_spectral_check"]=check
    (HERE/args.out).write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print([(r["width"],r["half_angle_mi_per_area_g4"]) for r in result["slabs"]])
    print([(r["bond_steps"],r["cov_g2"]) for r in result["witnesses"]])


if __name__ == "__main__":
    main()
