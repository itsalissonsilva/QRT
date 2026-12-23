"""Read-only checks of the archived principal run, chronologically and numerically."""

from datetime import datetime
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.fft import irfftn, rfftn
from scipy.linalg import eigvalsh
from scipy.special import xlogy

from dynamics import run_native
from source import position_weights


ROOT = Path(__file__).resolve().parents[1]
AXES = (0, 1, 2)


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def same(x, y, label, atol=2e-13, rtol=2e-11):
    np.testing.assert_allclose(x, y, rtol=rtol, atol=atol, err_msg=label, equal_nan=False)


def check_file(path, expected):
    content = (ROOT / path).read_bytes()
    if path == "docs/feasibility.md":
        # Restore only the moved link targets before comparing with the frozen bytes.
        for current, original in (
            (b'(../../../../research-history/working-papers/wp-x-common-realization/FROZEN_MODEL_v1.md)', b'(../../WP-X_common_physical_realization/FROZEN_MODEL_v1.md)'),
            (b'(../../../../manuscripts/geometry-of-relationships/sections/s8_realizations.tex)', b'(../../QRT_manuscript_v2/sections/s8_realizations.tex)'),
            (b'(../../../../research-history/audits/QRT_results_synthesis_2026-12-01.md)', b'(../../reports/QRT_results_synthesis_2026-12-01.md)'),
            (b'(../../../../research-history/audits/QRT_microscopic_entropy_dynamics_audit.md)', b'(../../reports/QRT_microscopic_entropy_dynamics_audit.md)'),
            (b'(../../../../manuscripts/geometry-of-relationships/sections/s3_geometry.tex)', b'(../../QRT_manuscript_v2/sections/s3_geometry.tex)'),
            (b'(../../../../manuscripts/geometry-of-relationships/sections/s7_gravity.tex)', b'(../../QRT_manuscript_v2/sections/s7_gravity.tex)'),
        ):
            require(current in content, "Missing study link in the feasibility note")
            content = content.replace(current, original)
    actual = hashlib.sha256(content).hexdigest()
    require(actual == expected, f"SHA-256 mismatch for {path}")


def check_manifest(protocol, record, measurement):
    for name, sha in record["inputs_sha256"].items():
        check_file(name, sha)
    check_file("freeze/prediction.npz", record["fields_sha256"])
    check_file("freeze/record.json", measurement["frozen_record_sha256"])
    check_file("results/principal_fields.npz", measurement["fields_sha256"])
    times = [datetime.fromisoformat(s) for s in (record["created_utc"], measurement["freeze_utc"],
             measurement["started_utc"], measurement["completed_utc"])]
    require(times[0] == times[1] < times[2] <= times[3], "Invalid recorded freeze/readout order")
    for key, field in [("prior", "entropy_prior"), ("principal", "principal"),
                       ("acceptance", "acceptance")]:
        require(record[key] == protocol[field], f"Frozen {key} differs from protocol")
    return (times[2] - times[0]).total_seconds()


def independent_source(p, protocol):
    """Use the static lattice Green function and sum each forward bond into both endpoints."""
    size, a, g = p["L"], p["a"], p["coupling"]
    shape = (size,) * 3
    n = np.arange(size)
    centers = np.asarray(p["center_fraction"]) * size
    coords = [((n-center+size/2) % size - size/2)*a for center in centers]
    x, y, z = np.meshgrid(*coords, indexing="ij", sparse=True)
    angle = np.deg2rad(p["angle_deg"])
    rotated = (np.cos(angle)*x+np.sin(angle)*y, np.cos(angle)*y-np.sin(angle)*x, z)
    weights = np.exp(-sum((v/w)**2 for v, w in zip(rotated, p["widths"]))/2)
    weights /= weights.sum()
    charge = p["probability"] * weights
    uniform = np.full(shape, p["probability"]/size**3)
    same(charge.sum(), p["probability"], "total particle charge", atol=1e-15)
    same(charge.sum(), uniform.sum(), "matched total background charge", atol=1e-15)

    ks = np.meshgrid(np.fft.fftfreq(size)*2*np.pi, np.fft.fftfreq(size)*2*np.pi,
                     np.fft.rfftfreq(size)*2*np.pi, indexing="ij", sparse=True)
    spring = protocol["gradient_stiffness"]*a
    onsite = protocol["K_density"]*a**3
    stiffness = onsite + 2*spring*sum(1-np.cos(k) for k in ks)
    shift = irfftn(-g/stiffness, s=shape, axes=AXES)
    energy = onsite*shift**2/2
    for axis in AXES:
        bond = spring*(np.roll(shift, -1, axis) - shift)**2/2
        energy += (bond + np.roll(bond, 1, axis))/2
    energy[0, 0, 0] += p["energy"] + g*shift[0, 0, 0]
    dressed = p["energy"] + g*shift[0, 0, 0]/2
    same(energy.sum(), dressed, "single-impurity dressed addition energy")
    localized = irfftn(rfftn(charge) * rfftn(energy), s=shape, axes=AXES)
    background = uniform*dressed
    same(localized.sum(), background.sum(), "matched total excess energy")
    rho = (localized-background)/a**3
    same(rho.sum()*a**3, 0, "integrated density contrast", atol=5e-15)
    k2 = sum(k**2 for k in ks)/a**2
    return weights, rho, dressed*p["probability"], stiffness, k2


