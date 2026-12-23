# WP12 — Spectral–symplectic geometry and entanglement equilibrium

Start with [the final synthesis](WP12_final_synthesis.md). It answers all 21 questions and records the ten gate decisions, including unresolved physical hypotheses. The proposed fixed-volume coefficient is correct conditionally; the microscopic model does not yet derive gravitational equilibrium.

The ten reports are:

| Report | Subject |
|---|---|
| [A](WP12A_kahler_geometry_and_strassen.md) | Kähler conventions, GIT, tensor spectrum, information loss |
| [B](WP12B_protected_collective_phase_space.md) | Protected algebras, Poisson projectability and physical variations |
| [C](WP12C_quantum_relational_spin_networks.md) | Exact singlets, coherent tetrahedra, dynamics and quantum gluing |
| [D](WP12D_spectral_reconstruction_of_spin_geometry.md) | Resource parties, genuine functionals and reconstruction obstructions |
| [E](WP12E_spectral_regge_curvature.md) | Regge identity, compatible prices and curvature convergence |
| [F](WP12F_spectral_jacobson_entanglement_equilibrium.md) | Weighted area-response theorem and physical equilibrium gap |
| [G](WP12G_modular_geometry_and_holography.md) | Regional centres, matter, modular response and holographic scope |
| [H](WP12H_canonical_gravity_and_collective_limits.md) | Canonical variables, limits and deformation constraints |
| [I](WP12I_induced_gravity_consistency.md) | Corrected WP11 induced action, measures and four couplings |
| [Synthesis](WP12_final_synthesis.md) | Results, all questions, stages and decision gates |

The [focused manuscript](manuscript_spectral_regge_entanglement.md) presents the weighted bridge and explicit failure certificates. It is a research draft; historical novelty is not certified, and nothing has been submitted.

## Reproduce

Python 3.14.3 was used, with versions in `requirements.txt`. The scripts use only local dependencies and write into this package. The induced-gravity recheck imports `../WP11_constrained_quantum_relational_gravity/code/common_measure_audit.py` without calling its output writer. Keep that previous package beside WP12.

From the workspace root:

```powershell
python -X utf8 WP12_spectral_symplectic_regge_entanglement_equilibrium/code/run_all.py
```

Or audit the existing outputs:

```powershell
python -X utf8 WP12_spectral_symplectic_regge_entanglement_equilibrium/code/audit_package.py
```

The full run includes a five-level ball mesh ending at 81,920 tetrahedra and 90-digit free-fermion calculations. It can take several minutes and uses substantial memory during the largest mesh. Each executable contains domain-specific assertions; the package audit checks cross-model consistency, analytic controls, artifact links and required files. Its result is [package_validation.json](data/package_validation.json). Source/output SHA256 hashes are in [file_manifest.json](data/file_manifest.json).

## Artifacts and provenance

- [Theorem dependencies](WP12_theorem_dependency_ledger.md), [literature verification](WP12_literature_verification_ledger.md), [baseline review](ledgers/baseline_review_index.md), [research log](WP12_research_log.md), and [negative controls](WP12_negative_results_and_obstruction_certificates.md).
- `code/`: exact quantum matrices, coherent projection/gluing, spectral tests, matter/replica checks, symbolic identities, ball refinements and plotting.
- `data/`: JSON/CSV numerical results, error budgets, validation and source hashes.
- `figures/`: PNG/PDF plots of measured bridge/convergence errors.
- [Original request](WP12_REQUEST.md), preserved verbatim from the attachment.

![Measured geometric convergence](figures/regge_bridge_convergence.png)

The figure is a supplied-geometry calibration. It does not use independently measured quantum spectral prices. No previous source/report is replaced by this package.
