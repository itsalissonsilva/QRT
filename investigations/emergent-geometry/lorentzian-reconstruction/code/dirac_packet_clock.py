"""Localized tetrahedral Wilson matter: propagate occupied Fourier modes and detect a moving Ramsey fringe."""
from pathlib import Path
import json

import numpy as np
from scipy.fft import ifftn
from threadpoolctl import threadpool_limits

from dirac_clock import (ALPHA, BETA, E, RW, MASS, PORT_PHASES, gaussian_price_gram,
                         velocity, speed, matrix)


ROOT = Path(__file__).resolve().parents[1]
CARRIER = (2*np.pi/256)*np.array([8., -12., 6.])
SEED = np.array([1., 1j, 0.4, 0.1j])


def prepare(box, width, a, splitting, reverse):
    spacing_p = 2*np.pi/box
    carrier = -CARRIER if reverse else CARRIER
    np.testing.assert_allclose(carrier/spacing_p, np.rint(carrier/spacing_p))
    cutoff = int(np.ceil(7.5*width/spacing_p))
    ids = np.arange(-cutoff, cutoff+1)
    offsets = spacing_p*np.stack(np.meshgrid(ids, ids, ids, indexing="ij"), axis=-1)
    p = offsets+carrier
    q = a*(p@PORT_PHASES.T)
    coefficients = -(np.sin(q)@E)/a
    wilson = 2*RW*np.sum(np.sin(q/2)**2,axis=-1)/a
    amp = np.exp(-np.sum(offsets**2,axis=-1)/(4*width**2))
    amp /= np.linalg.norm(amp.ravel())
    branches = []
    for m in (MASS-splitting/2, MASS+splitting/2):
        mass = m+wilson
        energy = np.sqrt(np.sum(coefficients**2,axis=-1)+mass**2)
        project = SEED+(coefficients@(ALPHA@SEED)+mass[...,None]*(BETA@SEED))/energy[...,None]
        spinor = project/np.linalg.norm(project,axis=-1)[...,None]
        # Check the spinor and its dispersion independently against full four-component matrices.
        for i in ((cutoff,cutoff,cutoff),(cutoff+1,cutoff-1,cutoff+2)):
            np.testing.assert_allclose(matrix(p[i],a,m)@spinor[i],energy[i]*spinor[i],atol=2e-14)
        branches.append((amp[...,None]*spinor,energy))
    return ids, branches


def position_readout(ids, branches, sites, box, time, gram, width, aperture_scale):
    # Only the smooth envelope is Fourier transformed. The common carrier phase cancels
    # identically in every local density and flavour interference observable.
    assert 2*(ids[-1]-ids[0]) < sites
    fft_indices = np.ix_(ids%sites,ids%sites,ids%sites)
    shape = (sites,)*3
    densities = np.zeros((2,*shape))
    coherence = np.zeros(shape,dtype=complex)
    modes = [amplitudes*np.exp(-1j*time*energy)[...,None] for amplitudes,energy in branches]
    for component in range(4):
        waves = []
        for j in range(2):
            grid = np.zeros(shape,dtype=complex)
            grid[fft_indices] = modes[j][...,component]
            field = ifftn(grid,norm="ortho",overwrite_x=True)
            waves.append(field)
            densities[j] += np.abs(field)**2
        coherence += waves[0].conj()*waves[1]
    np.testing.assert_allclose(densities.sum(axis=(1,2,3)),[1.,1.],atol=2e-12)
    density = densities.mean(axis=0)
    x = np.fft.fftfreq(sites)*box
    centers = np.array([np.sum(x*density.sum(axis=axes)) for axes in ((1,2),(0,2),(0,1))])
    circular = np.array([np.angle(np.exp(2j*np.pi*x/box)@density.sum(axis=axes))*box/(2*np.pi)
                         for axes in ((1,2),(0,2),(0,1))])
    coords = np.meshgrid(x-centers[0],x-centers[1],x-centers[2],indexing="ij",sparse=True)
    r2 = sum(gram[i,j]*coords[i]*coords[j] for i in range(3) for j in range(3))
    radius = np.sqrt(np.maximum(r2,0))*2*width/aperture_scale
    # Compact detector equals one through three initial position widths and smoothly
    # turns off over one more width to control coarse sampling at its edge.
    taper = np.clip(radius-3,0.,1.)
    weights = 0.5*(1+np.cos(np.pi*taper))
    z = np.sum(weights*coherence)
    retained = float(np.sum(weights*density))
    edge = np.abs(x)>0.46*box
    boundary = max(float(density.sum(axis=axes)[edge].sum()) for axes in ((1,2),(0,2),(0,1)))
    # A second positive, local-sensitivity detector is band-limited. With the stated
    # non-alias condition, every lattice site's contribution is integrated exactly.
    degree = max(1,int(round((width*box/(np.pi*aperture_scale))**2/2)))
    assert 2*ids[-1]+degree < sites
    axis_gates = [np.cos(np.pi*(x-center)/box)**(2*degree) for center in circular]
    trig = np.einsum("i,j,k->ijk",*axis_gates)
    trig_z = np.sum(trig*coherence)
    return dict(centers=centers, z=z, full=complex(coherence.sum()), visibility=float(abs(z)/retained),
                retained=retained, boundary=boundary, circular=circular, trig_z=trig_z,
                trig_degree=degree,trig_retained=float(np.sum(trig*density)))


