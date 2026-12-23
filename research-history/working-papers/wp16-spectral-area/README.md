# WP16 — Quantum geometric entropy and spectral area

WP16 constructs a variable physical communication service with genuine compatible spectral triangle geometry, proves independent boundary-counting and entropy-gradient criteria, and tests whether statistical compensation supplies the geometric area response. The shared controller model has nonzero compensating entropy variations and variable spectral area, but its full entropy–area identification fails. A separate disjoint ordered-patch ensemble has a controlled statistical entropy–area limit. Neither result derives local gravitational equilibrium.

Start with the [final synthesis](WP16_final_synthesis.md), [focused manuscript](focused_manuscript.md), [mathematical proof index](mathematical_proofs.md) and [common-model compatibility audit](ledgers/common_model_compatibility.md). The [original request copy](WP16_REQUEST.md) is byte-identical to the user attachment; [provenance](data/request_provenance.json) records its SHA-256. The [WP-M interface](WP_M_interface_report.md) states the additional localization requirements without doing that separate work package.

## Reproduce

Use Python 3.11 or later with the packages in [requirements.txt](requirements.txt). The saved run used Python 3.14.3; the pinned NumPy/SciPy releases require at least 3.11. From the repository root:

```powershell
python -m pip install -r research-history/working-papers/wp16-spectral-area/requirements.txt
python research-history/working-papers/wp16-spectral-area/code/run_all.py
```

The runner executes the four scientific programs sequentially, then generates figures and audits the package. It writes only inside WP16. It preserves the original scientific scripts and does not execute prior work packages. Use the ordinary interpreter without `-O`, so Python assertions remain enabled. No network access is required for the scientific run.

For a check without rerunning calculations:

```powershell
python research-history/working-papers/wp16-spectral-area/code/audit_package.py
```

`--allow-incomplete` is available during authoring: missing required documents are reported as pending, while scientific failures, invalid JSON, broken existing links and preservation failures remain errors. A complete final package must pass without that option. The audit checks exactly thirty synthesis question headings and twenty-eight negative-control labels, parses/compiles all current Python sources, verifies named validation cases, resolves local Markdown links and compares prior-package hashes. Escaped LaTeX delimiters are not interpreted as links.

## Reports and evidence

| Report | Scope |
|---|---|
| [A: physical geometric entropy](WP16A_physical_geometric_entropy.md) | Entropy definitions, physical boundary data and spectral-fiber obstructions |
| [B: genuine spectral area](WP16B_genuine_spectral_area.md) | Actual controlled erasure service, genuine completion, triangle area, averaging and stability |
| [C: resources and state counting](WP16C_asymptotic_resource_state_counting.md) | Independent counts, probability-sensitive conversion, AEP and capacity bounds |
| [D: boundary statistical area laws](WP16D_boundary_statistical_area_laws.md) | Ordered-word count, smoothed physical shell entropy and statistics/gauge qualifications |
| [E: general statistical equilibrium](WP16E_general_relational_statistical_equilibrium.md) | Sector theorems and shared thermal-controller compensation |
| [F: spectral area and modular charges](WP16F_spectral_area_modular_charges.md) | Exact/approximate quotient-gradient criterion and failure certificate |
| [G: local and asymptotic equilibrium](WP16G_local_and_asymptotic_equilibrium.md) | Physical conservation, regional transfer and derivative control |
| [H: common measure and normalization](WP16H_common_measure_and_gravitational_normalization.md) | Replica measure, normalization and gravitational coefficient limitations |
| [I: substrate-independent realizations](WP16I_substrate_independent_realizations.md) | Realization dictionary and missing common-model bridges |
| [J: gravitational integration](WP16J_spectral_modular_gravitational_integration.md) | Conditional integration with the weighted spectral–modular theorem |

The scientific outputs are saved as JSON under `data/`. Validation is recorded in `entropy_controls.json`, `spectral_validation.json`, `counting_validation.json` and `equilibrium_validation.json`. The audit reports each file's executed named cases and distinct case names separately. Repeated parameter cases and helper assertions are not advertised as independent theorems. The full spectral extension and asymptotic theorems are proved or imported with precise hypotheses; finite calculations do not replace their proofs.

![Actual experiment results](figures/wp16_results.png)

The [PDF figure](figures/wp16_results.pdf) is suitable for export. Panel A and panel C concern the same hub service. Panel B concerns the separate disjoint-patch ensemble; its statistical success is not combined with the hub's dynamics into a stronger realization. [Figure provenance](data/figure_manifest.json) records input hashes; no data are generated inside the plotting script.

## Audit and preservation

[Run manifest](data/run_manifest.json) records program order, versions, exit codes, durations, source/output hashes and logs. [Package audit](data/package_audit.json) records the current complete/pending status; [file manifest](data/package_file_manifest.json) lists delivery artifacts while excluding self-recursive manifests and generated execution logs. Detailed logs are in `logs/`.

[Prior-package snapshot](data/prior_package_manifest.json) covers every file in WP12–WP15. Its timestamp is explicitly **during WP16, before packaging**, not a claimed pre-WP16 capture. No old package was modified during WP16. Every audit compares that snapshot with the current files, including additions/deletions. On another machine, preserve the same sibling package directories to reproduce this cross-package integrity check. The copied request always checks against the recorded original digest; direct comparison with the original attachment is additionally made when that external path is available.

The [research log](research_log.md), [source verification](ledgers/primary_source_verification.md), [theorem dependencies](ledgers/theorem_dependencies.md), [negative controls](ledgers/negative_controls.md) and specialist ledgers document proof scope, source-read depth and the limits of each model. No manuscript has been submitted and no researcher contacted.
