# Can the entropy of quantum relationships predict a weak gravitational field?

**December 1, 2026 · Independent microscopic weak-field test**

In this quantized material model, the cost of sending a qubit defines spatial rods. Preparing a localized heavy particle changes those rods and produces measurable Regge curvature. An independent calculation of the reference region's quantum entropy gives a candidate $G_{\rm cut}=0.3578181$. It predicts the sign of the principal central curvature, but overestimates its magnitude by a factor of **318**. A material clock slows by about **1/602** of the predicted shift. The independently propagating matter band experiences zero deflection. All quoted measurements are computed quantum expectations. [Principal results and field profiles](docs/weak_field_results.md)

The species control explains why a universal interpretation fails. Two positive-energy species produce **identical local energy densities and opposite curvature**. Their couplings to the deformable degrees of freedom have opposite signs. The vacuum entropy has no dependence on those couplings. The same model also admits a variation that changes the operational area while leaving the region's entropy unchanged. These are independent failures of the proposed identification for this Hamiltonian. They leave open whether a physical constraint in another microscopic system enforces universal coupling. [Matter controls](docs/source_controls.md) · [Statistical normalization](docs/entropy.md)

![Predicted and measured spatial curvature and clock shift](results/weak_field.png)

## Scientific verdict

| Level | Verdict for this single model |
|---|---|
| WF0. Physical microscopic model | **Met as a theoretical model.** A specified quantum Hamiltonian, matter registers, operational instruments and a material response are jointly realizable in the model. No laboratory implementation was performed. |
| WF1. Operational geometry | **Partial.** Communication trials define compatible simplicial rods, and Regge curvature is reconstructed from them. Propagation agrees on the flat long-wave calibration and fails to follow the deformed rods and clock. General multiparty physical spectrality remains open. |
| WF2. Statistical coupling | **Partial.** The regional entropy and its reference cut ratio are independently calculable. The uniform area-variation test fails and the ratio runs with the regulator. A physical generalized-entropy Newton coupling is missing. |
| WF3. Independent prediction | **Completed for the provisional cut-entropy hypothesis.** The source, parameters, tolerances and full three-dimensional fields were fixed and timestamped before the native readout. A prediction from an established physical $G_{\rm ent}$ depends on WF2. |
| WF4. Sign and profile | **Fails.** The central signs agree for the primary species, but the absolute curvature and clock profiles fail their respective shape thresholds. The curvature even changes sign while the predicted curvature is still positive at radius 6 along the source's long axis. |
| WF5. Absolute normalization | **Fails.** All six frozen Fourier comparisons fail. Doubling the box roughly quarters the lowest-mode coupling, as expected for a screened elastic response. |
| WF6. Universality | **Fails.** Opposite particle vertices flip the response at matched energy density. Two propagating matter packets also carry energy and current without deforming the rods. |
| WF7. Beyond-Einstein field | **Unestablished.** A Ricci volume selection and a round-ball Weyl–Bach identity hold under stated geometric hypotheses. No physical curvature entropy coefficient or retarded spin-two mode in this model makes a higher-curvature field prediction. |
| WF8. Controlled gravity regime | **Unestablished.** Finite-size, angular and cutoff tests give a consistent account of the mechanical response. No common gravitational coupling or common perturbed spacetime emerges over the tested scales. |

## Research record

