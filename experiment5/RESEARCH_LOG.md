# WP5 research log

Date: 2026-11-27, America/Sao_Paulo. Original WP1–WP4 artifacts are preserved.

## Checkpoint 1 — scope and inherited audit

The complete new brief is saved as `WP5_REQUEST.md`. WP4's five reports, code inventory, test suite and prior source ledger provide the starting point; earlier proposal/WP1–WP3 findings are retained with WP4's corrections taking precedence. No old simulation is being rerun merely to reproduce existing data.

Work order: (1) fixed/reversible/recoverable algebras and explicit counterexamples; (2) operational records and recovery; (3) modular compatibility and conditional-expectation obstruction; (4) a common Gaussian quantum measure and induced-curvature/replica benchmark; (5) secondary graded invariants; (6) seven final reports, tests and integrated synthesis.

Initial mathematical leads, not yet final claims: faithful stationary states turn fixed points of unital CP maps into ordinary algebras; a state-preserving conditional expectation onto a proper subalgebra obstructs common cyclicity in the ambient standard representation. This may be a stronger limitation on exact equilibrium selection than the finite-dimensional dilation obstruction alone. Both will receive proofs and scope qualifications.

Primary-source audit already caught an important correction: the Le–Olaya-Castro spectrum-broadcast equivalence requires conditional multipartite independence; pairwise conditional mutual information is insufficient for more than two environmental fragments (their 2021 correction).

Experiments will be small discriminating controls, not a search optimized to produce spacetime. Globally scrambled encodings are reconstruction/covariance controls. No model will be described as level-4 emergence without an independent operational selection argument.

## Checkpoint 2 — seven experiments executed

Implemented and ran `algebra_selection.py`, `records_recovery.py`, `modular_selection.py`, `induced_gravity.py`, `gaussian_replica.py`, `integrated_model.py`, and `graded_invariants.py`; JSON outputs are in `results/`.

Analytic results: faithful-stationary fixed-point algebra proof; explicit nonfaithful fixed-space/product counterexample; slow-mode multiplication counterexample; conditional-expectation/common-cyclicity obstruction; exact Gaussian reduced-kernel cyclic gluing; regulated scalar action–cone correspondence including nonminimal contact term; state-sensitive modular-moment generating function with graded convolution but failed coefficientwise monotonicity.

Observed controls: collective three-spin algebra dimension 5, centre dimension 2; generic random-channel fixed dimension 1; exact recovery of a protected logical qubit against prescribed bit-flip noise and failure against an uncorrected phase error. Proper selected subalgebras are not cyclic in their ambient faithful GNS spaces. Prescribed affine packets converge on narrow packets but global operator residuals grow; broader packets expose a boundary error floor.

Integrated collective-noise model: preserved algebra C direct-sum M2, pointwise fixed dimension 3 after internal dynamics, faithful stationary Gibbs state, nontrivial logical evolution, nondisturbing central records, common transfer/replica partition functions, positive Kubo fluctuation Hessian and noncommuting BKM response. No spacetime geometry or curvature action follows.

The Gaussian oscillator benchmark supplies an independently computed state and glued replica determinant; the continuum scalar benchmark supplies induced action and conical entropy using one regulator. These are explicitly distinct from dynamically selected geometry.

Source access: the Kähler–Wiesbrock primary text remains inaccessible after renewed publisher/title searches. Takesaki's original publisher PDF returns 403; an alternative original research article by Accardi–Cecchini includes a proof of the relevant theorem. The direct obstruction proof here does not depend on inaccessible text.

## Completion work remaining at checkpoint 2

- Read primary theorem statements and hypotheses, including another attempt at Kähler–Wiesbrock access.
- Write WP5A–G, regression tests, source ledger and final provenance.

## Checkpoint 3 — reports and regression complete

Wrote all seven requested reports, the ten-point executive summary, explicit common-model construction, M1–M7 assessment, revised axioms with dependencies, answers Q1–Q7, and a focused WP6 recommendation. Primary statements and access qualifications are recorded in LITERATURE_VERIFICATION.md; the Kähler–Wiesbrock full-text audit remains open.

The final regression run completed with **45 passed in 2.04 seconds**. It includes independent Gaussian state/gluing comparisons and a fixed-time-spacing thermal determinant/transfer identity. Exported the four-panel scientific figure as PNG and SVG and visually inspected it. Added the exact symbolic calculation record, dependency versions, reproduction guide and final resume checkpoint.

Failed routes remain explicit: nonfaithful fixed spaces need not multiply; slow eigenspaces need not be algebras; mutual-information saturation can miss discord; pairwise independence can miss collective correlations; exact equilibrium expectations block proper common-standard inclusions; global affine finite-matrix residuals do not vanish; ordinary nonminimal matter entropy misses the action coupling; a protected state does not fix a unique heat operator. None was discarded to make the integrated model look geometric.

No WP1–WP4 source or report was edited. Final integrity results and the exact delivered file hashes are recorded in VALIDATION.md and ARTIFACT_MANIFEST.json. The old manifest covers 50 files; that scope is distinguished from a complete historical baseline.
