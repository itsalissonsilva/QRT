# WP-M2 — Algebraic emergence and spectral–modular symmetry

28 November 2026. This is a separate research package. Earlier files are preserved; corrections are documented here rather than written over the earlier results.

Start with the [final scientific synthesis](WPM2_final_synthesis.md): ten decision gates, ten theorem targets, foundational/realization levels and answers to all thirty questions. The [original request](WPM2_REQUEST.md) is retained for traceability.

The strongest self-contained result is a restriction on modular symmetry. For a faithful finite bipartite reference, preservation of **every** product preparation by the physical modular lifts for **every** time is equivalent to a product reference. A representative-compatible unital genuine resource action implies that premise. The correlated two-qubit example supplies an exact rank witness. This result does not select Lorentz symmetry, and historical novelty is not established. A new common physical realization of emergent relativistic spacetime remains open.

## Reports

| Report | Main content |
|---|---|
| [Technical audit](WPM2_WPM_technical_audit.md) | WP-M corrections, retained conditional results, gauge proof and source qualifications |
| [A — Algebra-first foundations](WPM2A_algebra_first_foundations.md) | Operational data, control-selected factors, common reference and finite obstructions |
| [B — Modular symmetry group](WPM2B_modular_symmetry_group_reconstruction.md) | Exact HSM theorem, intersection configurations, non-Lie and localization controls |
| [C — Genuine resource compatibility](WPM2C_genuine_resource_modular_compatibility.md) | Common action, product-reference rigidity, explicit witness and invisible kernels |
| [D — Translation cones](WPM2D_translation_cones_and_lorentzian_symmetry.md) | Effective translation topology, positivity dual, orthant control and conditional Lorentz criteria |
| [E — Homogeneous spaces](WPM2E_spacetime_and_homogeneous_space_reconstruction.md) | Manifold hypotheses, event-stabilizer ambiguity, incidence and implementation defects |
| [F — Compatible spectral atlases](WPM2F_compatible_spectral_atlases.md) | Regional normalization, scale cocycles, metric gluing, length and smoothness |
| [G — Physical selection](WPM2G_physical_selection_of_modular_configurations.md) | Conditional positive-compression bridge and missing microscopic/scaling premises |
| [H — Physical causal diamonds](WPM2H_general_physical_causal_diamonds.md) | Independent localization criteria, gauge transporters, conformal-vacuum lapse and curvature |
| [I — Realizations](WPM2I_substrate_independent_realizations.md) | Two finite resource/modular controls and honest assessment of infinite candidates |
| [J — WP17 interface](WPM2J_interface_with_WP17.md) | Same-system requirements and conditional equilibrium interface |
| [Concise WP17 handoff](WP17_integration_report.md) | What is supplied, what is conditional and what is still missing |

## Proofs and manuscript

The [proof index](WPM2_proofs.md) links five complete local supplements and the bounded-diamond calculations. Their theorem statements classify assumptions as Q (quantum mathematical), P (independent physical), D (derived), G (geometric) or U (unresolved physical). Imported framework theorems and unverified source chains are marked separately.

The focused working manuscript is [Asymptotic Resource Constraints on Modular Symmetry](paper/Asymptotic_Resource_Constraints_on_Modular_Symmetry.md). It contains the main proofs and their limitations. It is a Markdown theoretical manuscript, not a submitted paper or a claim of historical priority.

## Ledgers

| Ledger | Purpose |
|---|---|
| [Geometry-input dependencies](ledgers/geometry_input_dependency_ledger.md) | Makes supplied geometric content visible |
| [Modular configurations](ledgers/modular_configuration_ledger.md) | Exact assumptions, output and selection status |
| [Genuine resource symmetry](ledgers/genuine_resource_symmetry_ledger.md) | Realization/action constraints and witnesses |
| [Translation-cone classification](ledgers/translation_cone_classification.md) | Lorentz and non-Lorentz alternatives |
| [Spectral-atlas consistency](ledgers/spectral_atlas_consistency_ledger.md) | Constructors, restrictions, scales and compatibility levels |
| [Theorem-dependency graph](ledgers/theorem_dependency_graph.md) | Proven arrows versus unresolved bridges |
| [Physical assumptions and emergence](ledgers/physical_assumption_and_emergence_ledger.md) | Q/P/D/G/U premises and physical gaps |
| [Negative controls](ledgers/negative_control_ledger.md) | All 42 requested controls and theorem exclusions |
| [Primary-source verification](ledgers/primary_source_verification_ledger.md) | Exact inspected scope, primary links and unfinished verification |

The [research log](WPM2_research_log.md) links the detailed reading logs and records cross-reviews. Primary reading was substantial but not exhaustive. In particular, the Kähler–Wiesbrock full primary proof, some global integration/covering arguments, and parts of the analytical/classification chains remain unverified. These are not used to certify a new physical emergence theorem.

## Reproduction and integrity

From the workspace root, using Python 3.10+ and NumPy:

```powershell
python .\WP-M2_algebraic_emergence_and_spectral_modular_symmetry\code\run_checks.py
python .\WP-M2_algebraic_emergence_and_spectral_modular_symmetry\code\audit_integrity.py
```

The first script reproduces twenty finite checks and writes [check_results.json](data/check_results.json). They concern the exact modular/rank witness, product control, regional scales, snowflake length failure, relay errors, a matrix-cone boundary and incompatible schedules. They are illustrations and regression checks, not a continuum simulation or a full-spectrum oracle. The script records its hash, Python/NumPy versions and tolerances.

The second script uses only the Python standard library. It checks the 916-file baseline, required artifact coverage, local Markdown file targets, all ten gate headings, all thirty answers, all 42 negative controls, result/script consistency and text encoding. It writes the [final integrity audit](WPM2_final_integrity_audit.md), [machine-readable audit](data/final_integrity.json) and [artifact checksums](data/artifact_manifest.json). It never writes outside this package.

The [preservation manifest](WPM2_prior_package_preservation_manifest.md) describes the original snapshot. Integrity checks cannot certify mathematical truth; proof review and source verification remain distinct evidence.