| Work | Records |
|---|---|
| Model choice and relation to the existing manuscript, tetrahedral service and BCC experiments | [Feasibility assessment](docs/feasibility.md) · [Previous BCC and microscopic audit](../../../research-history/audits/QRT_microscopic_entropy_dynamics_audit.md) |
| Frozen Hamiltonian, states, source, apparatus and tolerances | [Physical specification](docs/specification.md) · [Numerical protocol](protocol.json) |
| Spatial geometry, clocks, signal timing and angular resolution | [Reconstruction and calibration](docs/geometry.md) · [Flat and prescribed-field checks](data/geometry_controls.json) |
| Physical regional entropy, area derivative and regulator dependence | [Entropy derivation](docs/entropy.md) · [Statistical measurements](results/entropy.json) |
| Static force, quantum fluctuations, retardation and activated polarization | [Microscopic derivation](docs/dynamics.md) · [Independent real-space and time-domain checks](docs/dynamics_controls.md) |
| Pre-measurement prediction and first readout | [Timestamped freeze and hashes](freeze/record.json) · [Predicted fields](freeze/prediction.npz) · [First measurement record](results/first_measurement.json) · [Measured fields](results/principal_fields.npz) |
| E1–E5 and continuum comparisons | [Results by test](docs/weak_field_results.md) · [Field norms, six momenta, radii and mesh sizes](results/comparison.json) · [Angular refinement](results/rotation_refinement.json) |
| Source universality and pressure-carrying mobile probes | [Pinned matter, stiffness and alternative prices](docs/source_controls.md) · [Mobile energy and currents](docs/wavepacket_source.md) |
| Higher curvature and admissible deformations | [Ricci, Weyl, generalized volume, potentials, spin and lensing](docs/higher_curvature.md) |
| Assumptions, failed controls and interpretation | [Complete control ledger](docs/ledger.md) · [Manuscript recommendations](#manuscript-recommendations) |

## Manuscript recommendations

1. **State the new result as a counterexample to sufficiency.** Operational rods, a regional area law and matter-induced Regge curvature can coexist in one quantum system while the energy-to-curvature response depends on the microscopic identity of the source. The parity-related pair makes this statement exact at linear order. The held-out field comparison quantifies the discrepancy in one specified preparation. A compact paragraph in the microscopic-realizations section and a figure or table in an appendix would support this claim.
2. **Keep the positive geometric results explicit.** Face-compatible simplicial reconstruction and conditional Einstein equilibrium remain distinct claims. The Weyl round-ball identity identifies the Bach contraction under stated curvature and normal conventions. A covariant equation, its spin-two poles, and the optical response require additional microscopic hypotheses. The new network supplies none of those identifications.
3. **Keep the earlier BCC entropy result under its own physical prescription.** Its universal Dirac Weyl logarithm, the finite Ricci response and the independently measured link gap should retain their respective interpretations. The BCC scalar mass discrepancy and the independently variable inertia are separate from the screened force measured in this new model. Neither dataset establishes a scalaron or a dark-matter lensing signal. [Earlier BCC measurements](../../numerical-experiments/dirac-subtraction/reports/QRT_BCC_Dirac_subtraction.md) · [Two-probe and real-time audit](../../../research-history/audits/QRT_microscopic_entropy_dynamics_audit.md)
4. **Name the missing physical principle.** A stronger candidate would need an operational reason all matter energy sources couple to the same deformations, a regional entropy whose variation tracks the physical area, and a long-range constraint or pole. A discriminating first test is to derive the common source vertex and its symmetry identity on the admissible microscopic domain, then vary the species at fixed local energy before attempting another mass match.

Suggested text for the article:

> We tested the weak-field identification in a quantized oscillator network whose communication costs define simplicial lengths. A localized matter excitation changed the Regge curvature and shifted a locally coupled clock. The coupling inferred from the reference cut entropy predicted the central signs for one species, but failed to predict the magnitudes and spatial profiles. A second species with the same local energy density produced curvature of the opposite sign. In this model the geometric response depends on a microscopic matter coupling that is absent from the reference entropy.

## Reproduction

From this package directory, run the following read-only check on the supplied record. It verifies the hashes and recorded chronology, reconstructs the source and external fields, recalculates the entropy prior and independently re-runs the native principal readout in memory.

```powershell
python -B code/verify_results.py
```

The calculations used Python 3.14.3, NumPy 2.4.2, SciPy 1.17.1, Matplotlib 3.10.8 and threadpoolctl 3.6.0. The following commands repeat the statistical and control calculations in a separate copy of the package.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
python -B code/entropy.py
python -B code/geometry_controls.py --output data/geometry_controls.json
python -B code/freeze.py --output replay_prediction
python -B code/compare.py
python -B code/source_controls.py
python -B code/time_controls.py
python -B code/wavepacket_source.py
python -B code/rotation_refinement.py
python -B code/ball_identity.py
python -B code/plot_results.py
```

A replay freeze needs an empty destination and records a fresh timestamp. The original freeze and first measurement are linked above. Byte-level verification of their archived inputs should be run before regenerating numerical files on a different numerical stack. The 96-site-per-side refinements use full spatial arrays; the main 24-site-per-side check runs independently of them.
