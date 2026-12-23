"""Equal-energy sources and material/protocol interventions on the frozen reference grid."""
import json
from pathlib import Path

import numpy as np
from threadpoolctl import threadpool_limits

from compare import overlap
from dynamics import run_native
from entropy import covariances, even_box_entropy
from geometry import geometry, face_area
from measure import require_freeze
from source import density, external_fields, position_weights

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("R", "Phi", "Psi")


def fractional_difference(first, second):
    return float(np.linalg.norm(first-second)/np.linalg.norm(second))


def mode_couplings(obs, rho, a, modes):
    density_modes = np.fft.fftn(rho)
    curvature = np.fft.fftn(obs["R"])
    clock = np.fft.fftn(obs["Phi"])
    out = []
    for mode in modes:
        index = tuple(mode)
        wavevec = 2*np.pi*np.asarray(mode)/(len(rho)*a)
        out.append({"mode": mode, "G_R": float((curvature[index]/(16*np.pi*density_modes[index])).real),
                    "G_Phi": float((-(wavevec@wavevec)*clock[index]/(4*np.pi*density_modes[index])).real)})
    return out


def source_control(params, energy_target, prior, nu, onsite=1., mass=1., gradient=1.,
                   protocol="single"):
    """Give every species the principal dressed energy using an independent one-impurity offset."""
    p = params.copy()
    probability, a = p["probability"], p["a"]
    _, original_energy = density(p, onsite, gradient)
    p["energy"] += (energy_target-original_energy)/probability
    rho, energy = density(p, onsite, gradient)
    np.testing.assert_allclose(energy, energy_target, rtol=0, atol=1e-14)
    weights = position_weights(p)
    obs = run_native(weights, a, probability, p["coupling"], nu, onsite, mass, gradient, protocol)
    predicted_R, predicted_phi = external_fields(rho, a, prior)
    predictions = {"R": predicted_R, "Phi": predicted_phi, "Psi": predicted_phi}
    peak = np.unravel_index(np.argmax(rho), rho.shape)
    reference = np.zeros((4, 4, 4))
    R_empty = float(geometry(reference, a, nu, protocol)["R"][0, 0, 0])
    R_uniform = float(geometry(reference+obs["s_uniform"], a, nu, protocol)["R"][0, 0, 0])
    face_ratio = float(face_area(reference, 0, 0, a, nu, protocol)/(16*a*a))
    kernels = covariances(p["L"], mass*a**3, onsite*a**3, gradient*.25*a)
    entropy = even_box_entropy(kernels, (4, 4, 4))+96*np.log(2)
    # Alternate service has different calibrated face area even in the empty reference.
    # Report each control's separate regional diagnostic without replacing the frozen prior.
    rec = {"coupling": p["coupling"], "bare_source_energy": p["energy"],
           "total_dressed_source_energy": energy, "oscillator_K_scale": onsite,
           "oscillator_gradient_scale": gradient, "oscillator_M_scale": mass,
           "service": protocol, "widths": p["widths"], "angle_deg": p["angle_deg"],
           "empty_R": R_empty, "uniform_mixture_R": R_uniform, "empty_square_area_ratio": face_ratio,
           "reference_4_box_entropy_nats": entropy, "control_4_box_G_cut": 96*a*a*face_ratio/(4*entropy),
           "peak_index": [int(i) for i in peak], "peak_density": float(rho[peak]),
           "R_pred_at_peak": float(predicted_R[peak]), "Phi_pred_at_peak": float(predicted_phi[peak]),
           "uniform_oscillator_gap": obs["uniform_gap"], "variance_X": obs["variance"],
           "fields": {}}
    for key in FIELDS:
        field = obs[key]
        rec["fields"][key] = {"at_density_peak": float(field[peak]), "max_abs": float(np.max(np.abs(field))),
                              "L2_norm": float(np.linalg.norm(field)),
                              "predicted_peak_ratio": float(field[peak]/predictions[key][peak]),
                              **overlap(field, predictions[key])}
    return rec, rho, weights, obs


def equal_wavenumber(weights, obs, density_field, a):
    """Remove prepared source shape to compare transfer in two directions at the same |k|."""
    modes = [(3, 0, 0), (2, 2, 1)]
    w, rho = np.fft.fftn(weights), np.fft.fftn(density_field)
    R, phi = np.fft.fftn(obs["R"]), np.fft.fftn(obs["Phi"])
    samples = []
    for mode in modes:
        k = 2*np.pi*np.asarray(mode)/(len(weights)*a)
        lattice_k2 = np.sum((2*np.sin(k*a/2)/a)**2)
        samples.append({"mode": list(mode), "k_squared": float(k@k),
                        "lattice_k_squared": float(lattice_k2), "phi_per_position_weight": float((phi[mode]/w[mode]).real),
                        "phi_per_energy_density": float((phi[mode]/rho[mode]).real),
                        "R_per_energy_density": float((R[mode]/rho[mode]).real)})
    first, second = samples
    ratios = {key: second[key]/first[key] for key in
              ("phi_per_position_weight", "phi_per_energy_density", "R_per_energy_density")}
    ratios["continuum_isotropic_transfer"] = 1.
    ratios["linear_discrete_elastic_phi_per_weight"] = (
        (1+.25*first["lattice_k_squared"])/(1+.25*second["lattice_k_squared"]))
    return {"samples": samples, "second_over_first": ratios}


