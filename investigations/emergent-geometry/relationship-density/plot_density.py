"""Plot two independent static density tests from saved results."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


root = Path(__file__).resolve().parent
collar = json.loads((root/"collar.json").read_text(encoding="utf-8"))
bands = json.loads((root/"bands"/"results.json").read_text(encoding="utf-8"))
fig, (left, right) = plt.subplots(1, 2, figsize=(9.0, 3.7), constrained_layout=True)
blue, orange, green = "#254F79", "#AD4F20", "#19705D"
j = np.linspace(.8,1.2,161)
left.axhline(1, color="#a0a0a0", linewidth=.8)
left.plot(j,j*j,color=orange,label="All cut bonds")
left.plot(j,3*j*j*(1-2*j/3),color=green,ls="--",label="Bonds spanning collar of width 2a/3")
fine = [r for r in bands["uniform_instantaneous"] if r["spacing"]==.015 and r["normal"]=="100"]
left.scatter([r["gain"] for r in fine],[r["proper_over_flat"] for r in fine],
             color=blue,marker="s",s=27,label="Propagating matter channels")
left.set(xlabel="Uniform hopping gain  J", ylabel="Density per proper area / flat density",
         title="Fixed material plane")
rows = collar["spheres"]
base = rows[0]["area_prediction"]
x = [r["width"]/r["spacing"] for r in rows]
right.plot(x,[r["area_prediction"]/base for r in rows],color=blue,marker="o",ms=4,
           label="Prediction from flat spheres")
right.plot(x,[r["slope"]/base for r in rows],color=orange,marker="s",ms=4,
           label="Bond entropy across the collar")
right.set(xlabel="Proper collar width / material spacing  a",
          ylabel="Response / unbuffered area prediction",title="Curvature change at fixed volume")
for axis in (left,right):
    axis.spines[["top","right"]].set_visible(False)
    axis.legend(fontsize=8,frameon=False,loc="best")
    axis.grid(axis="y",alpha=.15)
fig.savefig(root/"density_tests.png",dpi=190)
