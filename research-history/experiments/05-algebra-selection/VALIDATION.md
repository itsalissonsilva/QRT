# WP5 validation record

Date: 27 November 2026 (America/Sao_Paulo). Scope: the seven WP5 reports and research-history/experiments/05-algebra-selection artifacts. This is a reproducibility record, not a claim that numerical checks prove continuum emergence.

## Regression checks

Command: python -m pytest research-history/experiments/05-algebra-selection/tests -q

Observed final result: **45 passed in 2.04 seconds**; exit code 0. An earlier 44-test run also passed; the additional check compares regulated thermal determinants and transfer eigenvalues at fixed replica spacing.

| Check family | Evidence |
|---|---|
| Selected algebras | Dimensions and centres, product/adjoint closure, global-conjugation covariance; nonfaithful and slow-mode counterexamples |
| Stability and dynamics | Metastable window, perturbative subspace/closure change, nontrivial logical motion with a protected algebra |
| Information and recovery | Choi-level quantum recovery and phase-error failure; explicit readout/Holevo separation; discord false positive; conditional parity counterexample; exact/perturbed Petz recovery |
| Operational influence | Near/far short-time orders and a complete-interaction negative control |
| Modular consistency | Proper-subalgebra cyclic-rank failure; two-sided invariance or two-sided leakage; narrow packet convergence with growing global residual |
| Action and entropy | Independent massive quadrature, regulator normalization, sphere spectral heat coefficient, cone derivative and nonminimal contact term |
| Gaussian replicas | State spectrum versus cyclic-kernel determinant for two regions and four replica orders; entropy derivative; fixed-spacing thermal transfer identity |
| Common model | Faithful stationary state, nondisturbing centre, entropy multiplicities, transfer replicas, positive Kubo response and noncommuting BKM limit |
| Graded invariant | Tensor convolution, direct sums, mixedness evaluation and coefficientwise monotonicity counterexample |

The suite recomputes relevant small mathematical controls; it does not merely test that a saved JSON field equals a copied constant. Parameterized tests account for the reported count.

## Numerical and figure checks

All seven experiment scripts executed successfully and produced finite, parseable JSON outputs. No external experimental dataset is used. Random generators are seeded in the relevant scripts. Natural logarithms and the Euclidean action sign convention are stated in the reports.

The plot script reads saved results, without rerunning experiments, and exports PNG and SVG. The PNG was visually inspected: labels, legends, residual scales and supplied-geometry qualifications are readable; all four panels match their reported controls.

Faithful logarithms reject nonpositive eigenvalues. Handling exact support zero modes in entropy/square-root calculations does not claim modular standardness. Finite-difference and floating-point residuals are reported as numerical checks, not exact proof.

## Preservation and artifact checks

All **50 files in the existing WP4 manifest** were compared against their SHA-256 values with **zero mismatches**. No WP1–WP4 source or report was edited. This is an exact preservation check for those 50 files, not a fabricated baseline for unmanifested history.

The accompanying audit script checks seven report files, seven JSON outputs, Python syntax, math-delimiter balance, relative local links, prior WP4 hashes and the delivered WP5 snapshot. The final WP5 manifest records file sizes and SHA-256 values and excludes itself and generated caches. See [README](README.md) for commands. Hash equality identifies a snapshot; it is separate from tolerance-based scientific reproducibility.

## Literature check

[LITERATURE_VERIFICATION.md](LITERATURE_VERIFICATION.md) records the actual primary statements inspected and the inherited WP4 checks. Checked theorem statements, independently written proofs, numerical observations and interpretations have different labels.

The material unresolved access gap is the detailed Kähler–Wiesbrock four-dimensional theorem. The original Takesaki PDF was unavailable, but an alternative original proof by Accardi–Cecchini was inspected and the expectation/cyclicity obstruction is proved directly. Early historical sources not fully obtained are not falsely marked as fully read.

## Scientific limits

The selected finite model does not produce a common-standard proper modular inclusion, a local relativistic net, a physical spacetime fluctuation operator or an Einstein equation. Its positive response Hessian is a thermodynamic Legendre Hessian, not automatically a spacetime propagator. Supplied-background Gaussian gravity calculations cannot fill those gaps by juxtaposition.

The scalar action–entropy comparison uses a common regulator and includes the nonminimal contact term. A finite renormalized Newton coupling still requires a renormalization condition. No numerical Maxwell/fermion calculation, interacting continuum proof, general curved-surface validation or complete interference-sensitive graded functor is claimed.
