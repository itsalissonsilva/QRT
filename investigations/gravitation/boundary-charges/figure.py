"""Plot computed forward charges and the two scalar-response protocols."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter


HERE = Path(__file__).resolve().parent
data = json.loads((HERE/"temporal/normal_charge.json").read_text())
bulk = json.loads((HERE/"temporal/pulse.json").read_text())
rows = sorted((r for r in bulk if r["flavors"]==64 and r["mesh"]==72),
              key=lambda r:r["momentum"])
plt.rcParams.update({"axes.spines.top":False, "axes.spines.right":False,
                     "font.size":10, "axes.titlelocation":"left", "axes.titleweight":"bold"})
fig, (a,b) = plt.subplots(1,2,figsize=(9,3.65),layout="constrained")
for key, label, color, marker in [("matched","Matched speeds","#116055","o"),
                                   ("slower_frame","Half-speed frame","#7758a1","s")]:
    x = sorted(data[key],key=lambda r:r["p"])
    a.plot([r["p"] for r in x],[r["frame_to_matter"] for r in x],marker=marker,
           color=color,label=label,lw=1.7,ms=4)
for level in (1,.25):
    a.axhline(level,c=".55",ls=":",lw=.9,zorder=0)
a.set(title="A   Normal transformation on carriers",xlabel="Incident momentum  p",
      ylabel="Frame / matter matrix element", xscale="log",ylim=(.09,1.17))
a.set_yticks([.25,.5,.75,1.0])
a.legend(loc="center left", frameon=False)
for key,lab,color,symbol in [("proper_pulse_ratio","Temporal pulse  (negative)","#385e95","s"),
                             ("proper_static_residue","Static energy load  (positive)","#b65321","o")]:
    b.plot([r["momentum"] for r in rows],[abs(r[key]) for r in rows],color=color,
           marker=symbol,label=lab,lw=1.7,ms=4)
b.set(title="B   Scalar response at matched speeds",xlabel="Source momentum  q",
      ylabel=r"$|q_{\rm proper}^{2}\,\delta\log J / \delta\rho|$",
      xscale="log",yscale="log",ylim=(1.15e-8,4.2e-3))
b.legend(loc="center left",frameon=False)
for ax in (a,b):
    ax.set_xticks([.025,.05,.1,.2,.4])
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x,_:f"{x:g}"))
    ax.tick_params(which="minor",labelbottom=False)
    ax.grid(axis="y",alpha=.14)
fig.savefig(HERE/"common_charge_and_scalar_response.png",dpi=190,bbox_inches="tight")

