"""Test a half-line modular generator, affine packet displacements and bond measurements."""
from pathlib import Path
import json

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
from scipy.special import expit
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parents[1]
TIMES = np.array([-0.12, -0.06, 0.0, 0.06, 0.12])
PACKETS = [(32., 3.5, np.pi/2), (53., 3.5, np.pi/2),
           (39., 4.5, -np.pi/2), (72., 4.5, -np.pi/2), (40., 3.5, 0.35)]


def packet(x, center, width, wave_number, spacing):
    values = np.exp(-((x-center)/width)**2/4 + 1j*wave_number*x/spacing)
    return values/np.linalg.norm(values)


def reference_check(size, window=8):
    # Inverse check: recover the observed Fermi covariance from the truncated generator.
    evals, evecs = eigh_tridiagonal(np.zeros(size), -np.pi*np.arange(1, size),
                                    lapack_driver="stevd")
    local = evecs[:window]
    recovered = (local*expit(-evals)) @ local.T
    indexes = np.arange(window)
    expected = 0.5*np.sinc((indexes[:, None]-indexes)/2)
    return dict(cells=size, window=window,
                max_covariance_entry_error=float(np.max(np.abs(recovered-expected))))


def filled_sea_swap_check(size=12):
    # Explicitly evolve both backgrounds to verify the positive excess readout.
    x = np.arange(size)+0.5
    covariance = 0.5*np.sinc((x[:, None]-x[None, :])/2)
    mode = packet(x, 5.3, 1.7, 1.22, 1.)
    joint_mode = np.append(mode, 0.0)
    ancilla = np.eye(size+1)[-1]
    swap = np.eye(size+1)-np.outer(joint_mode-ancilla, (joint_mode-ancilla).conj())
    np.testing.assert_allclose(swap.conj().T @ swap, np.eye(size+1), atol=1e-12)
    evals, evecs = eigh_tridiagonal(np.zeros(size), -np.pi*np.arange(1, size))
    evolution = (evecs*np.exp(-0.12j*evals)) @ evecs.T
    backgrounds = []
    for ancilla_occupation in (0., 1.):
        initial = np.zeros((size+1, size+1), complex)
        initial[:-1, :-1] = covariance
        initial[-1, -1] = ancilla_occupation
        swapped = (swap @ initial @ swap.conj().T)[:-1, :-1]
        backgrounds.append(evolution @ swapped @ evolution.conj().T)
    difference = backgrounds[1]-backgrounds[0]
    moved_mode = evolution @ mode
    residual = float(np.linalg.norm(difference-np.outer(moved_mode, moved_mode.conj())))
    readings = []
    projector_cost_error = 0.0
    for sign in (1, -1):
        totals = [0., 0.]
        direct = 0.
        for m in range(1, size+1):
            b = np.zeros(size, dtype=complex)
            b[m-1] = 1/np.sqrt(2)
            if m < size:
                b[m] = 1j*sign/np.sqrt(2)
            for trial, state in enumerate(backgrounds):
                totals[trial] += m*(b.conj() @ state @ b).real/2
            direct += m*abs(b.conj() @ moved_mode)**2/2
        projector_cost_error = max(projector_cost_error, abs(totals[1]-totals[0]-direct))
        readings.append(dict(sign=sign, occupied=totals[1], empty=totals[0],
                             excess=totals[1]-totals[0], pure_marker_price=direct))
    assert residual < 1e-12 and projector_cost_error < 1e-12
    return dict(cells=size, covariance_difference_error=residual, phase_cost_error=projector_cost_error,
                measured_costs=readings)


def spatial_observables(states, spacing):
    size = states.shape[0]
    m = np.arange(1, size)
    x = spacing*(np.arange(size)+0.5)
    probabilities = np.abs(states)**2
    mean_x = x @ probabilities
    weighted_current = spacing*m @ np.imag(states[:-1].conj()*states[1:])
    # Each complete bond is read with probability 1/2. Two detector phases
    # resolve that bond's one-particle subspace. The final bond has a vacuum guard.
    bond_weights = spacing*np.arange(1, size+1)
    right = np.vstack((states[1:], np.zeros((1, states.shape[1]), dtype=complex)))
    measurements = []
    for sign in (1, -1):
        phase_clicks = np.abs((states-1j*sign*right)/np.sqrt(2))**2
        expected_cost = 0.5*bond_weights @ phase_clicks
        np.testing.assert_allclose(2*expected_cost, mean_x+sign*weighted_current,
                                   rtol=3e-12, atol=1e-11)
        measurements.append(2*expected_cost)
    return mean_x, weighted_current, measurements


