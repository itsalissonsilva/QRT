# WP12 B/C/H — Baseline reading and dependency audit

28 November 2026. Previous work packages were read in place and not edited or rerun by this branch. The list below is the branch's direct reading scope, not a claim that it alone reviewed the entire programme. Other branch ledgers cover the remaining reports and implementations. Earlier superseded interpretations are not treated as current results.

## Reports directly reviewed

- `research-history/experiments/reports/WP2_comparative_report.md` — complete: quotient/Bargmann construction, geometry-versus-price caveat, entanglement and collective-mode hypotheses. Its old claims of a hyperbolic bulk and full modular Lorentz reconstruction are retained only with later corrections.
- `research-history/experiments/reports/WP3A_quantum_relational_dynamics.md` and `research-history/experiments/reports/WP3D_synthesis.md` — complete: trace composition, special confluence examples, failure of available history-geometry reconstruction, and the withdrawal of hyperbolicity. WP4 further narrows the bounded-depth/nonconfluence and bounded-degree interpretations.
- `research-history/experiments/reports/WP4A_quantum_relational_foundations.md` and `research-history/experiments/reports/WP4B_emergent_locality_time_spacetime.md` — complete: independent operational interfaces, positivity versus dynamics, standardness and bounded-generator obstruction, and corrected causal-order conclusions.
- `research-history/experiments/reports/WP5A_generalized_einselection_pointer_algebras.md`, `research-history/experiments/reports/WP5B_quantum_darwinism_relational_structure.md`, `research-history/experiments/reports/WP5G_integrated_foundational_synthesis.md` — complete: fixed/reversible/correctable algebras, faithfulness caveat, protected multiplicities, record/recovery distinction, and failure to derive spatial accessibility or a common-standard net.
- `research-history/working-papers/wp10-gravitational-dynamics/WP10E_microscopic_dynamical_geometry.md` — complete: independently dynamical couplings, optical reconstruction, absence of gauge constraints, and scope of the Born–Oppenheimer positivity/lapse controls.
- `research-history/working-papers/wp11-constrained-gravity/WP11A_protected_algebras_and_physical_constraints.md`, `WP11B_operational_gauge_equivalence.md`, `WP11C_hypersurface_deformation_algebra.md`, `WP11D_constrained_microscopic_model.md` — complete current versions: singlet space versus protected algebra, admissible operations, centre-preserving interventions and fixed-metric calibration limits.
- `research-history/working-papers/wp11-constrained-gravity/WP11_SIGN_AUDIT.md` — corrected benchmark reviewed: the positive proper-time induced shift for minimal scalar coupling, matched generalized entropy and covariant temporal/spatial response; no microscopic metric phase space/HDA follows.

## Implementations directly inspected

- `research-history/experiments/02-microscopic-models/quotient_geometry.py` — complete: phase-minimized lifts and Bargmann comparison are not genuine descended tensor spectral points.
- `research-history/experiments/02-microscopic-models/quantum_graphity.py` — complete: graph representation, control Hamiltonian and symmetry-averaged conditional geometry are supplied.
- `research-history/experiments/05-algebra-selection/algebra_selection.py` — complete: commutant kernel, metastable versus exact algebra closure, faithfulness counterexample, recoverability and operational-access caveat.
- `research-history/working-papers/wp11-constrained-gravity/code/protected_algebras.py` — complete: collective matrices, exact singlets, twirls, restricted physical algebra, invariant exchange and centre-aware divergences.
- `research-history/working-papers/wp11-constrained-gravity/code/constraint_dynamics.py` — complete: canonical metric variables and linear ADM constraints are supplied by that calibration. It cannot establish microscopic canonical emergence.

## Retained dependencies and restrictions

