"""Scientific WP17 figure from saved experiment outputs only; no fitted data."""
from pathlib import Path
import hashlib
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.lines import Line2D
import numpy as np

ROOT=Path(__file__).resolve().parents[1]


def main():
    sources=["data/connected_geometry.json","data/counting_connected.json","data/equilibrium_connected.json"]
    geometry,counting,equilibrium=[json.loads((ROOT/p).read_text(encoding="utf-8")) for p in sources]
    plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,
                         "axes.titleweight":"bold","savefig.dpi":200,"pdf.fonttype":42})
    fig,axes=plt.subplots(1,3,figsize=(15.8,5.2),gridspec_kw={"width_ratios":[1.12,1,1.13]})
    fig.subplots_adjust(left=.035,right=.985,bottom=.19,top=.83,wspace=.37)
    ax=axes[0];strip=geometry["strips"][2]
    v=np.asarray(strip["vertices"])
    hubs=[]
    for i,face in enumerate(strip["faces"]):
        p=v[face];h=p.mean(axis=0);hubs.append(h)
        ax.add_patch(Polygon(p,facecolor=["#dbeafe","#e0f2fe"][i],edgecolor="#235789",lw=1.8))
        for q in p:ax.plot([h[0],q[0]],[h[1],q[1]],color="#b56917",ls=":",lw=1.25,zorder=3)
        ax.scatter(*h,s=45,marker="s",color="#b56917",zorder=6)
        ax.text(h[0]+(-.29 if i==0 else .1),h[1]+(.13 if i==0 else -.1),
                f"$h_{i}$",color="#925710",fontsize=10)
    ax.plot(v[[0,3],0],v[[0,3],1],color="#087f8c",ls="--",lw=1.5,zorder=4)
    route=[v[0],hubs[0],v[1],hubs[1],v[3]]
    route=np.asarray(route)
    ax.plot(route[:,0],route[:,1],color="#b56917",lw=2.2,zorder=5)
    ax.scatter(v[:,0],v[:,1],color="#17324d",s=38,zorder=7)
    for i,q in enumerate(v):
        ax.text(q[0],q[1]+(.17 if q[1]>0 else -.25),f"$v_{i}$",ha="center")
    ax.set(xlim=(-.3,3.3),ylim=(-.65,2.25));ax.set_aspect("equal");ax.axis("off")
    ax.set_title("A  Physical gluing, local spectral atlas",pad=25)
    handles=[Line2D([0],[0],color="#b56917",lw=2,label="4 charged arm uses"),
             Line2D([0],[0],color="#087f8c",ls="--",label="Intrinsic diagonal $2\\sqrt{3}$")]
    ax.legend(handles=handles,loc="upper center",bbox_to_anchor=(.5,1.07),frameon=False,fontsize=8.5,ncol=1)
    ax.text(.5,-.04,"Network pair prices: $4^2+2^2=20>16$\nFull shared edge agrees; global network point fails.",
            transform=ax.transAxes,ha="center",va="top",fontsize=9)
    ax=axes[1]
    rows=counting["sharp_shell_asymptotics"]
    n=np.array([r["N"] for r in rows])
    ax.plot(n,[r["entropy_per_area"] for r in rows],"o-",color="#235789",label="$\\log g_N/(aN)$")
    ax.plot(n,[r["adjacent_shell_slope"] for r in rows],"s--",color="#087f8c",ms=4,label="Adjacent shell slope")
    ax.axhline(counting["count_density"],color="#087f8c",ls=":",label="$\\log\\varphi/a$ (count)")
    ax.axhline(counting["charge_density_lambda_one"],color="#b56917",lw=1.6,label="$\\lambda/a$ (frozen charge)")
    ax.set(xscale="log",xlabel="Occupied tiles $N$",ylabel="Entropy per area / area response",
           ylim=(.25,.62),title="B  Count and charge densities differ")
    ax.grid(alpha=.15)
    ax.legend(loc="center right",frameon=False,fontsize=8.4)
    ax.text(.5,-.23,"Counting continuation beyond the five-slot cap;\nno infinite matter dynamics is asserted.",
            transform=ax.transAxes,ha="center",fontsize=9)
    ax=axes[2]
    v2=equilibrium["principal_v2"];v1=equilibrium["capacity_comparison_v1"]
    values=[];labels=[];colors=[]
    for i,r in enumerate(v2["regions"]):
        values.extend([r["quotients"]["charges"]["compensation"],r["quotients"]["common"]["compensation"],
                       v1["regions"][i]["quotients"]["common"]["compensation"]])
        labels.extend([f"$R_{i+1}$: v2 charges",f"$R_{i+1}$: v2 seam + charges",f"$R_{i+1}$: v1 same domain"])
        colors.extend(["#b56917","#087f8c","#8f5ca7"])
    values=np.asarray(values);positions=np.arange(len(values))
    ax.barh(positions,values,color=colors,height=.62)
    ax.set_yticks(positions,labels,fontsize=8.4);ax.invert_yaxis()
    ax.set_xscale("log");ax.set_xlim(1e-12,60)
    ax.set_xticks([1e-11,1e-7,1e-3,10])
    ax.set(xlabel="Hilbert–Schmidt quotient residual",title="C  Local compensation has conditions")
    ax.grid(axis="x",alpha=.15)
    for pos,value in zip(positions,values):
        ax.text(value*1.7,pos,f"{value:.2g}",va="center",fontsize=8)
    ax.text(.5,-.23,"Same parent regions and fixed reference.\nSmall residuals are supported by exact operator identities.",
            transform=ax.transAxes,ha="center",fontsize=9)
    fig.suptitle("Connected spectral geometry and conditional modular equilibrium",fontsize=15,y=.97)
    fig.text(.035,.025,"Panel A: hub locations are schematic; terminal coordinates are reconstructed from spectral edge data.  All panels use saved WP17 outputs.",fontsize=8,color="#475569")
    out=ROOT/"figures";out.mkdir(exist_ok=True)
    for suffix in ("png","pdf"):
        fig.savefig(out/("connected_spectral_modular."+suffix),facecolor="white")
    plt.close(fig)
    provenance={"source_files":{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in sources},
                "panels":{"A":"strips[2] and global_network_obstruction; hubs at face centroids are schematic",
                          "B":"sharp_shell_asymptotics, count_density, charge_density_lambda_one",
                          "C":"regions[].quotients.charges/common.compensation, v2 and v1"},
                "transformations":"Graphical placement, log axes and formatting only; no fitted or invented samples"}
    (ROOT/"data/figure_provenance.json").write_text(json.dumps(provenance,indent=2)+"\n",encoding="utf-8")
    print(out/"connected_spectral_modular.png")


if __name__=="__main__":main()
