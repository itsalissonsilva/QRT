"""Compare the frozen Poisson/curvature arrays with native readouts, then vary size and amplitude."""
from pathlib import Path
import json
import numpy as np
from source import density,external_fields,position_weights,axes
from dynamics import run_native
from measure import require_freeze

ROOT=Path(__file__).resolve().parents[1]


def overlap(x,y):
    xx=float(np.vdot(x,x).real)
    yy=float(np.vdot(y,y).real)
    xy=float(np.vdot(x,y).real)
    return {"norm_ratio":np.sqrt(xx/yy),"relative_L2_error":np.sqrt(max(0.,(xx+yy-2*xy)/yy)),
            "profile_cosine":xy/np.sqrt(xx*yy) if xx>0 else None}


def evaluate(p,obs,rho,target_R,target_phi,G,modes):
    a=p["a"]; L=p["L"]
    index=tuple(int(v) for v in np.unravel_index(np.argmax(rho),rho.shape))
    source=np.fft.fftn(rho)
    fields={key:np.fft.fftn(obs[key]) for key in ("R","Phi","Psi")}
    rows=[]
    for mode in modes:
        i=tuple(mode)
        q=2*np.pi*np.array(mode)/(L*a)
        k2=float(q@q)
        factor=source[i]
        rows.append({"mode":mode,"k":np.sqrt(k2),"G_R":float((fields["R"][i]/(16*np.pi*factor)).real),
          "G_Phi":float((-k2*fields["Phi"][i]/(4*np.pi*factor)).real),
          "G_Psi":float((-k2*fields["Psi"][i]/(4*np.pi*factor)).real)})
    peaks={key:float(obs[key][index]) for key in ("R","Phi","Psi")}
    rhs={"R":target_R,"Phi":target_phi,"Psi":target_phi}
    metrics={key:overlap(obs[key],rhs[key]) for key in rhs}
    metrics["clock_plus_rods"]=overlap(obs["Phi"]+obs["Psi"],2*target_phi)
    metrics["free_clock"]={"norm_ratio":0.,"relative_L2_error":1.,"profile_cosine":None}
    central={"R_pred":float(target_R[index]),"phi_pred":float(target_phi[index]),**peaks}
    center=np.array(index)
    nmax=L//2
    samples=[]
    for d in sorted(set([0,1,2,3,4,6,8,10,12,16,20])):
        if d>nmax*a: continue
        idx=tuple((center+np.array([round(d/a),0,0]))%L)
        samples.append({"r":d,"R":float(obs["R"][idx]),"R_pred":float(target_R[idx]),
                        "Phi":float(obs["Phi"][idx]),"phi_pred":float(target_phi[idx])})
    # Material linear elastic benchmark: unwrapped X responds to the same matter force.
    # This model control contains the known vacuum sine matrix element and no estimated coefficient.
    k=axes(L,a)
    D=a**3+.25*a*sum(4*np.sin(x*a/2)**2 for x in k)
    population=p["probability"]*(position_weights(p)-1/L**3)
    phi_el=-.25*np.exp(-obs["variance"]/2)*p["coupling"]*np.fft.ifftn(np.fft.fftn(population)/D).real
    curvature_el=4*sum((np.roll(phi_el,1,axis=j)+np.roll(phi_el,-1,axis=j)-2*phi_el)/a**2 for j in range(3))
    return {"L":L,"a":a,"physical_box":L*a,"var_X":obs["variance"],"central":central,"field_tests":metrics,
            "modes":rows,"x_ray":samples,"weak_field_peak":float(np.max(np.abs(target_phi))),
            "G_cut":G,"reference_elastic_vs_measured_Phi":overlap(obs["Phi"],phi_el),
            "continuum_curvature_stencil_vs_Regge":overlap(obs["R"],curvature_el)}


def main():
    record=require_freeze()
    p=record["principal"]; G=record["prior"]["G_cut"]
    spec=json.loads((ROOT/"protocol.json").read_text()); modes=spec["acceptance"]["low_modes"]
    with np.load(ROOT/"results/principal_fields.npz") as data:
        obs={k:data[k] for k in ("R","Phi","Psi")}; obs["variance"]=json.loads((ROOT/"results/first_measurement.json").read_text())["variance"]
        principal=evaluate(p,obs,data["rho"],data["R_pred"],data["phi_pred"],G,modes)
        ref_r,ref_phi=data["R"],data["Phi"]
    limits=spec["acceptance"]
    c=principal["central"];stat=principal["field_tests"]
    principal["acceptance"]={"weak":principal["weak_field_peak"]<limits["weak_field_max_abs_predicted_potential"],
      "central_curvature_sign":bool(c["R"]>0),"central_Ramsey_sign":bool(c["Phi"]<0),
      "curvature_magnitude":bool(stat["R"]["relative_L2_error"]<=limits["relative_L2_error_max"]),
      "clock_magnitude":bool(stat["Phi"]["relative_L2_error"]<=limits["relative_L2_error_max"]),
      "curvature_profile":bool(stat["R"]["profile_cosine"]>=limits["normalized_profile_cosine_min"]),
      "clock_profile":bool(stat["Phi"]["profile_cosine"]>=limits["normalized_profile_cosine_min"]),
      "all_curvature_modes":all(abs(r["G_R"]/G-1)<=limits["coupling_relative_error_max_each"] for r in principal["modes"]),
      "all_clock_modes":all(abs(r["G_Phi"]/G-1)<=limits["coupling_relative_error_max_each"] for r in principal["modes"])}
    amplitudes=[]
    for prob in spec["controls"]["probabilities"]:
        o=run_native(position_weights(p),p["a"],prob,p["coupling"],spec["nu"])
        scale=prob/p["probability"]
        amplitudes.append({"probability":prob,"curvature_fractional_nonlinearity":float(np.linalg.norm(o["R"]/scale-ref_r)/np.linalg.norm(ref_r)),
                           "clock_fractional_nonlinearity":float(np.linalg.norm(o["Phi"]/scale-ref_phi)/np.linalg.norm(ref_phi))})
    results={"principal":principal,"amplitudes":amplitudes,"size_and_spacing":[]}
    out=ROOT/"results/comparison.json"
    out.write_text(json.dumps(results,indent=2)+"\n")
    print("principal:",principal["central"],principal["field_tests"],principal["acceptance"],flush=True)
    for L,a in spec["controls"]["secondary_meshes"]:
        ps=dict(p,L=L,a=a)
        rho,added=density(ps)
        R,phi=external_fields(rho,a,G)
        o=run_native(position_weights(ps),a,p["probability"],p["coupling"],spec["nu"])
        ev=evaluate(ps,o,rho,R,phi,G,modes)
        ev["positive_source_energy"]=added
        results["size_and_spacing"].append(ev)
        print("size:",L,a,ev["central"],ev["modes"][0], flush=True)
        out.write_text(json.dumps(results,indent=2)+"\n")
if __name__=="__main__":main()
