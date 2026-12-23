"""Plot independent 3D BCC matter measurements against their continuum predictions."""
from pathlib import Path
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


HERE = Path(__file__).resolve().parent
stress = json.loads((HERE/"stress/wilson_stress.json").read_text())["rows"]
slabs = json.loads((HERE/"stress/halfspace.json").read_text())
fig,(left,right)=plt.subplots(1,2,figsize=(10.8,4.15),layout="constrained")
colors=["#147473","#973f1d"]
for j,(color,title) in enumerate(zip(colors,("Null direction along separation","Null direction across separation"))):
    rows=[r for r in stress if r["on_refinement"]]
    left.plot([r["distance"] for r in rows],[r["measured_over_continuum"][j+1] for r in rows],
              "o-",color=color,lw=1.9,label=title)
left.axhline(1.,color="#393c44",ls="--",lw=1.3,label="Continuum prediction")
left.axhline(0.,color="#939393",lw=.7)
left.set(title="Null stress away from the source",xlabel="Source–receiver separation  r  (box side = 6r)",
         ylabel="Measured / continuum stress response",xticks=[8,12,16,20,24])
left.legend(frameon=False,fontsize=8,loc="lower right")
for row,style,color in [(slabs[-3],"s",colors[1]),(slabs[-1],"o",colors[0])]:
    d=np.array(row["cut_distance"])
    y=np.array(row["site_source_completion"])
    # Distances displayed agree on both finite boxes and place support inside M.
    visible=(d>=2.5)&(d<=11.5)
    right.plot(d[visible],-y[visible],style,mfc="none",color=color,ms=5,
               label=f"BCC slab, box side {row['length']}")
d=np.linspace(2.3,12,80)
prefactor=-slabs[-1]["infinite_halfspace"][0]*slabs[-1]["cut_distance"][0]**3
right.plot(d,prefactor/d**3,"--",lw=1.3,color="#393c44",label="Continuum half-space")
right.set(yscale="log",title="Exterior response from the regional covariance",
          xlabel="Source depth from the planar cut  d",ylabel=r"Completion decrease  $-\partial_s C_M$ (nats)")
right.legend(frameon=False,fontsize=8)
for ax in (left,right):
    ax.spines[["top","right"]].set_visible(False)
    ax.grid(axis="y",alpha=.23)
fig.savefig(HERE/"three_dimensional_response.png",dpi=185)
plt.close(fig)