def check_entropy(p, protocol, stiffness):
    saved = read_json("results/entropy.json")
    size, a = p["L"], p["a"]
    shape = (size,)*3
    mass = protocol["M_density"]*a**3
    kernel = np.sqrt(mass*stiffness)
    q = irfftn(0.5/kernel, s=shape, axes=AXES)
    mom = irfftn(0.5*kernel, s=shape, axes=AXES)
    same(q[0, 0, 0], saved["reference_variance_X"], "vacuum variance")
    for dims in [(4, 4, 4), (2, 4, 8), (2, 8, 4)]:
        sites = np.indices(dims).reshape(3, -1)
        diffs = tuple(s[:, None] - s[None, :] for s in sites)
        # Congruence by the positive square root of the momentum covariance.
        momenta, vec = np.linalg.eigh(mom[diffs])
        root = (vec*np.sqrt(momenta)) @ vec.T
        occupation = np.sqrt(eigvalsh(root @ q[diffs] @ root)) - 0.5
        require(occupation.min() >= -1e-12, "Vacuum uncertainty bound failed")
        occupation = np.maximum(occupation, 0)
        entropy = np.sum((1+occupation)*np.log1p(occupation)-xlogy(occupation, occupation))
        cut_count = 2*(dims[0]*dims[1] + dims[1]*dims[2] + dims[2]*dims[0])
        area = a**2*cut_count
        eta = (entropy + cut_count*np.log(2))/area
        saved_region = saved["regions"]["x".join(map(str, dims))]
        same(entropy, saved_region["oscillator_entropy"], "oscillator entropy", atol=2e-11)
        same(eta, saved_region["eta_cut"], "cut entropy/area")
        if dims == (protocol["entropy_prior"]["reference_block_side"],)*3:
            same(eta, protocol["entropy_prior"]["eta_cut"], "frozen entropy prior")
            same(1/(4*eta), protocol["entropy_prior"]["G_cut"], "frozen coupling")


def check_fields(protocol, record, measurement):
    p, prior = record["principal"], record["prior"]
    weights, rho, energy, stiffness, k2 = independent_source(p, protocol)
    same(energy, record["added_energy"], "recorded added energy")
    check_entropy(p, protocol, stiffness)
    native_weights = position_weights(p)
    same(weights, native_weights, "independently constructed preparation")
    native = run_native(native_weights, p["a"], p["probability"], p["coupling"], protocol["nu"])
    for key in ["s_uniform", "uniform_gap", "variance"]:
        same(native[key], measurement[key], key)
    same(native["s"].mean(), native["s_uniform"], "matched uniform readout")

    G = prior["G_cut"]
    curvature = 16*np.pi*G*rho
    poisson = np.zeros(k2.shape, dtype=complex)
    np.divide(-4*np.pi*G*rfftn(rho), k2, where=k2 > 0, out=poisson)
    potential = irfftn(poisson, s=rho.shape, axes=AXES)
    with np.load(ROOT/"freeze/prediction.npz") as frozen, np.load(ROOT/"results/principal_fields.npz") as saved:
        for key, value in {"rho": rho, "R": curvature, "Phi": potential, "Psi": potential,
                           "lensing": 2*potential}.items():
            same(value, frozen[key], f"independent frozen {key}")
        for pred, key in [("rho", "rho"), ("R_pred", "R"), ("phi_pred", "Phi")]:
            np.testing.assert_array_equal(saved[pred], frozen[key])
        for key in ["R", "Phi", "Psi", "s", "volume"]:
            same(native[key], saved[key], f"native principal {key}")
    peak = np.unravel_index(np.argmax(rho), rho.shape)
    require(tuple(record["peak_index"]) == peak, "Source peak moved")
    for key, val in [("rho_peak", rho[peak]), ("R_at_peak", curvature[peak]),
                     ("Phi_at_peak", potential[peak]), ("peak_abs_Phi", np.abs(potential).max())]:
        same(record[key], val, key)
    return native, rho, curvature, potential, peak


