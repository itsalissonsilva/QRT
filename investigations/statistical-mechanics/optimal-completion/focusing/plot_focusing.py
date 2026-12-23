"""Plot null-cut focusing using the archived independent real-time stress meter."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


HERE = Path(__file__).resolve().parent
COMPLETION = "#0b7168"
AREA = "#b35424"
STRESS = "#253248"


def responses(row):
    pencil = row["null_pencil"]
    v = np.array(pencil["v"])
    dv = np.diff(v)
    assert np.all(dv == dv[0])
    completion = np.diff(pencil["statistical"], n=2) / dv[0]**2
    area = row["calibration"]["eta_transverse"] * np.diff(pencil["priced_area"], n=2) / dv[0]**2
    stress = -2*np.pi*np.array(pencil["real_time_chiral_stress"])[1:-1]
    residual = np.array([np.linalg.norm(a-stress)/np.linalg.norm(stress) for a in (completion,area)])
    archived = pencil["real_time_focus"]
    np.testing.assert_allclose(residual, [archived["statistical_line_residual"],
                                          archived["transverse_line_residual"]], rtol=1e-12)
    return v[1:-1], completion, area, stress, residual


def main():
    rows = json.loads((HERE/"selected_cuts.json").read_text(encoding="utf-8"))
    rows = sorted((r for r in rows if r["scaling"]=="line" and r["profile"]=="one_bump"),
                  key=lambda r:r["length"])
    sizes = [r["length"] for r in rows]
    assert sizes == [256,512,1024]
    largest = rows[-1]
    width = largest["pulse_halfwidth"]
    v, c, area, stress, _ = responses(largest)
    z = (v - 3*largest["length"]/8)/width
    r_c, r_a = np.array([responses(r)[-1] for r in rows]).T

    plt.rcParams.update({"font.size":10,"axes.titlelocation":"left","axes.titleweight":"bold",
                         "axes.spines.top":False,"axes.spines.right":False})
    fig, (left,right) = plt.subplots(1,2,figsize=(9.7,3.7),layout="constrained",
                                     gridspec_kw={"width_ratios":[1.5,1]})
    left.plot(z,width**2*c,color=COMPLETION,lw=2.3,label=r"Completion  $c''$")
    left.plot(z,width**2*stress,color=STRESS,lw=1,ls=":",marker="o",markevery=3,
              ms=3.9,mfc="white",mew=.9,label=r"Traveling stress  $-2\pi\,\delta T_{vv}$")
    left.plot(z,width**2*area,color=AREA,lw=1.9,ls="--",label=r"Transverse rods  $\eta\,\delta A''$")
    left.set(xlim=(-1.32,1.32),ylim=(-.65,1.20),title=r"A   Null-cut response at $L=1024$",
             xlabel=r"Cut position  $(v-3L/8)/w$",ylabel=r"Response multiplied by $w^2$")
    left.set_xticks([-1,-.5,0,.5,1])
    left.legend(frameon=False,fontsize=8.6,loc="upper left",handlelength=2.2)

    right.plot(sizes,r_a,"s--",color=AREA,lw=1.8,ms=4.8)
    right.plot(sizes,r_c,"o-",color=COMPLETION,lw=1.9,ms=5)
    right.set(xscale="log",yscale="log",xlim=(225,1210),ylim=(.023,1.7),
              title="B   Approach to the line limit",
              xlabel=r"Tube length  $L$ (lattice units)",ylabel="Relative RMS error against stress")
    right.set_xticks(sizes,labels=[str(x) for x in sizes])
    right.set_yticks([.03,.1,.3,1],labels=["0.03","0.1","0.3","1"])
    right.tick_params(axis="x",which="minor",bottom=False,labelbottom=False)
    right.text(300,1.15,"Transverse rods",color=AREA,fontsize=9)
    right.text(325,.076,"Completion",color=COMPLETION,fontsize=9)
    for axis in (left,right):
        axis.grid(axis="y",lw=.65,alpha=.22)
    img = HERE/"focusing.png"
    fig.savefig(img,dpi=195)
    plt.close(fig)
    print(img.name,sizes,r_c.tolist(),r_a.tolist())


if __name__=="__main__":
    main()

