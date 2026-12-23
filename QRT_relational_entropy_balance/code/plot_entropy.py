"""Plot same-volume entropy and geometric area changes from the archived calculations."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
INK, TEAL, RUST = "#263941", "#007c77", "#ab4329"


def read(name):
    return json.loads((RESULTS / name).read_text(encoding="utf-8"))


def area_lines(ax, parameter, change):
    ax.plot(parameter, change, color=INK, lw=2.7, label="Geometric area change", zorder=2)
    ax.axhline(0, lw=.8, color="#788889", zorder=0)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#d9e2e2", lw=.7)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylabel("Change from flat  (area units)")


def main():
    quadratic = read("centered_ball.json")
    affine = read("cut_density.json")
    eta = affine["eta_in_crossing_bonds_per_area"]
    rows = quadratic["continuum"]
    areas = np.array([r["area"] for r in rows])
    c = np.array([r["c"] for r in rows])
    flat = areas[c == 0].item()
    assert np.allclose([r["volume"] for r in rows], 4*np.pi/3)
    specimen = quadratic["specimens"][-1]
    measured = specimen["fixed_cut_state_comparison"]
    s = np.array([r["complete_entropy"] for r in measured])
    cm = np.array([r["c"] for r in measured])
    # The flat BCC slope in bonds per area scales as spacing^{-2}.
    eta_rotor = eta*(affine["spacing"]/specimen["spacing"])**2*specimen["entropy_per_rotor_bond"]
    delta_s = (s-s[cm == 0].item()) / eta_rotor

    rows = affine["cases"]
    assert np.allclose([r["fixed_volume"] for r in rows], 4*np.pi/3)
    b = np.array([r["b"] for r in rows])
    affine_area = np.array([r["area"] for r in rows]) - flat
    varying_cut = np.array([r["unit_center_gain_count"] for r in rows])
    fixed_cut = np.array([r["fixed_coordinate_radius_count"] for r in rows])
    varying_cut = (varying_cut-varying_cut[0])/eta
    fixed_cut = (fixed_cut-fixed_cut[0])/eta
    np.testing.assert_allclose(varying_cut, affine_area, atol=2e-14, rtol=0)
    assert np.all(delta_s == 0) and np.all(fixed_cut == 0)

    plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":11,
                         "text.color":INK, "axes.labelcolor":INK, "axes.edgecolor":"#8a9a9b",
                         "xtick.color":INK, "ytick.color":INK, "axes.labelpad":7,
                         "legend.frameon":False, "legend.fontsize":10, "mathtext.fontset":"dejavusans"})
    fig, (left,right) = plt.subplots(1,2,figsize=(11.2,4.95))
    fig.subplots_adjust(left=.092,right=.976,top=.77,bottom=.21,wspace=.34)
    fig.text(.092,.93,"Regional entropy at fixed proper volume",fontsize=20,
             fontweight="semibold",ha="left")
    fig.text(.092,.863,r"Changes are relative to the flat ball.  Both comparisons hold $V=4\pi/3$.",
             fontsize=11.7,color="#40545a",ha="left")

    left.set_title("Quadratic profile · fixed material boundary",loc="left",fontsize=13.3,pad=12)
    area_lines(left,c,areas-flat)
    left.plot(cm,delta_s,color=TEAL, marker="o", markersize=6.8,lw=1.2,
              markerfacecolor="white",markeredgewidth=2,zorder=4,
              label=r"Complete entropy change / $\eta$")
    left.set_xticks(c, [f"{v:.2f}" if v else "0" for v in c])
    left.set_xlabel(r"Quadratic coefficient $c$")
    left.set_ylim(-.24,.34)
    left.set_yticks([-.2,-.1,0,.1,.2,.3])
    left.legend(loc="upper right",borderaxespad=.18)

    right.set_title("Affine profile · averaged lattice placement",loc="left",fontsize=13.3,pad=12)
    area_lines(right,b,affine_area)
    right.plot(b,varying_cut,linestyle="none",marker="o", markersize=7.5,
               markerfacecolor="white",markeredgewidth=2.1,color=TEAL,zorder=4,
               label="Bond entropy / η, fixed central gain")
    right.plot(b,fixed_cut,color=RUST,linestyle=(0,(4,3)),lw=1.3,marker="s",markersize=5.3,
               label="Bond entropy / η, fixed coordinate radius",zorder=3)
    right.set_xlabel(r"Spatial gradient $b$")
    right.set_xticks(b, [f"{v:.2f}" if v else "0" for v in b])
    right.set_ylim(-.007,.132)
    right.set_yticks([0,.025,.05,.075,.10,.125])
    right.legend(loc="upper left",borderaxespad=.1)
    fig.text(.092,.055,r"$\eta$ is calibrated from independent flat cuts.  Complete entropy includes the field and bond registers.",
             fontsize=10.4,color="#40545a")
    fig.savefig(RESULTS/"entropy_balance.png",dpi=185,facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
