# WP15 — Quantum Relational Theory foundations and variational principles

**Result:** general conditional foundations, a modular scaling theorem, a genuine finite quantum-shape statistical mechanism, and exact local-transfer/replica diagnostics. Gravitational entanglement equilibrium remains unproved.

Start with the [final synthesis and thirty answers](WP15_final_synthesis.md) or the [comprehensive manuscript](Quantum_Relational_Theory_Foundations_and_Gravitational_Equilibrium.md). The manuscript integrates the complete reviewed chapters and proofs; its title deliberately retains “Conditional Gravitational Equilibrium.”

## What is new

- Strong modular-phase convergence without a uniform cutoff gap, with no limiting endpoint atoms and separate physical CAR/CCR/standard-form requirements.
- A quantum shape–matter system with actual geometry-changing dynamics, independent shell counts and a complete tangent-space entropy-compensation certificate.
- A physical regional extension showing exactly which charge/correlation conditions transfer equilibrium locally.
- An exact mixed-replica-derivative criterion and a stable two-level trace counterexample to automatic action-to-entropy stationarity.

The shape entropy is not a derived spectral-area entropy. The earlier QCA modular model and the new shape model are separate realizations. No Newton coefficient is fitted or transferred between them.

## Reports

| Report | Topic |
|---|---|
| [A](WP15A_model_independent_qrt_foundations.md) | Operational object, kinds of relations, representations, minimal/strong QRT |
| [B](WP15B_universal_spectral_modular_geometry.md) | Genuine spectral extensions and general modular scaling/localization |
| [C](WP15C_fundamental_quantum_equilibrium.md) | Passivity, information projection, conditional-state force ambiguities |
| [D](WP15D_relational_geometry_statistical_mechanics.md) | Actual quantum shape–matter statistical model |
| [E](WP15E_relational_partition_functions_and_effective_actions.md) | Common measure, replicas and action/entropy stationarity |
| [F](WP15F_physical_constraints_and_modular_charges.md) | Physical constraints, local transfer and modular charges |
| [G](WP15G_spectral_modular_gravitational_equilibrium.md) | Conditional weighted spectral–modular Einstein theorem |
| [H](WP15H_substrate_independent_realizations.md) | Candidate realizations, including GFT |
| [I](WP15I_unified_quantum_relational_theory.md) | Integrated theorem, gates, separate foundational/realization levels |

Additional records: [axioms](ledgers/foundational_axioms.md), [dependencies](ledgers/theorem_dependencies.md), [postulates/conjectures](ledgers/physical_postulates_and_conjectures.md), [testbed dictionary](testbed_realization_dictionary.md), [variational comparison](ledgers/variational_principle_comparison.md), [history](ledgers/historical_development.md), [22 controls](ledgers/negative_results.md), [primary sources](ledgers/literature_verification.md), [baseline](ledgers/foundational_baseline.md), and [research log](logs/research_log.md).

## Scientific figure

![Finite variational diagnostics](figures/WP15_variational_diagnostics.png)

Panels A–C concern the independently counted quantum-shape ensemble and its actual dynamics. Panel D concerns the separate mechanical trace counterexample. Compensation is a first-order equilibrium statement; it does not imply constant marginal entropy along a remote nonequilibrium trajectory. The [PDF](figures/WP15_variational_diagnostics.pdf) is suitable for export, and the plotted arrays are in [CSV](data/relational_figure_arrays.csv).

## Reproduce

From the workspace root, using Python with the packages in [requirements.txt](requirements.txt):

~~~powershell
python -X utf8 WP15_quantum_relational_theory_foundations_and_variational_principles/code/run_all.py
~~~

The runner executes five programs sequentially:

1. universal_modular_equilibrium.py — small exact modular/information controls;
2. dynamical_relational_equilibrium.py — physical shell, whole-tangent certificate, actual dynamics and local transfer;
3. replica_variational_bridge.py — normalized replicas, saddle response and common shape-ring check;
4. foundations_and_gravity_controls.py — resource-information loss and weighted-kernel controls;
5. make_figures.py — figures and source arrays.

All calculations run offline. They write only inside WP15 and do not import or rerun predecessor experiments. Do not use Python optimization, which disables assertion verification.

To audit existing outputs without repeating the calculations:

~~~powershell
python -X utf8 WP15_quantum_relational_theory_foundations_and_variational_principles/code/audit_package.py
~~~

The manuscript is a deterministic text compilation from the reviewed chapter files. After editing a chapter, rebuild it with:

~~~powershell
python -X utf8 WP15_quantum_relational_theory_foundations_and_variational_principles/code/build_manuscript.py
~~~

Then rerun the package audit to refresh its nonrecursive file manifest. This authoring step is separate from the five scientific/plotting programs.

## Validation and interpretation

The [validation JSON](data/package_validation.json), [run manifest](data/run_manifest.json) and per-program logs record the actual final status. Case registries, Python assertion executions and artifact checks are reported separately; repeated assertions in a loop are not advertised as independent scientific tests.

The calculation suite includes 15 named modular/equilibrium checks, 169 replica checks, 10 foundations/gravity controls, 13 figure checks, and the shape program's executable assertions. The integrated audit validates source syntax, finite JSON outputs, required documents, all local Markdown file links, the thirty-question and 22-control coverage, output freshness, the exact request-copy hash and 185 preserved WP12–WP14 files.

Numerical agreement verifies the finite examples and implementation, not the open gravitational conjecture. The highest unqualified foundational gravitational level is F3, with partial F4 statistical progress. The new finite realization meets R3 at quantum intrinsic-shape level. F5 and R4 remain unachieved.

The original [request](WP15_REQUEST.md) is retained unchanged. No journal submission or external contact was made.
