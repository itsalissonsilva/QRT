# WP13 B/C — Baseline reading and preservation ledger

28 November 2026. This is the B/C agent's inventory. It is not a claim that this agent alone read every programme artifact. Earlier full reads remain part of this same research session; they are recorded separately from fresh WP13 reads. Missing spans after truncated combined outputs were read in smaller ranges. Prior scientific outputs were not rerun or overwritten.

## Inherited complete source reads

The exact file-by-file list is preserved in [the WP12 spectral baseline ledger](../../wp12-entanglement-equilibrium/ledgers/spectral_baseline.md). It includes:

- All six WP-S reports and its experiment implementation, tests and provenance/audit/plot scripts; `sources/fetch_sources.py`.
- All nine WP-S2 scientific reports, `code/run_experiments.py`, `code/audit_package.py`, and the literature/dependency ledgers.
- All five WP8 scientific reports and all seven listed implementation/test files.
- All seven WP9 reports and all eight listed implementation/test files.
- All sixteen Python files under `research-history/experiments/01-spectral-geometry/`, including core, helpers, scripts and tests.
- WP11's complete sign audit, including its regulator-variation correction.
- WP12A and WP12D, written and checked by this agent; their `code/spectral_foundations.py`, data and ledgers. The WP12E/F reports and `code/regge_ball.py`/`code/bridge_identities.py` were read for the independent mathematical audit.

Those old packages were read as source, not executed to regenerate their outputs. The inherited ledger identifies exact filenames and the limitations discovered in the old operational numerics. A full source read is not a full-paper literature read.

## Fresh WP13 reads

Paths are relative to the repository root unless stated otherwise.

| Artifact | Reading scope and relevance |
|---|---|
| User attachment [WP13 request](../WP13_REQUEST.md) | WP13 brief read, with later chunk reads completing portions truncated in the first large response; B/C requirements and all package gates retained. |
| `research-history/experiments/reports/WP3B_spectral_actions_discrete_gravity.md` | Full report, including the middle spans reread separately. Exact Regge normalization, boundary treatment, finite identity versus continuum assumptions. |
| `research-history/experiments/reports/WP4C_spectral_invariants_geometric_gravity.md` | Full report, with separate range reads completing the geometric and higher-valuation sections. No degree-two price or spectral-action operator is imported as automatic. |
| `research-history/working-papers/wp09-relational-curvature/WP9A_exact_spectral_correspondence.md` and `code/petz_jv.py` | Full fresh reads, supplementing the earlier complete WP9 audit. Checked the Choi index/factor convention and actual supported moment calculation. |
| `research-history/working-papers/wp10-gravitational-dynamics/WP10_0_WP9_audit_and_corrections.md` | Full. Output monotonicity, range/support corrections, supplied wall measure, and nonadditivity of cut-rank means. |
| `research-history/working-papers/wp10-gravitational-dynamics/WP10A_operational_metric_tomography.md` | Full. Supplied medium, optical metric/clock degeneracy, source conditions, and curvature-scale limitations. |
| `research-history/working-papers/wp10-gravitational-dynamics/WP10B_local_spectral_regge_geometry.md` | Full. Global-wall mismatch, local length compatibility, prescribed complex and incomplete curvature convergence. |
| `research-history/working-papers/wp10-gravitational-dynamics/WP10C_spectral_modular_unification.md` and `code/modular.py` | Full. Scalar-measure counterexample, harmonic modular comparison, high-precision implementation and precision-floor diagnostics. The old executable was not run. |
| `research-history/working-papers/wp12-entanglement-equilibrium/WP12_final_synthesis.md`, `WP12_negative_results_and_obstruction_certificates.md`, `WP12_theorem_dependency_ledger.md` | Full fresh reads, with missing spans of the final synthesis completed by range reads. Retained the unweighted/weighted bridge distinction and incomplete gravity gates. |
| `research-history/working-papers/wp13-modular-equilibrium/code/modular_weight_experiment.py` | Full independent code review at root's request. Reviewed the covariance/energy convention, fit split, adjoint residual, faithfulness and finite-box sensitivity; findings sent to root. This is a companion audit, not ownership of that implementation. |

Other agents cover the remaining WP1–WP12 reports and implementations. This ledger does not claim their reads as this agent's own. The primary-source passages freshly checked for B/C are enumerated in [spectral_sources.md](spectral_sources.md).

## Corrections carried into B/C

