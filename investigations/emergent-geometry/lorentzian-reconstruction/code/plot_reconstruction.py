"""Plot the independently computed event, clock, price and modular-phase checks."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


RESULTS = Path(__file__).resolve().parents[1] / "results"
BLUE = "#216484"
GOLD = "#b95429"
GREEN = "#207357"
GRAPHITE = "#353a40"


def read(name):
    return json.loads((RESULTS / name).read_text(encoding="utf-8"))


def panel(ax, letter, title):
    ax.set_title(f"{letter}   {title}", loc="left", pad=10, fontsize=11, fontweight="bold")
    ax.grid(color="#e2e5e8", linewidth=0.65, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(color="#777777", length=3)


def main():
    plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":9,
                         "axes.edgecolor":"#77838b", "axes.labelcolor":GRAPHITE,
                         "xtick.color":GRAPHITE, "ytick.color":GRAPHITE})
    fig, axes = plt.subplots(2, 2, figsize=(10.8, 7.4))
    fig.subplots_adjust(left=.10, right=.98, bottom=.10, top=.95, wspace=.36, hspace=.52)
    ax, clock, meter, wedge = axes.ravel()

    runs = read("event_intervals.json")["runs"]
    run = min(runs, key=lambda item:item["coarse_spacing"])
    sample = max(run["readouts"], key=lambda item:item["modular_time"])
    original = np.array([p["original_square"] for p in sample["pairs"]])
    after = np.array([p["signed_square"] for p in sample["pairs"]])
    limits = (-725, 1400)
    ax.plot(limits, limits, color="#777777", lw=1, ls="--", label="Unchanged interval")
    for name, flag, color, marker in (("Spacelike", original>0, BLUE, "o"),
                                      ("Timelike", original<0, GOLD, "s"),
                                      ("Null", original==0, GREEN, "D")):
        ax.scatter(original[flag], after[flag], color=color, s=29, marker=marker,
                   edgecolors="white", linewidth=.5, zorder=3, label=name)
    ax.set(xlim=limits, ylim=limits, xlabel=r"Initial signed interval $\Delta\ell^2$",
           ylabel=r"After modular transport, $s=0.12$")
    ax.legend(loc="upper left", frameon=False, fontsize=8, handlelength=1.6, labelspacing=.22)
    panel(ax, "A", "Event intervals in one spatial dimension")

    rates = read("moving_clock.json")["runs"]
    v = np.linspace(-.92, .92, 300)
    clock.plot(v, np.sqrt(1-v*v), color=GRAPHITE, ls="--", lw=1.4,
               label=r"Proper time $\sqrt{1-v^2/c^2}$")
    for spacing, color, marker in ((.5, GOLD, "s"), (.0625, BLUE, "o")):
        group = [p for p in rates if p["spacing"] == spacing]
        clock.scatter([p["measured_velocity"] for p in group],
                      [p["localized_rate_over_rest"] for p in group],
                      s=28, color=color, marker=marker, edgecolors="white", linewidth=.5,
                      zorder=3, label=f"Clock, spacing {spacing:g}")
    clock.set(xlabel=r"Measured velocity $v/c$", ylabel="Moving rate / rest rate", ylim=(.31, 1.06))
    clock.legend(loc="lower center", frameon=False, fontsize=8, labelspacing=.18)
    panel(clock, "B", "Moving-clock rate")

    walks = read("random_cut_rods.json")["uniform_port_walks"]
    steps = [r["steps"] for r in walks]
    errors = [r["largest_fractional_difference"] for r in walks]
    meter.loglog(steps, errors, marker="o", lw=1.5, ms=5, color=GREEN,
                 label="Finite random-walk meter")
    meter.set_xticks(steps, [str(i) for i in steps])
    meter.set(xlabel="Port selections per meter draw", ylabel="Maximum fractional distance error")
    meter.text(.04, .08, "The isotropic continuum meter has zero error",
               transform=meter.transAxes, color=GRAPHITE, fontsize=8,
               bbox={"facecolor":"white", "edgecolor":"none", "pad":1.6})
    meter.legend(loc="upper right", frameon=False, fontsize=8)
    panel(meter, "C", "Resource distances in three spatial dimensions")

    runs = read("dirac_wedge.json")["axial_sector"]
    for cutoff, color, marker, label in ((1e-9, GOLD, "^", r"$10^{-9}$"),
                                         (1e-12, BLUE, "o", r"$10^{-12}$"),
                                         (1e-14, GREEN, "x", r"$10^{-14}$")):
        errors = [next(t["phase_error_l2"] for t in r["trials"] if t["cutoff"]==cutoff)
                  for r in runs]
        wedge.loglog([r["a"] for r in runs], errors, lw=1.25, ms=5.5, marker=marker,
                     color=color, label=label)
    wedge.set_xticks([r["a"] for r in runs], ["1", "1/2", "1/4", "1/8", "1/16"])
    wedge.invert_xaxis()
    wedge.set(xlabel="Physical lattice spacing", ylabel=r"Spinor $L^2$ error against wedge boost")
    wedge.legend(title="Occupation cutoff", loc="upper right", frameon=False, fontsize=8,
                 title_fontsize=8, labelspacing=.20)
    panel(wedge, "D", r"3D Dirac wedge, $k_y=0.23$, $k_z=0$")
    output = RESULTS / "lorentzian_reconstruction.png"
    fig.savefig(output, dpi=210, facecolor="white")
    plt.close(fig)
    print(output)


if __name__ == "__main__":
    main()