def run(a, box, sites, width, split, gram, c, reverse=False, aperture=1., time=16.):
    assert abs(box/(sites*a)-round(box/(sites*a)))<1e-9
    ids, branches = prepare(box,width,a,split,reverse)
    initial = position_readout(ids,branches,sites,box,0.,gram,width,aperture)
    final = position_readout(ids,branches,sites,box,time,gram,width,aperture)
    v = (final["centers"]-initial["centers"])/time
    rest = (np.linalg.eigvalsh(matrix(np.zeros(3),a,MASS+split/2))[-1]-
            np.linalg.eigvalsh(matrix(np.zeros(3),a,MASS-split/2))[-1])
    assert split*time < np.pi and max(initial["boundary"],final["boundary"])<1e-7
    ratios = {key:float(-np.angle(final[key]*initial[key].conjugate())/(time*rest))
              for key in ("z","full","trig_z")}
    ratio = ratios["z"]
    beta = speed(v,gram)/c
    prediction = np.sqrt(1-beta**2)
    return dict(spacing=a, box=box, spatial_readout_nodes_per_side=sites, occupied_modes_per_side=len(ids),
                envelope_momentum_std=width, mass_split=split, elapsed_time=time, reverse=reverse,
                detector_radius_scale=aperture, initial_centroid=initial["centers"].tolist(), final_centroid=final["centers"].tolist(),
                primitive_velocity=v.tolist(), speed_over_c=beta, predicted_ratio=prediction,
                measured_ratio=ratio, global_fringe_ratio=ratios["full"], fractional_error=ratio/prediction-1,
                rest_rate=rest, fringe_visibility_initial=initial["visibility"], fringe_visibility_final=final["visibility"],
                fraction_retained=final["retained"], largest_boundary_marginal=max(initial["boundary"],final["boundary"]),
                bandlimited_detector_rate=ratios["trig_z"],bandlimited_detector_degree=final["trig_degree"],
                bandlimited_detector_fraction=final["trig_retained"],
                circular_centroid_velocity=((final["circular"]-initial["circular"])/time).tolist())


def main():
    gram = gaussian_price_gram()
    c = speed(velocity(np.array([1e-5,0,0]),1.,0.),gram)
    with threadpool_limits(limits=1):
        runs = [run(a,256.,64,0.035,0.032,gram,c) for a in (0.25,0.0625,0.015625,1/256,1/1024)]
        scenarios = (
            ("finer_spatial_readout",dict(box=256.,sites=128)),
            ("larger_box",dict(box=384.,sites=96)),
            ("narrow_packet",dict(box=512.,sites=128,width=0.020)),
            ("narrower_packet",dict(box=512.,sites=128,width=0.015)),
            ("half_narrower_width",dict(box=1024.,sites=64,width=0.0075)),
            ("quarter_narrower_width",dict(box=2048.,sites=64,width=0.00375)),
            ("long_flight",dict(box=4096.,sites=128,width=0.00375,split=0.004,time=320.)),
            ("smaller_mass_split",dict(split=0.016)),
            ("smaller_detector",dict(aperture=0.70)),
            ("shorter_duration",dict(time=8.)),
            ("reverse_momentum",dict(reverse=True)))
        controls = {}
        params = dict(a=1/1024,box=256.,sites=64,width=0.035,split=0.032,gram=gram,c=c)
        for name, overrides in scenarios:
            controls[name] = run(**(params|overrides))
    out = ROOT/"results/dirac_packet_clock.json"
    out.parent.mkdir(parents=True,exist_ok=True)
    data = dict(carrier_primitive_momentum=CARRIER.tolist(),calibrated_speed=c,
                gram_from_gaussian_rod_prices=gram.tolist(),runs=runs,holds=controls)
    out.write_text(json.dumps(data,allow_nan=False,indent=2)+"\n",encoding="utf-8")
    for name,r in list((str(q["spacing"]),q) for q in runs)+list(controls.items()):
        print(name,r["speed_over_c"],r["measured_ratio"],r["predicted_ratio"],r["fractional_error"],
              r["fringe_visibility_final"],r["fraction_retained"],flush=True)


if __name__ == "__main__":
    main()
