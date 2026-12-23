# WP4 continuation: reports, code and reproduction

Completed investigation package, 27 November 2026. Start with the [executive synthesis](../reports/WP4E_unification_and_synthesis.md). The five reports are in `research-history/experiments/reports/`:

- [WP4A — Foundations](../reports/WP4A_quantum_relational_foundations.md)
- [WP4B — Locality, time and spacetime](../reports/WP4B_emergent_locality_time_spacetime.md)
- [WP4C — Spectral invariants and geometry](../reports/WP4C_spectral_invariants_geometric_gravity.md)
- [WP4D — Modular thermodynamic gravity](../reports/WP4D_modular_thermodynamic_gravity.md)
- [WP4E — Replica bridge and synthesis](../reports/WP4E_unification_and_synthesis.md)

See [research log](RESEARCH_LOG.md), [literature verification](LITERATURE_VERIFICATION.md), and the explicitly partial [original brief recovery](ORIGINAL_WP4_BRIEF_RECOVERED_PARTIAL.md). The source ledger records the inaccessible Kähler–Wiesbrock primary text and partial HKM verification. These are not silently marked complete.

## Reproduce new experiments

Run from `.` with Python, NumPy and SciPy. Pytest is required for regression checks. The observed environment was Python 3.14.3, NumPy 2.4.2, SciPy 1.17.1, pytest 9.1.1 on Windows. Standard-library modules supply the other dependencies. The coarse-order script imports the preserved `research-history/experiments/03-causal-rewriting/common` implementation.

```powershell
python research-history/experiments/04-locality/A/foundational_checks.py
python research-history/experiments/04-locality/B/multiple_modular.py
python research-history/experiments/04-locality/B/coarse_order_continuation.py
python research-history/experiments/04-locality/C/curvature_valuation.py
python research-history/experiments/04-locality/C/valuation_hierarchy.py
python research-history/experiments/04-locality/D/clock_audit.py
python research-history/experiments/04-locality/E/replica_bridge.py
python -m pytest research-history/experiments/04-locality/tests -q
```

Each experiment writes the correspondingly named JSON file in its own `results` directory. These commands overwrite only the **new continuation outputs**. They do not regenerate or overwrite the old runs. Seeds, sample choices and finite-difference steps are in the code; the coarse run is the most expensive. Floating-point last digits can depend on numerical libraries. Tolerances reflect that and the analytic convergence checks, not exact byte equality.

`clock_audit.py` deliberately reads the inherited `D/results/relational_clocks.json`; keep that file with the package. All other new calculations are independent of inherited JSON. Regression tests use live calculations and independent analytic controls, rather than merely asserting that saved outputs contain expected fields.

## New files and scientific scope

| File | Calculation | Main limitation |
|---|---|---|
| `geometry.py` | Euclidean lengths, angles, alternating valuations, hinge deficits, replicas | Assumes nondegenerate compatible simplex metrics; does not infer manifold topology |
| `C/curvature_valuation.py` | 4D simplex/cube/curved/boundary/non-manifold, scaling and Schläfli checks | Classical geometry, not a quantum spectral construction |
| `C/valuation_hierarchy.py` | Wills-product and rectangle heat-spectrum controls | No tensor-to-convex-body functor |
| `E/replica_bridge.py` | Integer cone covers, specified analytic continuation, density-matrix replica | Off shell; not a gravitational saddle solution or entropy equality |
| `B/multiple_modular.py` | Massive 1+1 generators on smooth rapidity packets | Known representation; no finite exact HSMI or operator-norm limit |
| `B/coarse_order_continuation.py` | Paired interval thinning, controls, bounded-fanin encoding | Narrow rewriting interval range; no manifold theorem |
| `A/foundational_checks.py` | Passivity, GNS spectrum, CNOT, relative entropy/BKM | Small exact counterexamples and local perturbations |
| `D/clock_audit.py` | Reduced-channel identity, readout/energy audit | Sharp-energy theorem and mixture-channel scope distinguished |
| `tests/test_wp4.py` | 24 regression cases | Tests calculations; does not verify external theorem proofs |

The regression suite passed **24/24**. It checks independent regular-simplex angles/volume, cube intrinsic volume, closed deficits, non-manifold correction, scaling, variation convergence, central replica defect and replicated boundary terms, microscopic replicas, positivity/counterexamples, two null directions, exact-enumeration thinning, bounded-fanin order preservation, clock reduction and heat coefficients.

## Preserved inherited work

Original A probes, `B/coarse_order.py`, `B/modular_inclusion.py`, `D/relational_clocks.py` and their original JSON files are unchanged. The files `B/results/modular_lie_algebra.json` and `modular_lie_algebra_scaled.json` have **no recovered generating script**. Existing `modular_inclusion.py` is a different experiment. Those fits are cited as inherited, with explicit provenance/convergence caveats.

`ARTIFACT_MANIFEST.json` records final SHA-256 hashes and file classifications for this package and its inherited context. It is a final-state provenance record, not a claimed pre-continuation baseline. The original research reports are preserved alongside the new reports.
