"""Leading Weyl/Volkov--Akulov pair response in three spatial dimensions."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad


F = 100.0  # Supercurrent decay constant, in units of energy squared
SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def unit(x):
    return np.array(x, dtype=float) / np.linalg.norm(x)


def polar_completion(positive, hole, coefficient, time):
    log_ratio = np.log(positive / hole)
    prefactor = -1 / (2 * np.pi * np.sqrt(positive * hole))
    phase = coefficient * np.exp(1j * (positive + hole) * time)

    def weighted(s):
        value = prefactor * np.tanh(np.pi * s) * (phase * np.exp(1j * s * log_ratio)).imag
        weight = 2 if s == 0 else 2 * np.pi * s / np.sinh(np.pi * s)
        return -weight * value

    value, _ = quad(weighted, -18, 18, epsabs=3e-13, epsrel=3e-13, limit=120)
    return value


def pair(omega, direction, launch, bias, time):
    # A coherent excitation from the negative to positive band at identical
    # spatial momentum. The physical hole and particle have opposite momenta.
    momentum = omega / 2 * unit(direction)
    axis = unit(launch)
    energies, spin = np.linalg.eigh(-np.einsum("i,iab->ab", momentum, SIGMA))
    occupied, empty = spin.T
    transition = np.array([empty.conj() @ mat @ occupied for mat in SIGMA])
    current = np.r_[0.0, -2 * (bias * np.exp(1j * omega * time) * transition).real]
    affine_p = energies[1] - momentum @ axis
    affine_q = -energies[0] + momentum @ axis
    flux = np.eye(2) + np.einsum("i,iab->ab", axis, SIGMA)
    coefficient = 2 * np.pi * bias * (empty.conj() @ flux @ occupied)
    completion = polar_completion(affine_p, affine_q, coefficient, time)

    # The native symmetric kinetic stress, without using either null readout.
    stress = (np.outer(momentum, current[1:]) + np.outer(current[1:], momentum)) / 2
    pressure = float(axis @ stress @ axis)

    # The coframe is evaluated before symmetrization. Physical scalar rulers
    # see its squared Gram in the two translation Jacobi directions.
    d_frame = 2 * np.outer(momentum, current[1:]) / F**2
    screen0 = unit(np.cross(axis, [0, 1, 0] if abs(axis[1]) < 0.85 else [0, 0, 1]))
    screen = np.stack([screen0, np.cross(axis, screen0)])

    def jacobian(s):
        labels = screen @ (np.eye(3) + s * d_frame)
        return np.sqrt(np.linalg.det(labels @ labels.T))

    step = 0.04
    area = (jacobian(step) - jacobian(-step)) / (2 * step)
    return dict(omega=omega, direction=unit(direction).tolist(), launch=axis.tolist(),
                time=time, stress_kk=pressure, polar_completion=completion,
                jacobi_area=area, polar_vs_stress=float(-omega**2 * completion + 2*np.pi*pressure),
                area_min_wave=float(area + omega**2*completion / (np.pi*F**2)),
                signed_eta_prediction=float(-np.pi*F**2/omega**2),
                spatial_trace=float(np.trace(stress)))


def broadband():
    # Homogeneous matter bilinear pump V=(p.d)(s.sigma). Its temporal
    # spectrum is specified before either readout; the full momentum sphere
    # is occupied with its physical Weyl spinor matrix elements.
    d, s, axis = unit([0.2, 0.3, 1]), unit([0.4, -0.2, 1]), unit([0, 0, 1])
    drive = np.einsum("i,iab->ab", s, SIGMA)
    angular = np.zeros((2, 3))
    cosines, weights = np.polynomial.legendre.leggauss(6)
    for cosine, weight in zip(cosines, weights):
        for azimuth in (0.5+np.arange(12))*2*np.pi/12:
            n = np.array([np.sqrt(1-cosine**2)*np.cos(azimuth),
                          np.sqrt(1-cosine**2)*np.sin(azimuth), cosine])
            p = n / 2  # Basis responses at omega=1
            _, spin = np.linalg.eigh(-np.einsum("i,iab->ab", p, SIGMA))
            occupied, empty = spin.T
            bias = (d @ p) * (occupied.conj() @ drive @ empty)
            for j, t in enumerate([0.0, np.pi/2]):
                row = pair(1.0, n, axis, bias, t)
                angular[j] += weight / 24 * np.array([
                    row["polar_completion"], row["stress_kk"], row["jacobi_area"]])
    # Positive-frequency C-infinity source with a frequency-dependent phase.
    u, dw = np.polynomial.legendre.leggauss(72)
    w = 0.48 + 0.27*u
    source = np.exp(-1/(1-u**2))*(1+0.3*u)
    phase = 0.4*u+0.7*u**2
    # Full Weyl phase-space density d^3p/(2pi)^3 = w^2 dw/(16pi^2)
    weight = 0.27*dw*w**2/(16*np.pi**2)*source
    times = np.linspace(-45, 45, 91)
    values = []
    for t in times:
        signals = np.outer(np.cos(w*t+phase), angular[0]) + np.outer(np.sin(w*t+phase), angular[1])
        c = weight @ signals[:, 0]
        c_second = -(weight*w**2) @ signals[:, 0]
        stress, area = (weight*w**2) @ signals[:, 1:]
        values.append([t, c, c_second, stress, area])
    time, c, c_second, stress, area = np.array(values).T
    return dict(times=time.tolist(), polar_completion=c.tolist(), polar_second=c_second.tolist(),
                physical_stress=stress.tolist(), area=area.tolist(), support=[0.21,0.75],
                relative_stress_defect=float(np.linalg.norm(c_second+2*np.pi*stress)/np.linalg.norm(c_second)),
                relative_differential_area_defect=float(np.linalg.norm(area-c_second/(np.pi*F**2))/np.linalg.norm(area)))


def equal_stress_cones():
    # Azimuthally uniform pair cones have a single independent (traceless)
    # rest-frame stress. The weights are chosen using that flat quadrupole,
    # independently of the boost-resolved spectra.
    omega, time = 0.34, 1.7
    first_cosine = 1/3
    records = []
    for cosine in [first_cosine, 2/3]:
        load = first_cosine**2*(1-first_cosine**2)/(cosine**2*(1-cosine**2))
        positive, hole = omega*(1-cosine)/2, omega*(1+cosine)/2
        coefficient = 2*np.pi*0.5*omega*cosine*(1-cosine**2)*load
        phase = coefficient*np.exp(1j*omega*time)
        boost = np.arange(-2, 2.01, 0.125)
        resolved = (-np.tanh(np.pi*boost)/(2*np.pi*np.sqrt(positive*hole))
                    * (phase*np.exp(1j*boost*np.log(positive/hole))).imag)
        records.append(dict(cosine=cosine, source_weight=load, boost=boost.tolist(),
                            positive_factor_diagonal=resolved.tolist(),
                            polar_completion=polar_completion(positive,hole,coefficient,time),
                            stress_kk=float((positive-hole)*phase.real/(2*np.pi))))
    return dict(cones=records, peak_spectral_difference=float(np.max(abs(
        np.array(records[0]["positive_factor_diagonal"])-records[1]["positive_factor_diagonal"]))))


def main():
    cases = [(0.34, [1, 1.9, 0.85], [0, 0, 1], 0.027 + 0.018j),
             (0.68, [-0.72, 0.5, 1.1], [0, 0, 1], -0.031 + 0.009j),
             (0.34, [1, 1.9, 0.85], [1.2, 0.4, -0.2], 0.027 + 0.018j),
             (0.68, [-0.72, 0.5, 1.1], [1.2, 0.4, -0.2], -0.031 + 0.009j)]
    records = [[pair(*case, t) for t in np.linspace(-8, 8, 17)] for case in cases]
    all_rows = sum(records, [])
    nonzero = [r for r in all_rows if abs(r["jacobi_area"]) > 1e-8]
    stated_ratios = [r["signed_eta_prediction"] for r in nonzero]
    actual_ratios = [r["polar_completion"]/r["jacobi_area"] for r in nonzero]
    # Keep the first predicted signed calibration unchanged on the second
    # frequency, including where the actual profiles change sign.
    first_eta = records[0][0]["signed_eta_prediction"]
    second_c = np.array([r["polar_completion"] for r in records[1]])
    second_area = np.array([r["jacobi_area"] for r in records[1]])
    defect = np.linalg.norm(first_eta * second_area-second_c)/np.linalg.norm(second_c)
    stats = dict(max_polar_vs_stress=max(abs(r["polar_vs_stress"]) for r in all_rows),
                 max_area_vs_wave_operator=max(abs(r["area_min_wave"]) for r in all_rows),
                 max_stress_trace=max(abs(r["spatial_trace"]) for r in all_rows),
                 max_fractional_signed_ratio_error=float(np.max(abs(np.array(actual_ratios)/stated_ratios-1))),
                 second_frequency_relative_defect_using_first_eta=float(defect))
    assert stats["max_polar_vs_stress"] < 2e-13
    assert stats["max_area_vs_wave_operator"] < 1e-13
    assert abs(defect-3) < 1e-7
    packet = broadband()
    assert packet["relative_stress_defect"] < 1e-11
    assert packet["relative_differential_area_defect"] < 2e-8
    cones = equal_stress_cones()
    a, b = cones["cones"]
    assert abs(a["stress_kk"]-b["stress_kk"]) < 1e-14
    assert abs(a["polar_completion"]-b["polar_completion"]) < 1e-13
    assert cones["peak_spectral_difference"] > 0.01
    out = dict(decay_constant=F, hbar=1, stats=stats, profiles=records, packet=packet,
               equal_stress=cones)
    Path(__file__).with_name("goldstino.json").write_text(json.dumps(out, indent=2)+"\n")
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
