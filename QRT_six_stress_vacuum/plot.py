"""Plot the pure-shear holdout from the archived independent calculations."""
from pathlib import Path
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
import numpy as np


base=Path(__file__).resolve().parent
data=json.loads((base/"abjm_shear.json").read_text())
samples=data["pure_shear_angles"]
fig,(a,b)=plt.subplots(1,2,figsize=(9,3.8),width_ratios=(1.65,1),layout="constrained")
x=[row["degrees"] for row in samples]
a.plot(x,[row["completion"] for row in samples],lw=2.2,color="#1b6377",label="Matter modular response")
a.plot(x[::2],[row["eta_times_area"] for row in samples[::2]],"o",ms=5,mfc="white",
       mec="#983a17",label=r"Independent price, $\eta\,\delta a/a_0$")
a.axhline(0,color="#888",lw=.7)
a.spines[["top","right"]].set_visible(False)
a.set(xlabel=r"Ray angle in the $xz$ plane (degrees)",ylabel="Response per unit pair amplitude",
      title="Rotating the ray through a pure shear",xticks=[-90,-45,0,45,90])
a.legend(loc="upper left",fontsize=8,frameon=False)
matrix=np.array(data["pure_shear_y_screen_per_kappa2"])
b.imshow(matrix,cmap="RdBu_r",norm=TwoSlopeNorm(0,-.15,.15))
for i in range(2):
    for j in range(2):
        v=matrix[i,j]
        b.text(j,i,"0" if abs(v)<1e-10 else f"{v:.3f}",ha="center",va="center",
               color="white" if abs(v)>.09 else "#222",fontsize=13)
b.set(xticks=[0,1],yticks=[0,1],xticklabels=["x","z"],yticklabels=["x","z"],
      title="Transverse strain for a y-directed ray",xlabel=r"Strain in units of $\kappa_4^2 B$")
fig.savefig(base/"pure_shear.png",dpi=180)