def quarter_turn(field, center):
    """Active positive right-angle rotation about the source centre on the cubic torus."""
    x, y = np.ogrid[:len(field), :len(field)]
    i, j = center[:2]
    return field[(i+y-j) % len(field), (j-x+i) % len(field), :]


def main():
    frozen = require_freeze()
    spec = json.loads((ROOT/"protocol.json").read_text())
    p, ctrl, prior = frozen["principal"], spec["controls"], frozen["prior"]["G_cut"]
    target_energy, nu = frozen["added_energy"], spec["nu"]
    g_plus, g_minus, neutral = ctrl["species_couplings"]
    scales = ctrl["mass_scales"]
    double = ctrl["common_K_kappa_M_energy_rescale"]
    variations = {
        "principal": ({"coupling": g_plus}, {}),
        "negative_species": ({"coupling": g_minus}, {}),
        "neutral_species": ({"coupling": neutral}, {}),
        "shape": ({"widths": ctrl["same_energy_profile_widths"]}, {}),
        "rotation_45": ({"angle_deg": ctrl["rotation_degrees"]}, {}),
        "rotation_90_diagnostic": ({"angle_deg": 90.}, {}),
        "half_g": ({"coupling": g_plus*ctrl["source_factor"]}, {}),
        "twice_onsite_K": ({}, {"onsite": ctrl["stiffness_scale"]}),
        "half_mass": ({}, {"mass": scales[0]}), "twice_mass": ({}, {"mass": scales[1]}),
        "twice_harmonic_H": ({}, {"onsite": double, "mass": 1/double, "gradient": double}),
        "double_service": ({}, {"protocol": "double"}),
    }
    rows, saved = {}, {}
    for name, (source_change, crystal_change) in variations.items():
        row, rho, weights, obs = source_control(dict(p, **source_change), target_energy, prior, nu, **crystal_change)
        if name == "principal":
            with np.load(ROOT/"results/principal_fields.npz") as original:
                for key in FIELDS:
                    np.testing.assert_allclose(obs[key], original[key], rtol=0., atol=5e-14)
                np.testing.assert_allclose(rho, original["rho"], atol=1e-15, rtol=0.)
            base_rho, base_obs = rho, obs
        row["density_relative_L2_to_principal"] = fractional_difference(rho, base_rho)
        row["fixed_modes"] = mode_couplings(obs, rho, p["a"], spec["acceptance"]["low_modes"])
        row["all_modes_within_frozen_G_tolerance"] = all(
            abs(mode[key]/prior-1) <= spec["acceptance"]["coupling_relative_error_max_each"]
            for mode in row["fixed_modes"] for key in ("G_R", "G_Phi"))
        for key in FIELDS:
            row["fields"][key]["L2_relative_to_principal_norm"] = float(np.linalg.norm(obs[key])/np.linalg.norm(base_obs[key]))
        if name in ("principal", "rotation_45", "rotation_90_diagnostic"):
            row["matched_wavenumber"] = equal_wavenumber(weights, obs, rho, p["a"])
        if name in ("negative_species", "neutral_species", "rotation_90_diagnostic"):
            saved[name] = (rho, obs)
        rows[name] = row
    neg_rho, neg_obs = saved["negative_species"]
    _, neutral_obs = saved["neutral_species"]
    rotate_rho, rotate_obs = saved["rotation_90_diagnostic"]
    peak = rows["principal"]["peak_index"]
    diagnostics = {"opposite_species_density_max_abs_difference": float(np.max(np.abs(base_rho-neg_rho))),
                   "opposite_species_even_residual_L2_relative_to_positive": {
                       key: fractional_difference(-neg_obs[key], base_obs[key]) for key in FIELDS},
                   "neutral_max_abs": {key: float(np.max(np.abs(neutral_obs[key]))) for key in FIELDS},
                   "quarter_turn_covariance_relative_L2": {"density": fractional_difference(
                       rotate_rho, quarter_turn(base_rho, peak)), **{key: fractional_difference(
                       rotate_obs[key], quarter_turn(base_obs[key], peak)) for key in FIELDS}}}
    assert diagnostics["opposite_species_density_max_abs_difference"] < 1e-14
    assert max(diagnostics["neutral_max_abs"].values()) < 1e-12
    out = {"reference_G_cut": prior, "compared_at_energy": target_energy,
           "matched_by": "independent isolated-particle rest-energy offset; probability held fixed",
           "control_specs": rows, "cross_checks": diagnostics}
    (ROOT/"results/source_controls.json").write_text(json.dumps(out, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    for name, row in rows.items():
        print(name, *(float(row["fields"][key]["at_density_peak"]) for key in FIELDS),
              float(row["fields"]["R"]["norm_ratio"]), float(row["fields"]["Phi"]["norm_ratio"]))
    print(json.dumps(diagnostics, indent=2))


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        main()
