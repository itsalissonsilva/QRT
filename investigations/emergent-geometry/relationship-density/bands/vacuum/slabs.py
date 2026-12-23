"""Mutual information of two equal slabs in the negative-energy BCC Wilson vacuum."""

import json
import os
from pathlib import Path

for variable in ["OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"]:
    os.environ[variable] = "1"

import numpy as np
from numpy.polynomial.legendre import leggauss


DIR = Path(__file__).resolve().parent
R = .5
S1 = np.array([[0, 1], [1, 0]])
S2 = np.array([[0, -1j], [1j, 0]])
S3 = np.diag([1., -1.])
IDENTITY = np.eye(2)


def quadrature(order, low, high):
    pts, weights = leggauss(order)
    return (high + low)/2 + (high-low)*pts/2, weights*(high-low)/2


def restriction(projectors, indices):
    n = len(projectors)
    dim = projectors.shape[-1]
    diff = indices[:, None]-indices[None, :]
    covariance = (np.fft.ifft(projectors, axis=0)[diff % n] *
                  np.exp(1j*np.pi*diff/n)[...,None,None])
    return covariance.transpose(0,2,1,3).reshape(dim*len(indices), -1)


def entropy(matrix):
    eigen = np.linalg.eigvalsh(matrix)
    assert eigen[0] > -2e-12 and eigen[-1] < 1 + 2e-12
    interior = eigen[(eigen > 0) & (eigen < 1)]
    return -np.sum(interior*np.log(interior)+(1-interior)*np.log1p(-interior))


def half_mi(qy, qz, width, gap, length, original=False):
    k = 2*np.pi*(np.arange(length)+.5)/length
    u = np.cos(qy)*np.cos(qz)
    x = np.sin(k)*u
    y = np.cos(k)*np.sin(qy)*np.cos(qz)
    z = np.cos(k)*np.cos(qy)*np.sin(qz)
    mass = R*(1-u*np.cos(k))
    energy = np.sqrt(x*x + y*y + z*z + mass*mass)
    if original:
        mats = [np.kron(S1, s) for s in (S1,S2,S3)] + [np.kron(S3, IDENTITY)]
        coeff = np.column_stack((-x, -y, -z, mass))
        degeneracy = 1
    else:
        perpendicular = np.hypot(np.sin(qy)*np.cos(qz), np.cos(qy)*np.sin(qz))
        mats = [S2, S1, S3]
        coeff = np.column_stack((x, perpendicular*np.cos(k), mass))
        degeneracy = 2
    projector = (np.eye(mats[0].shape[0]) - np.einsum('la,aij->lij',coeff/energy[:,None],mats))/2
    indices = np.r_[np.arange(width), np.arange(width)+width+gap]
    both = restriction(projector, indices)
    size = width*mats[0].shape[0]
    return degeneracy*(entropy(both[:size,:size]) - entropy(both)/2)


def density(width, length_ratio=48, orders=(5, 22, 12), gap=None):
    """Returns (I/2) times proper slab width squared divided by proper area."""
    if gap is None:
        gap = width
    length = length_ratio * width
    order_phi, order_low, order_tail = orders
    # Integrate over the entire square BCC surface Brillouin zone, split radially
    # to resolve the avoided infrared singularity and the short correlation lengths.
    angles, angle_weights = quadrature(order_phi, 0, np.pi/4)
    answer = 0.
    for phi, wphi in zip(angles, angle_weights):
        upper = width*np.pi/(2*np.cos(phi))
        split = min(7., upper)
        intervals = [(0., split, order_low)]
        if split < upper:
            intervals.append((split, upper, order_tail))
        for lo, hi, order in intervals:
            radii, weights = quadrature(order, lo, hi)
            for t, weight in zip(radii, weights):
                r = t/width
                answer += wphi*weight*t*half_mi(r*np.cos(phi),r*np.sin(phi),width,gap,length)
    return 8*float(answer)/(2*np.pi)**2


def main():
    errors = [abs(half_mi(y,z,6,6,192) - half_mi(y,z,6,6,192,True))
              for y,z in [(0.,0.), (.012,.09), (.17,.28), (.6,.3), (1.19,.75)]]
    assert max(errors) < 2e-12
    widths = [4,5,6,8,10,12,16,20,24,32,40,48]
    values = {}
    for n in widths:
        values[n] = density(n)
        print(f"n={n} proper density={values[n]:.10f}", flush=True)
    rows = []
    for ref_width in [5,10,20,40]:
        for j in [.8,1.,1.2]:
            width = round(j*ref_width)
            rows.append(dict(spacing=1/ref_width, gain=j, layers_per_slab=width,
                             layers_in_collar=width, proper_mi_density=values[width],
                             proper_over_flat=values[width]/values[ref_width]))
    controls = []
    for width in [4,12,48]:
        for ratio, orders in [(48, (8,34,20)), (96, (5,22,12))]:
            val = density(width, ratio, orders)
            controls.append(dict(width=width, longitudinal_period_over_slab_width=ratio,
                                 orders=list(orders), proper_density=val,
                                 fractional_change=val/values[width]-1))
    collars = []
    for gap in [10,20,40]:
        val = density(20, gap=gap)
        collars.append(dict(spacing=.05, gain=1., slab_width=1., proper_gap=gap/20,
                            proper_mi_density=val))
    out = dict(description="Half the mutual information per proper area, two slabs of proper width 1 and gap 1",
               longitudinal_boundary="antiperiodic", longitudinal_period_over_slab_width=48,
               integration_orders=[5,22,12], full_spinor_half_mi_check=max(errors),
               homogeneous_gains=rows, numerical_controls=controls, varying_collar=collars)
    (DIR/"results.json").write_text(json.dumps(out, indent=2)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
