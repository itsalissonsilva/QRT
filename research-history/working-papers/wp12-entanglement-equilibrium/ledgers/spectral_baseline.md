# A/D baseline reading and preservation ledger

28 November 2026. This is the spectral-foundations agent's own reading inventory, not a claim to have read every file in the repository. Scientific reports and implementations below were read in full; when a combined tool response truncated, the missing portions were reread in smaller ranges. Auxiliary documents and primary-source excerpts are separately identified. Other WP12 agents cover the rest of WP1–WP11. Earlier outputs were left unchanged.

## Complete scientific reports read

All paths in this section are relative to the repository root, two directories above this ledger.

| Package | Exact report files read |
|---|---|
| `research-history/working-papers/wp-s-process-spectra/` | `WPS1_quantum_relational_resource_theory.md`; `WPS2_intrinsic_asymptotic_spectrum.md`; `WPS3_tensor_spectrum_correspondence.md`; `WPS4_spectral_operational_locality.md`; `WPS5_geometric_and_gravitational_extension.md`; `WPS6_synthesis_and_publication_recommendation.md` |
| `research-history/working-papers/wp-s2-asymptotic-spectra/` | `WPS2A_strassen_obstructions_and_surviving_directions.md`; `WPS2B_multipartite_quantum_functionals.md`; `WPS2C_compatible_spectral_extensions.md`; `WPS2D_geometry_of_the_asymptotic_spectrum.md`; `WPS2E_local_spectral_geometry_and_curvature.md`; `WPS2F_graded_spectral_geometry_and_V2.md`; `WPS2G_spectral_equilibrium_and_gravity.md`; `WPS2H_holography_hydrodynamics_and_modular_geometry.md`; `WPS2_final_synthesis.md` |
| `research-history/working-papers/wp08-spectral-foundations/` | `WP8_relational_resource_spectrum.md`; `WP8_interface_selection_and_geometry.md`; `WP8_mathematical_unification.md`; `WP8_novelty_and_consistency_audit.md`; `WP8_final_scientific_synthesis.md` |
| `research-history/working-papers/wp09-relational-curvature/` | `WP9A_exact_spectral_correspondence.md`; `WP9B_multipartite_information_structure.md`; `WP9C_operational_cuts_and_spectral_geometry.md`; `WP9D_spectral_regge_curvature.md`; `WP9E_higher_intrinsic_volumes_and_gravity.md`; `WP9F_consistency_and_novelty_audit.md`; `WP9G_final_scientific_synthesis.md` |
| `research-history/working-papers/wp11-constrained-gravity/` | `WP11_SIGN_AUDIT.md`, including the later regulator-variation correction and withdrawal of the common-measure no-go. Other WP11 files belong to the other agents' reading inventories. |

Additional ledgers read: WP-S2 `LITERATURE_VERIFICATION.md` and `THEOREM_DEPENDENCY_LEDGER.md`. The pasted WP12 brief was read. Primary-source theorem excerpts and access limitations are listed in [spectral_sources.md](spectral_sources.md); they must not be confused with full-paper reading.

## Complete implementations read

| Directory | Exact files read |
|---|---|
| `research-history/working-papers/wp-s-process-spectra/experiments/` | `core.py`; `run_all.py`; `provenance.py`; `audit_artifacts.py`; `plot_results.py`; `tests/test_wps.py` |
| `research-history/working-papers/wp-s2-asymptotic-spectra/code/` | `run_experiments.py`; `audit_package.py` |
| `research-history/working-papers/wp08-spectral-foundations/code/` | `spectral_core.py`; `spectral_influence.py`; `control_algebra.py`; `propagation_geometry.py`; `crofton.py`; `plot_results.py`; `tests/test_wp8.py` |
| `research-history/working-papers/wp09-relational-curvature/code/` | `common9.py`; `petz_jv.py`; `multipartite.py`; `cuts_geometry.py`; `lattice_walls.py`; `regge_sections.py`; `plot_results.py`; `tests/test_wp9.py` |
| `research-history/experiments/01-spectral-geometry/sgeom/` | `__init__.py`; `behrend.py`; `control.py`; `hamiltonians.py`; `meanwidth.py`; `metrics.py`; `network_price.py`; `quantum.py` |
| `research-history/experiments/01-spectral-geometry/scripts/` | `analyse_xxz_results.py`; `run_continuum_limit.py`; `run_control.py`; `run_geometry_benchmarks.py`; `run_network_geometry_largeN.py`; `run_theoremA_demo.py`; `run_xxz_ensembles.py`; `test_core.py` |
| `research-history/working-papers/wp-s-process-spectra/sources/` | `fetch_sources.py` |

No claim is made to have read the old LaTeX manuscripts, generated binary plots, or every auxiliary README. All 16 Python files found under `research-history/experiments/01-spectral-geometry/`, including the four core files also covered by root, were read completely in bounded outputs. Reading the experiment code does not mean rerunning it: the prior packages were treated as read-only to avoid replacing their artifacts. The WP12 executable rechecks the relevant finite claims independently.

The root agent's complete WP12E and WP12F reports, `code/regge_ball.py` and `code/bridge_identities.py` were also read for an independent mathematical review. The review checked the flat weighted identity, radial nonconstant-curvature counterexample, nonflat reference subtraction and fixed-volume implementation. The only refinement clarification requested was to distinguish combinatorial nestedness from an exact geometric subdivision of a fixed piecewise-flat metric. A read-only independent calculation of mesh counts at levels 0–3 gave Euler characteristic one and boundary Euler characteristic two at every level. The flat-torus four-point arithmetic was independently checked.

