# WP13F baseline and execution ledger

28 November 2026. Ownership: WP13F report, code/equilibrium_domains.py, three data/equilibrium_*.json files, and this ledger with equilibrium_sources.md. Other agents own the common reconstruction, modular, geometric and integration reports. No preceding work-package implementation was executed or changed for this WP13F task.

## New reads for WP13F

Paths below are relative to the repository root.

| File | Actual reading scope | Retained consequence |
|---|---|---|
| User attachment at [WP13 request](../WP13_REQUEST.md) and copied research-history/working-papers/wp13-modular-equilibrium/WP13_REQUEST.md | Initial broad attachment read was output-truncated; the complete assigned WP13F section, including F1–F6, was subsequently read in bounded output | Evaluate mechanisms A–E and produce an independent stationarity result or explicit obstruction; do not assume the requested equilibrium conclusion. This is not a claim to have independently full-read every other agent's assigned request section. |
| research-history/working-papers/wp-s2-asymptotic-spectra/WPS2G_spectral_equilibrium_and_gravity.md | Full file | Spectral equilibrium constraints and missing physical link retained; no replacement by a single spectral invariant. |
| research-history/working-papers/wp12-entanglement-equilibrium/WP12F_spectral_jacobson_entanglement_equilibrium.md | Full file | Area–volume identity is independent geometry; microscopic entropy stationarity is a separate missing input. |
| research-history/working-papers/wp12-entanglement-equilibrium/WP12G_modular_geometry_and_holography.md | Full file, with truncated combined-output portions reread separately | Fixed-algebra modular identities and finite matter counterexample; no automatic geometric modular flow. |
| research-history/working-papers/wp12-entanglement-equilibrium/WP12I_induced_gravity_consistency.md | Full file, missing opening from initial combined output reread | Corrected induced-coupling sign, entropy/action normalization and limitations. |
| research-history/working-papers/wp12-entanglement-equilibrium/WP12_final_synthesis.md | Full file in a separate reread after an initial truncated combined read | Preserve gate status and no-go boundaries. |
| research-history/working-papers/wp12-entanglement-equilibrium/WP12_theorem_dependency_ledger.md | Full file | Conditional versus proved programme links. |
| research-history/working-papers/wp12-entanglement-equilibrium/WP12_negative_results_and_obstruction_certificates.md | Full file | State-density, geometry, dynamics and equilibrium obstructions remain operative. |
| research-history/working-papers/wp11-constrained-gravity/WP11_SIGN_AUDIT.md | Full file; a short initially truncated withdrawal paragraph was reread | Positive-norm induced gravity does not obey the withdrawn universal negative-coupling obstruction; retain common action/replica conventions and nonminimal contact term. |
| research-history/working-papers/wp12-entanglement-equilibrium/code/modular_matter.py | Lines 1–157: full finite geometry/matter model and its regional entropy calculation; remaining later functions not newly full-read in this phase | Recover the explicit singlet/matter construction. Read only, no import or execution. |
| research-history/working-papers/wp12-entanglement-equilibrium/data/modular_finite_matter.json | Full file | Preserve the nonzero regional entropy derivative at fixed scalar positive volume and areas. |

The earlier WP12 phase already authored/read WP12B, WP12C, WP12H and their spin/coherent implementations, and recorded the detailed full-read audit of preceding reports and implementations in [the previous spin baseline](../../wp12-entanglement-equilibrium/ledgers/spin_baseline.md). That audit includes the final bounded full reads of all current Python implementations in research-history/experiments/02-microscopic-models, research-history/experiments/03-causal-rewriting and WP11/code, excluding the superseded pre-sign archive. Those are inherited completed reads, not claimed as fresh WP13 work. No earlier data was regenerated for WP13F.

## Recovered finite counterexample

