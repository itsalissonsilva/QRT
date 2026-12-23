# WP6 validation record

28 November 2026, America/Sao_Paulo. Verification concerns the delivered calculations and explicitly stated analytical arguments; it is not evidence that the outstanding emergent-geometry milestones succeeded.

## Numerical regression check

Command: python -m pytest research-history/experiments/06-information-flow/tests -q

Result: **45 passed in 10.79 seconds**, exit status 0.

The suite checks independent finite identities, complex non-Hermitian cross-term inputs, full functional-norm normalization, algebra intersections/joins, consistency of old output observables, excitation amplitudes and conservation, the generic history-closure failure, complete positivity/trace preservation of averaged recovery, reference recovery without idempotence, fidelity inequalities, completed-instrument no-signalling, Fourier/real-space agreement, finite block-operator causal support, analytic convergence rates, boost identities, vacuum covariance projections, a nonzero unequal-speed limiting residual, entanglement transmission and reference-entangled decoding.

Test tolerances range from $10^{-14}$ to $10^{-10}$ for finite identities and quadrature effects, with explicit larger relative windows for asymptotic convergence rates. Passing finite tests does not prove an infinite-dimensional standardness claim.

## Numerical data check

All five experiment scripts completed successfully and wrote their own JSON results. Seeds and parameters are recorded in scripts, data and README. Tests combine fresh recomputation with checks of the saved diagnostic data.

The Dirac table reports sampled maxima on 161 momenta; the separate analytical estimate controls the full band. Recovery's normalized truncated average has omitted probability mass below $2.5\times10^{-11}$. No numerical test subtracts modular logarithms on unrelated GNS spaces, clips spectra to create standardness, or fits modular half-sidedness.

## Analytical review

WP6A includes proofs of the exact cross identity, preparation constraints, approximate-bimodule error, compactness gap, automatic normality and sufficient limiting-map conditions. The compactness proof explicitly fixes the inclusion and uses point-ultraweak topology. Resource divergence is conditional on a uniform residual-to-operator-norm ratio.

WP6B–E give the output-algebra identities, the full-factor preserving-expectation criterion, collision limit, no-signalling and preparation calculations, scalar energy-only reconstruction failure, Dirac band estimate, strong covariance-state comparison, finite-propagation argument and quantum-transmission witness. These are distinguished from inspected literature statements and physical conjectures.

The primary-source scope and access limitations are in [LITERATURE_VERIFICATION.md](LITERATURE_VERIFICATION.md). No blanket claim of complete verification of all cited proofs is made.

## Figure check

The four-panel PNG was generated from saved JSON and visually inspected. Labels and legends are legible; the conditional-bound curve, rejected closure selector, supplied-locality continuum and unequal-speed failure are distinguished. A vector SVG is provided from the same plotting script.

## Artifact and preservation check

The final audit checks seven reports, five JSON outputs, nine Python files, local links, basic mathematical delimiter balance and exact delivered hashes. It verifies the 35 files in the WP5 manifest and the 50 files in the WP4 manifest, plus the WP4-manifest digest already recorded by WP5. Its final output and delivery manifest provide the exact inventory.

WP1–WP5 scientific files were not edited. The audit does not claim that older manifests cover every earlier file. No previous heat-kernel, replica or scalar-gravity experiment was rerun.

## Physical acceptance check

M1 succeeds. M2 and M3 are conditional operational constructions. M4 has controlled nonmodular continuum calibration but no independently selected common-standard modular inclusion or background-independent locality. M5 implements record/quantum-transmission/causal coexistence but not the full geometric integration. M6 remains physically incomplete, for the precise prerequisites listed in WP6F.
