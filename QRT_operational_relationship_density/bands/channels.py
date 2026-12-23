"""Count one-way, positive-energy Bloch channels per area in the BCC massless field."""

import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss


ROOT = Path(__file__).resolve().parent
PORTS = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
NORMALS = {"100": [1, 0, 0], "110": [1, 1, 0], "111": [1, 1, 1]}
GAINS = [0.8, 0.9, 1.0, 1.1, 1.2]
SPACINGS = [0.12, 0.06, 0.03, 0.015]
OMEGA = 1.0
WILSON = 0.5
SPIN = 2


def energy_gradient(k):
    """Dimensionless E0 and grad((E0)^2/2) for momentum k=a*p near zero."""
    tangent = np.tan(k)
    product = np.prod(np.cos(k), axis=-1)
    norm_sq = np.sum(tangent**2, axis=-1)
    mass = WILSON * (1 - product)
    energy = np.sqrt(product**2 * norm_sq + mass**2)
    slope = product[..., None] * tangent * (
        product[..., None] * (1 + tangent**2 - norm_sq[..., None])
        + (mass * WILSON)[..., None]
    )
    return energy, slope


def shell(directions, level):
    radius = np.full(directions.shape[:-1], level)
    for _ in range(5):
        energy, slope = energy_gradient(radius[..., None] * directions)
        radius -= (energy - level) * energy / np.sum(slope * directions, axis=-1)
    energy, slope = energy_gradient(radius[..., None] * directions)
    if np.max(np.abs(energy - level)) > 1e-12:
        raise ArithmeticError("Energy-shell solve failed")
    return radius, slope


def projected_area(normal, level, polar_order=32, angles=64):
    """Momentum-space projection with multiplicity for a right-moving Fermi sheet."""
    normal = np.asarray(normal, dtype=float)
    normal /= np.linalg.norm(normal)
    side = np.cross(normal, [0., 0., 1.])
    side /= np.linalg.norm(side)
    up = np.cross(normal, side)
    phi = 2 * np.pi * np.arange(angles) / angles
    azimuth = np.cos(phi)[:, None] * side + np.sin(phi)[:, None] * up

    def directions(cos_theta):
        return cos_theta[..., None] * normal + np.sqrt(1-cos_theta**2)[..., None] * azimuth

    # After the longitudinal velocity changes sign the rays contribute to positive flux.
    # The cubic [111] axis need not have a mirror-symmetric projected silhouette.
    lower = np.full(angles, -0.1)
    upper = np.full(angles, 0.1)
    assert np.all((shell(directions(lower), level)[1] @ normal) < 0)
    assert np.all((shell(directions(upper), level)[1] @ normal) > 0)
    for _ in range(35):
        mid = (lower + upper) / 2
        positive = (shell(directions(mid), level)[1] @ normal) > 0
        lower = np.where(positive, lower, mid)
        upper = np.where(positive, mid, upper)
    grazing = (lower + upper) / 2
    nodes, weights = leggauss(polar_order)
    mu = grazing + (nodes[:, None] + 1) * (1 - grazing) / 2
    unit = directions(mu)
    radius, slope = shell(unit, level)
    element = radius**2 * (slope @ normal) / np.sum(slope * unit, axis=-1)
    return float(2 * np.pi * np.mean((1 - grazing) / 2 * (weights @ element)))


def slab_projection_100(level):
    """Direct [100] transverse momenta at kx=0, independent of surface flux quadrature."""
    angles = np.arange(256) * (2*np.pi/256)
    directions = np.column_stack((np.zeros_like(angles), np.sin(angles), np.cos(angles)))
    radius, _ = shell(directions, level)
    return float(np.pi * np.mean(radius**2))


def channels(normal, spacing, gain, **orders):
    level = spacing * OMEGA / gain
    return SPIN * projected_area(normal, level, **orders) / (2*np.pi*spacing)**2


