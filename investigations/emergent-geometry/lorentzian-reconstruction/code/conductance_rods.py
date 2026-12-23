"""Audit the four-port feedback service against band data and convex-hull intrinsic volumes."""
from itertools import combinations
from pathlib import Path
import json

import numpy as np
from scipy.spatial import ConvexHull
from scipy.special import gamma, gammainc
from threadpoolctl import threadpool_limits

from tetrahedral_3d import E, RW, bands, coherent_hop
from random_cut_rods import ORIGIN, TARGETS


ROOT = Path(__file__).resolve().parents[1]
CHART = np.vstack((ORIGIN, TARGETS[[0, 1, 2, 4, 5, 6, 9]]))
TASKS = list(combinations(range(len(CHART)), 2)) + [
    (0,1,2), (1,2,4), (0,1,3,4), (1,3,5,7), (0,1,2,3,4),
    (0,2,3,5,6,7), tuple(range(len(CHART)))]


def measure_positive_gains(j):
    estimates = []
    for t in (.005, .0025):
        _, p = coherent_hop(j,24,t)
        estimates.append(np.sqrt(4*p/((3+RW**2)*t*t)))
    return (4*estimates[1]-estimates[0])/3


def feedback(z, gains):
    inv = 1/gains
    common = (z @ inv)/inv.sum()
    return (z-common[:,None])*inv


def first_intrinsic_volume(points):
    """Length, half perimeter, or exterior-angle edge sum in the comparison coordinates."""
    centered = points-points.mean(axis=0)
    _, s, basis = np.linalg.svd(centered,full_matrices=False)
    rank = np.count_nonzero(s>1e-11)
    if rank == 0:
        return 0.0
    projected = centered @ basis[:rank].T
    if rank == 1:
        return float(np.ptp(projected))
    hull = ConvexHull(projected)
    if rank == 2:
        return float(hull.area/2)
    total = 0.0
    for i, triangle in enumerate(hull.simplices):
        for j in hull.neighbors[i]:
            if i >= j:
                continue
            edge = list(set(triangle) & set(hull.simplices[j]))
            assert len(edge)==2
            angle = np.arctan2(np.linalg.norm(np.cross(hull.equations[i,:3], hull.equations[j,:3])),
                               hull.equations[i,:3] @ hull.equations[j,:3])
            total += angle*np.linalg.norm(projected[edge[0]]-projected[edge[1]])
    return float(total/(2*np.pi))


def trial(j, scores_seed):
    gains = measure_positive_gains(j)
    inv = 1/gains
    # Bounds on controller voltage use controller space and graph labels only.
    height_coeff = CHART*inv - ((CHART@inv)/inv.sum())[:,None]*inv
    bound = 3*max(np.linalg.norm(height_coeff,axis=1)) + 1e-9
    widths = np.zeros(len(TASKS))
    bills = np.zeros(len(TASKS),dtype=int)
    radial = admitted = 0
    max_loop = 0.
    rng = np.random.default_rng(scores_seed)
    for _ in range(180):
        raw = rng.normal(size=(8000,4))
        z = raw[(raw*raw).sum(axis=1)<=9]
        h = feedback(z, gains)
        max_loop = max(max_loop,float(np.max(abs(h.sum(axis=1)))))
        heights = h @ CHART.T
        assert np.max(abs(heights)) < bound
        th = rng.uniform(-bound,bound,(len(z),1))
        flags = heights>th
        admitted += int((flags.any(axis=1) & ~flags.all(axis=1)).sum())
        radial += len(z)
        for k, subset in enumerate(TASKS):
            x = flags[:,subset]
            bills[k] += int((x.any(axis=1) & ~x.all(axis=1)).sum())
            widths[k] += (heights[:,subset].max(axis=1)-heights[:,subset].min(axis=1)).sum()
    assert max_loop < 1e-13
    assert bills[-1] == admitted

    # The benchmark and its coordinate transforms enter only after billing all tasks.
    triad = E.T @ np.diag(j) @ E
    positions = np.linalg.solve(triad, (CHART @ E).T).T
    expected = np.array([first_intrinsic_volume(positions[list(task)]) for task in TASKS])
    # Four-dimensional radial isotropy: raw widths = c4·V_1 of the travel-time cloud.
    mean_truncated_radius = np.sqrt(2)*gamma(2.5)*gammainc(2.5,4.5)/gammainc(2,4.5)
    c4 = 8*mean_truncated_radius/(3*np.pi)
    raw_prices = 2*bound*bills/radial
    expected_raw = c4*expected
    estimates = []
    for i,task in enumerate(TASKS):
        sem = 2*bound*np.sqrt((bills[i]/radial)*(1-bills[i]/radial)/radial)
        assert abs(raw_prices[i]-expected_raw[i]) < 6*sem
        estimates.append(dict(subset=task, expected_V1=expected[i], raw_billed=raw_prices[i],
                              predicted_abs_bill=expected_raw[i], raw_standard_error=sem,
                              observed_log_spectral_price=bills[i]/admitted,
                              target_log_spectral_price=expected[i]/expected[-1],
                              conditional_width_over_chart=widths[i]/widths[-1]))
    flat = CHART@E/4
    base_unadapted = np.array([first_intrinsic_volume(flat[list(task)]) for task in TASKS])
    # A different control law uses local transition RATES as gain instead of amplitudes.
    rate_triad = E.T @ np.diag(j*j) @ E
    rate_cloud = np.linalg.solve(rate_triad,(CHART@E).T).T
    rate_values = np.array([first_intrinsic_volume(rate_cloud[list(task)]) for task in TASKS])
    # Compare the price-derived unit tensor with a Fourier measurement external to the meter.
    axes = np.eye(3)
    pulse_A = E.T @ np.diag(gains) @ E
    slopes = []
    for direction in np.vstack((axes, np.array([[1,2,3],[-2,1,3]])/np.sqrt(14))):
        slopes.append({"direction":direction.tolist(), "price_implied_phase":float(np.linalg.norm(pulse_A@direction)),
                       "Fourier_phase":float(bands(1e-3*direction,j)[-1]/1e-3)})
    return dict(hoppings=j.tolist(), pulse_gains=gains.tolist(),
                max_pulse_gain_error=float(np.max(abs(gains-j))),
                radial_accepted=radial, chart_admitted=admitted, threshold_bound=bound,
                common_width_constant=c4, worst_loop_error=max_loop, tasks=estimates,
                max_absolute_chart_normalized_error=float(np.max(abs(bills/admitted-expected/expected[-1]))),
                max_relative_unadapted_error=float(np.max(abs(base_unadapted/expected-1))),
                max_relative_rate_gain_error=float(np.max(abs(rate_values/expected-1))), band_comparison=slopes)


def main():
    np.testing.assert_allclose(first_intrinsic_volume(np.array([[x,y,z] for x in (0,1) for y in (0,1) for z in (0,1)])),3)
    with threadpool_limits(limits=1):
        runs = [trial(np.array(j,float),487120+i) for i,j in enumerate((
            (1,1,1,1), (1.17,.81,1.09,.94), (.66,1.42,.85,1.36)))]
    out=ROOT/"results/conductance_rods.json"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(runs,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    for row in runs:
        print(row["hoppings"], row["chart_admitted"],row["max_pulse_gain_error"],
              row["max_absolute_chart_normalized_error"],row["max_relative_unadapted_error"],row["max_relative_rate_gain_error"])


if __name__=="__main__":
    main()
