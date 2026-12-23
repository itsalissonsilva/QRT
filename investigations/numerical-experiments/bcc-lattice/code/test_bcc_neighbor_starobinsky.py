"""Run the fixed-coupling neighbor-spring BCC experiment and regenerate its figure."""
import json
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from threadpoolctl import threadpool_limits

import test_bcc_starobinsky as bcc


PRIMARY = 24


def fix_couplings():
    _, hopping = bcc.geometry(PRIMARY)
    def phase_velocity(k):
        bloch = bcc.lattice.bloch_matrix(np.array([k, 0., 0.]), J0=hopping)
        return np.linalg.eigvalsh(bloch)[-1] / k

    # Remove the leading k-squared error in the flat matter phase velocity.
    speed = (4*phase_velocity(0.0005) - phase_velocity(0.001)) / 3
    if abs(speed - 4*hopping) > 1e-10:
        raise ValueError("Flat-matter calibration disagrees with the Dirac cone")
    return speed, {"speed_matched": bcc.INERTIA*speed**2/4,
                   "elastic": bcc.STIFFNESS/14}


def incidence_checks(kappa, length=8):
    """Apply the real-space pair forces to midpoint waves of each orientation."""
    lat = bcc.model["ConnectedBCCLattice"](length, r_W=0.5)
    edges = np.arange(4*lat.N)
    starts = np.tile(np.arange(lat.N), 4)
    inc = coo_matrix((np.ones(2*len(edges)),
                      (np.r_[starts, lat.nbr.ravel()], np.r_[edges, edges])),
                     shape=(lat.N, len(edges))).tocsr()
    degree = np.asarray(inc.T @ (inc @ np.ones(len(edges)))).ravel() - 2
    if not np.all(degree == 14):
        raise ValueError("Incorrect link coordination")
    probe = np.zeros(len(edges))
    probe[0] = 1
    # For unit displacement this equals twice its added spring energy divided by kappa.
    one_edge_cost = probe @ (16*probe - inc.T @ (inc @ probe))
    checks = {}
    for direction, name in [([1, 0, 0], "axial"), ([1, 1, 0], "face_diagonal"),
                            ([1, 1, 1], "body_diagonal")]:
        q = 2*np.pi*np.array(direction)/length
        phase = np.exp(1j*(lat.edge_midpoints @ q))
        mat = np.empty((4, 4), complex)
        for a in range(4):
            field = np.zeros_like(phase)
            field[a] = phase[a]
            field = field.ravel()
            laplace = 16*field - inc.T @ (inc @ field)
            coeff = laplace.reshape(4, lat.N) * phase.conj()
            mat[:, a] = coeff.mean(axis=1)
            if np.max(abs(coeff-mat[:, a, None])) > 2e-12:
                raise ValueError("Real-space neighbor forces mixed different wavevectors")
        v = np.cos(bcc.directions @ q / 2)
        analytic = 16*np.eye(4) - 4*np.outer(v, v)
        err = np.max(abs(mat-analytic))
        if err > 2e-12:
            raise ValueError("Pair forces disagree with the Fourier line-graph Laplacian")
        checks[name] = {"eigenvalues": np.linalg.eigvalsh(mat).tolist(), "operator_error": err}
        if name == "axial":
            axial_matrix = bcc.STIFFNESS*np.eye(4) + kappa*mat
    frequency_stiffness = bcc.STIFFNESS + 4*kappa*(2*np.sin(np.pi/length))**2
    trace = bcc.time_domain_control(length, restoring_matrix=axial_matrix,
                                    spectral_stiffness=frequency_stiffness)
    return {"neighbors": int(degree[0]), "one_link_unit_cost": one_edge_cost,
            "wavevectors": checks, "time_domain": trace}


def measured_branch(grid, hopping, mode, kappa):
    qhat = 2*np.sin(np.pi*mode/len(grid))
    stiffness = bcc.STIFFNESS + 4*kappa*qhat**2
    return bcc.response(grid, hopping, mode, restoring_stiffness=stiffness)


def dispersion_comparison(rows, speed, beta, keep_poles):
    """The measured poles have already been selected independently of beta."""
    target_mass_sq = 1/(6*beta)
    compact = []
    for row in rows:
        expected = speed*np.sqrt(target_mass_sq + row["qhat"]**2)
        poles = row["poles"]
        delta = abs(np.array(poles["omega"])/expected - 1)
        weight = np.array(poles["link_weights"])
        clean = {k: v for k, v in row.items() if k not in
                 ("poles", "curvature_impulse_trace_dt_0p1")}
        clean.update(predicted_omega=expected, fractional_frequency_excess=expected/row["omega"]-1,
                     link_weight_within_one_percent=weight[delta <= 0.01].sum())
        if keep_poles:
            clean["poles"] = poles
        compact.append(clean)
    x = np.array([r["qhat"]**2 for r in compact[:3]])
    y = np.array([r["omega_squared_in_length_units"] for r in compact[:3]])
    intercept, slope = np.polynomial.polynomial.polyfit(x, y, 1)
    return {"entropy_mass": np.sqrt(target_mass_sq), "measured_gap": np.sqrt(intercept),
            "measured_slope": slope, "uniform_gap": np.sqrt(bcc.STIFFNESS/bcc.INERTIA)/speed,
            "frequency_rows": compact}


