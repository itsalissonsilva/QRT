"""Summary of measured slopes in the native BCC models."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

root=Path(__file__).resolve().parent
load=lambda name:json.loads((root/name).read_text())
blue,red,green="#245C80","#B45538","#237563"

def main():
    data=load("cyclic/joint.json")[:4]
    balls=load("cyclic/geometry.json")["balls"]
    plt.rcParams.update({"font.size":10,"axes.titlesize":11})
    fig,axes=plt.subplots(1,3,figsize=(14,4.1),layout="constrained")
    for ax,title in zip(axes,["A   Eight fluctuating BCC links","B   Two operations on one vacuum","C   Fixed-volume geodesic balls"]):
        ax.set_title(title,loc="left",fontweight="semibold",pad=12)
        ax.spines[["right","top"]].set_visible(False)
        ax.grid(axis="y",alpha=.16); ax.set_axisbelow(True)
    ax=axes[0]
    g=[v['gamma'] for v in data]
    ax.plot(g,[v["rows"][1]["complete_conditional_slope"] for v in data],"o-",color=blue,label="Full quantum calculation")
    ax.plot(g,[v["rows"][1]["flat_predicted_completion"] for v in data],"s--",color=red,label="Flat prediction")
    ax.set_xscale("log"); ax.set_xticks(g,[str(x) for x in g]); ax.minorticks_off()
    ax.set_xlabel("Native modulation strength"); ax.set_ylabel("Completion slope (nats)")
    ax.legend(frameon=False,loc="upper left",fontsize=9)
    ax=axes[1]; labels=["Assisted\nlink pulse","Link + mass\ncommutator"]
    rows=[data[-1]["rows"][i] for i in [1,6]]
    x=np.arange(2)
    ax.bar(x-.16,[r["complete_conditional_slope"] for r in rows],width=.32,color=blue,label="Full completion")
    ax.bar(x+.16,[r["flat_predicted_completion"] for r in rows],width=.32,color=red,label="From measured gain")
    ax.axhline(0,color="#666",lw=.7)
    ax.set_xticks(x,labels); ax.set_ylabel("Completion slope (nats)"); ax.set_ylim(-3.6,1)
    ax.legend(frameon=False,loc="lower left",fontsize=9)
    ax=axes[2]
    for v,col,label in [(0,blue,"Resting ball"),(.6,green,"Tilt speed 0.6"),(.8,red,"Tilt speed 0.8")]:
        rows=[r for r in balls if r["radial_drive"]==4 and r["velocity"]==v and r["axis"]==[1.,0.,0.]]
        ax.plot([r["R_over_a"] for r in rows],[r["ratio"] for r in rows],"o-",color=col,label=label)
    ax.axhline(1,color="#7b8490",lw=.8,ls="--")
    ax.set_xscale("log"); ax.set_xticks([4,8,16,32,64],["4","8","16","32","64"]); ax.minorticks_off()
    ax.set_xlabel("Ball radius / flat lattice step"); ax.set_ylabel("Completion / flat area prediction")
    ax.legend(frameon=False,fontsize=9)
    fig.savefig(root/"bcc_statistical_response.png",dpi=155,bbox_inches="tight");plt.close(fig)

if __name__=="__main__":
    main()

