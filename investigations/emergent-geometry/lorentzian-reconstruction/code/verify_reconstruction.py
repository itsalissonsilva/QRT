"""Read-only consistency and independent normalization checks for the reconstruction."""
from pathlib import Path
import hashlib
import json
import re

import numpy as np


ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT/"results"/(name+".json")).read_text(encoding="utf-8"))


def verify_rods():
    data = load("gaussian_cut_meter")
    n = data["prepared_quadrature_sets"]
    radial_rate = 1-5.5*np.exp(-4.5)  # CDF of chi-square with four degrees of freedom at nine
    assert abs(data["radial_window_accepted"] - n*radial_rate) < 5*np.sqrt(n*radial_rate*(1-radial_rate))
    chart = np.array(data["chart_ports"])
    center = np.eye(4)-np.ones((4,4))/4
    bond_norm = np.sqrt(3)/2
    for row in data["records"]:
        if len(row["subset"]) == 2:
            i,j = row["subset"]
            independent = np.linalg.norm(center @ (chart[i]-chart[j]))/bond_norm
            np.testing.assert_allclose(independent,row["external_Dirac_bond_units"],rtol=1e-12)
            assert abs(independent-row["calibrated_bond_units"]) < 5*row["ratio_standard_error_upper_bound"]
    discrete = load("random_cut_rods")
    assert 0.0012 < discrete["uniform_port_walks"][-1]["quadrilateral_diagonal_minus_side_squares"] < 0.0014
    assert discrete["biased_port_control"]["largest_fractional_difference"] > 0.4
    assert discrete["physical_routing"]["rank_lower_bound_attained_in_every_case"]
    anisotropic = load("conductance_rods")
    assert len(anisotropic) == 3
    assert max(row["max_absolute_chart_normalized_error"] for row in anisotropic) < 0.0022
    print("Spatial prices, compulsory sampling, finite quadrilateral and anisotropic tests reproduced.")


def verify_events():
    data = load("event_intervals")
    for run in data["runs"]:
        observed = []
        curves = []
        for time in run["readouts"]:
            a = run["elementary_link"]
            for pair in time["pairs"]:
                first, second = [np.array(time["registered_events"][k]) for k in pair["pair"]]
                dx,dt = (second-first)*a
                square = dx*dx - dt*dt  # measured one lattice step per tick in these units
                np.testing.assert_allclose(pair["transported_prices"],[dx-dt,dx+dt],atol=1e-12)
                np.testing.assert_allclose(square,pair["radar_square"],atol=1e-12)
                if pair["original_square"]:
                    observed.append(abs(square/pair["original_square"]-1))
                    curves.append(abs(np.prod(pair["centroid_prices"])/pair["original_square"]-1))
                else:
                    assert square == 0
        np.testing.assert_allclose(max(observed),run["summary"]["max_relative_median_interval_error"])
        np.testing.assert_allclose(max(curves),run["summary"]["max_relative_centroid_interval_error"])
    print("All signed event pairs verified against the registered native events at four spacings.")


def verify_dirac():
    band = load("dirac_clock")
    gram = (4*np.eye(3)-np.ones((3,3)))/3
    np.testing.assert_allclose(band["gaussian_price_gram"],gram,atol=1e-13)
    speed = band["gaussian_single_speed_calibration"]
    for row in band["gaussian_checks"][-1]["clocks"]:
        v = np.array(row["primitive_velocity"])
        rate = np.sqrt(1-v@gram@v/speed**2)
        np.testing.assert_allclose(rate,row["predicted_ratio"],rtol=1e-11)
        assert abs(row["measured_ratio"]/rate-1) < 5e-6
    packet = load("dirac_packet_clock")
    for row in [*packet["runs"], *packet["holds"].values()]:
        v = (np.array(row["final_centroid"])-row["initial_centroid"])/row["elapsed_time"]
        np.testing.assert_allclose(v,row["primitive_velocity"],atol=1e-11)
        np.testing.assert_allclose(np.sqrt(1-v@gram@v/speed**2),row["predicted_ratio"],rtol=1e-10)
    for name in ("quarter_narrower_width", "long_flight"):
        row = packet["holds"][name]
        assert 0.69 < row["speed_over_c"] < 0.70
        assert abs(row["measured_ratio"]/row["predicted_ratio"] - 1) < 0.0002
    wedge = load("dirac_wedge")
    errors = [next(t["phase_error_l2"] for t in row["trials"] if t["cutoff"]==1e-12)
              for row in wedge["axial_sector"]]
    assert np.all(np.diff(errors)<0) and 0.007 < errors[-1] < 0.008
    old_source = ROOT.parent/"../microscopic-models/relational-qca/code/verify_bottom_up_qrt.py"
    assert hashlib.sha256(old_source.read_bytes()).hexdigest() == load("tetrahedral_3d")["source_sha256"]
    print("Rod/clock normalization, packet centroids, wedge convergence and source identity verified.")


def main():
    verify_rods()
    verify_events()
    verify_dirac()
    for doc in ROOT.rglob("*.md"):
        for target in re.findall(r"\]\(([^)]+)\)",doc.read_text(encoding="utf-8")):
            if not target.startswith(("http:","https:","#")):
                assert (doc.parent/target.split("#",1)[0]).exists(), (doc,target)
    print("All local report links resolve.")


if __name__=="__main__":
    main()
