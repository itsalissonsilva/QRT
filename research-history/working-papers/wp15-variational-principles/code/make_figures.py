"""Publication-style finite-model diagnostics from existing WP15 results.

No old package is imported or executed. A-C use D's vacancy/shape model;
D uses E's separate mechanical two-level trace. This is not spectral gravity.
"""
from pathlib import Path
import csv
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FIGURES = ROOT / "figures"
COLORS = {"geometry": "#236B9A", "matter": "#C86D28",
          "sum": "#344454", "action": "#7857A4", "entropy": "#24836D"}


def read(name):
    return json.loads((DATA/name).read_text(encoding="utf-8"))


def main():
    joint = read("relational_joint_equilibrium.json")
    trajectories = read("relational_exchange_trajectories.json")
    mechanical = read("replica_mechanical.json")
    checks = []
    plotted = []

    def check(name, actual, expected, tolerance=1e-9):
        error = float(np.max(np.abs(np.asarray(actual)-np.asarray(expected))))
        if error > tolerance:
            raise AssertionError((name, error, tolerance))
        checks.append({"name": name, "error": error, "tolerance": tolerance})

    def record(panel, curve, x, y):
        plotted.extend({"panel": panel, "curve": curve, "x": float(a), "y": float(b)}
                       for a, b in zip(np.atleast_1d(x), np.atleast_1d(y)))

    def binary_entropy(p):
        return -p*np.log(p)-(1-p)*np.log1p(-p)

    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10,
        "axes.titlesize": 11.5, "axes.titleweight": "bold",
        "axes.labelsize": 10, "axes.spines.top": False,
        "axes.spines.right": False, "axes.linewidth": .7,
        "xtick.labelsize": 9, "ytick.labelsize": 9,
        "legend.fontsize": 9, "legend.frameon": False,
        "pdf.fonttype": 42, "ps.fonttype": 42,
        "savefig.facecolor": "white",
    })
    fig, axes = plt.subplots(2, 2, figsize=(12.5, 8.4))
    fig.subplots_adjust(left=.095, right=.97, top=.855, bottom=.12,
                        wspace=.25, hspace=.47)
    for ax in axes.ravel():
        ax.axhline(0, color="#B6BEC5", lw=.8, zorder=0)
        ax.grid(axis="y", color="#E7EBEF", linewidth=.7)
        ax.set_axisbelow(True)

    # A: stored first-law derivatives at each independent shell equilibrium.
    ax = axes[0,0]
    ms = [2,3,4]
    dg = np.array([joint["joint_models"][str(m)]
                   ["analytic_slopes_geometry_matter_joint"][0] for m in ms])
    dm = np.array([joint["joint_models"][str(m)]
                   ["analytic_slopes_geometry_matter_joint"][1] for m in ms])
    total = dg+dm
    check("count-derived geometry gradients", dg, np.log(ms))
    check("count-derived matter gradients", dm, -np.log(3)*np.ones(3))
    check("unequal-count residual", total, np.log(np.array(ms)/3))
    positions = np.arange(3)
    width = .25
    ax.bar(positions-width/2, dg, width, color=COLORS["geometry"],
           label=r"$dS_G/dp$")
    ax.bar(positions+width/2, dm, width, color=COLORS["matter"],
           label=r"$dS_M/dp$")
    ax.plot(positions, total, "D", color=COLORS["sum"], ms=5.5,
            label="Sum", zorder=4)
    for xx, yy in zip(positions,total):
        ax.annotate(f"{yy:+.3f}" if abs(yy)>1e-10 else "0",
                    (xx,yy), xytext=(0,10), textcoords="offset points",
                    ha="center", fontsize=9, color=COLORS["sum"])
    ax.set_xticks(positions, [f"$m={m}$" for m in ms])
    ax.set_ylim(-1.55,2.02)
    ax.set_ylabel("Entropy derivative (nats)")
    ax.set_xlabel("Matter modes; three active geometry cells")
    ax.set_title("A  Physical shell: state-count condition", loc="left", pad=12)
    ax.legend(ncol=3, loc="upper left", columnspacing=1.3, handlelength=1.5)
    for curve, yy in [("dS_geometry_dp",dg),("dS_matter_dp",dm),("sum",total)]:
        record("A",curve,ms,yy)

    # B: analytic path follows the actual independent physical block counts.
    ax = axes[0,1]
    reference = joint["joint_models"]["3"]
    p = np.linspace(.3,.7,241)
    sg = binary_entropy(p)+np.log(4)+p*np.log(3)
    sm = binary_entropy(p)+(1-p)*np.log(3)
    sj = binary_entropy(p)+np.log(12)
    check("balanced reference entropies",
          [binary_entropy(.5)+np.log(4)+.5*np.log(3),
           binary_entropy(.5)+.5*np.log(3),binary_entropy(.5)+np.log(12)],
          reference["reference_entropies_geometry_matter_joint"])
    sg0,sm0,sj0 = reference["reference_entropies_geometry_matter_joint"]
    ax.plot(p,sg-sg0,color=COLORS["geometry"],lw=2,label=r"$\Delta S_G$")
    ax.plot(p,sm-sm0,color=COLORS["matter"],lw=2,label=r"$\Delta S_M$")
    ax.plot(p,sg+sm-sg0-sm0,color=COLORS["sum"],ls="--",lw=1.7,
            label="Marginal sum")
    ax.axvline(.5,color="#A9B2BB",lw=.8,ls=":")
    ax.scatter([.5],[0],s=27,color=COLORS["sum"],zorder=4)
    ax.set_title("B  Balanced shell: first-order compensation",loc="left",pad=12)
    ax.set_xlabel(r"Geometry excitation probability $p$")
    ax.set_ylabel("Entropy change from equilibrium (nats)")
    ax.set_xlim(.3,.7)
    ax.set_ylim(-.34,.23)
    ax.legend(loc="upper left",ncol=3,columnspacing=1.,handlelength=1.5)
    ax.text(.5,.05,r"$\Delta\langle\sum Q_{12}\rangle=p-\frac{1}{2}$"
            "\n"+r"$V,\ Q,\ \langle H\rangle$ fixed",
            transform=ax.transAxes,ha="center",va="bottom",fontsize=9,
            bbox={"facecolor":"white","edgecolor":"none","pad":2})
    for curve,yy in [("delta_entropy_geometry",sg-sg0),
                     ("delta_entropy_matter",sm-sm0),
                     ("delta_marginal_entropy_sum",sg+sm-sg0-sm0),
                     ("delta_joint_entropy",sj-sj0),
                     ("delta_shape_Q12_sum",p-.5)]:
        record("B",curve,p,yy)

    # C: actual stored unitary trajectory, not an entropy-gradient trajectory.
    ax = axes[1,0]
    rows = trajectories["3"]
    times = np.array([r["time"] for r in rows])
    shape = np.array([r["shape_Q12_sum"] for r in rows])
    exc = np.array([r["geometry_excitation"] for r in rows])
    energy = np.array([r["energy"] for r in rows])
    ent = np.array([r["entropy_joint"] for r in rows])
    check("shape occupation identity on trajectory",shape,exc-2.25)
    check("trajectory energy conservation",energy,energy[0],1e-11)
    check("trajectory joint entropy conservation",ent,ent[0],1e-11)
    ax.plot(times,shape-shape[0],color=COLORS["geometry"],lw=1.9,
            marker="o",ms=3.4,markevery=2)
    ax.set_xlabel("Physical time (model units)")
    ax.set_ylabel(r"$\Delta\langle\sum_c Q_{12,c}\rangle$")
    ax.set_title("C  Same shell: physical quantum-shape exchange",loc="left",pad=12)
    ax.set_xlim(times[0],times[-1])
    ax.set_ylim(-.18,.05)
    ax.text(.98,.95,r"Preparation $p(0)=0.72$"
            "\n"+r"$V,\ Q,\ \langle H\rangle,\ S_{GM}$ conserved",
            ha="right",va="top",transform=ax.transAxes,fontsize=9)
    ax.text(.02,.045,"Unitary dynamics from a nonequilibrium state",
            transform=ax.transAxes,fontsize=9,color="#48535D")
    record("C","delta_shape_Q12_sum",times,shape-shape[0])
    record("C","geometry_excitation",times,exc)
    record("C","energy",times,energy)
    record("C","joint_entropy",times,ent)

    # D: E's DIFFERENT model, recomputed from its stored H(q) parameters.
    ax = axes[1,1]
    q0,m,beta = mechanical["q_star"],mechanical["m"],mechanical["beta"]
    check("mechanical beta convention",beta,1.)
    q=np.linspace(q0-.2,q0+.2,241)
    x=m+q
    gamma=q*q-np.logaddexp(x,-x)
    se=np.logaddexp(x,-x)-x*np.tanh(x)
    gam0=q0*q0-np.logaddexp(m+q0,-m-q0)
    se0=np.logaddexp(m+q0,-m-q0)-(m+q0)*np.tanh(m+q0)
    check("mechanical action reference",gam0,mechanical["gamma_star"])
    check("mechanical entropy reference",se0,mechanical["entropy"])
    force=2*q0-np.tanh(m+q0)
    slope=-(m+q0)/np.cosh(m+q0)**2
    hessian=2-1/np.cosh(m+q0)**2
    check("mechanical action stationarity",force,0.)
    check("mechanical entropy slope",slope,mechanical["entropy_gradient"])
    check("mechanical stable action Hessian",hessian,mechanical["action_hessian"])
    ax.plot(q,gamma-gam0,lw=2,color=COLORS["action"],label=r"$\Delta\Gamma/\hbar$")
    ax.plot(q,se-se0,lw=2,color=COLORS["entropy"],label=r"$\Delta S$")
    ax.axvline(q0,color="#A9B2BB",lw=.8,ls=":")
    ax.scatter([q0],[0],s=27,color=COLORS["sum"],zorder=4)
    ax.set_title("D  Separate two-level mechanical trace",loc="left",pad=12)
    ax.set_xlabel(r"Mechanical coordinate $q$")
    ax.set_ylabel(r"Change from $q_*=1/4$")
    ax.set_xlim(q[0],q[-1])
    ax.set_ylim(-.105,.12)
    ax.legend(loc="upper left",ncol=2)
    ax.text(.97,.95,r"$\Gamma'(q_*)=0,\ \Gamma''(q_*)=1.25$"
            "\n"+rf"$S'(q_*)={slope:.3f}\ne 0$",
            transform=ax.transAxes,ha="right",va="top",fontsize=9)
    ax.text(.03,.05,r"$H(q)=q^2 I+(m+q)\sigma_z,\quad\beta=\hbar=1$",
            transform=ax.transAxes,fontsize=9,color="#48535D")
    record("D","delta_action_over_hbar",q,gamma-gam0)
    record("D","delta_entropy",q,se-se0)

    fig.suptitle("Finite-model variational diagnostics",x=.095,y=.98,
                 ha="left",fontsize=17,fontweight="bold")
    fig.text(.095,.938,"Quantum-shape charge shells (A–C) and an independent mechanical trace (D)",
             fontsize=11,color="#48535D")
    fig.text(.095,.038,"Finite statistical tests only  •  No spectral-area law or gravitational identification",
             fontsize=9.5,color="#48535D")
    FIGURES.mkdir(exist_ok=True)
    for suffix in ["png","pdf"]:
        fig.savefig(FIGURES/f"WP15_variational_diagnostics.{suffix}",dpi=240)
    plt.close(fig)
    with (DATA/"relational_figure_arrays.csv").open("w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=["panel","curve","x","y"])
        writer.writeheader()
        writer.writerows(plotted)
    validation={"source_files":["relational_joint_equilibrium.json",
                 "relational_exchange_trajectories.json","replica_mechanical.json"],
                "panels_A_B_C_model":"D vacancy/shape charge shell",
                "panel_D_model":"E separate two-level mechanical trace",
                "checks":checks,"plotted_rows":len(plotted),
                "figure_png":"figures/WP15_variational_diagnostics.png",
                "figure_pdf":"figures/WP15_variational_diagnostics.pdf"}
    (DATA/"relational_figure_validation.json").write_text(
        json.dumps(validation,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"checks_passed":len(checks),"plotted_rows":len(plotted),
                      "figure_png":validation["figure_png"],
                      "figure_pdf":validation["figure_pdf"]},indent=2))


if __name__=="__main__":
    main()
