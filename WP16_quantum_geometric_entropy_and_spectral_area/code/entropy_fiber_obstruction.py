"""Independent finite controls for WP16A. Run with Python 3 + numpy."""
from pathlib import Path
import json
import math
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def entropy(rho):
    eig = np.linalg.eigvalsh(rho)
    assert eig.min() >= -1e-12
    eig = eig[eig > 1e-15]
    return float(-np.dot(eig, np.log(eig)))


def binary(p):
    return -p * math.log(p) - (1-p) * math.log(1-p)


def main():
    checks = {}
    def check(name, condition):
        checks[name] = bool(condition)
        if not condition:
            raise AssertionError(name)

    # Build an actual matched-sector pure extension and trace the complement.
    # Sector 0 has 2 edge states, sector 1 has 3. Regional dimensions are 5.
    p = np.array([1/3, 2/3])
    psi = np.zeros((5, 5), dtype=complex)
    psi[0, 0] = psi[1, 1] = math.sqrt(p[0]/2)
    for j in range(2, 5):
        psi[j, j] = math.sqrt(p[1]/3)
    regional = psi @ psi.conj().T
    predicted = binary(p[0]) + p[0]*math.log(2) + p[1]*math.log(3)
    check("matched_sector_extension", abs(entropy(regional)-predicted) < 1e-12)
    check("extension_normalized", abs(np.vdot(psi, psi)-1) < 1e-12)
    check("center_entropy_is_additional", predicted > p[0]*math.log(2)+p[1]*math.log(3))
    # Coherent sector labels without a complementary trace have no H(p).
    coherent = np.sqrt(p).reshape(2, 1)
    check("untraced_coherence_not_shannon", abs(entropy(coherent @ coherent.T)) < 1e-12)
    check("dephased_entropy_is_shannon", abs(entropy(np.diag(p))-binary(p[0])) < 1e-12)

    # GHZ invertible local filters: every p is equivalent under ordinary
    # restriction, but physical scaled filter probabilities are not discarded.
    filter_cases = []
    for source_p, target_p in [(0.2, 0.5), (0.5, 0.8), (0.35, 0.61)]:
        source = np.zeros(8)
        source[0], source[-1] = math.sqrt(source_p), math.sqrt(1-source_p)
        target = np.zeros(8)
        target[0], target[-1] = math.sqrt(target_p), math.sqrt(1-target_p)
        f = np.diag([math.sqrt(target_p/source_p),
                     math.sqrt((1-target_p)/(1-source_p))])
        op = np.kron(np.kron(f, np.eye(2)), np.eye(2))
        filtered = op @ source
        check(f"ordinary_filter_{source_p}_{target_p}", np.allclose(filtered, target))
        check(f"invertible_filter_{source_p}_{target_p}", abs(np.linalg.det(f)) > 0)
        norm = np.linalg.norm(f, 2)
        success = float(np.vdot(filtered/norm, filtered/norm))
        check(f"physical_filter_probability_{source_p}_{target_p}", 0 < success < 1)
        filter_cases.append({"source_p": source_p, "target_p": target_p,
                             "success_probability": success,
                             "entropy_before": binary(source_p),
                             "entropy_after": binary(target_p)})
    check("same_full_ordinary_orbit_different_entropy", abs(binary(.2)-binary(.5)) > .1)

    # State count/support and entropy are independently computed.
    rank_entropy = []
    for x in [.1, .25, .5, .8]:
        rho = np.diag([x, 1-x])
        rank_entropy.append({"p": x, "rank": int(np.linalg.matrix_rank(rho)),
                             "support_entropy": math.log(2), "entropy": entropy(rho)})
    check("same_rank_not_same_entropy", np.ptp([x["entropy"] for x in rank_entropy]) > .2)
    check("count_bound_saturated_only_uniform",
          abs(rank_entropy[2]["entropy"]-math.log(2)) < 1e-12 and
          all(x["entropy"] < math.log(2) for i,x in enumerate(rank_entropy) if i != 2))

    # Fixed geometry and physical spectators: explicit density matrices.
    base = np.diag([.2, .8])
    spectator = np.eye(3)/3
    check("spectator_entropy_is_physical", abs(entropy(np.kron(base, spectator))
                                               -entropy(base)-math.log(3)) < 1e-12)

    # Leading asymptotic smallness versus derivative, at q=0.
    asymptotics = [{"N": n, "uniform_remainder_over_N_bound": 1/math.sqrt(n),
                    "derivative_remainder_over_N_at_zero": math.sqrt(n)}
                   for n in [10, 100, 1000, 10000]]
    check("C0_does_not_bound_C1", asymptotics[-1]["uniform_remainder_over_N_bound"] < .02
          and asymptotics[-1]["derivative_remainder_over_N_at_zero"] > 99)
    # Exact derivative of the sector-weighted entropy, compared with direct
    # eigenvalues of the physical regional state.
    def state_at(x):
        return np.diag([x/2]*2 + [(1-x)/3]*3)
    h = 1e-6
    numeric = (entropy(state_at(p[0]+h))-entropy(state_at(p[0]-h)))/(2*h)
    analytic = math.log((1-p[0])/p[0])+math.log(2/3)
    check("sector_weight_first_variation", abs(numeric-analytic) < 1e-8)

    result = {"description": "Finite diagnostics; theorem proofs are in WP16A.",
              "named_check_count": len(checks), "checks": checks,
              "extension_entropy": predicted,
              "extension_first_variation": {"direct_matrix": numeric, "formula": analytic},
              "filters": filter_cases, "rank_entropy": rank_entropy,
              "C0_vs_C1": asymptotics}
    out = ROOT / "data" / "entropy_controls.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    print(f"entropy_fiber_obstruction: {len(checks)} named checks passed")


if __name__ == "__main__":
    main()
