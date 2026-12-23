"""Plot independent geometry and entropy readouts from the archived simulations."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


base = Path(__file__).resolve().parent


def read(relative):
    return json.loads((base / relative).read_text())


def panel(ax, letter, title):
    ax.set_title(f"{letter}   {title}", loc="left", fontweight="semibold", pad=12)
    ax.spines[["right", "top"]].set_visible(False)
    ax.grid(axis="y", alpha=.17)
    ax.set_axisbelow(True)


def main():
    plt.rcParams.update({"font.size": 10, "axes.titlesize": 11, "legend.fontsize": 9,
                         "figure.facecolor": "white", "axes.labelcolor": "#1b2731"})
    fig, axes = plt.subplots(1, 3, figsize=(13.8, 4.5), layout="constrained")
    blue, rust, green = "#216686", "#b75136", "#23806a"
    ax=axes[0]
    panel(ax, "A", "Fixed-volume BCC waist")
    rows=[r for r in read("optical/diamond_trace_data.json") if r["R"]==1.]
    x=np.arange(len(rows))
    ax.bar(x-.16, [-r["cone_Rkk"] for r in rows], width=.30, color=blue, label="Null boundary")
    ax.bar(x+.16, [-r["volume_trace"] for r in rows], width=.30, color=rust, label="Bulk trace")
    ax.plot(x,[r["direct"][-1]["area_slope"] for r in rows],"D",markersize=6,color="#222222",label="Direct area")
    ax.axhline(0,color="#777",lw=.6)
    ax.set_xticks(x,["0","0.7",r"$\sqrt{3/2}$","1.8"])
    ax.set_xlabel(r"Prepared gain wavenumber $\kappa$")
    ax.set_ylabel("Area derivative")
    ax.legend(frameon=False, loc="upper left")
    ax=axes[1]
    panel(ax, "B", "Connected fermion slab")
    data=read("diamond/diamond.json")
    eta=data["flat_equal_volume_calibration"]["successive_secants"][0]
    rows=[r for r in data["rows"] if r["kind"]=="stress_tangent" and r["chirality"]==1
          and r["center"]==r["x0"]==r["length"]//2 and r["filling"]==.375]
    rows.sort(key=lambda r:r["length"])
    length=[r["length"] for r in rows]
    ax.plot(length,[-r["delta_S_pure_conditional"] for r in rows],"o-",color=blue,label="Completion (negative)")
    ax.plot(length,[eta*r["correlated_hopping"][0]["delta_two_face_service_area_fixed_volume"] for r in rows],
            "s-",color=rust,label="Flat area estimate (positive)")
    ax.set(yscale="log",xscale="log",ylim=(2e-6,4))
    ax.set_xticks(length,[str(i) for i in length])
    ax.minorticks_off()
    ax.set_xlabel("Axial sites")
    ax.set_ylabel("Absolute entropy slope (nats)")
    ax.legend(frameon=False, loc="center left")
    ax=axes[2]
    panel(ax, "C", "Conformal vacuum intervals")
    intervals=read("projective/orbit.json")[-1]["intervals"]
    values=[r["entropy_change"] for r in intervals]
    preds=[r["flat_slope_times_measured_log_chord"] for r in intervals]
    scale=np.array([-.027,.023])
    ax.plot(scale,scale,color="#8c969e",ls="--",lw=1.2,label="Equal readings")
    ax.scatter(preds,values,s=40,color=green,zorder=3)
    for i,(v,p) in enumerate(zip(values,preds),1):
        ax.annotate(str(i),(p,v),xytext=(5,-8),textcoords="offset points",fontsize=9)
    ax.set(xlim=scale,ylim=scale)
    ax.set_xlabel("Entropy change predicted by correlator (nats)")
    ax.set_ylabel("Measured entropy change (nats)")
    ax.legend(frameon=False, loc="upper left")
    fig.savefig(base/"null_measurements.png",dpi=165,bbox_inches="tight")
    plt.close(fig)


if __name__=="__main__":
    main()

