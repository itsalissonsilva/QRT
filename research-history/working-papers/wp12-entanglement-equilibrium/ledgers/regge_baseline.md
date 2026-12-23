# Root Regge/equilibrium baseline review

28 November 2026. Paths below are relative to the workspace root. Reads were of current files; earlier reports were not edited. This record supplements the three full workstream inventories.

## Reports

- `research-history/experiments/reports/WP1_Experiment1_report.md`: quantum-resource interpretation, spectral blindness, network-price versus mean-width distinction, operational arrivals, and finite-copy/control limitations. The first and second halves were read separately; a truncated passage was revisited.
- `research-history/experiments/reports/WP3B_spectral_actions_discrete_gravity.md`: exact V1 identity, boundary normalization, degree-one obstruction, curvature estimator failures and supplied-action limits.
- `research-history/experiments/reports/WP4_interim_results.md`: historical incomplete note; current WP4A–E supersede it.
- `research-history/experiments/reports/WP4C_spectral_invariants_geometric_gravity.md`: complete two-part read, including 4D V2, hinge-link correction, Wills hierarchy and operator-spectrum distinction.
- `research-history/working-papers/wp09-relational-curvature/WP9D_spectral_regge_curvature.md` and `WP9E_higher_intrinsic_volumes_and_gravity.md`: exact cut-section hypotheses, genuine-point versus cut-average distinction, global/local realization limits.
- `research-history/working-papers/wp10-gravitational-dynamics/WP10_0_WP9_audit_and_corrections.md`, `WP10A_operational_metric_tomography.md`, `WP10B_local_spectral_regge_geometry.md`, `WP10_theorem_dependency_ledger.md`, `WP10_research_log.md`: complete current reads. Inverse-eikonal identifiability is conditional on matter propagation; optical geometry and physical volume must not be conflated. Interior-curvature errors did not converge merely because lengths improved.
- `research-history/working-papers/wp11-constrained-gravity/WP11_SIGN_AUDIT.md`: root inspected the current corrected calculation and coordinated its complete reading with the spin/modular/spectral branches. The corrected interpretation is binding; archived sign claims are superseded.
- `research-history/working-papers/wp11-constrained-gravity/WP11_0_WP10_corrections.md`: complete root and modular-branch reads. Retain the operational-length downgrade, alpha=1 Gaussian influence scope, optical inverse metric, and supplied-background modular distinction.

## Implementations

- `research-history/experiments/03-causal-rewriting/B/geometry_actions.py`: complete text inspection, including top-level side effects; not imported or rerun.
- `research-history/experiments/04-locality/C/curvature_valuation.py`: complete 4D identity/Schlaefli and boundary/nonmanifold implementation.
- `research-history/working-papers/wp09-relational-curvature/code/regge_sections.py`: complete cut-section/LP/Regge implementation, also independently read by the spectral branch.
- `research-history/working-papers/wp10-gravitational-dynamics/code/regge3d.py`: complete original 3D arrival/length/curvature calculation; note its “exact_len” routine integrates a coordinate segment rather than solving arbitrary geodesics. WP12 space-form lengths use exact geodesic formulas instead.
- Selected `research-history/experiments/01-spectral-geometry/sgeom` modules were inspected as context and are fully inventoried in the supplemental spectral-branch source sweep.

The numerical WP12 ball work is a new implementation with explicit independent smooth references. Old scripts with import-time writers were read as text. The sole inherited executable import in the complete package is the corrected WP11 audit through the modular branch, whose writing entry point is not called.
