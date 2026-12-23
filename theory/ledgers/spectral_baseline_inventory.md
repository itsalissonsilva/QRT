# Spectral baseline reading and implementation inventory

28 November 2026. **[N: provenance]** All prior packages were read-only. The root captured 968 prior artifacts before WP-Final. No old experiment was executed or imported by this workstream. The new check file writes exclusively under WP-Final. This is a targeted consolidation inventory, not a claim to have freshly reread every historical source.

## Fresh complete report/proof reads

**[N: reading record]** The following bodies were freshly read completely in the WP-Final workstream (some in bounded consecutive chunks):

- `research-history/experiments/reports/WP3B_spectral_actions_discrete_gravity.md` (entire 230-line file; full retrieved retry).
- `research-history/experiments/reports/WP4C_spectral_invariants_geometric_gravity.md` (all §§1–8).
- `research-history/working-papers/wp-s-process-spectra/WPS3_tensor_spectrum_correspondence.md`.
- `research-history/working-papers/wp08-spectral-foundations/WP8_relational_resource_spectrum.md`.
- `research-history/working-papers/wp09-relational-curvature/WP9A_exact_spectral_correspondence.md`.
- `research-history/working-papers/wp09-relational-curvature/WP9D_spectral_regge_curvature.md`.
- `research-history/working-papers/wp09-relational-curvature/WP9E_higher_intrinsic_volumes_and_gravity.md`.
- `research-history/working-papers/wp-s2-asymptotic-spectra/WPS2C_compatible_spectral_extensions.md`.
- `research-history/working-papers/wp-s2-asymptotic-spectra/WPS2E_local_spectral_geometry_and_curvature.md`.
- `research-history/working-papers/wp12-entanglement-equilibrium/WP12E_spectral_regge_curvature.md`.
- `research-history/working-papers/wp14-causal-diamonds/WP14D_spectral_modular_geometric_rigidity.md`.
- `research-history/working-papers/wp14-causal-diamonds/WP14F_modularly_weighted_spectral_curvature.md`.
- `research-history/working-papers/wp17-boundary-charges/WP17D_connected_spectral_geometry.md`.
- `research-history/working-papers/wp-m2-modular-symmetry/WPM2F_compatible_spectral_atlases.md`.
- `research-history/working-papers/wp-m2-modular-symmetry/proofs/atlas_proofs.md` (F1–F6).
- `research-history/working-papers/wp-m2-modular-symmetry/WPM2C_genuine_resource_modular_compatibility.md`.

## Fresh scoped reads and output limitations

**[N: reading record]** `WPM2_WPM_technical_audit.md` was read for mandatory audit A, B, C and G, including the regional normalization and section-smoothness corrections. A combined tool return truncated part of mandatory D/E/F, so this workstream does not claim a complete fresh read of that report. Those modular corrections are covered by the modular workstream. The new request was read in consecutive chunks, with the output-sensitive H/audit range treated as scoped rather than claiming a byte-complete audit from one oversized return. The exact C/D obligations and canonical theorem hierarchy were fully retrieved. The consolidation contract and notation mapping c_U versus thermodynamic λ were inspected.

**[N: retained context]** WP16B/C and their source/code were authored and fully reviewed in this continuing workstream; WP17D and its connected geometry code were likewise authored and audited earlier. WP12–WP17 earlier full-read inventories remain in their preserved ledgers. They support retained context, not a claim that those implementations were freshly rerun here. WP12F's weighted bridge and WP13/WP14 continuation were reviewed in the earlier programme; the fresh WP14D/F reads are the direct consolidated proof baseline. Root and other agents own complementary baseline coverage.

## Fresh implementation inspection

**[N: reading record]** Read complete source, without execution:

- `research-history/experiments/04-locality/geometry.py`: Gram embedding, intrinsic contents, dihedrals, codimension-two valuation, independent hinge assembly, cube/closed complexes and replica joins.
- `research-history/experiments/04-locality/C/curvature_valuation.py`: regular four-simplex, four-cube, perturbed mesh, closed S4 and disconnected-link controls; finite Schläfli/variation checks.
- `research-history/working-papers/wp09-relational-curvature/code/regge_sections.py`: entire source through its main guard, including cut-section LP, hinge formula, curved stars and double-cut incidence control.

**[N: evidence scope]** These source reads verify what the archived programs compute. Their historic outputs are not reclassified as new computations. The archived WP12 mesh experiments are not silently generalized to all refinements; the new proof invokes CMS only under its hypotheses.

## New independent reproduction

**[N]** `code/reproduce_spectral_geometry.py` uses standard NumPy geometry and exact Fraction arithmetic. It imports no old package. It passes 48 uniquely named checks and writes `data/spectral_geometry_reproduction.json`: dimensional normalization in d=2,3,4; single/closed/cube/nonmanifold cases; homogeneity; calibrated normalized restriction; scale holonomy; exact 20>16 and 59/50; direct-sum defect; radial conformal weighted identities and an unweighted countercontrol. Exact rational and floating-point checks are labelled individually. These finite checks do not certify a full tensor point, a continuum limit or a microscopic curved bulk.
