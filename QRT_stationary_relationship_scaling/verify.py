"""Check cross-experiment normalizations and archived observables without repeating large solves."""
import json
from pathlib import Path
import math


ROOT = Path(__file__).resolve().parent
def read(name):
    return json.loads((ROOT/name).read_text(encoding="utf-8"))


def close(x,y,atol=1e-12):
    assert abs(x-y) <= atol, (x,y)


def main():
    elastic=read("elastic/results.json")
    samples={v["material_gap"]:v for v in elastic["unpinned"]}
    for r in elastic["rod_scan"]:
        u=r["material_gap"]
        j=r["rms_rod_gain"]
        eps=r["proper_gap"]
        close(u,j*eps)
        close(r["proper_density"],j*j*samples[u]["material_quantum_density"])
        close(r["proper_over_flat"], r["proper_density"]/samples[eps]["material_quantum_density"])
    for p in (112,224):
        refined={r["material_gap"]:r["scaled_quantum_half_mi"] for r in elastic["refined_gain_comparison"]
                 if r["period_per_gap"]==p}
        assert max(abs(refined[u]/refined[20]-1) for u in (16,24)) < .00077
    slope=math.log(samples[16]["material_quantum_density"]/samples[32]["material_quantum_density"],2)
    assert 1.995<slope<2.005 and samples[32]["scaled_log_negativity"]>0
    st=read("elastic/stability.json")
    assert all(r["largest_fourier_error"]<1e-10 for r in st["real_space_covariances"])
    sea=st["uniform_energy_slopes"][-1]
    perturb=read("bulk/all128.json")
    close(perturb["matter_mean_edge_at_zero_coupling"], sea["native_rotor_sea_energy_per_link"],1e-7)
    assert sea["earlier_linear_link_sea_energy_per_link"]<0
    scaling={r["gap"]:r["u2_scaled"] for r in perturb["slabs"]}
    assert scaling[4]/scaling[8]>400 and scaling[8]/scaling[16]>3000
    filled=read("native/half_filled.json")
    for row in filled["runs"]:
        for pair in row["pairs"]:
            close(pair["excess"],(pair["full_MI"]-pair["matter_MI"])/2)
            if row["amplitude"]==0:
                close(pair["matter_MI"],filled["free_matter_MI"],1e-10)
    certificate=max(filled["runs"],key=lambda row: row["untruncated_excess_lower_bound"])
    bound=certificate["binary_flag_ritz_excess"]-certificate["binary_entropy_continuity_error"]
    close(bound,certificate["untruncated_excess_lower_bound"])
    assert bound > 1e-5 and certificate["excited_component_norm_bound"] < 2e-7
    print("Verified proper-density ratios, finite-size controls, direct covariance check,")
    print("independent sea slope, weak-coupling coefficient and half-filled positivity bound.")


if __name__=="__main__":
    main()
