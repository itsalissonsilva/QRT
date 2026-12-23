"""Stationary Wilson curvature tangent from a fixed band of reflected momenta."""

import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.special import spherical_jn
from threadpoolctl import threadpool_limits

from standing import ALPHA, BETA, GAMMA, SPIN_WEIGHT, bands


ROOT = Path(__file__).resolve().parent
RADIUS = 24.0
WIDTH_TIMES_RADIUS = 0.8
CENTER_TIMES_RADIUS = np.pi / 2
WINDOW_CUTOFF = 1e-14
CLIFFORD = np.array([np.eye(4), *ALPHA, BETA])


def window(q, radius):
    center = CENTER_TIMES_RADIUS / radius
    width = WIDTH_TIMES_RADIUS / radius
    return sum(np.exp(-2 * (np.sin((q - shift) / 2) / width)**2)
               for shift in (-center, center))


def projector_coefficients(x, y, z):
    cx, cy, cz = np.cos(x), np.cos(y), np.cos(z)
    d = np.stack((-np.sin(x)*cy*cz, -np.sin(y)*cz*cx,
                  -np.sin(z)*cx*cy, .5*(1-cx*cy*cz)))
    return .5 * np.vstack((np.ones(y.size), -d/np.linalg.norm(d, axis=0)))


def transverse_grid(n):
    ky = np.pi * ((np.arange(n) + .5)/n - .5)
    y, z = np.meshgrid(ky, ky, indexing="ij")
    return y.ravel(), z.ravel()


