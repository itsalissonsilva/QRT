"""Frozen transition-count extraction and compulsory Bell top-up on an ordered bank."""

from collections import defaultdict
from itertools import product
import json
import math
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parent
LOG2 = math.log(2.0)


def positive_runs(loops, runs):
    if runs == 0:
        return int(loops == 0)
    return math.comb(loops + runs - 1, runs - 1)


def make_classes(n):
    classes = []
    for first, last in product(range(2), repeat=2):
        for n01 in range(n):
            n10 = n01 + first - last
            if n10 < 0:
                continue
            loops = n - 1 - n01 - n10
            runs0 = n10 + int(first == 0)
            runs1 = n01 + int(first == 1)
            for n00 in range(loops + 1):
                n11 = loops - n00
                size = positive_runs(n00, runs0) * positive_runs(n11, runs1)
                if size:
                    classes.append((first, last, n00, n01, n10, n11, size))
    assert sum(c[-1] for c in classes) == 2**n
    return classes


def chain(a, b):
    return np.array([b, a]) / (a+b), np.array([[1-a, a], [b, 1-b]])


def binary_entropy(p):
    return -p * math.log(p) - (1-p) * math.log1p(-p)


def evaluate(n, classes, a, b, da, db, success):
    pi, step = chain(a, b)
    dpi0 = (a*db-b*da)/(a+b)**2
    dpi = np.array([dpi0, -dpi0])
    dstep = np.array([[-da, da], [db, -db]])
    initial = np.array([c[0] for c in classes])
    transitions = np.array([c[2:6] for c in classes], dtype=float)
    log_rank = np.array([math.log(c[-1]) for c in classes])
    paid_qubits = np.array([n - (c[-1].bit_length()-1) for c in classes])
    log_eigenvalue = np.log(pi[initial]) + transitions @ np.log(step).ravel()
    weights = np.exp(log_rank + log_eigenvalue)
    scores = dpi[initial]/pi[initial] + transitions @ (dstep/step).ravel()
    dweights = weights * scores
    assert abs(weights.sum()-1) < 5e-12 and abs(dweights.sum()) < 5e-11
    information = float(weights @ (scores**2))
    predicted_fisher = float(np.sum(dpi**2/pi) +
                             (n-1)*np.sum(pi[:, None]*dstep**2/step))
    assert abs(information-predicted_fisher) < 1e-8
    derivative_completion = float(dweights @ log_eigenvalue)
    derivative_yield = float(dweights @ log_rank)
    derivative_attempts = float(dweights @ paid_qubits) / success
    paid_slope = success*LOG2*derivative_attempts
    bound = math.sqrt(information) * math.sqrt(
        math.log(len(classes))**2 + 2*math.log(len(classes)) + 2)
    assert abs(derivative_completion + derivative_yield) <= bound
    assert abs(paid_slope + derivative_yield) <= .5*LOG2*math.sqrt(information) + 1e-12
    entropy = float(-weights @ log_eigenvalue)
    entropy_formula = binary_entropy(pi[1]) + (n-1)*(
        pi[0]*binary_entropy(a) + pi[1]*binary_entropy(b))
    assert abs(entropy-entropy_formula) < 5e-10
    return dict(n=n, occupied_classes=len(classes), information=information,
                entropy=entropy, yield_nats=float(weights @ log_rank),
                expected_attempts=float(weights @ paid_qubits)/success,
                completion_per_port=derivative_completion/n,
                yield_slope_per_port=derivative_yield/n,
                attempts_slope_per_port=derivative_attempts/n,
                converted_top_up_slope_per_port=paid_slope/n,
                yield_completion_residual_per_port=(derivative_yield+derivative_completion)/n,
                certified_yield_residual_bound_per_port=bound/n)


def witness_interval(a, b):
    """Trace actual outside ports and apply the extraction projectors on an interior patch."""
    n = 8
    start, end = 2, 6
    pi, step = chain(a, b)
    amplitude = np.zeros((2**(end-start), 2**(n-end+start)))
    types = defaultdict(list)
    def number(bits):
        return sum(bit << i for i, bit in enumerate(reversed(bits)))
    for bits in product(range(2), repeat=n):
        weight = pi[bits[0]]
        for i, j in zip(bits, bits[1:]):
            weight *= step[i, j]
        inside = bits[start:end]
        t = (inside[0], inside[-1], *(list(zip(inside,inside[1:])).count(pair)
                                       for pair in product(range(2), repeat=2)))
        row = number(inside)
        col = number(bits[:start]+bits[end:])
        amplitude[row, col] = math.sqrt(weight)
        if col == 0:
            types[t].append(row)
    pair_patch = amplitude @ amplitude.T
    largest_error = 0.
    for indices in types.values():
        block = pair_patch[np.ix_(indices, indices)]
        largest_error = max(largest_error, abs(block/np.trace(block)-1/len(indices)).max())
    rank = int(np.sum(np.linalg.eigvalsh(pair_patch)>1e-12))
    assert rank > 1 and largest_error < 2e-15
    return dict(total_ports=n, interior_ports=end-start, mixed_patch_rank=rank,
                distinct_types=len(types), maximum_readout_matrix_error=float(largest_error))


