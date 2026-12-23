"""Ramsey phase and measured centroid of a mobile, two-flavour clock on the WP14 shift."""
import json
from pathlib import Path

import numpy as np


MASS = 0.8
DURATION = 20.0
BOX = 512.0


def initial_state(k, theta, center_momentum, width, a):
    """Positive folded band, assembled in momentum, then restricted to one checkerboard."""
    cosine, sine = np.cos(k), np.sin(k)
    nx = cosine * np.sin(theta)
    ny = sine * np.sin(theta)
    nz = sine * np.cos(theta)
    length = np.sqrt(nx**2 + ny**2 + nz**2)
    amp = np.exp(-0.25*((k / a - center_momentum)/width)**2)
    # Apply (I+n.sigma) to the same +X seed on both branches, choose its phase real there.
    spinor = np.array([1+(nx+ nz-1j*ny)/length, 1+(nx-nz+1j*ny)/length])
    mag = np.linalg.norm(spinor, axis=0)
    # At a zone boundary the chosen gauge can annihilate the seed, but the packet has zero weight.
    populated = amp > 1e-15
    assert np.min(mag[populated]) > 0.1
    normalized = np.divide(spinor, mag, out=np.zeros_like(spinor), where=mag>1e-14)
    wave = np.fft.ifft(normalized*amp, axis=1)
    wave[:, 1::2] = 0
    return wave/np.linalg.norm(wave)


def measure(wave, x, aperture_radius):
    densities = np.sum(abs(wave)**2, axis=1)
    total = densities.mean(axis=0)
    centroid = float(x @ total)
    aperture = abs(x-centroid) <= aperture_radius
    weights = densities[:, aperture].sum(axis=1)
    coherence = np.vdot(wave[0, :, aperture], wave[1, :, aperture])
    return dict(centroid=centroid, coherence=coherence,
                global_coherence=np.vdot(wave[0], wave[1]), retained=float(weights.mean()),
                visibility=float(abs(coherence)/weights.mean()),
                boundary_weight=float(total[abs(x) >= BOX/2-12].sum()))


def run_clock(a, momentum, width=0.035, split=0.032, uniform_phase=False):
    sites = int(round(BOX/a))
    ticks = int(round(DURATION/a))
    assert sites % 2 == ticks % 2 == 0
    k = 2*np.pi*np.fft.fftfreq(sites)
    x = np.fft.fftfreq(sites)*BOX
    offsets = np.array([-split/2, split/2])*a
    theta = np.array([MASS*a, MASS*a]) if uniform_phase else MASS*a + offsets
    phases = np.exp(-1j*offsets) if uniform_phase else np.ones(2)
    wave = np.array([initial_state(k, angle, momentum, width, a) for angle in theta])
    cos_angle, sin_angle = np.cos(theta)[:, None], np.sin(theta)[:, None]
    before = measure(wave, x, 3/(2*width))
    for _ in range(ticks):
        right, left = wave[:, 0], wave[:, 1]
        r_next = np.roll(cos_angle*right-1j*sin_angle*left, 1, axis=1)
        l_next = np.roll(cos_angle*left-1j*sin_angle*right, -1, axis=1)
        wave[:, 0], wave[:, 1] = phases[:, None]*r_next, phases[:, None]*l_next
    after = measure(wave, x, 3/(2*width))
    np.testing.assert_allclose(np.sum(abs(wave)**2, axis=(1, 2)), [1., 1.], atol=1e-12)
    assert after["boundary_weight"] < 1e-9
    # At q=0 the two positive energies are the onsite rotation angles per tick.
    # An exact separate rest experiment rotates a uniform +X checkerboard eigenstate.
    rest_eigenvalues = phases*np.exp(-1j*theta)
    rest_phase = np.angle((rest_eigenvalues[1]*rest_eigenvalues[0].conjugate())**ticks)
    assert 0 < split*DURATION < np.pi
    rest_rate = -rest_phase/DURATION
    phase = np.angle(after["coherence"]*before["coherence"].conjugate())
    clock_ratio = float((-phase/DURATION)/rest_rate)
    global_phase = np.angle(after["global_coherence"]*before["global_coherence"].conjugate())
    velocity = (after["centroid"]-before["centroid"])/DURATION
    predicted = float(np.sqrt(1-velocity**2))
    return dict(spacing=a, ticks=ticks, uniform_phase_control=uniform_phase, central_momentum=momentum, momentum_width=width,
                mass_splitting=split, rest_rate=rest_rate, measured_velocity=velocity,
                localized_rate_over_rest=clock_ratio, global_rate_over_rest=float(-global_phase/(DURATION*rest_rate)),
                proper_time_prediction=predicted, fractional_defect=clock_ratio/predicted-1,
                finite_band_tangent_factor=float(np.cos(momentum*a)),
                visibility=after["visibility"], aperture_fraction=after["retained"],
                final_boundary_probability=after["boundary_weight"])


def main():
    spacings = (0.5, 0.25, 0.125, 0.0625)
    momenta = (-1.5, -0.8, -0.3, 0.0, 0.3, 0.8, 1.5)
    runs = [run_clock(a, momentum) for a in spacings for momentum in momenta]
    controls = [run_clock(0.125, 0.8, width=w, split=d)
                for w, d in ((0.070, 0.032), (0.022, 0.032), (0.035, 0.016), (0.035, 0.064))]
    joint = [run_clock(a, 1.5, width=0.022, split=0.016) for a in (0.0625, 0.03125, 0.015625)]
    tick_clock = run_clock(0.0625, 0.8, uniform_phase=True)
    assert abs(tick_clock["localized_rate_over_rest"] - 1) < 1e-12
    for a in spacings:
        row = [r for r in runs if r["spacing"] == a]
        for p, m in zip(row[:3], reversed(row[-3:])):
            assert abs(p["measured_velocity"]+m["measured_velocity"])<5e-8
            assert abs(p["localized_rate_over_rest"]-m["localized_rate_over_rest"])<5e-8
        print(a, [(round(r["measured_velocity"],5), round(r["localized_rate_over_rest"],6),
                   round(r["fractional_defect"],6)) for r in row[3:]], flush=True)
    out = Path(__file__).resolve().parents[1]/"results"/"moving_clock.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(dict(clock_mass=MASS, physical_duration=DURATION,
                                   physical_box=BOX, runs=runs, controls=controls,
                                   narrow_fast_clock=joint, lab_tick_clock=tick_clock),
                              indent=2, allow_nan=False)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
