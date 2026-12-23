"""Price compulsory random cuts on tetrahedral ports; calibrate with a single edge."""
from pathlib import Path
import json
import numpy as np
from scipy.fft import next_fast_len, rfft, irfft


ROOT = Path(__file__).resolve().parents[1]
PORT = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]], dtype=int)
ORIGIN = np.zeros(4, dtype=int)
BOND = np.array([1,0,0,0])
# Free coefficients of oriented port moves. Relabelling a path by its elementary
# loop (1,1,1,1) changes none of its heights. Cartesian labels are for readback.
TARGETS = np.array([[1,0,0,0],[1,1,0,0],[2,1,1,0],[3,0,0,0],[0,-1,1,0],
                    [2,-1,0,3],[1,2,-3,2],[0,3,1,-1],[2,1,-2,4],[4,-1,3,2]])


def exact_width(path, steps, port_weights):
    # One trial contributes one of eight signed scores. Four times the score
    # is integer even when the path mean is fractional. FFT performs the exact
    # lattice convolution up to floating point error. No sampled angles enter.
    score = 4*path - path.sum()
    maximum = int(np.max(np.abs(score)))
    if not maximum:
        return 0.
    base = np.zeros(2*maximum+1)
    for value, weight in zip(score, port_weights):
        base[maximum+value] += weight/2
        base[maximum-value] += weight/2
    size = 2*steps*maximum + 1
    fft_size = next_fast_len(size)
    distribution = irfft(rfft(base, fft_size)**steps, fft_size)[:size]
    if abs(distribution.sum()-1)>1e-9 or distribution.min() < -1e-10:
        raise ArithmeticError("Invalid step convolution")
    offset = np.arange(size) - maximum*steps
    return float(distribution @ np.abs(offset))/(4*np.sqrt(steps))


def width_table(steps, weights):
    ref = exact_width(BOND, steps, weights)
    rows = []
    for path in TARGETS:
        x = path @ PORT
        cost = exact_width(path, steps, weights)/ref
        matter = np.linalg.norm(x)/np.sqrt(3)
        rows.append(dict(ports=path.tolist(), displacement=x.tolist(), priced_length=cost,
                         dirac_length=matter, fractional_difference=cost/matter - 1))
    second = np.array([0,1,0,0])
    plus = exact_width(BOND+second, steps, weights)/ref
    minus = exact_width(BOND-second, steps, weights)/ref
    # Corners 0, X, X+Y, Y with X=e1+e2 and Y=e1-e2.
    diagonals = (exact_width(2*BOND,steps,weights)/ref)**2 + (exact_width(2*second,steps,weights)/ref)**2
    four_point_excess = diagonals - 2*(plus**2 + minus**2)
    return dict(steps=steps, reference_raw_width=ref, pairs=rows,
                quadrilateral_diagonal_minus_side_squares=four_point_excess,
                largest_fractional_difference=max(abs(p["fractional_difference"]) for p in rows))


