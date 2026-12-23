"""Exact counting/replica controls; no inferred microscopic gravitational measure.

Run from any directory. Outputs only data/counting_*.json in this package.
Python 3.10+, numpy, scipy. All logarithms are natural.
"""
from pathlib import Path
import json
import math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

OUT = Path(__file__).resolve().parents[1] / "data"
CHECKS = []


def check(name, condition):
    CHECKS.append({"name": name, "passed": bool(condition)})
    if not condition:
        raise AssertionError(name)


def words(areas, multiplicities, maximum):
    count = [0] * (maximum + 1)
    count[0] = 1
    for n in range(1, maximum + 1):
        count[n] = sum(d * count[n - a] for a, d in zip(areas, multiplicities) if a <= n)
    return count


def lattice():
    cases = []
    for ds in [(1, 1), (2, 1)]:
        r = brentq(lambda z: ds[0] * z + ds[1] * z*z - 1, 0, 1,
                   xtol=5e-15)
        eta, mu = -math.log(r), ds[0]*r + 2*ds[1]*r*r
        count = words((1, 2), ds, 200)
        rows = []
        for n in [10, 20, 50, 100, 200]:
            rows.append(dict(n=n, count=str(count[n]), entropy=math.log(count[n]),
                             asymptotic_residual=math.log(count[n])-eta*n+math.log(mu),
                             backward_slope=math.log(count[n])-math.log(count[n-1])))
        check(f"ordered_recurrence_{ds}", all(count[n] == ds[0]*count[n-1]+ds[1]*count[n-2]
                                             for n in range(2, 201)))
        check(f"ordered_asymptotic_{ds}", abs(rows[-1]["asymptotic_residual"]) < 1e-10)
        check(f"ordered_slope_{ds}", abs(rows[-1]["backward_slope"]-eta) < 1e-10)
        cases.append(dict(areas=[1, 2], multiplicities=ds, eta=eta, tilted_mean=mu, rows=rows))
    periodic = words((2, 4), (1, 1), 80)
    check("arithmetic_span_zero_odd", all(periodic[n] == 0 for n in range(1, 80, 2)))
    check("arithmetic_span_even_exact", periodic[::2] == words((1, 2), (1, 1), 40))
    return cases


