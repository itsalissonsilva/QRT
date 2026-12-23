"""Phase selection, loss of memory and timelike stress content from the numerical records."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parent
def read(name):
    return json.loads((ROOT/(name+".json")).read_text(encoding="utf-8"))


if __name__=="__main__":
    fig,axes=plt.subplots(1,3,figsize=(12.3,3.9),layout="constrained")
    teal="#007869"; red="#a23f23"; blue="#46669b"
    a=axes[0]
    for k,label,color in [(.65,"Disordered",blue),(1.,"Critical",teal),(1.3,"Coexistence mixture",red)]:
        r=[x for x in read("selection")["moments"] if x["coupling"]==k]
        a.loglog([x["n"] for x in r],[x["relative_closed"] for x in r],"o-",label=label,color=color)
    a.set(xlabel="Number of modules",ylabel="Relative worst-case error",title="Closed boundary, static response")
    a.legend(frameon=False,fontsize=8)
    a=axes[1]
    for c,label,color,marker in zip(read("exchange"),["Uniform exchange","Unequal exchange","Frozen second latch"],
                                      [teal,blue,red],["o","x","s"]):
        a.semilogy([r["t"] for r in c["history"]],[r["worst_closed"] for r in c["history"]],
                   marker+"-",label=label,color=color)
    a.set(xlabel="Time after release",ylabel="Worst-case error (nats per module)",title="Closed boundary, token exchange")
    a.legend(frameon=False,fontsize=8)
    a=axes[2]
    records=[r for r in read("stress_rank")["shells"] if r["mass"]==.2]
    x=np.arange(len(records))
    scalar=np.array([r["scalar_weight"]/(r["scalar_weight"]+5*r["traceless_weight_each"]) for r in records])
    a.bar(x,scalar,.54,color=red,label="Scalar")
    a.bar(x,1-scalar,.54,bottom=scalar,color=teal,label="Five traceless")
    a.set(xticks=x,xticklabels=[r["omega"] for r in records],ylim=(0,1.23),yticks=[0,.25,.5,.75,1],
          xlabel="Rest-frame frequency (mass = 0.2)",ylabel="Fraction of stress spectral weight",
          title="Relativistic vacuum")
    a.legend(frameon=False,fontsize=8,ncol=2,loc="upper center")
    for a in axes:
        a.spines[["right","top"]].set_visible(False)
        a.tick_params(labelsize=9)
        a.set_title(a.get_title(),fontsize=11,pad=9)
    fig.savefig(ROOT/"phase_response.png",dpi=185)
    plt.close(fig)
