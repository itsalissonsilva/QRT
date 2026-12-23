"""Render the source-, receiver- and tensor-resolved results from the archived records."""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROOT=Path(__file__).resolve().parent
def data(name):
    return json.loads((ROOT/(name+".json")).read_text(encoding="utf-8"))


def main():
    tests=data("current")["families"]
    receivers=data("release")["receivers"]
    fig,axes=plt.subplots(1,3,figsize=(12,3.9),layout="constrained")
    colors=["#00796b","#54679a","#a34227"]
    ax=axes[0]
    for w,color in zip((.5,.6,.8),colors):
        series=[r for r in tests if r["omega"]==w]
        ax.loglog([r["spacing"] for r in series],[r["max_price_pole_error"] for r in series],
                  "o-",color=color,label=f"{w:g}")
    ax.set(xlabel="Material lattice step",ylabel="Relative rod–cone discrepancy",title="Geometry under refinement")
    ax.legend(title="Source frequency",frameon=False,fontsize=8,title_fontsize=8)
    ax=axes[1]
    scale=1.e3
    for r,marker,color in zip(receivers,["s","o"],colors):
        x=np.arange(3)+(.06 if marker=="o" else -.06)
        ax.plot(x,[v["d_entropy"]*scale for v in r["records"]],marker,linestyle="none",
                color=color,label=f'{r["n"]}³ cells')
    ax.axhline(0,color=".7",linewidth=.9)
    ax.set(xticks=range(3),xticklabels=["x + z","x − z","x + y"],xlabel="Two-site receiver orientation",
           ylabel="Entropy slope (10⁻³ nats)",title="Entropy under the same shear")
    ax.legend(frameon=False,fontsize=8)
    ax=axes[2]
    ref=sorted([r for r in tests if r["spacing"]==.001],key=lambda r:r["omega"])
    # A single common *unit* for both vertical readings, chosen from microscopic a,g,kappa.
    # Multiplication by gamma/(2 pi) leaves the predicted material frequency dependence visible.
    gain=4*.015*.001/(1/(4*.001))
    for j,label,color in zip((0,1),["Scalar","Shear"],[colors[2],colors[0]]):
        ax.plot([r["omega"] for r in ref],[r["required_eta_trace_shear"][j]*gain/(2*np.pi) for r in ref],
                "o-",label=label,color=color)
    ax.axhline(0,color=".6",linewidth=.9)
    ax.set(xlabel="Source frequency",ylabel="Required η × γ / (2π)",title="Normalization required by focusing")
    ax.legend(frameon=False,fontsize=8)
    for ax in axes:
        ax.spines[["top","right"]].set_visible(False)
        ax.tick_params(labelsize=9)
        ax.set_title(ax.get_title(),fontsize=11,pad=10)
    fig.savefig(ROOT/"coherent_response.png",dpi=190)
    plt.close(fig)


if __name__=="__main__":
    main()
