"""Draw the spectral and optical comparisons from the archived scalar-pair calculation."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


root=Path(__file__).resolve().parent
data=json.loads((root/"scalar_pairs.json").read_text())
fig,(left,right)=plt.subplots(1,2,figsize=(10,4),layout="constrained")
test=data["identical_null_sheet"]
for entry,color in zip(test["examples"],["#255e81","#aa4a27"]):
    left.plot(test["boost_frequencies"],entry["polar_diagonal"],lw=2,color=color,
              label=f"Pair mass {entry['pair_mass']:.2f} m")
left.set(title="Equal area on one null sheet",xlabel="Boost frequency",
         ylabel="Change in positive polar factor")
left.legend(frameon=False)
curves=data["screens"][1]["curves"]
v=[r["v"] for r in curves]
eta=data["eta_opposite_charge"]
right.plot(v,[eta*r["area"] for r in curves],lw=2.1,color="#255e81",
           label="Area, massless exchange")
right.plot(v,[eta*r["massive_area"] for r in curves],lw=1.6,ls="--",color="#aa4a27",
           label="Area, massive exchange")
right.plot(v[::3],[r["completion"] for r in curves[::3]],ls="none",marker="o",ms=4.5,
           mfc="white",mec="#282b2f",label="Weighted polar response")
right.set(title="Four pair masses in one source",xlabel=r"Affine cut $v$ in units of $m^{-1}$",
          ylabel=r"Completion and flat-calibrated $\eta\,\delta a/a_0$")
right.legend(frameon=False,fontsize=8)
for ax in (left,right):
    ax.spines[["top","right"]].set_visible(False)
    ax.grid(axis="y",alpha=.18)
fig.savefig(root/"polar_and_optical.png",dpi=180)