def plane_impulse(grid, hopping, kappa, first_modes):
    """Fourier inversion of the fully dressed response to one plane's velocity kick."""
    length = len(grid)
    times = np.arange(301)/100
    curvature = np.zeros((len(times), length//2 + 1))
    initial_rate = np.zeros(length//2+1)
    for mode in range(1, length//2 + 1):
        row = first_modes[mode-1] if mode <= len(first_modes) else measured_branch(grid, hopping, mode, kappa)
        poles = row["poles"]
        omega = np.array(poles["omega"])
        weights = np.array(poles["link_weights"])
        factor = 2*row["qhat"]**2/hopping
        curvature[:, mode] = factor * (np.sin(times[:, None]*omega) @ (weights/omega))
        initial_rate[mode] = factor * weights.sum()
    spatial = np.fft.irfft(curvature, n=length, axis=1)
    initial_stencil = np.zeros(length)
    initial_stencil[0] = 4/hopping
    initial_stencil[[1, -1]] = -2/hopping
    stencil_error = np.max(abs(np.fft.irfft(initial_rate, n=length)-initial_stencil))
    if stencil_error > 1e-10:
        raise ValueError("Plane impulse failed the localized initial-curvature check")
    detectors = {}
    for distance in (0, 4, 6):
        trace = spatial[:, distance]
        peak = np.argmax(abs(trace))
        detectors[str(distance)] = {"peak_abs": abs(trace[peak]), "peak_time": times[peak],
                                    "trace": trace.tolist()}
    return {"times": times.tolist(), "detectors": detectors, "initial_stencil_error": stencil_error}


def run():
    calibrated_speed, springs = fix_couplings()
    result = {"calibration_length": PRIMARY, "calibration_speed": calibrated_speed,
              "couplings": springs, "K": bcc.STIFFNESS, "M": bcc.INERTIA,
              "incidence_checks": {key: incidence_checks(k) for key, k in springs.items()},
              "sizes": {}, "plane_impulses": {}}
    for length in (16, PRIMARY, 32, 48, 64):
        grid, hopping = bcc.geometry(length)
        speed = 4*hopping
        size = {"equilibrium_hopping": hopping, "matter_speed": speed,
                "exact_uniform_gap": np.sqrt(bcc.STIFFNESS/bcc.INERTIA)/speed}
        if length <= 32:
            static = bcc.entropy_calibration(length, hopping)
            beta = static["calibrations"][0]["beta"]
            size["entropy"] = static
        else:
            static = bcc.tangent_calibration(length)
            beta = static["beta"]
            size["tangent_entropy"] = static
        size["beta"] = beta
        size["predicted_gap"] = 1/np.sqrt(6*beta)
        result["sizes"][str(length)] = size
        if length == 64:
            continue
        modes = range(1, 5) if length <= 32 else range(1, 4)
        for key, kappa in springs.items():
            rows = [measured_branch(grid, hopping, mode, kappa) for mode in modes]
            comparison = dispersion_comparison(rows, speed, beta, length == PRIMARY)
            comparison["bare_slope"] = 4*kappa/(bcc.INERTIA*speed**2)
            size[key] = comparison
            if length == PRIMARY:
                result["plane_impulses"][key] = plane_impulse(grid, hopping, kappa, rows)
        if length == PRIMARY:
            size["null_cut"] = bcc.null_defect(grid, hopping, 2)
            baseline = [measured_branch(grid, hopping, mode, 0.) for mode in modes]
            size["no_neighbors"] = dispersion_comparison(baseline, speed, beta, False)
            result["plane_impulses"]["no_neighbors"] = plane_impulse(grid, hopping, 0., baseline)
        print(f"L={length} beta={beta:.7f} matched gap={size['speed_matched']['measured_gap']:.7f} "
              f"slope={size['speed_matched']['measured_slope']:.7f}", flush=True)
    return result


def plot(result):
    from matplotlib import pyplot as plt

    primary = result["sizes"][str(PRIMARY)]
    fig, (disp, pulse) = plt.subplots(1, 2, figsize=(10.0, 3.9), layout="constrained")
    x = np.linspace(0, 1.02, 100)
    disp.plot(x, primary["predicted_gap"]**2+x, color="#272733", label="Entropy prediction")
    series = [("speed_matched", "Speed-matched springs", "#21618a", "o"),
              ("elastic", "Static-cost springs", "#aa541b", "s"),
              ("no_neighbors", "No neighbor springs", "#72787a", "^")]
    for key, label, color, marker in series:
        rows = primary[key]["frequency_rows"]
        disp.plot([row["qhat"]**2 for row in rows],
                  [row["omega_squared_in_length_units"] for row in rows],
                  color=color, marker=marker, markersize=4, linestyle="--", label=label)
        data = result["plane_impulses"][key]
        pulse.plot(data["times"], data["detectors"]["4"]["trace"], color=color, label=label)
    disp.set(xlabel=r"Lattice momentum squared $\hat q^2$", ylabel=r"$(\omega/c)^2$",
             title="Dispersion at L = 24")
    pulse.set(xlabel="Time (lattice units)", ylabel="Curvature per unit velocity kick",
              title="Response four planes from the impulse")
    for ax in (disp, pulse):
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", alpha=0.22)
        ax.legend(frameon=False, fontsize=8)
    target = bcc.ROOT / "bcc-lattice/reports/QRT_BCC_neighbor_Starobinsky_test.png"
    fig.savefig(target, dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        results = run()
    folder = Path(__file__).resolve().parents[1] / "data"
    (folder / "bcc_neighbor_starobinsky_test.json").write_text(
        json.dumps(results, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    plot(results)
