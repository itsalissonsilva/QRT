"""Static energy kernel of the dressed half-filled pi-flux cubic hopping operator."""
import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from threadpoolctl import threadpool_limits

from dirac import FluxCube, apply_static_source, region


def kernel(length, order):
    """Split the antiperiodic |h| FFT into its four nonzero parity classes.

    r=2z is supported by even powers; r=2z+e_i by a single h insertion.
    This is the same static susceptibility as the full projector calculation.
    """
    if length % 4:
        raise ValueError("Use a multiple of four and the nonzero antiperiodic gap.")
    m = length//2
    k = 2*np.pi*(np.arange(m)+.5)/length
    wave = np.meshgrid(k, k, k, sparse=True, indexing="ij")
    energy = 2*np.sqrt(sum(np.cos(x)**2 for x in wave))
    branches = np.zeros((4,m,m,m))
    phase = np.exp(1j*np.pi/length)
    nodes, ws = leggauss(order)
    def hop(u, axis):
        return phase*np.roll(u,-1,axis=axis)+phase.conjugate()*u
    for node, quadrature in zip(nodes,ws):
        y = (node+1)/2
        tau = y/(1-y)
        weight = .5*quadrature/(1-y)**2 / 4
        heat = np.exp(-tau*energy)
        inv = np.fft.ifftn(heat/energy)
        u = np.fft.ifftn(heat)
        a = np.fft.ifftn(heat*energy)
        b = np.fft.ifftn(heat*energy**2)
        branches[0] += weight*(abs(a)**2-(u.conj()*b).real)
        for i in range(3):
            branches[i+1] += weight*((hop(inv,i).conj()*hop(a,i)).real-abs(hop(u,i))**2)
    return branches


def unpack(branches):
    m = branches.shape[1]
    cube = np.zeros((2*m,)*3)
    cube[::2,::2,::2] = branches[0]
    cube[1::2,::2,::2] = branches[1]
    cube[::2,1::2,::2] = branches[2]
    cube[::2,::2,1::2] = branches[3]
    return cube


def bump(squared):
    value = np.zeros_like(squared)
    ids = squared < 1
    value[ids] = np.exp(-squared[ids]/(1-squared[ids]))
    return value


def continuum_prediction(center, radius, source, width):
    # Spherical source about its own center. Integrate exact infinite-space
    # stress response with the smooth continuous shape, independent of the FFT.
    nodes, ws = leggauss(64)
    r, wr = width*(1+nodes)/2, width*ws/2
    d = np.linalg.norm(center-source)
    if d-width <= radius:
        raise ValueError("Ball and source supports touch.")
    separation = np.sqrt(d**2+r[:,None]**2-2*d*r[:,None]*nodes)
    integral = 2*np.pi*np.sum(wr[:,None]*r[:,None]**2*bump((r/width)**2)[:,None]
                              *ws/(separation*(separation**2-radius**2)**3))
    return -(np.pi**3 * (4/np.pi**4) /15)*radius**4*integral


def measure(values, length, scale, source_vector, width):
    # Convolution over all translations of the measured point response.
    # No arbitrary normalization to the number of sampled source sites.
    pos = np.arange(length,dtype=float)
    cells = np.meshgrid(pos,pos,pos,indexing="ij",sparse=True)
    origin = np.full(3,length/2)
    source = origin+scale*np.array(source_vector)
    ds = sum((x-s)**2 for x,s in zip(cells,source))/(width*scale)**2
    profile = bump(ds)
    density = np.fft.irfftn(np.fft.rfftn(values)*np.fft.rfftn(profile),
                            s=(length,)*3, axes=(0,1,2)).real
    rows = []
    for shift, fraction in [([0.,0.,0.],1.), ([.22,.32,-.14],.90), ([-.22,-.18,.16],1.12)]:
        center = origin + scale*np.array(shift)
        radius = scale*fraction
        r2 = sum((x-s)**2 for x,s in zip(cells,center))
        w = np.maximum(0,radius**2-r2)/(2*radius)
        measured = np.pi*np.sum(density*w)
        pred = continuum_prediction(center,radius,source,width*scale)
        rows.append(dict(center=(center-origin).tolist(),radius=radius,measured=float(measured),
                         continuum=pred,ratio=float(measured/pred),
                         minimum_separation=float(np.linalg.norm(center-source)-radius-scale*width)))
    return rows


def run(sizes):
    small = FluxCube(8)
    reg = region(small,[2,2,2],1.6)
    site = [2,2,1]
    reference = apply_static_source(small,[reg],site,40)["regions"][0]["measured_energy_with_lapse"]
    from_kernel = np.pi*np.sum(reg["lapse"]*np.roll(unpack(kernel(8,40)),site,axis=(0,1,2)))
    if not np.isclose(reference,from_kernel,rtol=5e-10,atol=1e-12):
        raise ValueError((reference,from_kernel))
    results = []
    for size, scale, order in sizes:
        value = unpack(kernel(size,order))
        results.append(dict(L=size,scale=scale,order=order,uniform_source=float(value.sum()),
                            bump_x=measure(value,size,scale,[2.35,.14,.08],.62),
                            bump_mixed=measure(value,size,scale,[1.55,1.86,-.32],.67)))
    return dict(small_audit=dict(full_projector=float(reference),compact_kernel=float(from_kernel)),
                stress_coefficient=4/np.pi**4,velocity=2,results=results)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--quick',action='store_true')
    args=parser.parse_args()
    sizes=[(48,4.,28),(72,6.,32),(96,8.,36),(120,10.,40),(144,12.,44),
           (96,6.,36),(72,6.,44)]
    with threadpool_limits(limits=1):
        data=run(sizes[:2] if args.quick else sizes)
    if args.write:
        Path(__file__).with_name('infrared.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    for row in data['results']:
        print(row['L'],row['scale'],[(s['measured'],s['ratio']) for s in row['bump_x']])
