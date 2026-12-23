"""Quick checks on the archived collective-geometry results. Run with python -B verify.py."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import entr
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
INPUTS = []


def load(name):
    INPUTS.append(name)
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def close(actual, expected, *, atol=2e-10, rtol=2e-9):
    np.testing.assert_allclose(actual, expected, atol=atol, rtol=rtol)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_protected():
    data = load("protected/results.json")
    gamma = data["model"]["gamma"]
    var = data["variance_delta_q"]
    slabs = {row["gap"]: row for row in data["slabs"]}
    for row in slabs.values():
        scalar = row["scaled_scalar_half_MI"]
        close(row["scaled_ground_lower"], scalar - row["scaled_classical_position_half_MI"])
        close(row["scaled_ground_upper"], scalar + 2 * row["scaled_one_Wilson_half_MI"])
        require(0 < row["scaled_momentum_witness"] <= row["scaled_ground_lower"]
                <= row["scaled_ground_upper"], "inconsistent information bounds")
    for separation in data["readouts"]:
        for row in separation["readings"]:
            gain2 = (1 + np.exp(-2 * gamma**2 * var) * np.cos(2 * gamma * row["strain"])) / 2
            close([row["squared_gain"], row["rms_gain"]], [gain2, np.sqrt(gain2)])
    for row in data["exact_stationary_mixed_scan"]:
        eps = row["proper_gap"]
        material_gap = row["normalized_rod"] * eps
        close(material_gap, round(material_gap))
        raw = slabs[round(material_gap)]
        close(row["true_ground_proper_bounds"],
              [raw[key] / eps**2 for key in ("scaled_ground_lower", "scaled_ground_upper")])
        close(row["mixed_state_proper_density"], raw["scaled_scalar_half_MI"] / eps**2)
        close(row["mixed_state_over_flat"], raw["scaled_scalar_half_MI"] / slabs[eps]["scaled_scalar_half_MI"])
    two = load("protected/two_sites.json")
    close(two["zero_dressing_fock_entropy_minus_gaussian"], 0)
    for row in [*two["cuts"], two["check_higher_order"]]:
        full = row["oscillator_MI"] + row["unperturbed_fermion_MI"]
        close(row["physical_full_MI"], full)
        close(row["half_excess"], (full - row["physical_matter_MI"]) / 2)
    return gamma, var


def check_common_and_strain(gamma, var):
    data = load("common/results.json")
    close(data["gamma"], gamma)
    close(data["link_variance"], var)
    close(data["bare_single_fermion_pole_weight"], np.exp(-gamma**2 * data["onsite_variance"]))
    close(data["scalar_speed"], 2 * np.sqrt(data["kappa"] / data["M"]))
    flat = np.sqrt((1 + np.exp(-2 * gamma**2 * var)) / 2)
    for row in data["strains"]:
        gain2 = (1 + np.exp(-2 * gamma**2 * var) * np.cos(2 * gamma * row["winding"])) / 2
        gain = np.sqrt(gain2) / flat
        close([row["keep_flavor_probability"], row["all_flavors_probability"],
               row["relative_gain"], row["relative_rod_price"]], [gain2, 1, gain, 1/gain])
        close(row["spectral_price_gram_diagonal"], np.full(3, gain**-2))
    for row in data["clocks"]:
        close(row["measured_ratio"], row["moving"]["rate"] / row["rest"]["rate"])
        close(row["from_flat_metric"], np.sqrt(1-row["moving"]["speed"]**2))
    strain = load("strain/results.json")
    for row in strain["checks"]:
        close(row["finite_difference"], row["analytic"])
    for row in strain["scans"]:
        close(row["clamped_fermion_speed"], 1 + strain["coupling"] * np.sin(row["mean_strain"]))
        require(np.min(row["harmonic_speeds"]) > 0, "sampled strain instability")


def check_harmonic():
    data = load("common/harmonic.json")
    probe = data["point_probe"]
    dirs = np.asarray(probe["directions"])
    width = data["periodic_bond_variance"][str(data["finite_period"])]
    gamma, strain = data["gamma"], data["strain"]
    nodes, weights = np.polynomial.hermite.hermgauss(32)

    def retained(drops):
        phases = np.atleast_1d(drops)[:,None] + np.sqrt(2*width)*nodes
        return np.cos(gamma*phases)**2 @ weights/np.sqrt(np.pi)

    def gram(x, b):
        field = lambda p: strain*p[...,0] + b*p[...,0]*p[...,1]
        drops = field(x+dirs) - field(x)
        prices = np.sqrt(retained(0)/retained(drops))
        centered = dirs - np.average(dirs, axis=0, weights=prices)
        priced = centered*prices[:,None]
        return priced.T @ priced / 4

    close(retained(probe["mean_differences"]), probe["retained_probabilities"])
    local = gram(np.asarray(probe["point"]), probe["b"])
    close(local, probe["exclusive_gram"])
    close(probe["inclusive_gram"], np.eye(3))
    for ray in probe["null_and_clock_predictions"]:
        unit = np.asarray(ray["direction"])/np.linalg.norm(ray["direction"])
        norm = unit @ local @ unit
        close([ray["exclusive_light_speed"],ray["exclusive_moving_clock"]], [norm**-.5,np.sqrt(1-.36*norm)])
    # Evaluate the predicted midpoint coefficient 4JJ'' directly from quadrature.
    gain = lambda d: np.sqrt(retained(d)[0]/retained(0)[0])
    h = .002
    j2 = (-gain(strain+2*h)+16*gain(strain+h)-30*gain(strain)
          +16*gain(strain-h)-gain(strain-2*h))/(12*h*h)
    coefficient = 4*gain(strain)*j2
    close(coefficient, data["midpoint_scalar_over_b_squared"])
    for row in data["scalar_at_origin"]:
        close(row["midpoint_exact"], coefficient*row["b"]**2)
        close(row["midpoint"]["0.25"], coefficient*row["b"]**2, rtol=2e-6)

    # Reconstruct the outgoing-star scalar at b=.05 by differencing the
    # Levi-Civita connection itself. No archived metric derivatives are used.
    b = probe["b"]
    h = .01
    axes = np.eye(3)*h
    origin = np.zeros(3)
    def connection(x):
        dg = np.array([(gram(x+e,b)-gram(x-e,b))/(2*h) for e in axes])
        lower = (dg.transpose(1,0,2) + dg.transpose(1,2,0) - dg)/2
        return np.einsum("ab,bij->aij", np.linalg.inv(gram(x,b)), lower)
    ch = connection(origin)
    dch = np.array([(connection(e)-connection(-e))/(2*h) for e in axes])
    ric = (np.einsum("kkij->ij",dch) - np.einsum("jkik->ij",dch)
           + np.einsum("kkl,lij->ij",ch,ch) - np.einsum("kjl,lik->ij",ch,ch))
    observed = np.sum(np.linalg.inv(gram(origin,b))*ric)
    source = next(row for row in data["scalar_at_origin"] if row["b"] == b)
    close(observed, source["outgoing"]["0.25"], rtol=3e-6)
    return observed


def check_elastic():
    data = load("elastic_ball/results.json")
    require(data["real_space_error"] < 1e-11, "elastic covariance mismatch")
    for row in [*data["rows"], load("elastic_ball/refined.json")]:
        radius, gap = row["radius"], row["gap"]
        edges = np.asarray(row["input_boundary_derivatives"])
        shifts = np.array([-gap/2, gap/2])
        speeds = .4*shifts + shifts**2/radius + shifts**3/(3*radius**2)
        actual = edges @ speeds
        eta = edges.sum(axis=1) / (8*np.pi*radius)
        area = -16*np.pi*radius**2/5
        close(row["area_slope"], area, rtol=1e-8)
        for key, samples in (("flat_eta", eta), ("actual_slope", actual),
                             ("area_prediction", eta*area), ("difference", actual-eta*area)):
            close(row[key]["mean"], samples.mean())
            close(row[key]["replicate_se"], samples.std(ddof=1)/np.sqrt(samples.size))
        close(row["actual_over_prediction"], actual.mean()/(eta.mean()*area))
    for row in load("elastic_ball/plane.json"):
        close(row["scaled_quantum_half_mi"], row["material_quantum_density"]*row["material_gap"]**2)
        require(0 <= row["scaled_gain_readout_half_mi"] <= row["scaled_quantum_half_mi"], "readout exceeds joint MI")
    fixed = load("elastic_ball/fixed_masks.json")
    for row in fixed["rows"]:
        close(row["volume"], 4*np.pi*fixed["radius"]**3/3)
        close(row["MI_half"], fixed["rows"][0]["MI_half"])
        close(row["material_radii"], fixed["radius"] + np.array([-.5,.5])*fixed["gap"])
    radial = load("elastic_ball/radial.json")
    for row in [*radial["partial_waves"], radial["finite_s_wave_control"]]:
        close(row["ratio"], row["actual"]/row["predicted"])
        close(row["continuum_ratio"], 1-5*(row["gap"]/row["radius"])**2/12)
    for row in radial["hyperbolic_geometry"]:
        close(row["volume"], 4*np.pi/3)
    stationary = load("elastic_ball/stationary.json")
    runs = np.array(stationary["replicate_means"])
    for index, row in enumerate(stationary["rows"]):
        change = runs[:,index] - runs[:,0]
        close(row["paired_change"], change.mean())
        close(row["paired_replicate_SE"], change.std(ddof=1)/np.sqrt(len(change)))
        close(row["volume"], 4*np.pi*stationary["R"]**3/3, rtol=1e-7)


def direct_planar_calibration(n):
    # Fourier sum of the occupied two-band projector, including the angular
    # measure for a four-spinor. Work with explicit phases instead of the solver's FFT.
    length = 160*n
    q = 2*np.pi*(np.arange(length)+.5)/length
    hop = n*(1+np.exp(-1j*q))/2
    cells = np.r_[np.arange(n//2), n+np.arange(n//2)]
    delta = cells[:,None] - cells[None,:]
    unique, inverse = np.unique(delta.ravel(), return_inverse=True)
    phases = np.exp(1j*unique[:,None]*q) / length
    indices = inverse.reshape(n,n)

    def entropy(cov):
        eigen = np.clip(np.linalg.eigvalsh(cov), 0, 1)
        return (entr(eigen) + entr(1-eigen)).sum()

    def integrand(k):
        energy = np.sqrt(k*k + abs(hop)**2)
        p00 = (1-k/energy)/2
        p01 = -hop/(2*energy)
        blocks = np.column_stack((p00,p01,p01.conj(),1-p00))
        cov = (phases @ blocks)[indices].reshape(n,n,2,2).transpose(0,2,1,3).reshape(2*n,2*n)
        return k*(2*entropy(cov[:n,:n]) - entropy(cov))/(2*np.pi)

    # Different quadrature orders from the archived plane and radial calculations.
    nodes, weights = np.polynomial.legendre.leggauss(40)
    ans = 0.
    for left, right in ((0,1),(1,6),(6,16),(16,55)):
        ks = (left+right)/2 + (right-left)*nodes/2
        ans += (right-left)/2 * sum(w*integrand(k) for w, k in zip(weights,ks))
    return ans


def check_dirac():
    sys.path.insert(0, str(HERE / "dirac_shell"))
    from standing import finite_check

    standing = load("dirac_shell/standing.json")
    measured = finite_check()
    archived = standing["fixed_mask_verification"]
    require(measured["stations"] == archived["stations"], "native torus size changed")
    for new, old in zip(measured["states"], archived["states"], strict=True):
        for key in ("theta","rms","material_ball_entropy"):
            close(new[key], old[key])
    for key in ("analytic_gain_slope","numerical_gain_slope"):
        close(measured[key], archived[key])
    q = standing["zeta"]
    angular_mean = lambda r: np.sinc(q*r/np.pi)
    vol_mean = 3*quad(lambda r: r*r*angular_mean(r), 0, 1)[0]
    surface_mean = angular_mean(1)
    close([standing["ball_average_cosine"],standing["surface_average_cosine"]], [vol_mean,surface_mean])
    for row in standing["stationary_profiles"]:
        amplitude = row["gain_cosine_slope"]
        close(row["uniform_rotation_per_unit_texture"]*row["uniform_gain_slope"] + amplitude*vol_mean, 0)
        close(row["fractional_area_slope"], -2*amplitude*(surface_mean-vol_mean))
        for bond in row["sampled_bonds"]:
            close(bond["gain_tangent"], amplitude*np.cos(row["q"]*bond["midpoint_x"]))
        require(row["largest_commutator"] < 1e-10, "standing state fails stationarity")
    band = load("dirac_shell/waveband.json")
    shell_band = load("dirac_shell/waveband_shells.json")
    close(shell_band["band_radius"], band["radius"])
    momenta = np.asarray(band["momenta"])
    amplitudes = np.asarray(band["amplitudes"])
    require(np.all(momenta > 0) and np.all(np.diff(momenta) > 0), "invalid waveband momenta")
    wave_mean = lambda r: amplitudes @ np.sinc(momenta*band["radius"]*r/np.pi)
    wave_volume_mean = 3*quad(lambda r: r*r*wave_mean(r),0,1)[0]
    wave_surface = wave_mean(1) - wave_volume_mean
    close(band["uniform_gain_offset"], -wave_volume_mean)
    close(shell_band["fractional_area_slope"], -2*wave_surface)
    best = band["measurements"][-1]
    close(best["fractional_area_slope"], -2*wave_surface)
    close(best["central_scalar_curvature_slope"], -4*(amplitudes @ momenta**2))
    close(best["uniform_gain_slope"]*best["compensating_uniform_generator"], -wave_volume_mean)
    close(band["four_orientation_area_slopes"], band["four_orientation_area_slopes"][0])
    for scan in band["measurements"]:
        require(max(scan["largest_unweighted_reflection_residual"], scan["cosine_reconstruction_max_error"])
                < 1e-10, "waveband commutator or gain reconstruction failed")
    from waveband import fixed_mask
    mask = fixed_mask()
    close(mask["fixed_entropy_nats"], band["fixed_mask_verification"]["fixed_entropy_nats"])
    close(mask["fixed_entropy_nats"][0], mask["fixed_entropy_nats"][1])
    close(mask["covariances_after_local_reflection_max_difference"], 0)
    projected_gain = {
        "standing": lambda r: .4*(angular_mean(r)-vol_mean)/(surface_mean-vol_mean),
        "waveband": lambda r: .4*(wave_mean(r)-wave_volume_mean)/wave_surface,
    }
    data = load("dirac_shell/results.json")
    scales = data["planar_scaled_eta"]
    independent_plane = direct_planar_calibration(8)
    close(independent_plane, scales["8"], atol=1e-9, rtol=1e-7)
    for row in [*data["runs"], *load("dirac_shell/standing_shells.json"), *shell_band["runs"]]:
        b, n = row["radius_over_gap"], row["cells_per_gap"]
        eta = scales[str(n)]*b*b
        close(row["flat_eta"], eta)
        entropy, area = [], []
        offsets = np.array([-1.5,-.5,.5,1.5]) / b
        for sign, side in ((-1,"minus"),(1,"plus")):
            shell = row[side]
            c = sign*row["step"]
            close(shell["c"], c)
            boundary = shell["material_shell_boundaries"]
            profile = shell.get("profile", "quadratic")
            if profile == "quadratic":
                volume = lambda a: quad(lambda r: 4*np.pi*r*r/(a+c*r*r)**3,0,1)[0]
                a = brentq(lambda a: volume(a)-4*np.pi/3,.7,1.3)
                close(volume(a), 4*np.pi/3)
                close([quad(lambda r: 1/(a+c*r*r),1,radius)[0] for radius in boundary], offsets)
                area.append(4*np.pi/(a+c)**2)
            elif profile in projected_gain:
                projected = projected_gain[profile]
                shifts = [quad(projected,1,1+d)[0] for d in offsets]
                close(boundary, 1+offsets+c*np.asarray(shifts))
                area.append(4*np.pi*(1-2*c*projected(1)))
            else:
                raise ValueError(f"unknown profile {profile}")
            entropy.append(sum(shell["shell_by_k"]))
            close(entropy[-1], shell["half_mi"])
            close(area[-1], shell["proper_area"])
        de, da = entropy[1]-entropy[0], area[1]-area[0]
        close(row["entropy_slope"], de/(2*row["step"]))
        close(row["area_slope"], da/(2*row["step"]))
        close(row["over_planar_prediction"], de/(da*eta))
    return measured["numerical_gain_slope"], independent_plane


def main():
    with threadpool_limits(limits=1):
        check_common_and_strain(*check_protected())
        curvature = check_harmonic()
        check_elastic()
        tangent, plane = check_dirac()
    print(f"PASS: {len(INPUTS)} archives, native standing-torus gain slope {tangent:.9f}, "
          f"independent planar coefficient (n=8) {plane:.10f}, outgoing rod curvature {curvature:.10f}")
    print("\n".join(sorted(INPUTS)))


if __name__ == "__main__":
    main()
