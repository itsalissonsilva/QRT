# WP5 — Reproducible research package

27 November 2026. Start with [WP5G: executive summary, integrated model and Q1–Q7](../reports/WP5G_integrated_foundational_synthesis.md).

WP5 establishes conditional noncommutative algebra selection, record/recovery controls, and a precise obstruction to the direct equilibrium-projection route to modular spacetime. Gaussian benchmarks establish genuine state replicas and matched induced-action/generalized-entropy coefficients on supplied geometry. No model here derives Lorentzian spacetime and gravity from the selected finite algebras.

## Reports

| Package | Report |
|---|---|
| A | [Generalized einselection and pointer algebras](../reports/WP5A_generalized_einselection_pointer_algebras.md) |
| B | [Darwinism, recovery and relational structure](../reports/WP5B_quantum_darwinism_relational_structure.md) |
| C | [Modular compatibility and its obstruction](../reports/WP5C_dynamical_algebras_modular_spacetime.md) |
| D | [Relational operators and induced gravity](../reports/WP5D_quantum_relational_induced_gravity.md) |
| E | [Microscopic replicas and gravitational thermodynamics](../reports/WP5E_microscopic_replica_gravitational_thermodynamics.md) |
| F | [Graded spectral invariants](../reports/WP5F_graded_spectral_invariants.md) |
| G | [Integrated synthesis, revised axioms and WP6](../reports/WP5G_integrated_foundational_synthesis.md) |

## Reproduction

Run from the workspace root. Recorded environment: Windows, CPython 3.14.3, NumPy 2.4.2, SciPy 1.17.1, pytest 9.1.1, Matplotlib 3.10.8. Exact versions are in [requirements.txt](requirements.txt). Experiments require no external data downloads.

Install dependencies in your chosen Python environment if needed:

~~~powershell
python -m pip install -r research-history/experiments/05-algebra-selection/requirements.txt
~~~

Regenerate the seven JSON outputs, then the figure:

~~~powershell
python research-history/experiments/05-algebra-selection/algebra_selection.py
python research-history/experiments/05-algebra-selection/records_recovery.py
python research-history/experiments/05-algebra-selection/modular_selection.py
python research-history/experiments/05-algebra-selection/induced_gravity.py
python research-history/experiments/05-algebra-selection/gaussian_replica.py
python research-history/experiments/05-algebra-selection/integrated_model.py
python research-history/experiments/05-algebra-selection/graded_invariants.py
python research-history/experiments/05-algebra-selection/plot_results.py
~~~

Run the regression and provenance checks:

~~~powershell
python -m pytest research-history/experiments/05-algebra-selection/tests -q
python research-history/experiments/05-algebra-selection/audit_artifacts.py
~~~

Recorded regression result: **45 passed**. Tests check independently derived identities, exact counterexamples, covariance, recovery, noncommuting relative entropy, and convergence behavior. They do not prove continuum limits or external theorems.

Scripts overwrite only their own WP5 results. Floating-point last digits and numerical null-space bases may depend on BLAS/platform versions. Tests use tolerances; hashes identify the exact delivered snapshot. Regenerating figures may alter export metadata even when plotted data agree.

## Experiment map

| Script / JSON basename | Main controls |
|---|---|
| algebra_selection | Random channels; noiseless sector; scrambled dephasing; collective noise; global degeneracy; competing noise; approximate protection; quantum code; chain/complete interaction contrast |
| records_recovery | Holevo versus explicit readout; mutual-information false positive; multipartite independence counterexample; exact/perturbed Petz recovery |
| modular_selection | Common standardness; two-sided invariance; packet/domain versus global affine residuals; boundary floor |
| induced_gravity | Sphere heat spectrum; sharp/smooth regulators; masses/species; nonminimal contact term; cone/action comparison |
| gaussian_replica | State spectrum versus cyclic Gaussian gluing; fixed-spacing thermal replicas; modular versus physical energy |
| integrated_model | Selected algebra, records, internal dynamics, stationary state, transfer replicas, Kubo/BKM response and modular obstruction |
| graded_invariants | Graded tensor convolution; direct sums; state sensitivity; failed coefficientwise monotonicity |

Common functions use column-major operator vectorization and natural logarithms. Faithful matrix logarithms reject nonpositive eigenvalues. Support square roots and entropy evaluations handle zero modes separately; they never establish modular standardness by clipping.

## Supporting records

- [Symbolic calculations](SYMBOLIC_IDENTITIES.md): exact hand-derived identities and full-proof locations; no computer-algebra proof claim.
- [Literature verification](LITERATURE_VERIFICATION.md): primary statements inspected, inherited audits, hypotheses and access gaps.
- [Research log](RESEARCH_LOG.md) and [resume checkpoint](INTERIM_RESULTS.md).
- [Validation](VALIDATION.md), [artifact manifest](ARTIFACT_MANIFEST.json), and [original request](WP5_REQUEST.md).
- [PNG figure](figures/wp5_controls.png) and [vector SVG](figures/wp5_controls.svg).

![Four decisive WP5 controls](figures/wp5_controls.png)

The figure contrasts perturbative algebra leakage, domain-restricted modular convergence, nonminimal entropy matching, and thermal-determinant convergence. Supplied geometric benchmarks are labelled explicitly.

## Boundaries and source-access gap

M1 is conditional, M2 and M7 are partial, and M3–M4 are not achieved in the selected model. M5–M6 succeed as calibrated supplied-background/common-measure benchmarks. The state-preserving-expectation obstruction is proved directly and holds in infinite dimension under its hypotheses.

The detailed Kähler–Wiesbrock four-dimensional theorem could not be checked against its full primary text. Its hypothesis audit remains open; no guessed replacement is used. Historical-source limitations and alternative primary proofs are recorded in the source ledger.

WP1–WP4 files were not edited. The provenance audit checks all 50 files listed in the existing WP4 manifest against their recorded hashes; it does not pretend this manifest covers every earlier file.
