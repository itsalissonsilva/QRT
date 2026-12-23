# WP13 — Spectral–modular gravitational equilibrium

28 November 2026. Start with [the final synthesis](WP13_final_synthesis.md). **Finite enriched operational modular reconstruction is established under explicit access assumptions. Microscopic gravitational entanglement equilibrium is not derived.** The failed three-dimensional geometric and equilibrium tests are part of the deliverable.

## Reports

| File | Contents |
|---|---|
| [A — Foundations](WP13A_minimal_spectral_modular_foundations.md) | Common operational object and missing implications |
| [B — Spectral realization](WP13B_physical_spectral_realization.md) | Calibrated line fibers, genuine extension, overlap scales, price-selection controls |
| [C — Modular reconstruction](WP13C_operational_modular_reconstruction.md) | Fixed-target coherent filters, copy protocol, physical flows, gauge and precision limits |
| [D — Relativistic modular geometry](WP13D_emergent_relativistic_modular_geometry.md) | Exact inclusion theorem and supplied continuum benchmark; missing lattice bridge |
| [E — Weighted curvature](WP13E_modularly_weighted_spectral_curvature.md) | Independent lapse extraction and bulk/boundary certification |
| [F — Equilibrium](WP13F_microscopic_entanglement_equilibrium.md) | Physical tangent theorem, QEC, Gibbs maximum and failure certificates |
| [G — Einstein implication](WP13G_spectral_modular_einstein_equilibrium.md) | Conditional coefficients, shrinking balls, all normals and nonlinear limits |
| [H — Common model and tests](WP13H_common_physical_model_and_tests.md) | Same-state Gaussian experiments and separation of supplementary calibrations |
| [I — Consistency](WP13I_induced_gravity_and_consistency.md) | Corrected WP11 normalization; absent independent equilibrium coefficient |

The [focused manuscript](manuscript_operational_modular_reconstruction.md) concerns accessible modular reconstruction and lapse certification. It makes no submission or priority claim. [Theorem dependencies](WP13_theorem_dependency_ledger.md), [negative controls](WP13_negative_controls.md), [source verification](WP13_literature_verification_ledger.md), [research log](WP13_research_log.md) and the preserved [request](WP13_REQUEST.md) document the scientific scope.

## Reproduction

From `C:\Users\Lenovo\Downloads\qc-oai`, with the packages in `requirements.txt` available:

```powershell
python -X utf8 WP13_spectral_modular_gravitational_equilibrium/code/run_all.py
```

This runs seven calculation/plot programs in dependency order, captures logs, writes a run manifest and performs the cross-package audit. It requires no network access and does not execute or rewrite preceding work packages. For an audit of already generated files only:

```powershell
python -X utf8 WP13_spectral_modular_gravitational_equilibrium/code/audit_package.py
```

The code assumes the workspace retains WP12's original file manifest for preservation verification. Numerical dependencies are NumPy, SciPy, SymPy, mpmath and Matplotlib. Exact tested versions and pass/failure records are in [package_validation.json](data/package_validation.json); per-program execution results are in [run_manifest.json](data/run_manifest.json).

## Data and figures

| Dataset | Meaning |
|---|---|
| [Spectral/modular records](data/spectral_modular_results.json) | Service calibration, fixed-pair probe records, copy/noise tests, scalar counterexamples and Choi checks |
| [Operational energy calibration](data/operational_energy_calibration.json) | Independent ideal process tomography and dispersion estimates; no modular/state input |
| [Modular continuum](data/modular_continuum.json) | Packet covariance, unitary products, translations and localization witnesses |
| [Finite obstruction](data/modular_finite_obstruction.json) | Missing common cyclicity and finite inclusion controls |
| [Weight reconstruction](data/weight_reconstruction.json) | 1,200 synthetic train/held-out response rows, fit/rank/conditioning data, failed windows and equilibrium residuals |
| [Curvature compatibility](data/curvature_compatibility.json) | Exact symbolic identities and supplied-geometric tests of exported fitted lapses |
| [Gaussian domains](data/equilibrium_gaussian_domains.json) | Positive tangent intervals, entropy derivatives and small-block exceptions |
| [Code ensemble](data/equilibrium_code_ensemble.json) | Exact QEC identities, central entropy, constrained Gibbs Hessian and circular-ensemble control |
| [Overlaps](data/equilibrium_overlap_control.json) | Compatible regional restrictions and total-versus-regional equilibrium control |

All measurements are synthetic, generated from the declared quantum models. Large shot counts are sampled as aggregate experimental records; they do not represent laboratory trials. Copy-only informational completeness is not a claim of practical efficiency. The 80-digit large-chain derivative calculations can certify mathematical paths much smaller than double-precision perturbations; the data label those cases as derivative-only.

![Separate finite and continuum diagnostics](figures/spectral_modular_diagnostics.png)

The figure is also available as [a vector PDF](figures/spectral_modular_diagnostics.pdf). Its panels represent explicitly separated calibrations. Improving errors in the supplied continuum reference do not establish a lattice-to-continuum theorem.

## Preserved boundaries

The directory contains only new WP13 work. WP12's stored hashes are checked by the audit. The line source model, lattice vacuum, continuum current net, QEC encoding and scalar induced-action benchmark have distinct physical inputs; their successful parts are not asserted to be one completed gravitational model. No entropy coefficient is fitted separately to failed perturbations. No journal was contacted.