def measure(length, transverse, radius, edge=(1, 1, 1)):
    kx = 2*np.pi*((np.arange(length)+.5)/length-.5)
    y, z = transverse_grid(transverse)
    yz_phase = np.exp(1j*(edge[1]*y + edge[2]*z))
    norm = length * len(y)
    coefficients = np.zeros((2, 5), complex)
    fourier = {}
    commutator = 0.
    raw_reflection_err = 0.
    sample_x = np.array([0, 2, 9, 24, length//4])
    direct = np.zeros((len(sample_x), 8, 8), complex)
    for x in kx:
        expansion = projector_coefficients(x, y, z)
        edge_factor = yz_phase * np.exp(1j * edge[0]*x)
        coefficients[0] += expansion.sum(axis=1)
        coefficients[1] += expansion @ edge_factor.conj()
        m = int(round(np.angle(np.exp(2j*x)) * length / (2*np.pi)))
        q = 2*np.pi*m/length
        w = window(q, radius)
        if w < WINDOW_CUTOFF:
            continue
        k = np.column_stack((np.full_like(y, x), y, z))
        mirror = k.copy()
        mirror[:, 0] *= -1
        h, p = bands(k)
        hr, pr = bands(mirror)
        b = p @ pr
        residual = float(np.max(np.abs(h @ b - b @ hr)))
        raw_reflection_err = max(raw_reflection_err, residual)
        commutator = max(commutator, residual*w)
        # Real-space block <i|P R P|j> at an edge starting at x=0.
        mirror_edge_factor = yz_phase * np.exp(-1j*edge[0]*x)
        coeff = b.sum(axis=0)
        left = np.einsum("k,kij->ij", edge_factor, b)
        right = np.einsum("k,kij->ij", mirror_edge_factor.conj(), b)
        local = np.block([[coeff, right], [left, coeff*np.exp(2j*x*edge[0])]])
        local *= w / norm
        if m not in fourier:
            fourier[m] = np.zeros_like(local)
        fourier[m] += local * np.exp(-.5j*q*edge[0])
        direct += np.exp(2j*x*sample_x)[:,None,None]*local

    onsite, near = np.einsum("jc,cab->jab", coefficients/norm, CLIFFORD)
    pr = np.block([[onsite, near], [near.conj().T, onsite]])
    tr = np.trace(pr).real
    tr2 = np.trace(pr@pr).real
    ell = (1-SPIN_WEIGHT)/8

    def gain(polarization):
        mean = ell*polarization*tr
        var = ell**2*(tr-polarization**2*tr2) + SPIN_WEIGHT**2/2
        return np.sqrt((1+GAMMA*mean)**2 + GAMMA**2*var)

    pol = brentq(lambda t:gain(t)-1, -1, 1)
    norm_gain = gain(pol)
    zperp = np.sqrt(1-pol**2)

    def tangent(block):
        # Complex-linear extension of the real tangent on Hermitian blocks.
        dm = 2*zperp*np.trace(block)
        dsq = 2*pol*tr*dm-4*pol*zperp*np.trace(pr@block)
        return (2*GAMMA*ell*dm+GAMMA**2*ell**2*dsq)/(2*norm_gain)

    positive = sorted(m for m in fourier if m>0)
    momenta = 2*np.pi*np.array(positive)/length
    complex_amp = np.array([2*tangent(fourier[m]) for m in positive])
    amplitudes = complex_amp.real
    readouts = np.array([tangent(block) for block in direct])
    reconstructed = np.cos(np.outer(sample_x+edge[0]/2, momenta)) @ amplitudes
    err = max(float(np.max(np.abs(readouts-reconstructed))),
              float(np.max(np.abs(complex_amp.imag))))
    assert err < 2e-13 and raw_reflection_err < 2e-12
    qr = momenta*radius
    volume_mean = float(amplitudes @ (3*spherical_jn(1,qr)/qr))
    surface_mean = float(amplitudes @ spherical_jn(0,qr))
    uniform = tangent(pr).real
    return dict(longitudinal_period=length, transverse_modes_per_axis=transverse,
                radius=radius, flat_flavor_polarization=pol, flat_rms=norm_gain,
                uniform_gain_slope=uniform, uniform_gain_offset=-volume_mean,
                compensating_uniform_generator=-volume_mean/uniform,
                center_uncompensated_gain_slope=amplitudes.sum(),
                center_compensated_gain_slope=amplitudes.sum()-volume_mean,
                surface_compensated_gain_slope=surface_mean-volume_mean,
                fractional_area_slope=-2*(surface_mean-volume_mean),
                central_scalar_curvature_slope=-4*(amplitudes @ momenta**2),
                scaled_central_curvature_slope=-4*(amplitudes @ qr**2),
                largest_weighted_commutator=commutator,
                largest_unweighted_reflection_residual=raw_reflection_err,
                cosine_reconstruction_max_error=err, number_positive_momenta=len(positive),
                momenta=momenta.tolist(), amplitudes=amplitudes.tolist())


def fixed_mask():
    """Independent exponentiation of the band plus uniform compensation."""
    length, n, radius = 12, 6, 2.
    row = measure(length, n, radius)
    uniform = row["compensating_uniform_generator"]
    xs = 2*np.pi*((np.arange(length)+.5)/length-.5)
    y,z = transverse_grid(n)
    ks = np.column_stack((np.repeat(xs,len(y)),np.tile(y,length),np.tile(z,length)))
    reflected = np.arange(len(ks)).reshape(length,n,n)[::-1].ravel()
    _, p = bands(ks)
    overlap = p@p[reflected]
    weights = window(2*ks[:,0], radius)
    b = overlap*weights[:,None,None]
    v = np.sqrt(np.maximum(0,np.einsum("kij,kij->k",b.conj(),b).real/2))
    np.testing.assert_allclose(b @ b.conj().transpose(0,2,1),v[:,None,None]**2*p,
                               atol=3e-14,rtol=0)
    coords = np.array([r for r in np.ndindex(7,7,7)
                       if np.linalg.norm(np.array(r)-3)<2.5 and r[0]%2==r[1]%2==r[2]%2])-3
    f = np.exp(1j*(coords@ks.T))/np.sqrt(len(ks))

    def local(right, kernel):
        return np.einsum("rk,sk,kij->risj",f,right.conj(),kernel,
                         optimize=True).reshape(4*len(f),-1)

    base = local(f,p)
    states = []
    entropies = []
    for theta in (-.04,.04):
        cos0 = local(f,p*np.cos(2*theta*v)[:,None,None])
        sin0 = local(f[:,reflected], b*(2*theta*np.sinc(2*theta*v/np.pi))[:,None,None])
        c0,s0 = np.cos(2*theta*uniform), np.sin(2*theta*uniform)
        cos, sine = c0*cos0-s0*sin0, s0*cos0+c0*sin0
        corr = np.block([[.5*(base+cos),.5*sine],[.5*sine,.5*(base-cos)]])
        states.append(corr)
        eig = np.clip(np.linalg.eigvalsh(corr),0,1)
        eig = eig[(eig>1e-14) & (eig<1-1e-14)]
        entropies.append(float(-np.sum(eig*np.log(eig)+(1-eig)*np.log1p(-eig))))
    flip = np.repeat([1,-1],len(base))
    err = np.max(np.abs(states[0]-flip[:,None]*states[1]*flip))
    assert err<2e-13 and abs(entropies[0]-entropies[1])<2e-11
    return dict(longitudinal_period=length,transverse_modes_per_axis=n,radius=radius,
                fixed_sites=len(coords),angles=[-.04,.04],fixed_entropy_nats=entropies,
                covariances_after_local_reflection_max_difference=err)


def main():
    with threadpool_limits(limits=1):
        rows=[]
        for n in (24,48):
            for length in (192,384,768,1536):
                row=measure(length,n,RADIUS)
                rows.append(row)
                print(length,n,row["fractional_area_slope"],row["central_scalar_curvature_slope"],
                      flush=True)
        rows.append(measure(1536,96,RADIUS))
        check=fixed_mask()
        diag = [measure(192,24,RADIUS,(1,sy,sz))["fractional_area_slope"]
                for sy,sz in ((1,1),(-1,1),(1,-1),(-1,-1))]
        np.testing.assert_allclose(diag,diag[0],atol=2e-13,rtol=0)
    finest=rows[-1]
    data=dict(radius=RADIUS, momenta=finest["momenta"], amplitudes=finest["amplitudes"],
              uniform_gain_offset=finest["uniform_gain_offset"],
              center_times_radius=CENTER_TIMES_RADIUS,width_times_radius=WIDTH_TIMES_RADIUS,
              discarded_window_below=WINDOW_CUTOFF, finest_longitudinal_period=1536,
              finest_transverse_modes_per_axis=96,
              measurements=[{k:v for k,v in row.items() if k not in ("momenta","amplitudes")}
                            for row in rows],four_orientation_area_slopes=diag,
              fixed_mask_verification=check)
    (ROOT/"waveband.json").write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",
                                     encoding="utf-8")


if __name__=="__main__":
    main()
