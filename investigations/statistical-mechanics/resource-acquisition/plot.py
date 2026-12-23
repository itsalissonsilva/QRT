"""Draw the acquisition frontier, oriented face response and long-wave shear results."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


root = Path(__file__).resolve().parent
def read(name):
    return json.loads((root/name).read_text(encoding="utf-8"))


surface = read("surface.json")
frontier = read("optimization/frontier.json")["stock_frontier"]
transport = read("transport/contact.json")["tensor"][-1]
fig, (a,b,c) = plt.subplots(1,3,figsize=(12.3,3.7),layout="constrained")
teal, red = "#15636d", "#a64024"
rows = [r for r in frontier["rows"] if r["amount"]<=5]
x = np.array([r["amount"] for r in rows])
y = [r["cost"] for r in rows]
a.scatter(x,y,color=teal,label="Optimized purchases")
point = frontier["heldout"]
t = np.linspace(1.71,2.29)
a.plot(t,point["budget"]+point["marginal_price"]*(t-2),color=red,label="Marginal price at 2 ebits")
a.set(xlabel="Required output (ebits)", ylabel="Minimum activation credits",title="Purchasing with existing stock")
a.legend(frameon=False,fontsize=8,loc="upper left")
normal = np.array(surface["face_normals"])
tilt = normal[:,0]*normal[:,2]
reading = surface["rotations"][6]
order = np.argsort(tilt)
b.plot(tilt[order],np.array(reading["area_fractions"])[order], color=teal, label="Area from priced sides")
scaled = np.array(reading["modular_by_face"])/(surface["eta_one_isolated_face"]*surface["reference_area"])
b.scatter(tilt,scaled,facecolors="white",edgecolors=red,label="Yield at vacuum calibration",zorder=3)
b.axhline(0,lw=.7,color="#777")
b.set(xlabel=r"Face orientation, $n_xn_z$",ylabel="Fractional area slope",title="Pure shear on 20 material faces")
b.legend(frameon=False,fontsize=8)
eig = transport["transfer_eigenvalues"]
vals = [eig[-1],np.mean(eig[:2]),np.mean(eig[2:5])]
bars = c.bar(["Isotropic","Diagonal\ntraceless","Off-diagonal\nshear"],vals,width=.58,color=[teal,red,red])
c.axhline(1,color="#555",ls="--",lw=.8)
c.bar_label(bars,fmt="%.2f",padding=2)
c.set(ylim=(0,1.17),ylabel="Propagation strain / priced strain",title="Six infrared strain components")
for ax in (a,b,c):
    ax.spines[["top","right"]].set_visible(False)
fig.savefig(root/"acquisition_tests.png",dpi=170)