| WP12 claim | Dependency/input | What is not inherited as a theorem |
|---|---|---|
| Noise commutant and invariant sector | WP5A, WP11A and independently repeated full-matrix calculation | Noise does not select the singlet probability, a spatial graph or all admissible instruments |
| Exact physical symplectic qubit | Projective quantum geometry plus the invariant subspace | Fubini–Study metric is not a spacetime metric |
| Classical tetrahedral interpretation | Closing fixed-length vectors, Euclidean reconstruction, free area conversion | No Planck-area or Newton coefficient derived |
| Coherent large-spin trend | Exact CG projection and established stationary-phase motivation | No uniform bound over degenerate shapes; finite-spin state family not exactly invariant under exchange |
| Gluing | Common irrep and an explicitly chosen invariant pairing | Area matching and edge entropy do not impose face congruence; no independent holonomy dynamics |
| Canonical gravitational target | Corrected WP11 audit and conditional HKT benchmark | Internal SU(2) constraints are not spacetime deformation constraints |

## Execution log for this branch

1. Recovered prior algebra and corrected constraint claims; fixed the singlet basis jointly with the spectral and modular branches.
2. Built the full 16-dimensional spin/noise calculation, a Bloch-bracket projection failure and an exact nonautonomy counterexample.
3. Constructed projected coherent intertwiners at spins 1/2, 1, 2, 4 and 8; calculated expectation values, fluctuations, Berry rank, derivative-step error, exact exchange trajectories and TDVP normal residuals.
4. Reconstructed two nondegenerate tetrahedra with every face area equal but unequal shared-face edge triples. An initial mildly different pair had mismatch smaller than the deliberately strict diagnostic threshold; the final explicitly reported pair is more separated. The threshold is a diagnostic, not a physical law or fitted measurement.
5. Built genuine six-leg quantum tensors by invariant contraction; proved and checked the normalized gluing map is isometric, preserves the node Berry forms and yields a flat interface Schmidt spectrum. Literature search identified the entropy result as established in Livine 2017.
6. Reviewed `code/regge_ball.py` and WP12F for integration: small-ball and weighted-area coefficients, RNC metric variation, extrinsic caveats and spin-half fixed-volume obstruction agree with this branch. No formula or computational bug was found in that review. The mesh's projected boundary refinement remains a measured-convergence calibration.

All generated files are inside the new WP12 directory. No previous package, archive or data file was modified. Root integration adds the final aggregate audit and any later corrections.

## Completion audit of preceding Python implementations

The final inventory was obtained with `rg --files` over `research-history/experiments/02-microscopic-models`, `research-history/experiments/03-causal-rewriting` and `research-history/working-papers/wp11-constrained-gravity/code`, including nested helper and test directories and excluding caches and the superseded `archive/pre_sign_audit` tree. All **30 current Python files** were read in full: 9 in research-history/experiments/02-microscopic-models, 11 in research-history/experiments/03-causal-rewriting and 10 in current WP11/code. Four were already fully read above; the following **26 additional files** were read from beginning to end in bounded batches. A preliminary truncated output was reread in smaller batches and was not counted as a complete read. No previous script was executed or imported; several have top-level numerical work and result-file writes.

| Root | Additional files fully read |
|---|---|
| `research-history/experiments/02-microscopic-models/` | `multipartite_resources.py`; `relational_rewriting.py`; `rewriting_history_geometry.py`; `history_interior_test.py`; `modular_velocities.py`; `entanglement_algebraic.py`; `bw_entanglement_spectrum.py` |
| `research-history/experiments/03-causal-rewriting/common/` | `rewriting.py`; `causal.py` |
| `research-history/experiments/03-causal-rewriting/A/` | `confluence.py`; `causal_spacetime.py` |
| `research-history/experiments/03-causal-rewriting/B/` | `geometry_actions.py`; `curvature_calibration.py`; `matter_response.py` |
| `research-history/experiments/03-causal-rewriting/C/` | `scalar_probe.py`; `history_entanglement.py`; `modular_first_law.py` |
| `research-history/experiments/03-causal-rewriting/D/` | `audit_wp2_claims.py` |
| `research-history/working-papers/wp11-constrained-gravity/code/` | `audit_supplement_artifacts.py`; `common_measure_audit.py`; `covariant_regulator.py`; `refine_conformal.py`; `pft_constraints.py`; `thermo_consistency.py`; `wp10_corrections.py` |
| `research-history/working-papers/wp11-constrained-gravity/code/tests/` | `test_common_measure_audit.py` |

