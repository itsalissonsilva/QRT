"""Plot the fixed-volume Dirac shell test. Run with python plot.py.

Sources relative to this file:
    dirac_shell/results.json          Quadratic gain, computed by radial.py.
    dirac_shell/standing_shells.json  Standing-wave response, computed by standing_shells.py.
    dirac_shell/waveband_shells.json  Localized profile, computed by waveband_shells.py.
All three data sets use the planar calibration from dirac_shell/radial.py.
"""

import json
from math import isclose
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "dirac_shell"
CELLS_PER_GAP = 12
AMPLITUDE_STEP = 0.0125


def direct_response(rows):
    points = []
    for row in rows:
        if row["cells_per_gap"] != CELLS_PER_GAP or row["step"] != AMPLITUDE_STEP:
            continue
        plus, minus = row["plus"], row["minus"]
        delta_information = plus["half_mi"] - minus["half_mi"]
        delta_area = plus["proper_area"] - minus["proper_area"]
        ratio = delta_information / (row["flat_eta"] * delta_area)
        if not isclose(ratio, row["over_planar_prediction"], rel_tol=1e-11):
            raise ValueError("Response from the raw observations disagrees with the archive")
        points.append((1 / row["radius_over_gap"], ratio))
    return sorted(points)


def main():
    quadratic = json.loads((DATA / "results.json").read_text(encoding="utf-8"))
    standing = json.loads((DATA / "standing_shells.json").read_text(encoding="utf-8"))
    band = json.loads((DATA / "waveband_shells.json").read_text(encoding="utf-8"))
    profiles = [
        ("Quadratic gain", direct_response(quadratic["runs"]), "#0072B2", "o"),
        ("Standing-wave gain", direct_response(standing), "#C04E00", "D"),
        ("Localized stationary gain", direct_response(band["runs"]), "#008163", "s"),
    ]
    radius_ratios = (8, 6, 4, 3)
    x_ticks = [1 / ratio for ratio in radius_ratios]
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
    fig, ax = plt.subplots(figsize=(7.0, 4.65))
    fig.subplots_adjust(left=.18, right=.965, top=.82, bottom=.18)
    fig.text(.18, .945, "Curved-ball response at fixed proper volume",
             fontsize=15, weight="semibold", ha="left", va="top")
    fig.text(.18, .877, "Massless Dirac control  ·  12 radial cells per proper gap",
             fontsize=10, color="#38454F", ha="left", va="top")

    ax.axhline(1, color="#414A50", linestyle=(0, (4, 3)), linewidth=1.15)
    ax.text(.334, 1.006, "Planar area prediction", ha="right", va="bottom",
            fontsize=9, color="#414A50")
    for label, points, color, marker in profiles:
        xs, ys = zip(*points)
        if list(xs) != x_ticks:
            raise ValueError(f"Unexpected settings or repeated observations for {label}")
        ax.plot(xs, ys, label=label, color=color, marker=marker, linewidth=1.45,
                markersize=6, markeredgecolor="white", markeredgewidth=.7, zorder=3)
    ax.legend(loc="lower left", borderaxespad=.55, frameon=False, handlelength=2.2)
    ax.set_xlabel(r"Proper gap width / reference ball radius, $\epsilon/R$", labelpad=6)
    ax.set_ylabel(r"Measured $\delta[I/2]$ / planar $\eta_\epsilon\,\delta A$", labelpad=7)
    ax.set_xticks(x_ticks, [f"1/{ratio}" for ratio in radius_ratios])
    ax.set_yticks([.80, .85, .90, .95, 1.00])
    ax.set_xlim(.113, .346)
    ax.set_ylim(.768, 1.033)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#DDE1E4", linewidth=.65)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#58626A")
    ax.tick_params(color="#58626A", length=3.5)
    fig.savefig(ROOT / "response.png", dpi=300, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
