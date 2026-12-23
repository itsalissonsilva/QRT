"""Verify the relative-information controls and archived curved-mask calculations."""
import json
import runpy
import subprocess
import sys
from pathlib import Path

import numpy as np
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parent


def read(relative):
    return json.loads((ROOT/relative).read_text(encoding="utf-8"))


def check_exchange():
    val = runpy.run_path(str(ROOT/"variational/check.py"))
    stored = read("variational/results.json")
    for fname, name in [("qutrit_exchange","pure_exchange"),("dimer_gibbs","thermal_dimer")]:
        actual = val[fname]()
        for key, value in actual["differences"].items():
            np.testing.assert_allclose(stored[name]["differences"][key],value,atol=5e-8)
    actual = val["reference_losses"]()
    np.testing.assert_allclose(actual["identity_remainder"],stored["relative_entropy_identity"]["measured_remainder"])
    prep = runpy.run_path(str(ROOT/"variational/preparation.py"))["calculate"]()
    np.testing.assert_allclose(prep["exchange_entropy_slopes"],read("variational/preparation.json")["exchange_entropy_slopes"])
    record = runpy.run_path(str(ROOT/"exchange/records.py"))["small_specimen"]()
    np.testing.assert_allclose(record["predicted_functional_slope"],.3*np.log(3))
    archived = read("exchange/results.json")
    np.testing.assert_allclose(record["central_slopes"][-1]["functional"],
                               archived["pulse"]["central_slopes"][-1]["functional"])
    assert 1.49 < archived["sizes"][-1]["variance_ratio"] < 1.5


def check_lattice():
    functions = runpy.run_path(str(ROOT/"native/stationarity.py"))
    data = read("native/results.json")
    exact = functions["high_temperature"]()
    assert (exact["coefficient_numerator"], exact["coefficient_denominator"]) == (221,16384)
    np.testing.assert_allclose(exact["coefficient"],data["exact_high_temperature"]["coefficient"])
    first = data["native"][0]
    rep = functions["native"](first["period"],first["beta"])
    np.testing.assert_allclose(rep["relational_functional_slope"],first["relational_functional_slope"],rtol=1e-8)
    for row in data["native"]:
        inner, outer, both = row["dS_inner_outer_union"]
        dloss = outer+both-inner
        np.testing.assert_allclose(outer-dloss/2,row["relational_functional_slope"])
        assert row["max_two_station_tangent"] < 1e-12
        assert abs(row["energy_slope_per_station"]) < 1e-12
    for row in data["curved"]:
        np.testing.assert_allclose(row["dimless_area_slope"],row["dimless_area_from_lapse"])
        np.testing.assert_allclose(row["residual_slope"],row["measured_E_slope_per_angle"]-row["eta_area_slope_per_angle"])
        assert abs(row["relative_proper_volume_slope"]) < 1e-12
    for row in read("susceptibility/results.json"):
        for family, grad_key, charge_key in [(row,"geometry_gradient","charge4_gradient"),
                (row["cubic_invariant"],"gradient","charge4_x_gradient")]:
            g = np.array(family[grad_key])
            metric = np.array(family["metric_per_station"])
            charge = np.array(family[charge_key])
            free = np.linalg.solve(metric,g)
            qdir = np.linalg.solve(metric,charge)
            restricted = free - qdir*(charge@free)/(charge@qdir)
            for opt,direction in zip(family["maxima"],[free,restricted],strict=True):
                np.testing.assert_allclose(opt["sharp_response"],np.sqrt(g@direction),rtol=1e-8)
                np.testing.assert_allclose(g@opt["unit_direction"],opt["sharp_response"],rtol=1e-8)


def main():
    with threadpool_limits(limits=1):
        check_exchange()
        check_lattice()
    subprocess.run([sys.executable,"-B",str(ROOT/"curvature/verify.py")],check=True)
    print("Verified exchange spectra, the native BCC tangent and integer coefficient, "
          "the susceptibility, and the independent curvature controls.")


if __name__ == "__main__":
    main()
