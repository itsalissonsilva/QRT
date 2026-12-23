import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.linalg import expm


def main():
    root=Path(__file__).resolve().parent
    load=lambda file: json.loads((root/file).read_text(encoding="utf-8"))
    receiver=load("receiver.json")["routing"]
    transport=load("transport.json")["finite_size"]
    dynamics=load("dynamics.json")
    fig,(left,middle,right)=plt.subplots(1,3,figsize=(11.6,3.5),layout="constrained")
    r=np.linspace(.25,1.,100)
    left.plot(r,np.sqrt(2/3)*(2+r*r),color="#07566a",label="Isotropic")
    left.plot(r,2*(1-r*r)/np.sqrt(15),color="#a54a23",label="Shear (five modes)")
    for i,color in ((0,"#07566a"),(-1,"#a54a23")):
        left.scatter([row["amplitude_gain"] for row in receiver],
                     [row["frame_singular_values"][i] for row in receiver],s=16,color=color)
    left.set(xlabel="Directional amplitude gain",ylabel="Spanning singular value",title="What the calibration can resolve")
    left.legend(frameon=False,fontsize=8)
    length=np.array([row["panel_size"] for row in transport])
    middle.loglog(length,[1/row["gap"] for row in transport],"o-",color="#07566a")
    middle.set(xticks=length,xticklabels=length,xlabel="Number of outcome pairs",
               ylabel="Relaxation time (clock units)",title="Mixing slows with panel size")
    middle.minorticks_off()
    for mode,color,label in (("closed","#777777","Coherent rotation"),("reduced_open","#07566a","Unobserved flips")):
        rows=dynamics[mode]["samples"]
        w=dynamics["omega"]
        g=dynamics[mode]["gamma"]
        generator=np.array([[0.,-w],[w,-g]])
        times=np.linspace(rows[0]["t"],rows[-1]["t"],250)
        radii=np.array([np.linalg.norm(expm(t*generator)@dynamics["initial_xy"]) for t in times])
        join=((1+radii)*np.log1p(radii)+(1-radii)*np.log1p(-radii))/2
        right.plot(times,join,color=color,label=label)
        right.scatter([d["t"] for d in rows],[d["joining_nats"] for d in rows],s=9,color=color)
    right.set(xlabel="Time (clock units)",ylabel="Joining cost (nats)",title="Fixed local marginals")
    right.legend(frameon=False,fontsize=8)
    for ax in (left,middle,right):
        ax.title.set_fontsize(10)
        ax.tick_params(labelsize=8)
        ax.spines[["top","right"]].set_visible(False)
    fig.savefig(root/"collective_responses.png",dpi=180)
    plt.close(fig)


if __name__=="__main__":
    main()
