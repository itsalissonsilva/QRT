"""Scientific diagnostic figure from saved records; no fabricated interpolation data."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]


def main():
    load=lambda f:json.loads((ROOT/"data"/f).read_text())
    m=load("modular_microscopic_scaling.json")["rows"]
    g=load("geometric_rigidity.json")["ellipsoids"]
    e=load("equilibrium_compatibility_kernel.json")["regular_kernel_tests"]
    fig,axs=plt.subplots(2,2,figsize=(11,8),constrained_layout=True)
    ns=[r["n"] for r in m]
    axs[0,0].loglog(ns,[max(v["relative_flow_error"] for v in r["flow_records"])
                      for r in m],"o-",label="Maximum tested flow error")
    axs[0,0].loglog(ns,[r["neutral_bilinear_relative_error"] for r in m],
                   "s-",label="Neutral bilinear diagnostic")
    axs[0,0].set(xlabel="Modes per chiral flavor",ylabel="Relative error",
                 title="Actual lattice modular flow")
    axs[0,0].legend(fontsize=8)
    axs[0,1].semilogy(ns,[max(v["microscopic_leakage"] for v in r["localization"]
                              if v["allowed_negative_halfside"]) for r in m],"o-")
    axs[0,1].set(xlabel="Modes per chiral flavor",ylabel="Outside-support norm",
                 title="Allowed half-side localization")
    ss=[r["shape"] for r in g]
    for key,label in [("bulk_op","Bulk tensor"),("neumann_max","Normal derivative"),
                       ("mean_curvature_max","Mean curvature")]:
        axs[1,0].plot(ss,[r[key] for r in g],"o-",label=label)
    axs[1,0].set(xlabel="Ellipsoid parameter (fixed volume)",ylabel="Defect, L = 1",
                 title="Supplementary geometric compatibility")
    axs[1,0].legend(fontsize=8)
    axs[1,1].plot([r["coarse_sites"] for r in e],
                  [r["entropy_covector_kernel_norm"] for r in e],"o-",color="#a24b35")
    axs[1,1].set(xlabel="Coarse sites per wire",ylabel="Entropy gradient on kernel",
                 title="Compatibility does not enforce equilibrium")
    for ax in axs.flat:
        ax.grid(alpha=.2)
    fig.suptitle("WP14: localization progress and the remaining equilibrium obstruction",
                 fontsize=13)
    (ROOT/"figures").mkdir(exist_ok=True)
    fig.savefig(ROOT/"figures/WP14_diagnostics.png",dpi=170)
    fig.savefig(ROOT/"figures/WP14_diagnostics.pdf")
    plt.close(fig)
    print("Wrote PNG and PDF diagnostics from saved data.")


if __name__=="__main__":
    main()
