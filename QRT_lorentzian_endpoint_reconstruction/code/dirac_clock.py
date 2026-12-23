"""Compare independent compulsory-cut rods and two massive Wilson-band clocks in primitive coordinates."""
from pathlib import Path
import json

import numpy as np

from random_cut_rods import exact_width
from tetrahedral_3d import ALPHA, BETA, E, RW


ROOT = Path(__file__).resolve().parents[1]
PORT_PHASES = np.vstack((np.eye(3), -np.ones(3)))
METER_STEPS = 1024
MASS = 0.8
SPLIT = 0.0016
INTERROGATION_TIME = 17.0
MOMENTA = np.array([[0.18, 0., 0.], [0.16, 0.37, -0.21], [-0.42, 0.11, 0.18],
                    [0.18, -0.30, -0.15], [0.38, 0.27, 0.45], [-0.38, -0.27, -0.45]])


def measured_gram(port_weights):
    # Primitive basis index is an observed number of signed port moves modulo the elementary loop.
    # Three basis costs and three difference costs suffice. Clifford directions do not enter here.
    basis = np.eye(4, dtype=int)[:3]
    unit = exact_width(basis[0], METER_STEPS, port_weights)

    def rod(path):
        return float(exact_width(path, METER_STEPS, port_weights)/unit)

    lengths = np.array([rod(e) for e in basis])
    gram = np.diag(lengths**2)
    for i in range(3):
        for j in range(i):
            dij = rod(basis[i]-basis[j])
            gram[i, j] = gram[j, i] = (lengths[i]**2+lengths[j]**2-dij**2)/2
    assert np.all(np.linalg.eigvalsh(gram) > 0)
    x, y = basis[0], basis[1]
    # In a full translation-invariant Hilbert norm the parallelogram residual vanishes.
    residual = rod(x+y)**2+rod(x-y)**2-2*rod(x)**2-2*rod(y)**2
    return gram, residual


def gaussian_price_gram():
    """Normalized mean width in the independent isotropic quadrature instrument."""
    basis = np.eye(4)[:3]

    def width_squared(displacement):
        centered = displacement-displacement.mean()
        return float(np.dot(centered, centered))

    unit = width_squared(basis[0])
    gram = np.empty((3,3))
    for i, e in enumerate(basis):
        for j, f in enumerate(basis):
            gram[i,j] = (width_squared(e)+width_squared(f)-width_squared(e-f))/(2*unit)
    return gram


def matrix(p, a, mass, scale=1.):
    q = a*(PORT_PHASES @ p)
    spin_coefficients = -(np.sin(q) @ E)*scale/a
    wilson = (2*RW*scale/a)*np.sum(np.sin(q/2)**2)
    return np.einsum("i,ijk->jk", spin_coefficients, ALPHA)+(mass+wilson)*BETA


def positive_energy(p, a, mass, scale=1.):
    return np.linalg.eigvalsh(matrix(p, a, mass, scale))[-1]


def velocity(p, a, mass, scale=1.):
    step = min(1e-5, 0.0004*np.linalg.norm(p))
    unit = np.eye(3)
    return np.array([(positive_energy(p+step*v,a,mass,scale)-positive_energy(p-step*v,a,mass,scale))/(2*step)
                     for v in unit])


def speed(v, gram):
    return float(np.sqrt(v @ gram @ v))


def clock(p, a, gram, c):
    # Prepare each flavour in a matched positive-energy spinor with the same momentum.
    seed = np.array([1., 1j, 0.4, 0.1j])
    initial, final, velocities = [], [], []
    for mass in (MASS-SPLIT/2, MASS+SPLIT/2):
        energy, spinor = np.linalg.eigh(matrix(p, a, mass))
        positive = spinor[:, 2:]
        projection = positive @ (positive.conj().T @ seed)
        state = projection/np.linalg.norm(projection)
        initial.append(state)
        final.append(spinor @ (np.exp(-1j*INTERROGATION_TIME*energy)*(spinor.conj().T @ state)))
        velocities.append(velocity(p, a, mass))
    before = np.vdot(initial[0], initial[1])
    after = np.vdot(final[0], final[1])
    ratio = float(-np.angle(after*before.conjugate())/(INTERROGATION_TIME*SPLIT))
    compare = (positive_energy(p,a,MASS+SPLIT/2)-positive_energy(p,a,MASS-SPLIT/2))/SPLIT
    np.testing.assert_allclose(ratio, compare, rtol=1e-10, atol=1e-11)
    v = np.mean(velocities, axis=0)
    rod_speed = speed(v, gram)
    predicted = float(np.sqrt(max(0, 1-(rod_speed/c)**2)))
    return dict(momentum=p.tolist(), primitive_velocity=v.tolist(), speed_over_c=rod_speed/c,
                predicted_ratio=predicted, measured_ratio=ratio,
                relative_error=(ratio/predicted-1 if predicted > 0 else None), visibility=float(abs(after)))


