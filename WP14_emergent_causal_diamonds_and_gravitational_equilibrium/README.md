# WP14 — Emergent causal intervals and modular localization

Start with [the final synthesis](WP14_final_synthesis.md), then [the common-model and gate audit](WP14H_common_model_and_scaling_experiments.md). The package supplies reports A–I, proofs, explicit microscopic constructions, code, raw data, source/dependency/control ledgers and a focused research manuscript.

The strongest result is a controlled \(1+1\) operational/modular localization bridge, with the charged-field twist and global-charge fixed-point qualification stated explicitly. The geometric rigidity results are a separate \(n\ge2\) branch. Gravitational entanglement equilibrium is not derived.

## Reports

| Report | Subject |
|---|---|
| [A](WP14A_operational_causal_intervals.md) | Operational order, checkerboard intervals, actual event algebras |
| [B](WP14B_spectral_geometry_of_operational_regions.md) | Same-process resource services and genuine spectral line geometry |
| [C](WP14C_operational_modular_localization.md) | Microscopic covariance/modular scaling and localization equality |
| [D](WP14D_spectral_modular_geometric_rigidity.md) | Flat rigidity, quantitative estimate and curved counterexample |
| [E](WP14E_emergent_causal_diamond_generators.md) | Actual interval flow and calibrated diamond vector |
| [F](WP14F_modularly_weighted_spectral_curvature.md) | Signed nested curvature measure and its limitations |
| [G](WP14G_microscopic_gravitational_equilibrium.md) | Operator-valued compatibility kernels and equilibrium obstruction |
| [H](WP14H_common_model_and_scaling_experiments.md) | Common-model audit, numerical results and ten gates |
| [I](WP14I_gravitational_implications_and_consistency.md) | Conditional gravitational implication and normalization |

## Reproduction

Python 3.14.3 with NumPy, SciPy, SymPy, mpmath and Matplotlib was available in the workspace. Version ranges are recorded in requirements.txt; the run manifest records the actual versions. No network, credentials, external application or prior package implementation is needed to run the calculations.

~~~powershell
Set-Location 'C:\Users\Lenovo\Downloads\qc-oai'
python -X utf8 WP14_emergent_causal_diamonds_and_gravitational_equilibrium/code/run_all.py
~~~

The runner executes six calculation/figure scripts sequentially, saves stdout/stderr logs, then audits the package. It writes only inside this WP14 directory. The modular script uses 90-digit arithmetic; allow several minutes depending on hardware. The finite calculations do not replace the analytic continuum proofs. Raw modular eigenvalues, per-vector flow errors, source crossings, compatibility Jacobians/path diagnostics and signed-edge data are preserved in JSON.

To inspect artifacts without rerunning calculations:

~~~powershell
python -X utf8 WP14_emergent_causal_diamonds_and_gravitational_equilibrium/code/audit_package.py
~~~

Results: [validation](data/package_validation.json), [run manifest](data/run_manifest.json), [file hashes](data/file_manifest.json), [earlier package preservation](data/prior_package_preservation.json), and [diagnostic figure](figures/WP14_diagnostics.png). The PDF figure is also supplied for export.

## Research audit

- [22 required negative controls](ledgers/negative_controls.md)
- [Theorem dependencies](ledgers/theorem_dependencies.md)
- [Literature verification index](ledgers/literature_verification.md)
- [Research log](logs/research_log.md)
- [Focused manuscript](manuscript_operational_intervals_and_modular_limits.md)

Earlier work packages and the foundations manuscript remain unchanged. This package does not submit or contact a journal.