def measured_shared_labels():
    # Independent sampling of physical one-bit bills. Reject flags *only* when
    # the compulsory cut leaves the whole calibration chart on one side. A device
    # asked to prepare S cannot reject a cut that splits the chart but misses S.
    rng = np.random.default_rng(81241)
    charts = np.vstack([ORIGIN, TARGETS[:4]])
    paths = charts - charts.mean(axis=1, keepdims=True)
    subsets = ((0,1),(0,2),(0,3),(0,1,2),(0,2,3),(0,1,2,3,4))
    steps = 16
    threshold_bound = np.max(abs(paths))*np.sqrt(steps) + .01
    counts = np.zeros(len(subsets), dtype=int)
    expectations = np.zeros(len(subsets))
    expected_chart = 0.
    accepted = 0
    total = 0
    for _ in range(50):
        n = 20000
        draws = rng.multinomial(steps, np.ones(8)/8, size=n)
        coefficients = (draws[:,:4]-draws[:,4:])/np.sqrt(steps)
        heights = coefficients @ paths.T
        offsets = rng.uniform(-threshold_bound, threshold_bound, (n,1))
        side = heights > offsets
        split_chart = np.any(side,axis=1) & ~np.all(side,axis=1)
        accepted += int(split_chart.sum())
        total += n
        expected_chart += np.ptp(heights,axis=1).sum()
        for k, subset in enumerate(subsets):
            subset_sides = side[:,subset]
            counts[k] += (np.any(subset_sides,axis=1) & ~np.all(subset_sides,axis=1)).sum()
            expectations[k] += np.ptp(heights[:,subset],axis=1).sum()
    records = []
    for i, subset in enumerate(subsets):
        observed = counts[i]/accepted
        expected = expectations[i]/expected_chart
        sem = np.sqrt(observed*(1-observed)/accepted)
        records.append(dict(subset=subset, actual_bills=int(counts[i]), measured=observed,
                            conditional_width=expected, binomial_standard_error=sem))
        assert abs(expected-observed)<5*sem+1e-12
    return dict(random_seed=81241, chart=charts.tolist(), attempted=total,
                accepted=accepted, accepted_rows=records, steps=steps)


def routing_checks():
    """Count the billed hops on explicit native-edge routes for real shared labels."""
    rng = np.random.default_rng(69243)
    chart = np.vstack([ORIGIN, TARGETS])
    cases = 0
    all_hops = 0
    billed_hops = 0
    for _ in range(128):
        draws = rng.multinomial(16, np.ones(8)/8)
        scores = draws[:4]-draws[4:]
        increments = scores - scores.mean()
        heights = chart @ increments
        if np.ptp(heights) == 0:
            continue
        threshold = rng.uniform(heights.min(), heights.max())
        subset = rng.choice(len(chart), size=5, replace=False)
        groups = [subset[heights[subset] <= threshold], subset[heights[subset] > threshold]]
        # Within each side prepare/fan out the logical label by native-edge
        # routing. If both sides participate, send one coherent copy across.
        pairs = [(group[0], j) for group in groups if len(group) for j in group[1:]]
        split = all(len(group) > 0 for group in groups)
        if split:
            pairs.append((groups[0][0], groups[1][0]))
        charges = 0
        for i, j in pairs:
            pos = chart[i].copy()
            moves = [(axis, int(np.sign(delta))) for axis,delta in enumerate(chart[j]-pos)
                     for _ in range(abs(delta))]
            moves.sort(key=lambda item: increments[item[0]]*item[1], reverse=heights[i]>threshold)
            for axis, direction in moves:
                prior = pos @ increments > threshold
                pos[axis] += direction
                charges += int(prior != (pos @ increments > threshold))
            np.testing.assert_array_equal(pos, chart[j])
            all_hops += len(moves)
        assert charges == int(split)
        billed_hops += charges
        cases += 1
    return dict(seed=69243, routed_five_party_cases=cases, native_hops=all_hops,
                metered_hops=billed_hops, rank_lower_bound_attained_in_every_case=True)


def main():
    uniform = np.full(4, 0.25)
    principal = [width_table(n, uniform) for n in (1, 4, 16, 64, 256, 1024)]
    biased = width_table(1024, np.array([0.55,0.15,0.15,0.15]))
    loop = np.ones(4, dtype=int)
    for path in TARGETS:
        assert exact_width(path, 16, uniform)==exact_width(path+2*loop, 16, uniform)
        assert abs(3*exact_width(path, 16, uniform)-exact_width(3*path, 16, uniform))<1e-10
    sample = measured_shared_labels()
    result=dict(uniform_port_walks=principal, biased_port_control=biased, shared_labels=sample,
                physical_routing=routing_checks())
    out=ROOT/"results/random_cut_rods.json"
    out.parent.mkdir(exist_ok=True,parents=True)
    out.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print([(r["steps"],r["largest_fractional_difference"]) for r in principal])
    print("biased",biased["largest_fractional_difference"],"accepted",sample["accepted"])


if __name__=="__main__":
    main()
