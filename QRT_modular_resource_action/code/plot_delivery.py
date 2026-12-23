"""Plot the two untruncated wave-packet readouts and their normalized products."""

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FuncFormatter
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
COLORS = ("#185E83", "#B74E19")
MARKERS = ("o", "^")


def main():
    data = json.loads((ROOT / "results/precision_check.json").read_text(encoding="utf-8"))
    assert data["sites"] == 48 and data["precision_decimal_digits"] == 80
    plus, minus = data["probes"]
    s = np.array([row["s"] for row in plus])
    np.testing.assert_equal(s, [row["s"] for row in minus])
    shift = np.array([[row["delta_z"] for row in probe] for probe in (plus, minus)])
    success = np.array([[row["success"] for row in probe] for probe in (plus, minus)])
    assert np.all((success > 0) & (success < 1))
    zero, = np.flatnonzero(s == 0)
    coordinate_product = np.exp(shift.sum(axis=0) - shift[:, zero].sum())
    delivery_product = np.prod(success / success[:, zero, None], axis=0)
    np.testing.assert_allclose([coordinate_product[zero], delivery_product[zero]], 1)

    plt.rcParams.update({"font.size": 10, "axes.spines.right": False, "axes.spines.top": False,
                         "axes.edgecolor": "#596269", "axes.labelcolor": "#263239",
                         "xtick.color": "#34434A", "ytick.color": "#34434A",
                         "legend.frameon": False, "mathtext.fontset": "dejavusans"})
    fig, axes = plt.subplots(1, 3, figsize=(12.0, 4.1))
    fig.subplots_adjust(left=0.072, right=0.984, top=0.80, bottom=0.21, wspace=0.39)
    for ax in axes:
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#E3E6E8", linewidth=0.7)
        ax.set(xlabel=r"Modular parameter $s$", xlim=(-0.132, 0.132))
        ax.xaxis.set_major_locator(FixedLocator([-0.12, -0.06, 0, 0.06, 0.12]))
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, pos: "0" if abs(v) < 1e-8 else f"{v:.2f}".replace("-", "−")))
        ax.tick_params(length=3)
    titles = ("A   Packet displacement", "B   Delivery to the right half", "C   Products relative to s = 0")
    for ax, title in zip(axes, titles):
        ax.set_title(title, loc="left", fontsize=12.2, fontweight="semibold", pad=15, color="#18242B")

    for sign in (1, -1):
        axes[0].plot(s, sign*2*np.pi*s, "--", lw=1.4, color="#647076",
                     label=r"Continuum $\pm 2\pi s$" if sign == 1 else None)
    for i in range(2):
        axes[0].scatter(s, shift[i], s=36, facecolor="white", edgecolor=COLORS[i],
                        linewidth=1.6, marker=MARKERS[i], zorder=3)
        axes[1].plot(s, success[i], color=COLORS[i], marker=MARKERS[i], lw=1.6,
                     ms=5, label=("Right-moving packet", "Left-moving packet")[i])
    axes[0].set(ylabel=r"Change in mean log odds, $\Delta\langle z\rangle$", ylim=(-0.86, 0.86))
    axes[0].legend(loc="lower center", bbox_to_anchor=(0.50, -0.47), fontsize=9, handlelength=2)
    axes[1].set(ylabel="One-attempt success probability", ylim=(-0.04, 1.04))
    axes[1].legend(loc="lower center", ncol=2, bbox_to_anchor=(0.43, -0.47), fontsize=8.6,
                   columnspacing=0.8, handletextpad=0.45, handlelength=1.3)

    ax = axes[2]
    ax.set_yscale("log")
    ax.plot(s, coordinate_product, color="#2C695C", marker="s", ms=4.2, ls="--", lw=1.5,
            label="Coordinate odds")
    ax.plot(s, delivery_product, color="#70417B", marker="D", ms=4, lw=1.7,
            label="Delivery probabilities")
    ax.set(ylabel="Product / initial product", ylim=(0.006, 2.9))
    ax.yaxis.set_major_locator(FixedLocator([0.01, 0.1, 1]))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, pos: f"{v:g}"))
    ax.legend(loc="lower center", ncol=2, bbox_to_anchor=(0.45, -0.47), fontsize=8.6,
              columnspacing=0.8, handletextpad=0.45, handlelength=1.5)
    output = ROOT / "results/modular_delivery.png"
    fig.savefig(output, dpi=190, bbox_inches="tight", pad_inches=0.15, facecolor="white")
    plt.close(fig)
    print(f"{output.name}; max coordinate-product deviation {np.max(abs(coordinate_product-1)):.5g}; "
          f"delivery-product range {min(delivery_product):.5g}–{max(delivery_product):.5g}")


if __name__ == "__main__":
    main()
