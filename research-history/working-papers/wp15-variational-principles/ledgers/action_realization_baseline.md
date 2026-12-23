# WP15 E/H — Baseline, preservation and execution ledger

28 November 2026. This records this agent's work, not a claim to have performed the complementary agents' audits. All previous work packages remained read-only. Truncated combined outputs were recovered through smaller reads of the missing relevant spans. No old implementation was executed.

## Fresh reads for this task

| Repository-relative path | Scope and consequence |
|---|---|
| `research-history/working-papers/wp15-variational-principles/WP15_REQUEST.md` | Entire brief in contiguous bounded ranges, including all E/H requirements, negative controls, gates and final questions. |
| `research-history/experiments/reports/WP5E_microscopic_replica_gravitational_thermodynamics.md` | Full; E6 onward reread separately after a long combined output. Physical Gaussian replica construction, common measure, nonminimal contact and Hessian distinctions retained. |
| `research-history/working-papers/wp11-constrained-gravity/WP11_SIGN_AUDIT.md` | Full; first 100 lines separately recovered. Authoritative supersession, regulator response, counterterms, covariance/ADM scope and missing physical metric variation retained. |
| `research-history/working-papers/wp12-entanglement-equilibrium/WP12F_spectral_jacobson_entanglement_equilibrium.md` | Full in two ranges. Weighted curvature identity is geometric, not a variational law; retained tangent-domain obstruction. |
| WP12 `WP12I_induced_gravity_consistency.md` | Full, with middle ranges separately recovered after output truncation. ℏ, measure provenance, normalization distinctions and UV split retained. |
| `research-history/working-papers/wp13-modular-equilibrium/WP13I_induced_gravity_and_consistency.md` | Full fresh read. No independent equilibrium Newton coefficient; central entropy is not spectral area. |
| `research-history/working-papers/wp14-causal-diamonds/WP14I_gravitational_implications_and_consistency.md` | Full fresh read. Localization achievement versus missing geometric dynamics; conditional rich-family gravitational implication retained. |
| `research-history/experiments/reports/WP2_comparative_report.md` | Focused fresh recovery of §§3–6, especially all §4 history construction/probe, plus comparison/conclusion passages from the initial read. Not advertised as a fresh complete report audit. |
| `research-history/experiments/02-microscopic-models/relational_rewriting.py`, `research-history/experiments/02-microscopic-models/rewriting_history_geometry.py` | Both complete source reads. Neither constructs quantum event tensors, a coherent-history density matrix, replicas or modular operators. No execution/import: the latter has output-writing top-level code. |
| WP15 `WP15D_relational_geometry_statistical_mechanics.md`, `WP15F_physical_constraints_and_modular_charges.md` | Both complete independent mathematical review after they were written (before the author's final filename prefixes). Shell counting, sharp volume versus mean energy, full-tangent certificate, local extension and preparation-domain scope checked. |
| WP15 `code/dynamical_relational_equilibrium.py` | Complete source review in two bounded reads. No execution or modifications by this agent. The full vacancy Hamiltonian and separate fixed-occupancy ring are explicitly distinguished. |

Earlier complete reads retained in this session are inventoried in [WP12's spectral ledger](../../wp12-entanglement-equilibrium/ledgers/spectral_baseline.md), [WP13's spectral ledger](../../wp13-modular-equilibrium/ledgers/spectral_baseline.md), and [WP14's spectral ledger](../../wp14-causal-diamonds/ledgers/spectral_baseline.md). They cover the inherited genuine spectral sector, WP12 quantum shape/spectral obstructions, WP13 operational/modular and equilibrium controls, and this agent's complete WP14 A/B implementation and D/F/C5–C6/H review. These historical reads are not represented as fresh full-text literature verification.

## Model interfaces and provenance

The D/F agent independently selected the physical shape–matter model and Hamiltonian. E uses its fixed-occupancy six-site charge-one submodel, geometry sites 0,2,4, matter sites 1,3,5, ω=1 and J=0.37. E independently constructs the six-dimensional Hamiltonian and its isometry into the six-qubit space, evaluates thermal and regional replicas and verifies the p-path entropy derivatives. It does not independently implement the fuller four-cell variable-occupancy model or import a geometric area. That separation is explicit in E6/H3.

The two-level mechanical example is a separate minimal counterexample to a general action/entropy implication. It is not combined with the D/F geometry to claim a gravitational model. Its physical scalar potential, spectral splitting and allowed q variations are explicit. The scalar-shift diagnostic changes the full q dynamics while preserving conditional normalized states; it is not called a gauge equivalence.

The GFT free-Fock normalization test is another explicitly separate mathematical control. A zero occupation gap gives a divergent unrestricted trace even though the Gibbs operator is bounded. No GFT condensate dynamics or gravitational continuum was numerically simulated.

## Reproduction and new outputs

```powershell
python research-history/working-papers/wp15-variational-principles/code/replica_variational_bridge.py
```

The script writes only these new WP15 files:

- `data/replica_mechanical.json`
- `data/replica_noncommuting.json`
- `data/replica_charge_ring.json`
- `data/replica_fock_trace.json`
- `data/replica_validation.json`

It uses NumPy/SciPy deterministic matrix traces, exact index contractions, root solves and finite-difference checks against derived formulas. The saved validation contains 169 passing checks. β=ħ=1 in the two-level example; its action Hessian is 1.25, entropy derivative −0.411979608250541 and replica-saddle velocity 0.329583686600433. The six-site coupling was aligned to the D/F interface before the final run. No random-state fit or invented entropy–area normalization is used.

New authored reports are E, H and the nine-column `testbed_realization_dictionary.md`. Only assigned files were edited. Final source verification depth is recorded in [action_realization_sources.md](action_realization_sources.md).

The D/F independent review found no substantive mathematical defect. Two notation fixes were sent to its author: the missing plus before vacancy transport in D4 and an unambiguous ring adjacency-matrix expression. The review confirmed that local charge/isolation is an independently declared preparation budget, not a conservation law supplied automatically by the full ring Hamiltonian. Entropy compensation is not advertised as thermalization, a relativistic vacuum, a spectral-area relation or gravitational dynamics.
