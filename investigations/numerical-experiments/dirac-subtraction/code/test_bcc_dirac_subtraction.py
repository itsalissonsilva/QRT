"""Subtract the Dirac logarithm at the flat-band Wilson scale and test the BCC gaps."""
import argparse
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from threadpoolctl import threadpool_limits

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "bcc-lattice" / "code"))
import test_bcc_long_wavelength as wave


SOURCE = wave.DATA / "bcc_long_wavelength_test.json"
RESULT = Path(__file__).resolve().parents[1] / "data" / "bcc_dirac_subtraction_test.json"
FIGURE = Path(__file__).resolve().parents[1] / "reports" / "QRT_BCC_Dirac_subtraction.png"
EXTRA_SIZES = (512, 768)
DENSITY_SIZE = 256


def flat_wilson_scale():
    """Use unit hopping: the positive band energy and cone velocity scale together."""
    lat = wave.bcc.lattice
    directions = wave.bcc.directions
    axial_tangent = np.tensordot(directions[:, 0] @ directions, wave.bcc.alpha, axes=1)
    band_slope = float(np.linalg.eigvalsh(axial_tangent)[-1])

    def positive_energy(k):
        return float(np.linalg.eigvalsh(lat.bloch_matrix(np.array([k, 0., 0.])))[-1])

    edge = positive_energy(np.pi)
    h = 1e-3
    velocity_check = (4*positive_energy(h/2)/(h/2)-positive_energy(h)/h)/3
    if abs(positive_energy(0)) > 1e-13 or abs(velocity_check-band_slope) > 1e-10:
        raise ValueError("Flat Dirac cone disagrees with its analytic tangent")
    if not math.isclose(edge, 8*lat.r_W, rel_tol=1e-13):
        raise ValueError("Unexpected axial Wilson energy")
    return {"r_W": lat.r_W, "edge_energy_at_unit_hopping": edge,
            "cone_slope_in_lattice_units": band_slope, "slope_from_small_k": velocity_check,
            "mu_times_a": edge/band_slope}


def subtract(length, mode, measurement, mu_a, amplitude, eta):
    q = 2*math.pi*mode/length
    qhat = measurement["qhat"]
    if not math.isclose(qhat, 2*math.sin(q/2), rel_tol=2e-13):
        raise ValueError("Entropy mode disagrees with the archived lattice momentum")
    raw = measurement["beta"]
    logarithm = math.log(mu_a/qhat)
    beta = raw-amplitude*logarithm
    return {"q_times_a": q, "qhat_times_a": qhat, "wavelength_over_a": length/mode,
            "raw_beta": raw, "subtracted_term": amplitude*logarithm, "beta": beta,
            "mass": 1/math.sqrt(6*beta),
            "beta_using_continuum_momentum": raw-amplitude*math.log(mu_a/q),
            "beta_using_each_flat_density": raw-logarithm/(240*math.pi*eta)}


def extra_entropies(checkpoint):
    if checkpoint is not None:
        rows = json.loads(checkpoint.read_text(encoding="utf-8"))["sizes"]
    else:
        rows = {}
        for length in EXTRA_SIZES:
            rows[str(length)] = wave.entropy_run(length, modes=wave.EXTRA_MODES)
    if set(rows) != {str(l) for l in EXTRA_SIZES}:
        raise ValueError("Expected the two additional wavelength-control lattices")
    for row in rows.values():
        if set(row["modes"]) != {str(n) for n in wave.EXTRA_MODES}:
            raise ValueError("Missing a supplementary entropy mode")
    return rows