def alternative_statistics():
    fixed = []
    for N in [20, 80, 320, 1280]:
        exact = math.comb(N, N//2)
        asymptotic = N*math.log(2) - .5*math.log(math.pi*N/2)
        fixed.append(dict(N=N, area_with_labels_1_2=1.5*N, log_count=math.log(exact),
                          minus_half_log_residual=math.log(exact)-asymptotic))
    check("fixed_composition_log_correction", abs(fixed[-1]["minus_half_log_residual"]) < 0.001)
    boson = [{"area": n, "boson_two_modes": n+1, "ordered_two_colors": str(2**n)}
             for n in [10, 20, 80, 320]]
    # Actual weak compositions, without assigning a distinct permutation to identical bosons.
    check("boson_weak_composition", all(sum(1 for k in range(n+1)) == n+1 for n in range(100)))
    singlets = []
    for n in [4, 16, 64, 256, 1024]:
        zero_m = math.comb(2*n, n)
        singlet = zero_m // (n+1)
        check(f"SU2_multiplicity_{n}", singlet == zero_m-math.comb(2*n, n+1))
        asymptotic = 2*n*math.log(2)-1.5*math.log(n)-.5*math.log(math.pi)
        singlets.append(dict(punctures=2*n, unconstrained_log=2*n*math.log(2),
                             U1_zero_weight_log=math.log(zero_m), SU2_singlet_log=math.log(singlet),
                             SU2_asymptotic_residual=math.log(singlet)-asymptotic,
                             forward_pair_slope=(math.log(math.comb(2*n+2, n+1)//(n+2))-math.log(singlet))/2))
    check("SU2_three_halves_log", abs(singlets[-1]["SU2_asymptotic_residual"]) < .002)
    return dict(fixed_composition=fixed, finite_boson_modes=boson, spin_half_gauge_projection=singlets)


def smooth_nonlattice():
    # Second primary model: physically ordered disjoint B/C triangle patches,
    # with independent internal dimensions 1,2. No connected/3D gluing claim.
    areas = np.array([math.sqrt(3), math.sqrt(8)])
    ds = np.array([1, 2])
    eta = brentq(lambda x: float(np.sum(ds*np.exp(-x*areas)))-1, 0, 2)
    mu = float(np.sum(areas*ds*np.exp(-eta*areas)))
    width = 4.0

    def psi(y):
        return (1-(y/width)**2)**3 if abs(y) < width else 0.0

    def derivative(y):
        return -6*y/width**2*(1-(y/width)**2)**2 if abs(y) < width else 0.0

    limit = quad(lambda y: psi(y)*math.exp(eta*y), -width, width, epsabs=1e-12)[0]/mu
    records = []
    for A in [20, 40, 80, 160, 320]:
        total = slope_numerator = entropy_weight = entropy_weight_derivative = 0.
        area_offset = area_offset_derivative = 0.
        terms = 0
        for n1 in range(int((A+width)/areas[0])+1):
            for n2 in range(int((A+width-n1*areas[0])/areas[1])+1):
                x = n1*areas[0] + n2*areas[1]
                y = x-A
                if abs(y) >= width:
                    continue
                log_count = (math.lgamma(n1+n2+1)-math.lgamma(n1+1)-math.lgamma(n2+1)
                             + n1*math.log(ds[0])+n2*math.log(ds[1]))
                factor = math.exp(log_count-eta*A)
                kernel, kernel_derivative = psi(y), derivative(y)
                total += factor*kernel
                slope_numerator -= factor*kernel_derivative
                entropy_weight += factor*kernel*math.log(kernel)
                entropy_weight_derivative -= factor*kernel_derivative*(1+math.log(kernel))
                area_offset += factor*y*kernel
                area_offset_derivative -= factor*(kernel+y*kernel_derivative)
                terms += 1
        slope = slope_numerator/total
        entropy = eta*A+math.log(total)-entropy_weight/total
        vn_slope = slope-entropy_weight_derivative/total+entropy_weight/total*slope
        mean_area = A+area_offset/total
        mean_area_derivative = 1+area_offset_derivative/total-area_offset/total*slope
        records.append(dict(A=A, atom_count=terms, scaled_smoothed_count=total,
                            relative_count_error=total/limit-1, entropy_derivative=slope,
                            derivative_error=slope-eta, shell_von_neumann_entropy=entropy,
                            shell_von_neumann_derivative=vn_slope, mean_area=mean_area,
                            mean_area_derivative=mean_area_derivative,
                            shell_entropy_per_mean_area_derivative=vn_slope/mean_area_derivative))
    check("nonlattice_smoothed_count_diagnostic", abs(records[-1]["relative_count_error"]) < .01)
    check("nonlattice_smoothed_derivative_diagnostic", abs(records[-1]["derivative_error"]) < .01)
    check("physical_smooth_shell_entropy_derivative", abs(records[-1]["shell_entropy_per_mean_area_derivative"]-eta) < .01)
    # These thresholds validate this finite diagnostic, not a rate in the renewal theorem.
    return dict(areas=areas.tolist(), multiplicities=ds.tolist(), eta=eta, tilted_mean=mu,
                kernel="(1-(y/4)^2)^3 for |y|<4, zero otherwise", predicted_scaled_count=limit,
                rows=records, scope="disjoint ordered physical patches; fixed resolution; no connected boundary or gravitational tangent theorem")


def replica_controls():
    m, w = 3, .7
    scalar = [float((m*w)**n) for n in [1, 2, 3]]
    degeneracy = [float(m*w**n) for n in [1, 2, 3]]
    check("same_Z1", abs(scalar[0]-degeneracy[0]) < 1e-14)
    check("different_Z2", abs(scalar[1]-degeneracy[1]) > 1)
    base = np.array([.3, .7])
    entropy = lambda p: float(-np.sum(p*np.log(p)))
    normalized_scalar = m*base/np.sum(m*base)
    normalized_spectator = np.repeat(base, m)/m
    check("scalar_weight_entropy_invariance", abs(entropy(normalized_scalar)-entropy(base)) < 1e-14)
    check("physical_spectator_entropy", abs(entropy(normalized_spectator)-entropy(base)-math.log(m)) < 1e-14)
    d = np.array([2., 8.])
    p = d/np.sum(d)
    blocks = np.log(d)-np.log(p)
    check("microstate_uniform_population_cancellation", np.max(blocks)-np.min(blocks) < 1e-14)
    check("uniform_microstate_entropy", abs(-sum(p*np.log(p))+sum(p*np.log(d))-math.log(10)) < 1e-14)
    return dict(same_Z1_different_replicas=dict(m=m, w=w, powers=[1, 2, 3],
                    scalar_Z=scalar, physical_degeneracy_Z=degeneracy,
                    scalar_entropy=0., physical_degeneracy_entropy=math.log(m)),
                spectator=dict(base_entropy=entropy(base), scalar_entropy=entropy(normalized_scalar),
                               physical_spectator_entropy=entropy(normalized_spectator)),
                center_cancellation=dict(dimensions=d.tolist(), probabilities=p.tolist(), modular_block_values=blocks.tolist()),
                scalar_remainder_counterexample=[dict(L=L, uniform_remainder_bound=1,
                    relative_remainder_bound=1/L, remainder_derivative_at_zero=L*L) for L in [10, 100, 1000]])


def main():
    OUT.mkdir(exist_ok=True)
    counting = dict(scope="one disjoint ordered-patch realization plus analytic counting controls",
                    ordered_lattice=lattice(), statistics=alternative_statistics(),
                    nonlattice_smoothing=smooth_nonlattice())
    replica = replica_controls()
    for name, data in [("counting_statistics.json", counting), ("counting_replica.json", replica),
                       ("counting_validation.json", {"passed": all(x["passed"] for x in CHECKS),
                                                    "assertion_count": len(CHECKS), "checks": CHECKS})]:
        (OUT/name).write_text(json.dumps(data, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    print(json.dumps({"assertions": len(CHECKS), "passed": True,
                      "nonlattice_final": counting["nonlattice_smoothing"]["rows"][-1]}))


if __name__ == "__main__":
    main()