def discrete_aperture(side, spacing, gain, full_bz=False):
    """Count [100] channels on a finite square with periodic transverse boundaries."""
    cells = round(side / (2 * spacing))
    assert np.isclose(side, 2 * spacing * cells)
    level = spacing * OMEGA / gain
    if full_bz:
        wave_numbers = np.arange(-(cells//2), cells-(cells//2))
    else:
        # E >= P |tan(q_i)| and P >= 1-E/r for every allowed physical Bloch vector.
        bound = np.arctan(level/(1-level/WILSON))
        top = int(np.floor(bound * side / (2*np.pi*spacing))) + 1
        assert top < cells/2
        wave_numbers = np.arange(-top, top+1)
    q = wave_numbers * (2*np.pi*spacing/side)
    y, z = np.meshgrid(q, q, indexing='ij')
    # Direct four-link sum at the minimum of the physical longitudinal branch (kx=0).
    k = np.stack([np.zeros_like(y), y, z], axis=-1)
    phases = k @ PORTS.T
    kinetic = np.sin(phases) @ PORTS / 4
    mass = WILSON*np.mean(1-np.cos(phases), axis=-1)
    minimum_squared = np.sum(kinetic**2, axis=-1) + mass**2
    return int(SPIN*np.sum(minimum_squared < level**2))


def check():
    rng = np.random.default_rng(106785)
    momentum = rng.uniform(-.22, .22, (75,3))
    phases = momentum @ PORTS.T
    kinetic = np.sin(phases) @ PORTS / 4
    mass = WILSON * np.sum(1-np.cos(phases), axis=1)/4
    direct = np.sqrt(np.sum(kinetic**2, axis=1) + mass**2)
    energy, slope = energy_gradient(momentum)
    assert np.allclose(energy, direct, atol=1e-15, rtol=1e-14)
    analytic_gradient = slope / energy[:,None]
    finite_grad = np.stack([(energy_gradient(momentum+v)[0] - energy_gradient(momentum-v)[0])
                             / (2e-6) for v in 1e-6*np.eye(3)], axis=-1)
    grad_error = np.max(np.abs(analytic_gradient-finite_grad))
    assert grad_error < 1e-9
    worst = SPACINGS[0] * OMEGA / min(GAINS)
    direct_projection = slab_projection_100(worst)
    projected = projected_area(NORMALS["100"], worst)
    normal_errors = {}
    for name, normal in NORMALS.items():
        basic = projected_area(normal, worst)
        fine = projected_area(normal, worst, polar_order=64, angles=128)
        normal_errors[name] = abs(fine / basic - 1)
    err = abs(projected / direct_projection - 1)
    assert max(err, max(normal_errors.values())) < 1e-10
    for gain in GAINS:
        assert discrete_aperture(19.2, .12, gain) == discrete_aperture(19.2, .12, gain, full_bz=True)
    return dict(port_symbol_error=float(np.max(abs(energy-direct))),
                energy_gradient_error=float(grad_error),
                flux_vs_transverse_count_100=err, maximum_level=worst,
                quadrature_fractional_changes_at_maximum_level=normal_errors)


def main():
    diagnostics = check()
    table = []
    continuum_density = SPIN * OMEGA**2 / (4*np.pi)
    for name, normal in NORMALS.items():
        norm = np.asarray(normal) / np.linalg.norm(normal)
        raw_factor = np.sum(abs(PORTS @ norm))/4
        for a in SPACINGS:
            flat = channels(normal, a, 1.)
            for j in GAINS:
                native = channels(normal, a, j)
                proper = j*j*native
                table.append(dict(normal=name, spacing=a, gain=j, count_per_material_area=native,
                                  count_per_proper_area=proper, flat_reference=flat,
                                  proper_over_flat=proper/flat, proper_over_continuum=proper/continuum_density,
                                  raw_cut_bonds_per_proper_area=raw_factor*j*j/a**2))
    windows = []
    for duration in [.1, 1., 2*np.pi]:
        for j in [GAINS[0], GAINS[-1]]:
            mean_j = 1 + (j-1)*np.sinc(duration/(2*np.pi))
            native = channels(NORMALS["100"], SPACINGS[-1], mean_j)
            flat = channels(NORMALS["100"], SPACINGS[-1], 1.)
            windows.append(dict(duration=duration, gain_at_center=j, mean_gain=mean_j,
                                center_proper_over_flat=native*j*j/flat,
                                continuum_prediction=(j/mean_j)**2))
    periodic = []
    a = SPACINGS[-1]
    for side in [60., 120., 240., 480.]:
        for j in GAINS:
            count = discrete_aperture(side, a, j)
            infinite = channels(NORMALS["100"], a, j)
            periodic.append(dict(material_side=side, spacing=a, gain=j, channel_count=count,
                                 proper_density=count*j*j/side**2,
                                 count_over_thermodynamic_prediction=count/(side**2*infinite)))
    result = dict(omega=OMEGA, wilson=WILSON, spin_degeneracy=SPIN,
                  continuum_count_per_proper_area=continuum_density, checks=diagnostics,
                  uniform_instantaneous=table, homogeneous_clock_windows=windows,
                  finite_transverse_periodic_aperture=periodic)
    (ROOT/'results.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    for a in SPACINGS:
        err = max(abs(r['proper_over_flat']-1) for r in table if r['spacing']==a)
        print(f"a={a:g}: largest held-out fractional change in proper density {err:.9g}")
    print("Window control", windows[-2:])


if __name__ == "__main__":
    main()
