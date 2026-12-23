"""Visual comparison of stationary, separated-slab information measurements."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


root = Path(__file__).resolve().parent
elastic = json.loads((root/"elastic"/"results.json").read_text(encoding="utf-8"))
bulk = json.loads((root/"bulk"/"all128.json").read_text(encoding="utf-8"))
blue, orange, green = "#245B80", "#AA4C24", "#20775B"
fig,(ax,bx)=plt.subplots(1,2,figsize=(9.4,3.7),constrained_layout=True)
rows=elastic["unpinned"]
ax.plot([r["material_gap"] for r in rows],[r["scaled_quantum_half_mi"] for r in rows],
        color=blue,marker="o",ms=3,label="Quantum link information")
ax.plot([r["material_gap"] for r in rows],[r["scaled_gain_readout_half_mi"] for r in rows],
        color=green,marker="s",ms=3,label="Measured link coordinates")
ax.set(xscale="log",xlabel="Slab width and gap  u  (lattice steps)",ylabel="u² × half mutual information / area",
       title="Unpinned BCC spring ground state",ylim=(0,.00265))
ax.set_xticks([2,4,8,16,32],labels=["2","4","8","16","32"])
rr=[r for r in bulk["slabs"] if r["gap"]<=16]
bx.plot([r["gap"] for r in rr],[r["u2_scaled"]/rr[0]["u2_scaled"] for r in rr],
        color=orange,marker="o",ms=4)
bx.set(yscale="log",xlabel="Slab width and gap  u  (lattice steps)",
       ylabel="u² × leading readout coefficient / value at u = 4",
       title="Weakly coupled rotors in the filled sea")
bx.set_xticks([4,8,12,16])
ax.legend(frameon=False,fontsize=9)
for panel in (ax,bx):
    panel.spines[["top","right"]].set_visible(False)
    panel.grid(axis="y",alpha=.18)
fig.savefig(root/"scaling.png",dpi=190)