def check_outcome(record, native, rho, curvature, potential, peak):
    limits = record["acceptance"]
    acceptance = {"weak": np.max(np.abs(potential)) < limits["weak_field_max_abs_predicted_potential"],
                  "central_curvature_sign": native["R"][peak] > 0,
                  "central_Ramsey_sign": native["Phi"][peak] < 0}
    comparison = read_json("results/comparison.json")["principal"]
    for key, target, label in [("R", curvature, "curvature"), ("Phi", potential, "clock"),
                               ("Psi", potential, "rods")]:
        observed = native[key].ravel()
        expected = target.ravel()
        norms = np.linalg.norm(observed), np.linalg.norm(expected)
        relative = np.linalg.norm(observed-expected)/norms[1]
        cosine = np.dot(observed/norms[0], expected/norms[1])
        metrics = comparison["field_tests"][key]
        for name, value in [("relative_L2_error", relative), ("profile_cosine", cosine),
                            ("norm_ratio", norms[0]/norms[1])]:
            same(value, metrics[name], f"{label} {name}")
        if key in ("R", "Phi"):
            acceptance[label+"_magnitude"] = relative <= limits["relative_L2_error_max"]
            acceptance[label+"_profile"] = cosine >= limits["normalized_profile_cosine_min"]
        print(f"{key}: relative L2 error {relative:.10g}, profile cosine {cosine:.10g}")
    G = record["prior"]["G_cut"]
    modes = limits["low_modes"]
    require([row["mode"] for row in comparison["modes"]] == modes, "Comparison modes changed")
    p = record["principal"]
    source = np.fft.fftn(rho)
    for key, label in [("R", "curvature"), ("Phi", "clock"), ("Psi", "rods")]:
        fourier = np.fft.fftn(native[key])
        couplings = []
        for mode, row in zip(modes, comparison["modes"]):
            i = tuple(mode)
            q2 = np.dot(mode, mode)*(2*np.pi/(p["a"]*p["L"]))**2
            factor = 1/(16*np.pi) if key == "R" else -q2/(4*np.pi)
            value = factor*(fourier[i]/source[i]).real
            same(value, row["G_"+key], f"mode coupling {key} {i}")
            couplings.append(value)
        if key in ("R", "Phi"):
            acceptance[f"all_{label}_modes"] = np.all(
                np.abs(np.asarray(couplings)/G-1) <= limits["coupling_relative_error_max_each"]
            )
    require(acceptance == comparison["acceptance"], "Published acceptance classifications differ")
    passed = {name for name, ok in acceptance.items() if ok}
    require(passed == {"weak", "central_curvature_sign", "central_Ramsey_sign"},
            "The archived sign, magnitude, profile, or Fourier-mode verdict changed")


def main():
    record = read_json("freeze/record.json")
    measurement = read_json("results/first_measurement.json")
    protocol = read_json("protocol.json")
    lead = check_manifest(protocol, record, measurement)
    fields = check_fields(protocol, record, measurement)
    check_outcome(record, *fields)
    print(f"Recorded prediction predates the first run by {lead:.6f} s.")
    print("Verified archived hashes, matched source charge/energy, vacuum prior, fields and principal verdicts.")


if __name__ == "__main__":
    main()