Together with `research-history/experiments/02-microscopic-models/quotient_geometry.py`, `research-history/experiments/02-microscopic-models/quantum_graphity.py`, `research-history/working-papers/wp11-constrained-gravity/code/protected_algebras.py` and `research-history/working-papers/wp11-constrained-gravity/code/constraint_dynamics.py` already listed, this exhausts the requested current implementation inventory. `research-history/experiments/05-algebra-selection/algebra_selection.py` remains an additional complete read outside these three roots.

Findings carried into WP12's interpretation:

1. The history geometry scripts measure graph distances, cuts and finite-size fits. The later implementation actually contracts event isometries and compares von Neumann entropy with cut bounds. Neither a cut bound nor near saturation derives a universal Newton coefficient. The old phrase about generic min-cut saturation must retain the WP3D and subsequent topology/dimension qualifications. The small network rank examples are examples, not a proof for all networks.
2. The confluence implementation checks explicit Bell braid and Fibonacci pentagon identities, then a bounded multiway search using Weisfeiler–Lehman hashes. That search is neither a complete graph-isomorphism certificate nor a confluence theorem. These checks remain distinct from hypersurface-deformation closure.
3. The rewritten common engine supplies rules, labels, admissible matching, scheduling and relation-to-event bookkeeping. Matter competes for update resources with a chosen acceptance probability; its activity and capacity-normalized event rate are operational diagnostics, not an independently reconstructed lapse or universal stress-energy law. The graph scalar probe likewise supplies a harmonic Hamiltonian and tests an assumed modular profile.
4. The earlier modular scripts distinguish spectral-gap fits, full density matrices, observable modular flow and first-order state variations. In `modular_first_law.py`, the label “mix in first excited state” is implemented as a coherent state-vector tangent, via the cross terms in `drho`, rather than an incoherent convex mixture. WP12's density-matrix variations and admissible tangent directions are stated explicitly rather than inferred from that label.
5. `pft_constraints.py` supplies the scalar energy and momentum quadratic forms used to fit a structure function. Its actual returned Schwinger-term verdict is **inconclusive**: the tested naive lattice densities yield a term proportional to mode number and do not isolate the cubic central term. Entropy/Casimir central-charge agreement therefore does not establish quantum deformation-algebra closure. The two-species comparison is a supplied-background consistency calibration.
6. Current `thermo_consistency.py` expressly withdraws the old unmatched-prescription no-go. `common_measure_audit.py` includes regulator derivatives, noncommuting finite-difference checks, the common proper-time cone/contact/counterterm calculation, Wilsonian-shell consistency and complete continuum four-dimensional response at order momentum squared. Its tests independently compare the grouped finite operator spectrum and a Christoffel-based nonminimal second vertex. These are substantial corrected benchmarks; they do not construct a microscopic gravitational phase space or its constraints.
7. `wp10_corrections.py` has a stale top-level description naming a Petz–Rényi-2/Fock-truncation calculation. The executed mathematical implementation `gauss_rel_entropy`, returned `D1` quantities and final statement instead use the closed-form **Umegaki relative entropy (alpha = 1)** of one-mode Gaussian states. Only the actual implementation is inherited. The weak-source branch also includes explicit vacuum-tadpole cancellation and a supplied restoring potential; it does not derive a lapse multiplier or first-class constraint.
8. `covariant_regulator.py` retains spectral clipping in its historical energy helper. The matched `common_measure_audit.spatial_spectrum` rejects a nonpositive matter operator instead of silently clipping it. These are distinct diagnostic behaviors, and WP12 does not infer stability from a clipped spectrum. The positive spectral weight is not a statement about physical-state norms.

This final read-through required no change to WP12 B/C/H conclusions or experiments. It records source-level scope and qualifications, not a rerun of the historical numerical results.
