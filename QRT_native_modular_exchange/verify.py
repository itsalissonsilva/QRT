"""Verify the reported balance from raw regional measurements, then rerun controls."""
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
for folder in ("trajectory", "fixed_event", "recoil"):
    sys.path.insert(0, str(HERE / folder))

from charge_flow import check as charge_check
from event import run_case
from four_ports import inspect as price_ball
from history import run as evolve_sea
from recoil import one as recoil_case
from response import categories, flat_density, geometry


def read(relative):
    return json.loads((HERE / relative).read_text(encoding="utf-8"))


def verify_moving_ball():
    data = read("trajectory/results.json")
    phase = data["reference_phase"]
    h = 1e-4
    left, right = geometry(phase-h), geometry(phase+h)
    for row in data["experiments"]:
        spacing = row["spacing"]
        density = flat_density(spacing)
        counts = (categories(right,spacing)-categories(left,spacing))/(2*h)
        np.testing.assert_allclose(counts,row["outer_bridge_collar_count_derivatives"],atol=2e-8)
        outward, bridge, collar = counts*np.log(data["sharp_register_dimension"])
        dm = np.array(row["central_replicates"])
        ym = np.array(row["outer_replicates"])
        ja = dm+ym+outward
        loss = ym+collar
        area_term = density*row["area_dot_from_lapse"]
        residual = bridge-area_term
        balance = ja-loss-residual
        for samples, key in [(ja,"J"),(loss,"half_L"),(balance,"balance")]:
            pair = [samples.mean(),samples.std(ddof=1)/np.sqrt(len(samples))]
            np.testing.assert_allclose(pair,row[key],atol=2e-8,rtol=3e-7)
        np.testing.assert_allclose(balance,dm+area_term,atol=3e-7)
        np.testing.assert_allclose(residual,row["geometric_residual"],atol=2e-8)
    assert flat_density(.05)==0
    print("Three registration averages reproduced from bridge counts and matter slopes.")


def verify_native_ticks():
    for tick in read("trajectory/tick.json")["ticks"]:
        dm, ym = (np.array(tick["plus"])-tick["minus"])/(2*tick["step"])
        np.testing.assert_allclose([dm+ym,ym,dm+tick["eta_area"]],
                                   [tick["J_entropy_rate"],tick["half_L_entropy_rate"],tick["balance"]],atol=5e-12)
    histories = read("trajectory/history.json")
    for run in histories:
        s = np.asarray(run["three_matter_entropies"])
        dm, ym = (s[2]-s[0])/(2*run["step"])
        np.testing.assert_allclose([dm+ym,ym,dm-run["geometric_residual"]],
                                   [run["J_centered_entropy_slope"],run["half_L_centered_entropy_slope"],
                                    run["balance"]],atol=4e-12)
        np.testing.assert_allclose(dm,run["central_reference_modular_slope"],atol=3e-10)
        assert run["maximum_norm_error"]<1e-8
    first = histories[0]
    for grid in read("trajectory/four_ports.json"):
        past, event, future = grid["readings"]
        assert all(grid["fixed_native_masks"])
        for timestamp in [past,event,future]:
            np.testing.assert_allclose(timestamp["proper_volume"],4*np.pi*.5**3/3,atol=2e-12)
            assert all(mask["symmetric_difference"]==0 for mask in timestamp["masks"])
        area_term = flat_density(first["spacing"])*(future["proper_area"]-past["proper_area"])/(future["phase"]-past["phase"])
        np.testing.assert_allclose(area_term,grid["area_term"],atol=2e-10)
        if np.isclose(grid["phase_step"], first["step"]):
            defect = first["J_centered_entropy_slope"]-first["half_L_centered_entropy_slope"]+area_term
            np.testing.assert_allclose(defect,.16853338,atol=2e-7)
    # Rerun the original evolution from the flat sea and the priced geometry
    # separately, without using the stored entropy slopes to set either one.
    rerun = evolve_sea(first["period"], first["spacing"], first["clock_period"])
    np.testing.assert_allclose(rerun["three_matter_entropies"],first["three_matter_entropies"],rtol=0,atol=2e-11)
    grid = read("trajectory/four_ports.json")[0]
    for reading in [grid["readings"][0],grid["readings"][2]]:
        sphere = price_ball(reading["phase"],reading["spacing"],reading["order"])
        np.testing.assert_allclose(sphere["proper_area"],reading["proper_area"],rtol=0,atol=1e-10)
        assert sphere["masks"]==reading["masks"]
    print("Original sea re-evolved from the flat slice, and four-port area and mask measurements repeated.")


def verify_fixed_event():
    rows = read("fixed_event/results.json")["cases"]
    for row in rows:
        np.testing.assert_allclose(row["volume_rate"],0,atol=4e-13)
        np.testing.assert_allclose(row["area_rate_from_lapse"],row["area_rate"],atol=3e-10)
        eta = row["eta_per_pair"]*(row["single_end_entropy"]-row["pair_entropy"]/2)
        defect = row["fixed_event_J"]-row["fixed_event_half_L"]-row["fixed_event_R"]
        np.testing.assert_allclose(defect,eta*row["area_rate_from_lapse"],atol=3e-8)
        assert min(row["clearances"])>0
    new = run_case(16,1/16)
    np.testing.assert_allclose(new["fixed_event_defect"],rows[0]["fixed_event_defect"],atol=2e-10)
    op = read("fixed_event/operator.json")[-1]
    new_op = charge_check(op["spacing"],op["period"],op["occupation_floor"])
    np.testing.assert_allclose(new_op["compressed_generator_commutator_max"],
                               op["compressed_generator_commutator_max"],atol=2e-10)
    assert abs(new_op["modular_slope"])<1e-11
    print("Fixed-volume rotor event and nonzero modular commutator remeasured.")


def verify_recoil():
    keys = ["J","L","R","defect"]
    for row in read("recoil/results.json")["runs"]:
        measured = recoil_case(row["coupling"],row["phase_sign"])
        np.testing.assert_allclose([measured[k] for k in keys],[row[k] for k in keys],atol=2e-12)
    print("Three recoil controls remeasured.")


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        verify_moving_ball()
        verify_native_ticks()
        verify_fixed_event()
        verify_recoil()
    subprocess.run([sys.executable,"-B",str(HERE/"generators"/"verify.py")],check=True)
    print("All checks passed.")