WP12's four-spin singlet geometry has a two-dimensional invariant sector coupled to two matter qubits. The regional algebra is two M2 blocks with a central spin label; the extended entropy has the additional spin-one edge contribution. Positive volume is the scalar 0.3102016197 in its declared units and all face areas remain fixed. The gauge-invariant quench gives algebraic entropy derivative approximately −0.02697893522. This is an exact finite obstruction to automatic fixed-volume stationarity, not a semiclassical vacuum or a horizon model. WP13F retains that scope and adds an independent vacuum-restriction example.

## New implementation and tests

code/equilibrium_domains.py is standalone. It imports NumPy/SciPy and no earlier work-package module. Natural logarithms, hopping amplitude one and hbar one are used for its statistical experiments.

- Gaussian vacuum restriction: sizes 2, 3, 4, 6, 8 and 10. The modular matrix is projected off the independently fixed identity and open-chain hopping matrix. Nonzero projected directions preserve mean number and regional hopping energy. Faithfulness intervals are computed by matrix whitening, and both entropy slopes and finite differences are recorded. Small-block accidental Gibbs references are retained.
- Same-constraint Gibbs controls: temperature is determined by the independent energy budget; entropy-deficit/relative-entropy equality is checked without fitting an area term.
- Exact code: a 32-dimensional code is embedded in dimensions 80 by 5, with actual edge multiplicities 2 and 3. Full isometry, full encoded density, partial trace, entropy decomposition, full physical modular logarithm, relative entropy and BKM comparison are computed.
- Complete constrained Hessian: all 140 real Hermitian directions of the two-sector number-preserving four-site algebra are generated. Normalization, energy and number leave 137 directions. The Gibbs gradient vanishes numerically on that full space and the BKM matrix is strictly positive.
- Overlap control: two compatible four-site marginals of one six-site positive Gaussian path have nonzero entropy derivatives despite exact marginal agreement and fixed patch energy/number.
- Total-Gibbs control: a genuine six-site thermal state of its finite Hamiltonian is stationary for total entropy under fixed total energy/number, but has a nonzero four-site regional entropy slope on the same path.
- Centre-only and deliberately fitted-area controls separate actual edge counting from the circular construction of arbitrary entropy-area equilibrium coefficients.

The script completed with all assertions passing and wrote equilibrium_gaussian_domains.json, equilibrium_code_ensemble.json and equilibrium_overlap_control.json. A preliminary run encountered a dense-logarithm modular-compression residual of 1.65e-11 above an overly strict 1e-11 tolerance; the tolerance was corrected to 1e-9 with the raw residual retained. The calculation, state and physics were unchanged. The later stronger total-Gibbs overlap control was then included and the complete script rerun successfully.

After the final prose and source additions, a read-only artifact check parsed the Python source, parsed all three JSON outputs, verified the report/ledger local links, checked balanced display-math delimiters, and confirmed the 137-direction Hessian and nonstationarity values against the stored data. It passed without executing earlier code or regenerating historical outputs.

No clipping is used to create positive states. The smallest covariance eigenvalue at ten sites is approximately 5.44e-7, and the negative-side admissible interval narrows to approximately 1.38e-6. The sweep is not a uniform continuum-neighborhood theorem. Constraints on regional energy are preparation budgets; they are not claimed to be separately conserved while the region interacts with its infinite complement. The exact nondegenerate full ground-energy level would freeze the state instead.

## Integration review

The current root-owned WP13G_spectral_modular_einstein_equilibrium.md and WP13I_induced_gravity_and_consistency.md were read in full for the requested focused review. G1/G2 retain the separately supplied stationarity assumption and give the correct factors: spectral response 1/(4pi), fixed-volume area response −2pi times the spectral response, conformal matter modular factor 2pi/hbar, and eta=1/(4hbar G). G4 correctly distinguishes all-normal vanishing, which determines a zero tensor, from scalar/reference freedom that can leave a cosmological constant. The corrected scalar action/replica coefficient in I is (1−6xi)J/(48pi), with the contact term and shared regulator. No edits were made to either root-owned file.