| Baseline issue | WP13 treatment |
|---|---|
| A task cost or cut average need not be one genuine spectral point | The line theorem identifies generator prices and supplies a known genuine laminar completion; uniqueness on arbitrary tensors remains unproved. |
| Padding across party sets does not preserve both full-party sums | Exponent-normalized restrictions and local dimensional scales are retained, with explicit overlap length cocycle. |
| Ordinary restriction forgets branch probability and amplitudes | The short-pulse service control proves zero bare time infimum under free postselection; physical source budgets are declared separately. |
| Euclidean spectral existence does not choose a physical metric | Line incidence and independently calibrated interaction services are inputs. The graph square explicitly fails the necessary four-point condition. |
| Optical reconstruction cannot separate spatial scale and clock lapse unaided | No equality is imposed between service-budget length, chain propagation speed and three-dimensional candidate geometry. |
| Choi flatness and Rényi support/range hypotheses matter | Square-unitary algebraic identities are separated from the DPI interval, and a nonflat replacer is a failure control. |
| One scalar spectral measure cannot reconstruct the modular operator | Same-dimensional and fixed-denominator controls are supplemented by actual coherent probes of one fixed pair. |
| Repreparing a probe state can change the target relative operator | The protocol measures Tr(V†σVρ⁻¹), with the same source σ and denominator ρ throughout; it never substitutes Δ_(τV/pV|ρ). |
| Physical and operational relative modular structures are distinct | Partial-supertrace factorization reconstructs the actual two physical states, conditionally on known algebra labels; then physical flows/cocycle follow. |
| Gauge constraints and centres change operational access | The common example is M1⊕M2⊕M1, not full M4. Charge references and cross-region embeddings are not invented. |
| Faithfulness alone says little about practical stability | Explicit inverse/log bounds and finite-shot controls disclose large characteristic-polynomial noise amplification. |

## New executable and artifact boundary

Run from the repository root:

```powershell
python research-history/working-papers/wp13-modular-equilibrium/code/spectral_modular_tomography.py
```

The implementation uses seed 13013026, hbar=1, NumPy/SciPy, and natural logarithms except the explicitly binary tensor prices. It writes only `data/spectral_modular_results.json` and `data/spectral_validation.json`. The saved run passes **126 checks**. It records the actual instrument completeness and charge commutators, polarization, scalar controls, independent density tomography, physical flows/cocycle, copy contractions, finite characteristic-polynomial reconstruction, sampling errors, Choi endpoint/support identities, line-service calibration, overlapping restrictions and postselection collapse.

The shot experiments are simulated probability draws; very large multinomial shot counts do not mean that a physical experiment was performed. Main calibrated-inverse errors condition on exact denominator calibration, with calibration uncertainty separately bounded. Copy-only moments avoid that calibration assumption, but the explicit shot tests demonstrate poor conditioning. The line and modular experiments share an allowed number-conserving logical-control setting; they do not prove that the same unassisted Hamiltonian selects a three-dimensional genuine fiber.

Finite tests check implementation and examples. The general statements in B/C rely on their written proofs and imported theorems, not on numerical sampling. No old result is silently upgraded into continuum emergence or gravitational equilibrium.

## Independent companion-code audit

Read-only tests imported the current WP13 `modular_weight_experiment.py` without invoking its output-writing main function. A separate two-mode complex Fock calculation verified the convention C_ij=<c_j†c_i>, E=Tr(hC), and k=log[(I−C)/C], with errors below 5×10^−16. An independent discrete Fourier coefficient confirmed the +i r_axis α_axis/2 hopping sign. The declared regional energy is fixed independently of the lapse fit; its boundary assignment is a supplied convention.

Re-evaluating the 123-site vacuum window at 12,24,36 low modes found design ranks 2,3,3 and condition numbers approximately 6.70×10^15,1066.03,196.52. The 12-mode held-out residual near 10^−10 therefore does **not** identify three lapse coefficients. Root was asked to retain it as a rank-deficient negative control, report the rank/condition and avoid treating its least-norm coefficients as unique geometric data. The full-rank 24/36 comparisons still expose window sensitivity. Root was also informed that the code's v=2/1 values are analytically calibrated from the independently supplied dispersion, not measured within that executable, and that 24/32-site chain positivity steps below machine precision certify an infinitesimal family through the high-precision covariance rather than demonstrate finite float-valued perturbations. No companion source or data file was changed by this audit.