The added `research-history/experiments/01-spectral-geometry` audit identifies limitations without changing old outputs: GRAPE success supplies a feasible preparation-time upper bound, while failed local optimization is not an impossibility certificate; finite bisection therefore does not certify the exact global minimum time. The OTOC trace uses two random-vector estimates in the ensemble script, and arrivals depend on a threshold and finite time grid. The theorem-A plot includes the exact product-state endpoint t = pi/(4J), where floating-point `cos(pi/2)>0` can make the `lambda>0` rank test count two instead of one; A5 uses an analytic open-interval statement and is unaffected. Sparse shortest-path routines interpret unstored zero entries as absent edges, so zero off-diagonal pseudometric distances require explicit treatment before using those older closure helpers. The MI reanalysis already replaces the initial sample-maximum normalization with the physical two-bit scale. None of these diagnostic limitations is imported as a proof in A/D.

## Baseline conclusions retained or corrected

| Baseline point | Treatment in WP12 A/D |
|---|---|
| Full-party coherent direct sum differs from a channel mixture or a sequential operation | D2 specifies coherent flags, fixed charge sectors and typed contraction separately. |
| Ordinary restriction forgets nonzero amplitudes and success probabilities | A5 proves full-profile loss on GHZ; D4 labels probability-sensitive reconstruction explicitly. |
| Square-unitary Choi identities are genuine, but a channel's existence does not supply a quantum phase space | A6 derives zero Choi pullback and the nonmaximal-probe presymplectic rank; old information-flow identities remain intact. |
| Dimension-changing isometry total support weight is input dimension times output dimension | The WP-S2 correction is retained; no square-unitary normalization is silently applied to arbitrary isometries. |
| Tensor-spectrum equality concerns a declared operation class, grouping and field | A/D distinguish algebraic face diagnostics from gauge-invariant physical node operations. |
| Genuine multipartite quantum functionals contain information beyond fixed bipartite spectra | Matched GHZ/W is reproduced and checked; its moment-polytope premise remains an explicit imported result. |
| Lower and upper general-cut quantum functionals are different constructions | Only the verified noncrossing upper theorem supplies the D1 completion. |
| The geometric cut-rank mean is not generally additive | Its direct-sum defect is kept as a control; it is not treated as a requirement on all genuine completions. |
| Positive crossing cut measures can fail spectral feasibility | The crossing-square four-point violation is retained as a rejection certificate. |
| Euclidean fibers exist, but no general evaluation algorithm or physically selected point is known | D1 uses the theorem only for existence; D7 explicitly fails the independent-selector comparison. |
| Polynomial-preorder criterion is exact only with the true generated subsemiring and inherited order | D1 preserves these hypotheses; finite screens are necessary tests, not sufficient algorithms. |
| Padding across party sets is not additive under the two full-party sums | D6 retains the exponent-normalized restriction, its zero-scale exception and physical scale factor. |
| Complete-spectrum resource quotient geometry is not spacetime geometry | A5 separates Poisson projectability from symplectic recovery; D7 separates resource, Gram and propagation geometry. |
| Positive coefficientwise grading rigidity and higher-intrinsic-volume issues | No graded escape or curvature coefficient is asserted in A/D; the prior obstruction remains in force. |
| WP8 width/Steiner difference was not established as irreversibility; WP9 withdrew that reading | No such interpretation is reused. |
| Non-entanglement-breaking at one use does not establish positive quantum capacity | D2 uses specified preparation/intervention data without importing an unproved asymptotic capacity claim. |
| Enlarging the observed output set cannot reduce directed information influence | A wording error in WP9's monotonicity discussion was reported to root; tracing away output decreases accessible influence, so the reversed verbal direction is not inherited. The old files were not edited. |
| WP11 determinant and positive spatial-energy prescriptions have different unrenormalized curvature signs | The sign audit's correction is retained: matching/counterterms and regulator variation matter, and this is not a norm no-go. |
| WP11 area/generalized-entropy calibration and a matter-on-background bracket do not produce full gravitational dynamics | A/D do not turn quantum state symplectic geometry, resource prices or gauge closure into a gravitational constraint algebra. |

## New executable evidence and limits

Run from the repository root:

```powershell
python research-history/working-papers/wp12-entanglement-equilibrium/code/spectral_foundations.py
```

The deterministic calculation uses seed 12012026 and numerical hbar = 1. It writes only [spectral_results.json](../data/spectral_results.json) and [spectral_validation.json](../data/spectral_validation.json). The saved run passes **53 checks**. Tests include projective brackets, filter derivatives, the GIT counterexample, GHZ and W comparisons, Choi ranks, laminar/crossing brackets, exact feasibility controls, and independent reconstruction on 20 singlet states. General statements are proved in A/D; a sampled zero or nonzero is not advertised as a universal proof.

The coherent higher-spin and glued-network calculations are executed by the spin-geometry agent, with separate source and data. A/D share the basis convention and use those companion artifacts with an analytic singlet-gluing proof. Reading their output and coordinating the formulas is not reported as independently implementing their entire computation.

## Final spectral scope audit

A covers the Kähler normalization, moment map, filtering, Kempf–Ness hypotheses, spectral-descent obstruction, nested/crossing distinction, full-profile loss, and enriched Choi probes. D supplies an explicit physical-party caveat, genuine-fiber feasibility, singleton-blindness theorem, successful symmetry-resolved probability reconstruction, phase/orientation obstruction, and matched-interface shape failure. No missing arbitrary-spectrum oracle is replaced by a finite rank list. No supplied triangle or tetrahedron geometry is counted as an independently measured ordinary spectral metric. The unresolved physical selector and propagation calibration remain stated failures of the comparison gate, not suppressed deliverables.
