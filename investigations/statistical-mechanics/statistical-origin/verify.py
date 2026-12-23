"""Remeasure a representative case in each mechanism and verify calibrations."""
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
from threadpoolctl import threadpool_limits


HERE=Path(__file__).resolve().parent
for folder in ("modular","infrared","reciprocity"):
    sys.path.insert(0,str(HERE/folder))

import ladder
import paired_ball
import paired_gain
import pole
import response
import thermal_ball


def read(relative):
    return json.loads((HERE/relative).read_text(encoding="utf-8"))


def verify_reciprocity():
    expected=read("reciprocity/results.json")
    control=expected["independent_real_space"][-1]
    step=control["step"]
    strain=(response.real_space(step,0.)-response.real_space(-step,0.))/(2*step)
    mass=(response.real_space(0.,step)-response.real_space(0.,-step))/(2*step)
    np.testing.assert_allclose([strain[0],mass[1]],
                               [control["strain_from_mass"],control["mass_from_pressure"]],atol=5e-11)
    np.testing.assert_allclose(strain[0],mass[1],atol=4e-9)
    np.testing.assert_allclose(response.response(8,1,1.83)["ball"]["central_modular_slope"],
                               expected["ball_check_period_8"]["central_entropy_difference"],rtol=2e-7)
    paired=read("reciprocity/paired_results.json")
    assert all(abs(r["vacuum_sum"])<2e-12 for r in paired_gain.vacuum_check())
    row=next(r for r in paired["occupied"] if r["period"]==16)
    np.testing.assert_allclose(paired_gain.response_to_particle(16)["curvature_over_excitation_density"],
                               row["curvature_over_excitation_density"],atol=2e-10)
    plane=next(r for r in paired["flat_planar"] if r["gap"]==4)
    np.testing.assert_allclose(paired_gain.planar(4,42),plane["eta"],rtol=2e-5)
    ball=paired_ball.run()["rows"][-1]
    reference=read("reciprocity/paired_ball.json")["rows"][-1]
    for key in ("full_reference_modular_slope","full_matter_slope","area_slope","calibrated_eta"):
        np.testing.assert_allclose(ball[key],reference[key],atol=3e-5)
    np.testing.assert_allclose(ball["full_reference_modular_slope"]+ball["calibrated_eta"]*ball["area_slope"],
                               -3.84340,atol=4e-5)
    print("Verified static reciprocity, the curvature response, two matter logarithms and the planar calibration.")


def verify_overlaps():
    actual=ladder.run()
    known=read("modular/results.json")
    np.testing.assert_allclose(actual["overlap_log_dimension_commutator_norm"],known["overlap_log_dimension_commutator_norm"])
    for key,source in actual["sources"].items():
        for window,regional in source["regions"].items():
            other=known["sources"][key]["regions"][window]
            for field in ("log_dimension_slope","flux_comparator_defect"):
                np.testing.assert_allclose(regional[field],other[field],atol=2e-10)
    print("Verified the virtual exchange and the flux comparator on overlapping spin regions.")


def verify_infrared():
    thermal=thermal_ball.run(quick=True)
    np.testing.assert_allclose(thermal["continuum_limit"],7*np.pi**4/900,rtol=2e-14)
    elastic=pole.run()
    stored=read("infrared/pole.json")
    for new,old in zip(elastic["unscreened"],stored["unscreened"],strict=True):
        np.testing.assert_allclose(new["area_fixed_volume"],old["area_fixed_volume"],atol=2e-11)
    print("Verified ball covariance responses, independent thermal integrals and elastic pole.")


if __name__=="__main__":
    subprocess.run([sys.executable,"-B",str(HERE/"counting"/"verify.py")],check=True)
    with threadpool_limits(limits=1):
        verify_reciprocity()
        verify_overlaps()
        verify_infrared()
    print("All four mechanism checks passed.")
