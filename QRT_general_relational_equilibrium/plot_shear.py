"""Plot the held-out null directions for the scalar-calibrated geometry."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


root=Path(__file__).resolve().parent
data=json.loads((root/"shear_readout.json").read_text())
rows=[r for r in data["profiles"] if r["pair_mass"]==2.61]
theta=np.linspace(0,90,300)
fig,ax=plt.subplots(figsize=(7.4,3.9),layout="constrained")
ax.plot(theta,1.5*np.sin(np.deg2rad(theta))**2,label="Tensor response from physical stress",
        color="#215e79",lw=2.5)
ax.axhline(1,color="#a34b21",lw=1.8,ls="--",label="Area predicted by the scalar-calibrated rods")
ax.plot(np.rad2deg(np.arccos([r["ray_axis_cosine"] for r in rows])),
        [r["response_over_scalar"] for r in rows],ls="none",marker="o",ms=6,
        mec="#215e79",mfc="white",label="Independent modular-spectrum integral")
ax.set(xlabel="Angle between the null ray and the preparation axis (degrees)",
       ylabel="Response / isotropic reference",xlim=(-2,92),ylim=(-.08,1.67),
       xticks=[0,15,30,45,60,75,90])
ax.legend(loc="upper left",fontsize=8.5,frameon=False)
ax.spines[["top","right"]].set_visible(False)
ax.grid(axis="y",alpha=.18)
fig.savefig(root/"tensor_holdout.png",dpi=180)