def run(checkpoint=None):
    source_bytes = SOURCE.read_bytes()
    source = json.loads(source_bytes)
    original = json.loads(wave.ARCHIVE.read_text(encoding="utf-8"))
    scale = flat_wilson_scale()
    eta_ref = source["sizes"][str(DENSITY_SIZE)]["entropy"]["eta"]
    amplitude = 1/(240*math.pi*eta_ref)
    if not math.isclose(amplitude*math.log(2), source["scaling"]["dirac_predicted_increment_per_doubling"],
                        rel_tol=1e-13):
        raise ValueError("Subtraction must reproduce the archived Dirac prediction")

    extra = extra_entropies(checkpoint)
    sizes, fixed_wavelength = {}, {}
    for l, archived in source["sizes"].items():
        length = int(l)
        entropy = archived["entropy"]
        modes = dict(entropy["modes"])
        if l in extra:
            if abs(extra[l]["eta"]-entropy["eta"]) > 1e-11:
                raise ValueError("Incompatible flat reference for supplementary modes")
            modes.update(extra[l]["modes"])
        subtracted = {}
        for mode, raw in modes.items():
            row = subtract(length, int(mode), raw, scale["mu_times_a"], amplitude, entropy["eta"])
            subtracted[mode] = row
            wavelength = str(Fraction(length, int(mode)))
            fixed_wavelength.setdefault(wavelength, {})[mode] = row["beta"]
        sizes[l] = {"eta": entropy["eta"], "modes": subtracted}

    # Dynamics enters only after all the entropy-side predictions have been made.
    for key in ("K", "M", "couplings"):
        if source[key] != original[key]:
            raise ValueError(f"Archived spring calibration disagrees for {key}")
    for l, size in sizes.items():
        dynamics = source["sizes"][l]["dynamics"]
        if dynamics["couplings"] != original["couplings"]:
            raise ValueError("Size-dependent spring constants in input")
        size["gaps"] = {}
        for name, branch in dynamics["branches"].items():
            gap = branch["mass"]
            target = 1/(6*gap**2)
            if not math.isclose(target, branch["required_beta"], rel_tol=1e-13):
                raise ValueError("Stored gap and required beta disagree")
            size["gaps"][name] = {"measured_mass": gap, "required_beta": target,
                                  "fractional_mass_error": {
                                      mode: row["mass"]/gap-1 for mode, row in size["modes"].items()}}

    doublings = {}
    for l, size in sizes.items():
        half = sizes.get(str(int(l)//2)) if int(l)%2 == 0 else None
        if half:
            doublings[l] = {n: row["beta"]-half["modes"][n]["beta"]
                            for n, row in size["modes"].items() if n in half["modes"]}
    return {"source": SOURCE.name, "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
            "K": original["K"], "M": original["M"], "couplings": original["couplings"],
            "spacing": source["spacing"], "flat_matter_scale": scale, "eta_reference_L": DENSITY_SIZE,
            "eta_reference": eta_ref, "dirac_amplitude": amplitude, "finite_counterterm": 0.,
            "additional_measurements": {"sizes": list(EXTRA_SIZES), "modes": list(wave.EXTRA_MODES)},
            "sizes": sizes, "doubling_deltas_by_upper_size": doublings,
            "fixed_wavelength_beta_by_period_count": fixed_wavelength}


def plot(result, path):
    from matplotlib import pyplot as plt
    from matplotlib.ticker import FormatStrFormatter, ScalarFormatter

    fig, (plateau, gap) = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    palette = ["#275b88", "#b15928", "#20816c", "#815d92"]
    for mode, color, marker in zip(("2", "4", "8", "16"), palette, ("o", "s", "^", "D")):
        points = [s["modes"][mode] for s in result["sizes"].values() if mode in s["modes"]]
        points = sorted((p["wavelength_over_a"], p["beta"]) for p in points if p["wavelength_over_a"] >= 16)
        plateau.plot(*zip(*points), color=color, marker=marker, ms=4, label=f"{mode} periods")
    plateau.set_xscale("log", base=2)
    plateau.set_xticks([16, 32, 64, 128, 256, 512])
    plateau.xaxis.set_major_formatter(ScalarFormatter())
    plateau.yaxis.set_major_formatter(FormatStrFormatter("%.4f"))
    plateau.set(xlabel="Wavelength / lattice spacing", ylabel="Subtracted β  (lattice units)",
                title="Approach to the finite remainder")
    plateau.legend(frameon=False, fontsize=8, loc="center right")
    largest = result["sizes"]["1024"]
    labels = ["Matter-speed spring", "Static elastic spring", "Entropy, 2 periods", "Entropy, 4 periods"]
    values = [largest["gaps"][s]["measured_mass"] for s in ("speed_matched", "elastic")]
    values.extend(largest["modes"][n]["mass"] for n in ("2", "4"))
    for i, (v, color) in enumerate(zip(values, ["#383838", "#383838", *palette[:2]])):
        gap.scatter(v, i, color=color, s=40)
        gap.annotate(f"{v:.5f}", (v, i), xytext=(7, 0), textcoords="offset points", va="center", fontsize=9)
    gap.set(yticks=range(4), yticklabels=labels, ylim=(3.6, -0.6), xlim=(1.49, 1.85),
            xlabel="Mass  (inverse lattice spacing)", title="Measured and predicted gaps at L = 1024")
    for ax in (plateau, gap):
        ax.grid(axis="y", alpha=.18)
        ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(path, dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extra-entropy", type=Path, help="Read the two supplementary entropy runs from a checkpoint")
    args = parser.parse_args()
    with threadpool_limits(limits=1):
        result = run(args.extra_entropy)
        RESULT.write_text(json.dumps(result, indent=2, allow_nan=False)+"\n", encoding="utf-8")
        plot(result, FIGURE)