def weighted_merge(a, b, side_angle=.46):
    """Two differently priced spokes merge adjacent Markov symbols with a quantum side record."""
    pi, step = chain(a,b)
    states = np.array([[1.,0.], [math.cos(side_angle),math.sin(side_angle)]])
    joint = np.zeros((2,2,2,2,2,2))
    for x, y in product(range(2),repeat=2):
        joint[x,y,:,x,y,:] = pi[x]*step[x,y]*np.outer(states[y],states[y])
    one_side = np.trace(joint, axis1=1, axis2=4)
    two_side = np.trace(joint, axis1=0, axis2=3)
    side = np.trace(one_side, axis1=0, axis2=2)
    def entropy(array,dim):
        values = np.linalg.eigvalsh(array.reshape(dim,dim))
        values = values[values>1e-14]
        return float(-values @ np.log(values))
    h1,h2,hb,h12 = [entropy(q,d) for q,d in ((one_side,4),(two_side,4),(side,2),(joint,8))]
    conditional_information = h1+h2-hb-h12
    prices = np.array([1/.73,1/.43])
    first = np.array([h1-hb,h12-h1])/LOG2
    last = np.array([h12-h2,h2-hb])/LOG2
    # Here both net rates are positive, so actual expenditure applies without any clipping.
    assert min(*first,*last)>0
    bill1, bill2 = float(prices@first), float(prices@last)
    assert abs(bill1-bill2-(prices[0]-prices[1])*conditional_information/LOG2)<2e-14
    return dict(price_attempts_per_ebit=prices.tolist(), angle=side_angle,
                conditional_information_nats=conditional_information,
                rates_for_cheap_first=first.tolist(), rates_for_dear_first=last.tolist(),
                cheap_first_bill=bill1, dear_first_bill=bill2,
                savings_from_optimal_order=bill2-bill1)


def main():
    a, b, success = .17, .42, .73
    records = {}
    drives = {"common_rate_at_fixed_marginals": (a,b), "directed_transition": (.31,-.08)}
    for label, (da, db) in drives.items():
        rows = []
        for n in (8, 24, 64, 128, 256):
            types = make_classes(n)
            row = evaluate(n, types, a, b, da, db, success)
            if n in (8, 64):
                h = 2e-6
                plus = evaluate(n, types, a+h*da, b+h*db, da, db, success)
                minus = evaluate(n, types, a-h*da, b-h*db, da, db, success)
                for value, slope in (("yield_nats","yield_slope_per_port"),
                                     ("expected_attempts","attempts_slope_per_port")):
                    measured = (plus[value]-minus[value])/(2*h*n)
                    row["fd_" + slope] = measured
                    assert abs(measured-row[slope]) < 3e-9
            rows.append(row)
        records[label] = rows

    error = .08
    costs = []
    for q in (.04, error, .16, .4):
        spectrum = np.array([1-q, q/3, q/3, q/3])
        density = (q/3)*np.eye(4)
        bell = np.array([1.,0.,0.,1.]) / math.sqrt(2)
        density += (1-4*q/3)*np.outer(bell,bell)
        marginal = np.trace(density.reshape(2,2,2,2), axis1=0, axis2=2)
        eigs = np.linalg.eigvalsh(density)
        c = -float(eigs @ np.log(eigs))-LOG2
        assert abs(c-(-spectrum @ np.log(spectrum)-LOG2)) < 1e-14
        assert np.max(abs(marginal-.5*np.eye(2))) < 1e-14
        costs.append(dict(error_budget=q, worst_net_ebits=c/LOG2, guaranteed_ebits=-c/LOG2,
                          slope_in_nats=math.log(3*(1-q)/q)))
    data = dict(a=a, b=b, erasure_success=success, operations=records,
                interior=witness_interval(a,b), compound_merging=costs,
                weighted_merging=weighted_merge(a,b))
    (ROOT/"conditional.json").write_text(json.dumps(data, indent=2)+"\n", encoding="utf-8")
    for name, rows in records.items():
        row = rows[-1]
        print(name, row["completion_per_port"], row["yield_slope_per_port"],
              row["converted_top_up_slope_per_port"])


if __name__ == "__main__":
    main()
