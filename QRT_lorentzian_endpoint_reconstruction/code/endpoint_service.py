"""Route two-flavour charges through the shift circuit and price the resulting endpoint tensors."""
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[1]


def trace_route(origin, sign, ticks, active_boundaries):
    # The walker shifts one site per laboratory tick. Crossing logs are kept separately
    # from the final pure-state bipartition calculation.
    position = origin
    crossed = []
    for _ in range(ticks):
        following = position + sign
        edge = min(following, position)
        assert edge in active_boundaries
        crossed.append(edge)
        position = following
    return position, crossed


def bell_terms(left_site, right_site):
    # A mode is (site, register, flavour). The two register names distinguish
    # a source reference and a carrier, or two counterpropagating carriers.
    return [(1/np.sqrt(2), ((left_site, 0, f), (right_site, 1, f))) for f in (0, 1)]


def cut_rank(terms, cut):
    coefficients = defaultdict(complex)
    for amplitude, occupied in terms:
        # Exterior-algebra site ordering may add a minus sign on exchanging
        # the two particles. Neither detector condition nor Schmidt ranks depend on it.
        ordered = sorted(occupied)
        sign = 1 if list(occupied) == ordered else -1
        left = tuple(mode for mode in ordered if mode[0] <= cut)
        right = tuple(mode for mode in ordered if mode[0] > cut)
        coefficients[left, right] += amplitude*sign
    rows = {k: i for i, k in enumerate(sorted({k for k, _ in coefficients}))}
    columns = {k: j for j, k in enumerate(sorted({k for _, k in coefficients}))}
    matrix = np.zeros((len(rows), len(columns)), complex)
    for (left, right), amplitude in coefficients.items():
        matrix[rows[left], columns[right]] = amplitude
    assert np.isclose(np.linalg.norm(matrix), 1)
    return int(np.linalg.matrix_rank(matrix, tol=1e-12))


def audit_service(origin, ticks, mode, fees):
    cuts = list(fees)
    plus_dest, plus_edges = trace_route(origin, 1, ticks, fees)
    minus_dest, minus_edges = trace_route(origin, -1, ticks, fees)
    routes = {"right": (origin, plus_dest, plus_edges),
              "left": (origin, minus_dest, minus_edges),
              "echo": (minus_dest, plus_dest, minus_edges+plus_edges)}
    site0, site1, crossings = routes[mode]
    output = bell_terms(site0, site1)
    ranks = [cut_rank(output, e) for e in cuts]
    assert set(ranks).issubset({1, 2})
    attained = sum((fees[e] for e in crossings), Fraction(0))
    lower = sum((fees[e] for e, rank in zip(cuts, ranks) if rank == 2), Fraction(0))
    assert attained == lower
    width = sum(fees.values())
    return {"origin": origin, "ticks": ticks, "mode": mode, "endpoints": [site0, site1],
            "crossed_interfaces": crossings, "schmidt_ranks_by_cut": ranks,
            "paid_price": str(attained), "cut_lower_bound": str(lower),
            "log2_spectral_evaluation": str(lower/width), "chart_width": str(width)}


def lattice_control():
    cycle = [Fraction(1, 2), Fraction(9, 5), Fraction(7, 10)]
    assert sum(cycle) == len(cycle)
    samples = []
    for inverse_a in (24, 48, 96, 192, 384):
        a = Fraction(1, inverse_a)
        right = round(Fraction(61, 100)/a)
        left = round(-Fraction(31, 100)/a)
        lattice_distance = a*(right-left)
        micro = a*sum(cycle[j%3] for j in range(left, right))
        # A fixed-scale smooth price gradient persists as the lattice is refined.
        # Midpoint-sampled fee 1+x² has physical scale one.
        macro = a*sum(1+(a*(j+Fraction(1, 2)))**2 for j in range(left, right))
        samples.append({"inverse_a": inverse_a, "lattice_distance": float(lattice_distance),
                        "periodic_minus_distance": float(micro-lattice_distance),
                        "smooth_minus_distance": float(macro-lattice_distance)})
    return {"cycle": [str(x) for x in cycle], "samples": samples}


def main():
    cycles = {"uniform": [Fraction(1)], "periodic": [Fraction(1, 2), Fraction(9, 5), Fraction(7, 10)]}
    runs = {}
    for name, cycle in cycles.items():
        fees = {edge: cycle[edge % len(cycle)] for edge in range(-13, 14)}
        runs[name] = [audit_service(origin, ticks, mode, fees)
                      for origin in (-2, 0, 3) for ticks in (1, 3, 5, 9)
                      for mode in ("left", "right", "echo")]
    output = ROOT / "results/endpoint_service.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({"service_cases": runs, "refinement": lattice_control()},
                                 indent=2, allow_nan=False)+"\n", encoding="utf-8")
    print(f"{sum(len(case) for case in runs.values())} routed Bell states saturate their separate cut bounds")
    print(lattice_control()["samples"])


if __name__ == "__main__":
    main()
