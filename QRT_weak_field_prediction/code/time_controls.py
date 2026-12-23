"""Independent real-space, time-domain and polarization controls for the frozen harmonic model."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import coo_matrix, eye
from scipy.sparse.linalg import spsolve

from source import addition_energy, symbol


ROOT = Path(__file__).resolve().parents[1]


def periodic_springs(L, onsite, spring):
    """Each +axis edge enters once. Its two incidence entries carry opposite signs."""
    grid = np.arange(L**3).reshape((L,) * 3)
    tail = np.tile(grid.ravel(), 3)
    head = np.concatenate([np.roll(grid, -1, axis=i).ravel() for i in range(3)])
    rows = np.arange(tail.size)
    incidence = coo_matrix(
        (np.tile([-1., 1.], tail.size),
         (np.repeat(rows, 2), np.column_stack((tail, head)).ravel())),
        shape=(tail.size, grid.size),
    ).tocsr()
    stiffness = (onsite * eye(grid.size) + spring * (incidence.T @ incidence)).tocsr()
    return stiffness, tail, head


def static_control(spec, onsite, spring):
    L, a, g = (spec[k] for k in ("L", "a", "coupling"))
    matrix, tail, head = periodic_springs(L, onsite, spring)
    force = np.zeros(L**3)
    force[0] = -g
    x = spsolve(matrix, force)
    stiffness, mass = symbol(L, a)
    transform_x = (-g * np.fft.ifftn(1/stiffness).real).ravel()
    error_in_x = float(np.max(np.abs(x - transform_x)))
    local = .5 * onsite * x**2
    half_edge_energy = .25 * spring * (x[head] - x[tail])**2
    np.add.at(local, tail, half_edge_energy)
    np.add.at(local, head, half_edge_energy)
    local[0] += spec["energy"] + g*x[0]
    global_energy = float(.5*x @ (matrix @ x) - force @ x + spec["energy"])
    exact_excess = spec["energy"] + g*x[0]/2
    fft_energy = addition_energy(spec).ravel()
    output = {
        "sites": L**3, "undirected_bonds": len(tail),
        "static_force_norm": float(np.linalg.norm(force)),
        "real_space_force_residual_max": float(np.max(np.abs(matrix @ x-force))),
        "direct_vs_fft_x_max_abs": error_in_x,
        "direct_vs_calibration_local_energy_max_abs": float(np.max(np.abs(local-fft_energy))),
        "native_minimum_energy": global_energy, "pinned_displacement": float(x[0]),
        "local_energy_sum": float(local.sum()), "calibration_energy_sum": float(fft_energy.sum()),
        "absolute_total_error_vs_completed_square": abs(global_energy-exact_excess),
        "total_excess_away_from_origin": float(local[1:].sum()),
    }
    assert max(output[k] for k in ("real_space_force_residual_max", "direct_vs_fft_x_max_abs",
               "direct_vs_calibration_local_energy_max_abs", "absolute_total_error_vs_completed_square")) < 1e-12
    return output, matrix, force, stiffness, mass


def integrate_lattice(matrix, mass, force, end, times):
    n = matrix.shape[0]

    def rhs(t, state):
        return np.concatenate((state[n:], (force(t) - matrix @ state[:n])/mass))

    fit = solve_ivp(rhs, (0., end), np.zeros(2*n), method="DOP853",
                    rtol=2e-11, atol=2e-13, t_eval=times, max_step=.17)
    if not fit.success:
        raise RuntimeError(fit.message)
    return fit.y[:n], fit.y[n:]


def step_control(matrix, force, stiffness, mass):
    """A single impulse-site step projects on every allowed spatial mode, including zero."""
    times = np.linspace(0., 25., 151)
    positions, velocities = integrate_lattice(matrix, mass, lambda t: force, times[-1], times)
    force_k = np.fft.fftn(force.reshape(stiffness.shape))
    omega = np.sqrt(stiffness/mass)
    t = times.reshape((1, 1, 1, -1))
    static_k = (force_k/stiffness)[..., None]
    phase = omega[..., None]*t
    x_exact = np.fft.ifftn(static_k*(1-np.cos(phase)), axes=(0, 1, 2)).real.reshape(positions.shape)
    v_exact = np.fft.ifftn(static_k*omega[..., None]*np.sin(phase), axes=(0, 1, 2)).real.reshape(velocities.shape)
    eq = spsolve(matrix, force)
    rel = positions-eq[:, None]
    energy = .5*(mass*np.sum(velocities**2, axis=0)+np.sum(rel*(matrix@rel), axis=0))
    out = {
        "time_end": float(times[-1]), "sample_count": len(times),
        "max_position_error": float(np.max(np.abs(positions-x_exact))),
        "max_velocity_error": float(np.max(np.abs(velocities-v_exact))),
        "excitation_energy_above_displaced_ground": float(energy[0]),
        "max_relative_excitation_energy_drift": float(np.max(np.abs(energy/energy[0]-1))),
    }
    assert out["max_position_error"] < 1e-9 and out["max_velocity_error"] < 1e-9
    assert out["max_relative_excitation_energy_drift"] < 1e-8
    return out


def ramp_control(matrix, stiffness, mass, g):
    """Solve the full real-space ODE for the cosine Fourier mode driven by a half-cosine ramp."""
    L = stiffness.shape[0]
    mode = np.broadcast_to(np.cos(2*np.pi*np.arange(L)/L)[:, None, None], (L,)*3).ravel()
    force = -g*mode
    norm = mode @ mode
    d = stiffness[1, 0, 0]
    w = np.sqrt(d/mass)
    equilibrium = -g/d
    period = 2*np.pi/w
    runs = []
    for n in (1, 2, 4):
        T = n*period
        v = np.pi/T
        end = T+2*period
        times = np.concatenate((np.linspace(0, T, 81), np.linspace(T, end, 101)[1:]))
        q, p = integrate_lattice(matrix, mass, lambda t: force*(.5*(1-np.cos(v*t)) if t<T else 1.),
                                 end, times)
        q_mode = mode @ q/norm
        v_mode = mode @ p/norm
        exact = np.zeros_like(times)
        exact_v = np.zeros_like(times)
        inside = times <= T
        t = times[inside]
        exact[inside] = -g/(2*mass)*((1-np.cos(w*t))/w**2-(np.cos(v*t)-np.cos(w*t))/(w**2-v**2))
        exact_v[inside] = -g/(2*mass)*(np.sin(w*t)/w-(-v*np.sin(v*t)+w*np.sin(w*t))/(w**2-v**2))
        delta = times[~inside]-T
        dq, dv = exact[inside][-1]-equilibrium, exact_v[inside][-1]
        exact[~inside] = equilibrium+dq*np.cos(w*delta)+dv*np.sin(w*delta)/w
        exact_v[~inside] = -w*dq*np.sin(w*delta)+dv*np.cos(w*delta)
        after = times >= T
        residual = np.hypot(q_mode[after]-equilibrium, v_mode[after]/w)/abs(equilibrium)
        expected = 1/(4*n*n-1)
        row = {
            "switch_length_periods": n, "switch_length": float(T), "mode_frequency": float(w),
            "max_mode_position_error": float(np.max(np.abs(q_mode-exact))),
            "max_mode_velocity_error": float(np.max(np.abs(v_mode-exact_v))),
            "max_other_mode_position_abs": float(np.max(np.abs(q-mode[:, None]*q_mode))),
            "residual_amplitude_fraction_analytic": expected,
            "residual_amplitude_fraction_measured": float(residual.mean()),
            "residual_amplitude_max_abs_error_over_next_two_periods": float(np.max(np.abs(residual-expected))),
        }
        assert max(row[k] for k in ("max_mode_position_error", "max_mode_velocity_error",
                   "max_other_mode_position_abs", "residual_amplitude_max_abs_error_over_next_two_periods")) < 1e-8
        runs.append(row)
    return runs


def dipoles(stiffness, mass):
    ky, my = 4., 1.
    cases = []
    for mode in ((0, 0, 0), (1, 0, 0)):
        d = stiffness[mode]
        for h in (0., .6):
            k2 = np.array([[d, h], [h, ky]])
            masses = np.diag([mass, my])
            invroot = np.diag([1/np.sqrt(mass), 1/np.sqrt(my)])
            squared, eigenvectors = np.linalg.eigh(invroot @ k2 @ invroot)
            strengths = eigenvectors[0]**2/mass
            assert min(squared)>0
            error = 0.
            for z in (.25+.1j, 1.25+.2j, 2.75+.15j):
                projected = np.linalg.inv(k2-z*z*masses)[0, 0]
                spectral = np.sum(strengths/(squared-z*z))
                eliminated = 1/(d-mass*z*z-h*h/(ky-my*z*z))
                error = max(error, abs(projected-spectral), abs(projected-eliminated))
            static_sus = np.linalg.inv(k2)[0, 0]
            assert abs(1/static_sus-(d-h*h/ky)) < 1e-12
            assert abs(sum(strengths)-1/mass) < 1e-12 and error < 1e-12
            cases.append({
                "mode": list(mode), "mixing": h, "dipole_stiffness": ky, "dipole_mass": my,
                "bare_x_stiffness": float(d), "relaxed_static_x_stiffness": float(1/static_sus),
                "static_chi_xx": float(static_sus), "normal_mode_frequencies": np.sqrt(squared).tolist(),
                "X_oscillator_strengths": strengths.tolist(),
                "complex_residues_at_positive_frequency": (-strengths/(2*np.sqrt(squared))).tolist(),
                "max_complex_resolvent_difference": float(error),
            })
    return cases


def main():
    protocol = json.loads((ROOT/"protocol.json").read_text(encoding="utf-8"))
    spec = dict(protocol["principal"], L=6, a=1.)
    a = spec["a"]
    stat, matrix, force, stiffness, mass = static_control(
        spec, protocol["K_density"]*a**3, protocol["gradient_stiffness"]*a)
    data = {
        "settings": {k: spec[k] for k in ("L", "a", "energy", "coupling")},
        "interpretation": "Independent finite-volume controls, outside the principal measurement.",
        "static_localized_particle": stat,
        "localized_step": step_control(matrix, force, stiffness, mass),
        "adiabatic_single_mode": ramp_control(matrix, stiffness, mass, spec["coupling"]),
        "dipole_on_off": dipoles(stiffness, mass),
    }
    out = ROOT/"results"/"time_controls.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(data, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
