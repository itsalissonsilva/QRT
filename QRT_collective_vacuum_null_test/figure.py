import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    root = Path(__file__).resolve().parent
    rows = json.loads((root/"pulses.json").read_text())["summary"]
    freq = [row["center"] for row in rows]
    shear = [row["checks"]["xz_shear"] for row in rows]
    fig,(left,right) = plt.subplots(1,2,figsize=(9.1,3.6),layout="constrained")
    for key,label,marker,color,size in (
        ("prediction_collar","Fixed-collar prediction","s","#ac4d24",5),
        ("prediction_cone","Cone prediction","o","#48738c",8),
        ("area","Probe readout","x","#163e35",6)):
        left.semilogy(freq,[r[key] for r in shear],marker=marker,color=color,
                      markersize=size,label=label,linewidth=1.2 if key!="area" else 0)
    left.set_title("Pure shear, equal preparation energy",fontsize=11)
    left.set_ylabel(r"Area change ($m^{-2}$)")
    left.legend(frameon=False,fontsize=8,loc="center left")
    for key,label,marker,color in (("trace","Trace","o","#48738c"),("xz_shear","Shear","s","#9b4722")):
        values = np.array([r["checks"][key]["ratio_cone"] for r in rows])
        right.plot(freq,100*(values-1),marker=marker,color=color,label=label)
    right.axhline(0,color="#777777",lw=.8,ls="--")
    right.set_title("Finite-frequency correction",fontsize=11)
    right.set_ylabel(r"$100(\eta_{\mathrm{cone}}\,\delta A/c-1)$ (%)")
    right.legend(frameon=False,fontsize=8)
    for ax in (left,right):
        ax.set_xticks(freq)
        ax.set_xlabel(r"Pulse band center $\omega/m$")
        ax.spines[["top","right"]].set_visible(False)
    fig.savefig(root/"pulse_response.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    main()