def boost_run(spacing, box=256):
    size = int(box/spacing)
    x = spacing*(np.arange(size)+0.5)
    hopping = -0.5*np.arange(1, size)
    modular = 2*np.pi*diags([hopping, hopping], [-1, 1], shape=(size, size), format="csr")
    seeds = np.column_stack([packet(x, *spec, spacing) for spec in PACKETS])
    initial_x, initial_j, initial_readouts = spatial_observables(seeds, spacing)
    records = []
    for s in TIMES:
        eta = 2*np.pi*s
        states = expm_multiply((-1j*s)*modular, seeds, traceA=0) if s else seeds
        np.testing.assert_allclose((np.abs(states)**2).sum(axis=0), 1., atol=2e-12)
        observed_x, observed_j, readouts = spatial_observables(states, spacing)
        expected_x = initial_x*np.cosh(eta)+initial_j*np.sinh(eta)
        expected_j = initial_j*np.cosh(eta)+initial_x*np.sinh(eta)
        # Endpoint pairs are prepared and measured separately, with unequal
        # translations and unrelated chirality-specific widths.
        affine = []
        for first, last, chirality in ((0, 1, 1), (2, 3, -1)):
            scale = float((observed_x[last]-observed_x[first]) /
                          (initial_x[last]-initial_x[first]))
            affine.append(dict(chirality=chirality, scale=scale,
                               expected=float(np.exp(chirality*eta)),
                               relative_error=scale/np.exp(chirality*eta)-1))
        scale_errors = []
        for j, sign in enumerate((1, -1)):
            predicted_readouts = np.exp(sign*eta)*initial_readouts[j]
            scale_errors.append(float(np.max(np.abs(readouts[j]-predicted_readouts) /
                                              np.maximum(initial_x, 1))))
        records.append(dict(s=s, affine=affine, affine_product=affine[0]["scale"]*affine[1]["scale"],
                            mean_position=observed_x.tolist(), weighted_current=observed_j.tolist(),
                            coordinate_abs_error=float(np.max(np.maximum(np.abs(observed_x-expected_x),
                                                                         np.abs(observed_j-expected_j)))),
                            phase_service_scaling_error_over_initial_position=scale_errors,
                            far_boundary_prob=float(np.max((np.abs(states[-8:])**2).sum(axis=0))),
                            off_fermi_ordinary_position_scale=float(observed_x[-1]/initial_x[-1])))
    return dict(a=spacing, cells=size, physical_box=box, initial_position=initial_x.tolist(),
                initial_current=initial_j.tolist(), times=records)


def laboratory_clock(spacing):
    # A balanced preparation has equal populations on two independently prepared
    # wavepackets. Native evolution occurs on the full uniform chain using FFT.
    size = int(512/spacing)
    x = (np.arange(size)+0.5-size/2)*spacing
    k = 2*np.pi*np.fft.fftfreq(size)
    h = -np.cos(k)/spacing
    v = np.sin(k)
    seeds = np.column_stack([packet(x, 58., 4., c*np.pi/2, spacing) for c in (1, -1)])
    fourier = np.fft.fft(seeds, axis=0, norm="ortho")
    v1 = v @ np.abs(fourier)**2
    v2 = (v*v) @ np.abs(fourier)**2
    rows = []
    for t in (0., 4., 9., 15.):
        states = np.fft.ifft(np.exp(-1j*h*t)[:, None]*fourier, axis=0, norm="ortho")
        velocity_states = np.fft.ifft(v[:, None]*np.fft.fft(states, axis=0), axis=0)
        xs = x @ np.abs(states)**2
        js = x @ np.real(states.conj()*velocity_states)
        rows.append(dict(t=t, positions=xs.tolist(), ensemble_x=float(xs.mean()),
                         ensemble_j=float(js.mean()), unnormalized_clock_error=float(js.mean()-t)))
    np.testing.assert_allclose([r["ensemble_j"] for r in rows],
                               [v2.mean()*r["t"] for r in rows], atol=2e-10)
    return dict(a=spacing, physical_velocities=v1.tolist(), clock_rate=float(v2.mean()), times=rows)


def main():
    with threadpool_limits(limits=1):
        covariance = [reference_check(n) for n in (128, 256, 512, 1024)]
        boosts = [boost_run(a) for a in (1., 0.5, 0.25)]
        box_control = boost_run(0.5, 192)
        clocks = [laboratory_clock(a) for a in (1., 0.5, 0.25)]
        filled_sea = filled_sea_swap_check()
    for run in boosts:
        for row in run["times"]:
            assert row["coordinate_abs_error"] < 2e-8
    result = dict(state="half-filled infinite hopping chain, half-line algebra",
                  input_packets=PACKETS, covariance=covariance, boosts=boosts,
                  finite_box_control=box_control, clocks=clocks, filled_sea_swap=filled_sea)
    destination = ROOT / "results/halfline_boost.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(result, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    print("covariance", covariance)
    for run, clock in zip(boosts, clocks):
        row = run["times"][-1]
        print("a", run["a"], "affine", row["affine"], "product", row["affine_product"],
              "boost residual", row["coordinate_abs_error"], "clock", clock["clock_rate"])
    print("smaller box residual", max(v["coordinate_abs_error"] for v in box_control["times"]))
    print("filled sea", filled_sea)


if __name__ == "__main__":
    main()
