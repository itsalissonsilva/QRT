"""Compare a BCC vacuum modular phase with the continuum axial wedge at fixed transverse momentum."""
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parents[1]
TRANSVERSE_K = 0.23
S = 0.07
WILSON = 0.5


def packet_u(u):
    envelope = np.exp(-((u-np.log(3.0))/0.42)**2/4)
    return envelope[:, None]*np.column_stack((np.exp(0.4j*u), (0.2+0.35j)*np.exp(-0.6j*u)))


def reference(log_sites, steps):
    # In the Hilbert space L2(du) the continuum BW generator divided by 2π
    # is σz*(-i∂u) + exp(u)*ky*σx, where x=exp(u), g(u)=sqrt(x)*f(x).
    u = np.linspace(-7., 7., log_sites, endpoint=False)
    frequency = 2*np.pi*np.fft.fftfreq(log_sites, 14/log_sites)
    dt = 2*np.pi*S/steps
    phase = np.exp(-1j*dt*frequency[:, None]*np.array([1., -1.]))
    theta = dt*np.exp(u)*TRANSVERSE_K/2
    cos_half = np.cos(theta)[:, None]
    sin_half = -1j*np.sin(theta)[:, None]
    state = packet_u(u)
    for _ in range(steps):
        state = cos_half*state+sin_half*state[:, ::-1]
        state = np.fft.ifft(phase*np.fft.fft(state, axis=0), axis=0)
        state = cos_half*state+sin_half*state[:, ::-1]
    return CubicSpline(u, state, axis=0)


def lattice_trial(a, aperture, continuum, cutoffs=(1e-12,), fourier_points=32768):
    dim = int(round(aperture/a))
    q = 2*np.pi*np.fft.fftfreq(fourier_points)
    transverse = a*TRANSVERSE_K
    dx = np.sin(q)*np.cos(transverse)
    dy = np.cos(q)*np.sin(transverse)
    mass = WILSON*(1-np.cos(q)*np.cos(transverse))
    norm = np.sqrt(dx*dx+dy*dy+mass*mass)
    # One irreducible 2x2 sector of αx, αy, β at kz=0.
    values = np.empty((fourier_points, 2, 2), complex)
    values[:, 0, 0] = (1-dx/norm)/2
    values[:, 1, 1] = (1+dx/norm)/2
    values[:, 0, 1] = -(dy-1j*mass)/(2*norm)
    values[:, 1, 0] = values[:, 0, 1].conj()
    correlation = np.fft.ifft(values, axis=0)
    delta = np.arange(dim)[:, None]-np.arange(dim)[None, :]
    block = correlation[delta].transpose(0, 2, 1, 3).reshape(2*dim, 2*dim)
    np.testing.assert_allclose(block, block.T.conj(), atol=1e-13)
    occup, modes = eigh(block, driver="evd")
    x = a*(np.arange(dim)+0.5)
    seed = (packet_u(np.log(x))*np.sqrt(a/x)[:, None]).ravel()
    initial_norm = np.linalg.norm(seed)
    seed /= initial_norm
    target = (continuum(np.log(x))*np.sqrt(a/x)[:, None]).ravel()/initial_norm
    coeff = modes.conj().T @ seed
    initial_covariance = float(np.vdot(seed, block @ seed).real)
    trials = []
    for cutoff in cutoffs:
        occupations = np.clip(occup, cutoff, 1-cutoff)
        h = np.log1p(-occupations)-np.log(occupations)
        actual = modes @ (np.exp(-1j*S*h)*coeff)
        weight = np.sum(np.abs(coeff[(occup<cutoff)|(occup>1-cutoff)])**2)
        trials.append(dict(cutoff=cutoff, clipped_seed_weight=float(weight),
                           phase_error_l2=float(np.linalg.norm(actual-target)),
                           predicted_motion_l2=float(np.linalg.norm(target-seed)),
                           lattice_motion_l2=float(np.linalg.norm(actual-seed)),
                           norm= float(np.linalg.norm(actual)), continuum_sample_norm=float(np.linalg.norm(target))))
    return dict(a=a, slice_width=aperture, ky=TRANSVERSE_K, kz=0, s=S, number_of_x_sites=dim,
                aggregate_seed_occupation=initial_covariance, trials=trials)


def symbol_check():
    momenta = np.array([[.6, .2, -.35], [.4, -.7, .3], [-.2, .4, .65],
                        [.17, 0., 0.], [0., .31, 0.], [.35, .35, .35]])
    result = []
    for a in (1., .5, .25, .125, .0625):
        arguments = a*momenta
        cos = np.cos(arguments)
        displacements = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)])
        arguments_bond = a*momenta @ displacements.T
        components = np.sin(arguments_bond) @ displacements/(4*a)
        wilson = WILSON*np.sum(1-np.cos(arguments_bond), axis=1)/(4*a)
        np.testing.assert_allclose(wilson, WILSON*(1-np.prod(cos, axis=1))/a, atol=1e-13)
        p4 = np.column_stack((components, wilson))
        p0 = np.column_stack((momenta, np.zeros(len(momenta))))
        unit = p4/np.linalg.norm(p4, axis=1, keepdims=True)
        unit0 = p0/np.linalg.norm(p0, axis=1, keepdims=True)
        errors = np.linalg.norm(unit-unit0, axis=1)/2
        result.append(dict(a=a, projector_operator_errors=errors.tolist(),
                           max_error=float(errors.max())))
    return dict(momenta=momenta.tolist(), spacings=result)


def main():
    with threadpool_limits(limits=1):
        reference_fine = reference(2048, 768)
        reference_coarse = reference(1024, 384)
        u = np.linspace(-5., 5., 2048)
        reference_error = np.linalg.norm(reference_fine(u)-reference_coarse(u))/np.linalg.norm(reference_fine(u))
        runs = [lattice_trial(a, 40., reference_fine, (1e-9, 1e-12, 1e-14)) for a in (1., .5, .25, .125, .0625)]
        boxes = [lattice_trial(.125, width, reference_fine) for width in (20., 60., 80.)]
        fourier = lattice_trial(.25, 40., reference_fine, fourier_points=8192)
    output = dict(wilson=WILSON, symbol=symbol_check(), axial_sector=runs, apertures=boxes,
                  continuum_grid_relative_difference=float(reference_error), fft_control=fourier)
    target = ROOT / "results/dirac_wedge.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(output, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    for r in runs+boxes:
        print(r["a"], r["slice_width"], [(t["cutoff"], t["phase_error_l2"], t["clipped_seed_weight"])
                                          for t in r["trials"]])
    print("continuum resolution check", reference_error)
    print("Fourier grid check", fourier["trials"][0]["phase_error_l2"])


if __name__ == "__main__":
    main()
