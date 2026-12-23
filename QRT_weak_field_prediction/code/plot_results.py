"""Plot the frozen Einstein prediction and microscopic readouts on a common cut."""

import json
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator


ROOT = Path(__file__).resolve().parents[1]
PREDICTED = dict(color="#202b38", linestyle="--", linewidth=1.8, zorder=2)
CURVATURE = dict(color="#9a3d00", marker="o", markersize=3.5, linewidth=1.6)
CLOCK = dict(color="#006a70", marker="o", markersize=3.5, linewidth=1.8)
RODS = dict(color="#854f92", marker="s", markersize=4, markerfacecolor="white",
            linestyle=":", linewidth=1.5)


def central_traces():
    record = json.loads((ROOT / "freeze/record.json").read_text())
    peak = tuple(record["peak_index"])
    size = record["principal"]["L"]
    a = record["principal"]["a"]
    offsets = np.arange(-(size // 2), size - size // 2)
    line = ((peak[0] + offsets) % size, peak[1], peak[2])
    with np.load(ROOT / "results/principal_fields.npz") as measured:
        with np.load(ROOT / "freeze/prediction.npz") as frozen:
            for key, prediction in [("R_pred", "R"), ("phi_pred", "Phi")]:
                np.testing.assert_array_equal(measured[key], frozen[prediction])
        curves = {key: measured[key][line] for key in ("R", "Phi", "Psi",
                                                        "R_pred", "phi_pred")}
    return a * offsets, curves, peak, a


def present_axis(ax):
    ax.axhline(0, color="#a5aeb4", linewidth=0.7, zorder=0)
    ax.axvline(0, color="#ccd1d4", linewidth=0.7, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#9aa5ad")
    ax.tick_params(color="#9aa5ad", labelsize=9)
    ax.yaxis.set_major_locator(MaxNLocator(nbins=5))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: format(y, ".6g")))
    ax.margins(x=0.015, y=0.15)


def main():
    x, c, peak, a = central_traces()
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
    fig, axes = plt.subplots(2, 2, figsize=(10.6, 6.8), sharex=True)
    fig.subplots_adjust(left=0.105, right=0.98, bottom=0.13, top=0.82,
                        wspace=0.30, hspace=0.44)
    fig.text(0.105, 0.94, "Weak-field response to a localized matter source",
             size=19, weight="semibold", color="#202b38")
    fig.text(0.105, 0.893, f"Axial cut through the source peak at {peak}. "
             "Lower panels show the measured curves on expanded vertical axes.",
             size=10, color="#46515b")
    for ax in axes.flat:
        present_axis(ax)
    for row in range(2):
        left, right = axes[row]
        left.plot(x, c["R"], label="Regge curvature", **CURVATURE)
        right.plot(x, c["Phi"], label=r"$\Phi$  Ramsey clock", **CLOCK)
        right.plot(x, c["Psi"], label=r"$\Psi$  axial rods", **RODS)
        left.set_ylabel(r"$\delta R^{(3)}$  (inverse length squared)")
        right.set_ylabel("Dimensionless potential")
    axes[0, 0].plot(x, c["R_pred"], label="Frozen prediction", **PREDICTED)
    axes[0, 1].plot(x, c["phi_pred"], label=r"Frozen $\Phi=\Psi$", **PREDICTED)
    axes[0, 0].set_title("A    Spatial curvature", loc="left", size=12, weight="bold")
    axes[0, 1].set_title("B    Clock and rod potentials", loc="left", size=12, weight="bold")
    axes[1, 0].set_title("C    Measured curvature", loc="left", size=12, weight="bold")
    axes[1, 1].set_title("D    Measured potentials", loc="left", size=12, weight="bold")
    for ax in axes[0]:
        handles, labels = ax.get_legend_handles_labels()
        ax.legend(handles[-1:] + handles[:-1], labels[-1:] + labels[:-1],
                  loc="best", fontsize=8, frameon=False, handlelength=2.8)
    for ax in axes[1]:
        ax.set_xlabel(r"Displacement along $x$ from source peak (length units)")
        ticks = np.arange(-12, 13, 4) * a
        ax.set_xticks(ticks[(ticks >= x.min()) & (ticks <= x.max())])
    output = ROOT / "results/weak_field.png"
    fig.savefig(output, dpi=180, facecolor="white")
    plt.close(fig)
    print(output)


if __name__ == "__main__":
    main()
