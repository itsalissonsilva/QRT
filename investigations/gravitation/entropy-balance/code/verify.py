"""Check the archived geometric derivatives, complete entropies and statistical controls."""
import ast
import json
from pathlib import Path
import re

import numpy as np
from scipy.integrate import quad
from scipy.special import xlogy

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((ROOT/"results"/(name+".json")).read_text(encoding="utf-8"))


def check_links():
    for path in (ROOT/"code").glob("*.py"):
        ast.parse(path.read_text(encoding="utf-8"))
    for path in ROOT.rglob("*.md"):
        for link in re.findall(r"\]\(([^)\s]+)\)",path.read_text(encoding="utf-8")):
            if "://" not in link and not (path.parent/link.split("#")[0]).exists():
                raise FileNotFoundError(f"{path.name}: {link}")


def check_fixed_boundary():
    centered = read("centered_ball")
    L = centered["radius"]
    # Integrate the traced metric tangent over the flat ball and its boundary.
    mean_r2 = quad(lambda r:r**4,0,L)[0]/quad(lambda r:r**2,0,L)[0]
    area_slope = -8*np.pi*L**2*(L**2-mean_r2)
    weighted = quad(lambda r:4*np.pi*r*r*(L*L-r*r)/(2*L),0,L)[0]
    np.testing.assert_allclose(-.5*centered["scalar_derivative"]*weighted,area_slope)
    for case in centered["finite_rod_controls"]:
        np.testing.assert_allclose(case["area_derivative"],area_slope,rtol=2e-7)
        np.testing.assert_allclose(case["native_stations"]["scalar_slope"],24,rtol=1e-6)
        assert abs(case["native_stations"]["volume_slope"])<1e-5
    for lattice in centered["specimens"]:
        for row in lattice["fixed_cut_state_comparison"]:
            np.testing.assert_allclose(row["proper_volume"],centered["proper_volume"],atol=1e-12)
            np.testing.assert_allclose(row["complete_entropy"],lattice["total_initial_entropy"],atol=1e-10)
            np.testing.assert_allclose(row["rotor_entropy"]+lattice["field_entropy"],row["complete_entropy"])
        np.testing.assert_allclose(lattice["packet_entropy_slope"],lattice["packet_extrapolated_slope"],atol=3e-6)
    affine = read("fixed_cut")
    for row in affine["geometry"]:
        np.testing.assert_allclose(row["d_area_db"],-.5*row["integral_w"]*row["d_scalar_db"],atol=1e-11)
        assert abs(row["d_volume_db"]) < 1e-11
    assert affine["measured_entropy_difference_for_fixed_cut"] == 0


def check_moving_boundary():
    cuts = read("cut_density")
    a = cuts["spacing"]
    eta = np.sqrt(3)/(2*a*a)
    const = np.pi*np.sqrt(3)/2
    np.testing.assert_allclose(eta,cuts["eta_in_crossing_bonds_per_area"])
    for row in cuts["cases"]:
        np.testing.assert_allclose(eta*row["area"]-const,row["unit_center_gain_count"])
        np.testing.assert_allclose(row["fixed_coordinate_radius_gain"]*row["areal_radius"],
                                   cuts["volume_radius"])
    datasets = read("moving_cut")
    s = np.log(datasets["endpoint_dimension"])
    for sample in datasets["raw"] + datasets["window"]:
        for state in sample["rows"].values():
            np.testing.assert_allclose(state["cut_edges"]*s+state["dirac_entropy"],state["complete_entropy"])
            assert abs(state.get("volume_integrator_residual",0)) < 1e-9
    for sample in datasets["window"]:
        flat = sample["rows"]["b=0.00,j=1.04"]
        assert flat["delta_complete_entropy"]>0 and flat["predicted_delta_cut_edges"] == 0
    tangent = read("moving_cut_tangents")
    for branch, means in tangent["means"].items():
        for label, row in means.items():
            measured = np.mean([r[branch][label] for r in tangent["paired_samples"]],axis=0)
            np.testing.assert_allclose(measured,row,atol=1e-12)


def check_full_state():
    store = read("rotor_entropy")
    for row in store["sharp_label_examples"]:
        p = row["probability"]
        np.testing.assert_allclose(row["entropy"],-xlogy(p,p)-xlogy(1-p,1-p))
        np.testing.assert_allclose(row["derivative"],np.log((1-p)/p))
        assert row["wrong_offset_probability"]<1e-12
    for case in store["rotor"]:
        response = case["final_regional_response"]
        assert abs(case["equal_energy_difference"])<1e-10
        slope = response["signed_derivatives"]
        np.testing.assert_allclose(slope["total"],slope["matter"]+slope["controller"]-slope["mutual_information"],
                                   atol=2e-9)
        total = response["reference_modular_pairings"]["total"]
        np.testing.assert_allclose(slope["total"],total,atol=1e-8)
        np.testing.assert_allclose(response["finite_weight_change"]*total-response["finite_region_entropy_change"],
                                   response["finite_relative_entropy"],atol=1e-10)


if __name__=="__main__":
    check_links()
    check_fixed_boundary()
    check_moving_boundary()
    check_full_state()
    print("Verified fixed volumes, independent area slopes, complete entropies, moving cuts and rotor first laws.")
