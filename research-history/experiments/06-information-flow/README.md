# WP6 — Reproducible research package

28 November 2026. Start with [WP6G: ten-point executive summary, Q1–Q7 and milestone verdicts](../reports/WP6G_foundational_synthesis.md).

WP6 proves quantitative and fixed-inclusion obstructions to equilibrium-projection selection, constructs conditional operational output algebras, separates recovery from projection, and establishes a controlled Dirac continuum for a supplied local walk. It does not derive a background-independent local net. Gravitational transfer remains physically incomplete.

## Reports

| Package | Report |
|---|---|
| A | [Quantitative equilibrium obstruction](../reports/WP6A_quantitative_equilibrium_obstruction.md) |
| B | [Quantum information flow and dynamical locality](../reports/WP6B_quantum_information_flow_dynamical_locality.md) |
| C | [Vacuum correlations, recovery and locality](../reports/WP6C_vacuum_correlations_recoverability_locality.md) |
| D | [Modular and alternative spacetime reconstruction](../reports/WP6D_modular_and_alternative_spacetime_reconstruction.md) |
| E | [Classical/quantum selection and relational time](../reports/WP6E_classical_quantum_selection_relational_time.md) |
| F | [Conditional gravitational transfer](../reports/WP6F_gravitational_transfer.md) |
| G | [Foundational synthesis and WP7 decision](../reports/WP6G_foundational_synthesis.md) |

## Reproduce calculations

Run from the workspace root. Recorded environment: Windows, CPython 3.14.3, NumPy 2.4.2, SciPy 1.17.1, pytest 9.1.1, Matplotlib 3.10.8. Exact package versions are in [requirements.txt](requirements.txt). No experiment downloads external data. Common finite matrix helpers are imported read-only from the preserved WP5 package.

~~~powershell
python -m pip install -r research-history/experiments/06-information-flow/requirements.txt
python research-history/experiments/06-information-flow/quantitative_obstruction.py
python research-history/experiments/06-information-flow/information_flow.py
python research-history/experiments/06-information-flow/preparation_recovery.py
python research-history/experiments/06-information-flow/dirac_continuum.py
python research-history/experiments/06-information-flow/hybrid_process.py
python research-history/experiments/06-information-flow/plot_results.py
~~~

Scripts overwrite only their own WP6 outputs. Random controls use fixed seeds 606 and 620. BLAS, quadrature and null-space rounding can change the last digits; tests use tolerances. Figure exports can change metadata. The delivery manifest records the exact saved files, not a platform-independent numerical equivalence class.

## Verification

~~~powershell
python -m pytest research-history/experiments/06-information-flow/tests -q
python research-history/experiments/06-information-flow/audit_artifacts.py
~~~

Recorded regression result: **45 passed**. The audit verifies report count, local links, basic math-delimiter balance, JSON parsing, Python syntax and exact artifact hashes. It also verifies all 35 manifested WP5 files and all 50 manifested WP4 files. It does not pretend these older manifests cover every file in WP1–WP4.

After intentionally changing or regenerating the package, review the differences and rerun numerical tests before creating a new delivery snapshot with:

~~~powershell
python research-history/experiments/06-information-flow/audit_artifacts.py --write-manifest
~~~

This command never updates earlier-package manifests.

## Experiments and limitations

| Script / JSON basename | Main evidence | What it does not establish |
|---|---|---|
| quantitative_obstruction | Full norm normalization; finite cyclicity failure; bimodule/range witnesses; conditional resource bounds | A finite proper common-standard inclusion or a family saturating the cost bound |
| information_flow | Exact output windows, correlations, coherent amplitudes, collision scaling; shift/onsite/generic closure controls | Selection of ports, spatial geometry or modular half-sidedness |
| preparation_recovery | Schmidt preparation and completed instruments; averaged rotated-Petz recovery | A local net selected by recovery; physical energy from modular energy alone |
| dirac_continuum | Band error bound, vacuum covariances, held-out boosts, causal support, port reconstruction, unequal-speed failure | Background independence, ultraviolet entropy convergence or universal speed across arbitrary species |
| hybrid_process | Controlled classical records with quantum transmission and decoding | A single model with independently selected Lorentzian geometry |

Finite matrix functions use natural logarithms and column-major operator vectorization. Faithful logarithms reject nonpositive states. Support square roots/fidelity allow roundoff-scale zeros; they are not used to manufacture common modular standardness. Recovery quadrature uses absolute and relative tolerances $10^{-11}$ on $[-8,8]$, normalized by its exact retained mass; omitted mass is below $2.5\times10^{-11}$.

The Dirac calculations use $m=0.7$, observation time $t=2$, and 161 momenta on $[-2,2]$ for sampled error maxima. The analytical bound holds on the entire band. Spacings are $0.2,0.1,0.05,0.025$. Separate boost tests use four held-out momenta and two rapidities; finite causality is also checked at the block-operator level in the regression suite. The continuum proofs and ultraviolet qualifications are in WP6D.

## Supporting records

- [Analytical calculation index](SYMBOLIC_IDENTITIES.md).
- [Literature verification and access gaps](LITERATURE_VERIFICATION.md).
- [Research log](RESEARCH_LOG.md) and [resume checkpoint](INTERIM_RESULTS.md).
- [Validation record](VALIDATION.md), [delivery manifest](ARTIFACT_MANIFEST.json), [original brief](WP6_REQUEST.md).
- [PNG figure](figures/wp6_controls.png) and [vector SVG](figures/wp6_controls.svg).

![WP6 quantitative constraints and controls](figures/wp6_controls.png)

The preparation curve is a conditional theorem bound. The history-closure test rejects a proposed selector. The Dirac curve reconstructs a continuum on supplied spatial structure. The unequal-velocity control has a nonzero limiting error for the proposed common metric.

## Open physical and source questions

No independently selected common-standard modular inclusion was obtained. The scalar QFT energy-window reconstruction attempt fails standardness analytically. Effective detector interfaces, universal propagation across interacting species and an independent geometric response dictionary remain the next research targets. WP6F records why the WP5 action/entropy benchmark cannot yet be transferred.

Original Bhat and Buchholz–Wichmann PDFs returned access errors; narrower claims use inspected sources and explicit calculations. The original Takesaki and detailed Kähler–Wiesbrock gaps are inherited and disclosed. These gaps do not invalidate the direct WP6 proofs. No historical-priority claim is made.
