"""Plot the independently archived completion, area, and clock responses."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parent
released = json.loads((ROOT / "release" / "released.json").read_text())
trimers = json.loads((ROOT / "partner" / "trimer_clock.json").read_text())
profile = next(row for row in released["profiles"] if row["name"] == "signed")
offsets = [row for row in trimers if row["source"] == "double"]
colors = {"area": "#11665d", "entropy": "#a44619", "clock": "#466e97"}

fig, (left, right) = plt.subplots(
    1, 2, figsize=(10, 4.15), width_ratios=(1.6, 1), layout="constrained"
)
v = np.array(profile["affine"])
left.plot(v, released["eta_per_copy"] * np.array(profile["fractional_area"]),
          color=colors["area"], linewidth=2.0, label=r"Optical area $\eta_1\,\delta a/a_0$")
left.plot(v[::2], profile["completion_per_copy"][::2], linestyle="none",
          marker="o", ms=5.5, mfc="white", mec=colors["entropy"], mew=1.3,
          label=r"Completion $c_N/N$")
left.set(xlabel="Affine distance in units of the texture length",
         ylabel="First variation per copy and reference area", xlim=(-0.013, 1.013))
left.set_title("Released bond pairs", loc="left", weight="bold")
left.legend(frameon=False, loc="lower left", fontsize=9)

ratios = [row["clock_to_modular_ratio"] for row in offsets]
bars = right.bar(range(len(ratios)), ratios, width=0.5, color=colors["clock"])
right.bar_label(bars, labels=[f"{x:.2f}" for x in ratios], padding=3, fontsize=11)
right.axhline(1, color=colors["entropy"], ls="--", lw=1.3)
right.text(0.5, 1.12, "Unit ratio", transform=right.get_yaxis_transform(),
           color=colors["entropy"], ha="center", va="bottom", fontsize=9)
right.set(xticks=range(len(ratios)), xticklabels=[f"{row['charge_offset']:.2f}" for row in offsets],
          xlabel="Native charge offset (oscillator units)",
          ylabel="Physical boost / modular response", ylim=(0, 15.1))
right.set_title("Three-end energy test", loc="left", weight="bold")
for ax in (left, right):
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.18)
    ax.spines[["top", "right"]].set_visible(False)
fig.savefig(ROOT / "common_transport.png", dpi=185)
