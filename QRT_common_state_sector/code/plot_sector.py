"""Compare three independent observables in the affine bond-correlation sector."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import PercentFormatter
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
INK = "#24343a"
TEAL = "#087b76"
RUST = "#ae442c"
GRID = "#d9e1df"


def read(name):
    return json.loads((ROOT / "results" / name).read_text(encoding="utf-8"))


def report_axes(ax, title, axis="y"):
    ax.set_title(title, loc="left", fontsize=15, fontweight="semibold", color=INK, pad=12)
    ax.grid(axis=axis, color=GRID, lw=0.65, zorder=0)
    ax.set_axisbelow(True)


def geometry_panel(ax, packet):
    report_axes(ax, "Spatial curvature at the origin")
    data = packet["geometry"]
    t = [r["time"] for r in data]
    inferred = [r["curvature_from_rods"][1] for r in data]
    dense = np.linspace(t[0], t[-1], 300)
    theory = -6*(packet["gradient"]*np.sin(dense))**2
    np.testing.assert_allclose([r["expected"] for r in data],
                               -6*(packet["gradient"]*np.sin(t))**2, atol=1e-12)
    ax.plot(dense, theory, color=INK, lw=1.8, label=r"Geometric prediction  $-6b(t)^2$")
    ax.scatter(t, inferred, s=55, edgecolor=TEAL, facecolor="white", linewidth=2,
               label="Reconstructed from rods", zorder=3)
    ax.set_xticks(t, [r"$0$", r"$\pi/6$", r"$\pi/3$", r"$\pi/2$"])
    ax.set_yticks([-.08, -.06, -.04, -.02, 0])
    ax.set_ylim(-.094, .006)
    ax.set_xlabel("Time  (clock units)")
    ax.set_ylabel(r"$R^{(3)}(0,t)$  (length$^{-2}$)")
    ax.legend(loc="lower left", bbox_to_anchor=(0.0, .015))


def flight_panel(ax, packet):
    report_axes(ax, "Light travel beyond the flat prediction")
    fine = max(packet["runs"],key=lambda run: run["n"])
    t = np.array(fine["time"])
    flight = fine["flights"]["null"]
    x = np.array(flight["position"])
    ray = np.array(flight["ray_position"])
    flat_speed = flight["unit_rods_ray"] / t[-1]
    np.testing.assert_allclose(flat_speed, 1., atol=1e-13)
    measured = x - x[0] - flat_speed*t
    predicted = ray - ray[0] - flat_speed*t
    ax.plot(t, predicted, color=INK, lw=2.0, label="Ray predicted by rods")
    inds = np.arange(0, len(t), 4)
    if inds[-1] != len(t)-1:
        inds = np.r_[inds, len(t)-1]
    ax.scatter(t[inds], measured[inds], s=31, edgecolor=TEAL, facecolor="white",
               linewidth=1.6, label="Measured packet centroid", zorder=3)
    ax.set_xticks([0, np.pi/6, np.pi/3], [r"$0$",r"$\pi/6$",r"$\pi/3$"])
    ax.set_ylim(-.003, .060)
    ax.set_yticks([0, .02, .04, .06])
    ax.set_xlabel("Time  (clock units)")
    ax.set_ylabel(r"$x(t)-x(0)-t$  (length)")
    ax.legend(loc="upper left")


def modular_panel(ax, modular):
    report_axes(ax, "Modular error on the same field probes", axis="x")
    rows = [r for r in modular["runs"] if r["period"] in (32, 40, 48)]
    assert [r["period"] for r in rows] == [32, 40, 48]
    totals = 100*np.array([r["curved"]["projected_relative_errors"][1] for r in rows])
    changes = 100*np.array([r["delta_relative_error"] for r in rows])
    y = np.arange(len(rows))[::-1]
    ax.hlines(y, totals, changes, color="#c1ccca", lw=1.3)
    ax.scatter(totals, y, s=65, c=TEAL, edgecolors="white", linewidth=.6, zorder=3)
    ax.scatter(changes, y, s=65, c=RUST, edgecolors="white", linewidth=.6, marker="D", zorder=3)
    for left, right, ypos in zip(totals, changes, y):
        ax.annotate(f"{left:.1f}%", (left, ypos), xytext=(8, 3), textcoords="offset points",
                    va="bottom", color=TEAL, fontsize=10, fontweight="semibold")
        ax.annotate(f"{right:.1f}%", (right, ypos), xytext=(8, 3), textcoords="offset points",
                    va="bottom", color=RUST, fontsize=10, fontweight="semibold")
    ax.set_xlim(0, 205)
    ax.set_ylim(-.48,2.9)
    ax.set_xticks([0, 50, 100, 150, 200])
    ax.xaxis.set_major_formatter(PercentFormatter(xmax=100, decimals=0))
    ax.set_yticks(y, [str(r["period"]) for r in rows])
    ax.set_ylabel("Lattice period")
    ax.set_xlabel("Difference from the geometric prediction / measured norm")
    ax.legend(handles=[
        Line2D([], [], marker="o", color=TEAL, linestyle="none", label=r"Curved profile  (relative to $\|k_b\|$)"),
        Line2D([], [], marker="D", color=RUST, linestyle="none", label=r"Change from flat  (relative to $\|k_b-k_0\|$)"),
    ],loc="upper center", bbox_to_anchor=(.53,1.04), ncol=2, columnspacing=2.0, handletextpad=.35)


def main():
    packet, modular = read("affine_packet.json"), read("affine_modular_ball.json")
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10.5,"mathtext.fontset":"dejavusans",
                         "text.color":INK,"axes.labelcolor":INK,"xtick.color":INK,"ytick.color":INK,
                         "axes.edgecolor":"#8b999a","axes.spines.top":False,"axes.spines.right":False,
                         "axes.labelpad":6,"legend.frameon":False,"legend.fontsize":9.2,
                         "legend.borderaxespad":.35,"xtick.major.size":3.5,"ytick.major.size":3.5})
    fig = plt.figure(figsize=(11.5,7.35), facecolor="white")
    grid = fig.add_gridspec(2,2,height_ratios=[1,.91],left=.097,right=.958,top=.935,bottom=.105,
                            hspace=.67,wspace=.34)
    geometry_panel(fig.add_subplot(grid[0,0]),packet)
    flight_panel(fig.add_subplot(grid[0,1]),packet)
    modular_panel(fig.add_subplot(grid[1,:]),modular)
    fig.savefig(ROOT/"results"/"sector_comparison.png",dpi=180,facecolor="white")
    plt.close(fig)


if __name__=="__main__":
    main()