def main():
    gram, finite_defect = measured_gram(np.full(4, .25))
    biased_gram, _ = measured_gram(np.array([.55,.15,.15,.15]))
    cal_p = np.array([1e-5, 0., 0.])
    v_cal = velocity(cal_p,1.,0.)
    c = speed(v_cal,gram)
    c_biased = speed(v_cal,biased_gram)
    runs = []
    for a in (0.25, 0.125, 0.0625, 0.03125, 0.015625, 1/128, 1/512, 1/4096):
        # Check the rest-rate normalization in the actual 4x4 Hamiltonian on each mesh.
        rest_rate = positive_energy(np.zeros(3),a,MASS+SPLIT/2)-positive_energy(np.zeros(3),a,MASS-SPLIT/2)
        np.testing.assert_allclose(rest_rate, SPLIT, atol=1e-14)
        tests = [clock(p,a,gram,c) for p in MOMENTA]
        nulls = [speed(velocity(p,a,0.),gram)/c for p in MOMENTA]
        assert all(row["relative_error"] is not None for row in tests)
        runs.append(dict(spacing=a, clock_tests=tests, massless_speeds_over_c=nulls, rest_frequency=rest_rate,
                         max_clock_relative_error=max(abs(row["relative_error"]) for row in tests),
                         max_null_speed_relative_error=max(abs(v-1) for v in nulls)))
    failed = [speed(velocity(p,1/4096,0.),biased_gram)/c_biased for p in MOMENTA]
    gaussian_gram = gaussian_price_gram()
    gaussian_c = speed(v_cal, gaussian_gram)
    gaussian_checks = []
    for a in (1/512, 1/4096, 1/32768, 1/262144):
        clocks = [clock(p,a,gaussian_gram,gaussian_c) for p in MOMENTA]
        directions = [speed(velocity(p,a,0.),gaussian_gram)/gaussian_c for p in MOMENTA]
        gaussian_checks.append(dict(spacing=a, clocks=clocks, massless_speed_ratios=directions,
                                    max_clock_relative_error=max(abs(r["relative_error"]) for r in clocks),
                                    max_null_speed_relative_error=max(abs(v-1) for v in directions)))
    data = dict(primitive_phase_map=PORT_PHASES.tolist(), meter_draws=METER_STEPS,
                gram_from_six_prices=gram.tolist(), calibrated_speed=c,
                calibration_primitive_covector=cal_p.tolist(), clock_mass=MASS, splitting=SPLIT,
                interrogation_time=INTERROGATION_TIME, finite_meter_parallelogram_defect=finite_defect,
                biased_gram=biased_gram.tolist(), biased_null_speeds_with_own_single_calibration=failed,
                runs=runs, gaussian_price_gram=gaussian_gram.tolist(),
                gaussian_single_speed_calibration=gaussian_c, gaussian_checks=gaussian_checks)
    path = ROOT/"results/dirac_clock.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, allow_nan=False, indent=2)+"\n", encoding="utf-8")
    print("Rod Gram:", gram, "c", c, "biased speeds", failed)
    print([(r["spacing"],r["max_clock_relative_error"],r["max_null_speed_relative_error"]) for r in runs])
    print("Last speeds and rates",[(x["speed_over_c"],x["measured_ratio"],x["predicted_ratio"]) for x in runs[-1]["clock_tests"]])
    print("Gaussian-meter refinements", [(r["spacing"],r["max_clock_relative_error"],
                                         r["max_null_speed_relative_error"]) for r in gaussian_checks])


if __name__ == "__main__":
    main()
