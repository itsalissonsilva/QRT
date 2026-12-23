"""Combine the independently generated records. The optical reconstruction never reads eta."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parent
LABELS = ["x","y","z","xy_plus","xz_plus","yz_plus"]


def read(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8"))


def main():
    comparisons = read("comparison.json")
    spectroscopy = read("optics/packet_spectroscopy.json")["readouts"]
    eta = read("calibration/vacuum_collar.json")["eta_vacuum_leading"]
    bands = []
    for band in comparisons["bands"]:
        center = band["center"]
        refs = {(row["source"],row["ray"],phase["phase"]):phase for row in band["cases"]
                if row["aperture"] == "full_wedge" for phase in row["signals"]}
        rows = [r for r in spectroscopy if r["center"] == center]
        settings = []
        for launch in sorted({r["momentum_ratio"] for r in rows}):
            scan = [r for r in rows if r["momentum_ratio"] == launch]
            assert len(scan)==len(refs)
            charge = np.array([refs[r["source"],r["ray"],r["phase"]]["minus_delta_K"] for r in scan])
            local = np.array([refs[r["source"],r["ray"],r["phase"]]["optical_area"] for r in scan])
            measured = np.array([r["optical_exchange"] for r in scan])
            np.testing.assert_allclose(charge,[r["modular"] for r in scan],
                                       rtol=1e-12,atol=2e-15*np.max(abs(charge)))
            np.testing.assert_allclose(local,[r["optical_local"] for r in scan],
                                       rtol=1e-12,atol=2e-14*np.max(abs(local)))
            pred = charge/eta
            assert np.linalg.norm(measured-pred)/np.linalg.norm(pred) > .99
            by_name = {(r["source"],r["ray"]):r for r in scan if r["phase"]<1}
            square = [[by_name[src,ray] for ray in LABELS] for src in LABELS]
            arr = np.array([[r["optical_exchange"] for r in row] for row in square])
            stat = np.array([[r["modular"] for r in row] for row in square])
            singular = np.linalg.svd(arr,compute_uv=False)
            assert singular[-1]>1e-4*singular[0]
            assert (arr*stat < 0).all()
            q = by_name["xz_shear","xz_plus"]
            t = by_name["trace","z"]
            ratio = (t["modular"]/t["optical_exchange"])/(q["modular"]/q["optical_exchange"])
            first = refs["xz_shear","xz_plus",q["phase"]]
            settings.append(dict(launch_k_over_M=launch, matched_channels=arr.size,
                                 wrong_sign_channels=int((arr*stat<0).sum()),
                                 optical_singular_values=singular.tolist(),
                                 trace_to_shear_required_eta=ratio,
                                 xz_shear=dict(half_flux=first["half_flux"],moment=first["affine_moment"],
                                               modular=q["modular"],predicted_area=q["modular"]/eta,
                                               detected_area=q["optical_exchange"],
                                               raw_crest_area=q["optical_crest"])))
        bands.append(dict(center=center,settings=settings))
    output = dict(eta=eta, matched_energy=comparisons["energy"],bands=bands,
                  number_of_packet_probe_readouts=len(spectroscopy))
    (ROOT/"results.json").write_text(json.dumps(output,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    shown = [next(s for s in b["settings"] if s["launch_k_over_M"]==.55) for b in bands]
    freq = np.array([b["center"] for b in bands])
    fig,axes=plt.subplots(1,3,figsize=(10,3.4),layout="constrained")
    for ax,key,scale,title,units in (
            (axes[0],"predicted_area",1,"Area predicted from the boost",r"$m^{-2}$"),
            (axes[1],"detected_area",1e14,"Area from the optical probe",r"$10^{-14}\,m^{-2}$")):
        values = np.array([s["xz_shear"][key] for s in shown])*scale
        ax.plot(freq,values,"o-",color="#116b79",label=r"$\varphi=\pi/6$")
        ax.plot(freq,-values,"s--",color="#a74920",label=r"$\varphi=5\pi/6$")
        ax.axhline(0,lw=.7,color="#777777")
        ax.set_title(title,fontsize=10)
        ax.set_ylabel(units)
    axes[0].legend(frameon=False,fontsize=8)
    axes[2].plot(freq,[s["trace_to_shear_required_eta"] for s in shown],"o-",color="#4a3879")
    axes[2].axhline(1,ls="--",lw=1,color="#777777",label=r"Common $\eta$")
    axes[2].legend(frameon=False,fontsize=8)
    axes[2].set_title("Trace and shear consistency",fontsize=10)
    axes[2].set_ylabel(r"$(c/d)_{\mathrm{trace}}/(c/d)_{\mathrm{shear}}$")
    for ax in axes:
        ax.set_xlabel(r"Pulse band center $\omega/m$")
        ax.set_xticks(freq)
        ax.spines[["top","right"]].set_visible(False)
    fig.savefig(ROOT/"pulse_areas.png",dpi=170)
    plt.close(fig)
    print("Finite-exchange trace/shear ratios",[s["trace_to_shear_required_eta"] for s in shown])
    print("Sign of 6 x 6 response matrices checked for",len(spectroscopy),"packet readouts including controls.")


if __name__ == "__main__":
    main()
