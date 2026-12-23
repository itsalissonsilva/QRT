# WP10 — Final synthesis

28 November 2026.

**Manuscript:** [From_Quantum_Information_Flow_to_Intrinsic_Curvature.pdf](paper/From_Quantum_Information_Flow_to_Intrinsic_Curvature.pdf), titled *From Quantum Information Flow to Intrinsic Curvature: Local Spectral Geometry and Relational Dynamics*. Gravity was not obtained, so the gravity title was not used.

**Status:** nothing has been submitted, and no journal has been contacted. The manuscript has not been through an external novelty audit and is not claimed to be ready for submission.

## 1. Highest level achieved

| Level (brief's definition) | Outcome |
|---|---|
| I. Operational curved geometry | **Achieved.** Optical metric from arrival gradients (median error 0.04–1.9% after the uniform dispersive scale). Nonzero curvature by three independent methods on sphere, hyperbolic, cone and bump calibrations. Controls flag anisotropy, Finsler and graph-distance light cones |
| II. Spectral curvature | **Achieved, with a convergence caveat.** Local operational cut systems (pair-arrival V₁ valuations with shared-edge compatibility) reproduce the Regge functional with nonzero interior deficits: 2D totals within 2–10%, 3D interior Σℓε within 5–14%. Global walls are obstructed (4πR vs 3πR). Convergence at the curvature scale is not established |
| III. Lorentzian geometry | **Partial.** Lapse and shift from relational data (1+1: 1% and 4%); conformal class from causal order; clock factor from a massive mode. Not done: a 3+1 common Lorentzian metric across species, or K_ab |
| IV. Dynamical geometry | **Achieved.** In the principal model the couplings q are dynamical with an ultralocal H_Q. The reconstructed geometry responds to quantum matter by genuine Born–Oppenheimer backreaction (lapse: exact Hessian of the matter vacuum energy), not by prescribed changes |
| V. Gravitational effective theory | **Achieved as an effective theory of the dynamical geometry, at the static plus adiabatic level.** The exact induced action (three sectors, two regulators), the BO kinetic metric, mode content and symmetry accounting (no gauge redundancy) are all derived. **Verdict:** a non-covariant, Lorentz-violating, multi-field medium, not general relativity |
| VI. General-relativistic limit | **Not achieved.** Proved obstructions: λ_eff ≤ 1/3 (Thm E.2) and no lapse stiffness (Thm E.1). The TT/conformal ratio is +0.010 instead of −1/4 |
| VII. Unified spectral and thermodynamic gravity | **Tested; fails.** G_spectral is undefined; G_TT = 15.1, G_conf = −0.62, G_entropy = 10.5; G_entropy is a field (Prop. G.1) |

**Highest level achieved: V,** in the precise sense above: an effective theory of a dynamical geometry, whose verdict is non-gravitational. Levels I, II, IV and V hold; level III is partial.

## 2. Gates

| Gate | Result | Diagnosis |
|---|---|---|
| 1 Intrinsic geometry | pass | — |
| 2 Spectral curvature | pass (local, not fitted) | curvature-scale error: needs o(a²) relative length error |
| 3 Lorentzian structure | partial | supplied: lattice time, clock standard (μ), species coupling functions; only 1+1 shift/lapse demonstrated |
| 4 Dynamical geometry | pass | BO regime; q a genuine dynamical variable |
| 5 Physical action | pass as a determination: non-gravitational medium | no diffeomorphism invariance in coupling space |
| 6 Gravitational response | 4 of 5 criteria fail; the 5th (state-dependent curvature response obeying a derived field equation) holds only as a contact response | Thms E.1 and E.2; massive TT; σ blind to rest energy |
| 7 Thermodynamic consistency | fail (performed) | non-covariant action; entropic G is a field; regulator dependence (G_TT/G_entropy = 1.44 → 1.35) |

## 3. Answers to Q1–Q20

**Q1. Can quantum spectral information propagation determine a local metric without supplying geometric coordinates?**
Yes, up to two things: a uniform scale, and the optical/clock degeneracy.
- Arrival-time gradients determine G^{ab} pointwise whenever the rank condition holds (Prop. A.1), and the result is chart-covariant.
- The lattice adjacency is used only as a chart, and any chart gives the same tensor.
- Source offsets cancel exactly.

**Q2. Does the tomography reconstruct physical geometry or only an optical or information metric?**
Only the optical inverse metric v²h⁻¹, i.e. the covariant optical metric h/v² (Prop. A.1, A.4; inverse corrected in WP11).
- Separating a spatial metric from a clock rate requires a clock (the massive-mode frequency).
- A scale requires a standard.
- In prescribed media this is recovery of the medium's optical geometry, which is not a gravitational metric.

**Q3. Can intrinsic curvature be recovered independently from arrival functions?**
Yes, by three methods that share no information beyond the arrival maps.
- **Gauss–Bonnet** (first derivatives) is within 2–6% for smooth curvature: sphere 1.056 vs 1.038, hyperbolic −0.299 vs −0.289, cone 1.274 vs 1.223.
- **Local Regge** gets totals and signs right.
- **Brioschi** works only for slowly varying curvature: hyperbolic −1.007; it fails on the cone and the bump.

**Q4. Can locally selected cut measures overcome the global wall obstruction?**
Yes, by changing the cut system, not by renormalising.
- The global obstruction is verified: walls 11.87 vs Regge/2π 9.25 at n = 500, tending to 4π vs 3π.
- Local measures μ_σ, realised by operational edge lengths with shared-edge compatibility, satisfy the Regge identity by the WP9 cut-section theorem for any local family.

**Q5. Do the resulting valuations independently reproduce nonzero Regge curvature?**
Yes, for totals.
- 3D S³ patch, interior Σℓε: 4.68 vs 4.95 and 5.33 vs 5.58 (exact-length reference).
- 2D totals: sphere 3.51 vs 3.45, hyperbolic −1.29 vs −1.35, cone 1.32 vs 1.25.
- Individual deficits are noisy, and convergence is not established.

**Q6. Can the simplicial complex and local compatibility be derived?**
- **Compatibility: yes.** Edge lengths are pair properties, so shared edges agree automatically.
- **The complex: no.** It is a subdivision of the chart. Its fatness is checkable from operational lengths, and any fat short-edge complex has the same continuum limit (Cheeger–Müller–Schrader), but no canonical complex is derived.

**Q7. Can the Petz–JV correspondence become a spectral–modular reconstruction principle?**
Only partly.
- The Petz family equals ⟨ρ^{1/2}, Δ_{σ|ρ}^{1−α}ρ^{1/2}⟩. It is the Laplace transform of a single scalar spectral measure of the relative modular operator (verified to 7×10⁻¹⁴).
- It does **not** determine Δ: a counterexample with dimensions 2 and 3 has equal Q_α and different Δ spectra.
- It is a principle for scalar modular data, not for modular generators.

**Q8. Do operationally selected regions support the modular configurations relativistic symmetry requires?**
- **Half-chains bounded by an operational cut: yes,** with a local modular Hamiltonian (1–5% off-diagonal weight) whose temperature profile is the BCFT/Bisognano–Wichmann form.
- **Common standardness and half-sided modular inclusions:** not established. The WP9 obstructions are retained: no bounded generator, no state-preserving expectation, and an erasure expectation that is not vacuum-preserving.

**Q9. Do modular and spectral reconstructions recover compatible geometry from the same dynamics?**
Yes, in a controlled regime.

**Agreement.** For half-chains of conformally coupled (impedance-matched), slowly varying media, the exact modular inverse temperature equals 2π × the operationally measured optical distance, in the BCFT form. Only the BW 2π is calibrated. The agreement is:
- < 1% near the cut;
- ≤ 2.3% across a smooth inhomogeneity where the speed rises by 48%.

**Impedance mismatch.** The arrivals are identical to the matched case, but the modular data deviate (2.6–4.7% near the cut). Modular data therefore carry information that arrival-time tomography lacks.

**Sharp inhomogeneities.** At speed changes over ≲ 4 sites, BW fails by 13–15% and the modular Hamiltonian loses locality.
- Ruled out: precision (200 and 320 digits identical) and the arrival protocol (the exact coordinate gives the same).
- Ruled out: cutoff mismatch (the reversed-profile test).
- Diagnosis: lattice non-conformality at lattice-scale gradients.

**Q10. Can a 4D Lorentzian geometry with universal causal structure be constructed?**
No.
- Achieved: 1+1 lapse, shift and conformal class.
- Universality across species needs identical coupling functions; it is not derived (Eötvös-like violations 1–10% for p = 1.5–2).
- Lorentzian spectral Regge is not available.

**Q11. Can the affine data for V₂ be derived operationally?**
Conditionally.
- The tomographic metric supplies a connection (already used in Gauss–Bonnet), and therefore the affine interpolation that double walls lack.
- This was not carried out in 4D, where the error requirement becomes O(a⁴).

**Q12. Can relational degrees of freedom produce a metric that responds dynamically to matter?**
Yes. In the principal model the lapse (clock-rate coupling) responds to a heavy matter excitation through genuine BO backreaction with an exact vacuum Hessian.
- The response is softened by vacuum polarisation.
- It is confined to a few lattice spacings: less than 0.7% of its weight lies beyond three sites.

**Q13. Does the microscopic measure generate an Einstein–Hilbert or Regge term?**
It generates gradient terms for the couplings: a₂^conf = 0.064 and a₂^TT = 6.6×10⁻⁴, both positive. These are **not** an Einstein–Hilbert term:
- covariance would require their ratio to be −1/4; it is +0.010 (+0.013 with the improved regulator);
- the TT mode is massive (a₀^TT = +0.377);
- the lapse sector vanishes at O(k²).

No Regge form arises, so no single constant relates the induced action to the spectral Regge functional.

**Q14. Does the effective theory generate the right kinetic terms and constraints?**
No.
- The BO kinetic metric is positive semidefinite, which forces λ_eff ≤ 1/3 (Thm E.2). The computed values are −0.87 and −0.77; GR has λ = 1.
- No Hamiltonian or momentum constraints arise: the lapse is not a multiplier and the couplings have no gauge redundancy.

**Q15. Do the equations reduce to Einstein's equations or a meaningful alternative?**
No. They are linearised massive multi-field equations, (M^tot ω² − U″ − a₀ − a₂k̂²)δq = source, with a preferred frame.
- With independent fine-tunings, the conformal and TT sectors give 1/r forces between relativistic excitations.
- The result is a fine-tuned, Lorentz-violating scalar–tensor medium, not a viable gravitational alternative.

**Q16. Are there stable gravitational degrees of freedom and a consistent weak field?**
- **Stability:** there are no ghosts, since the kinetic metric is positive.
- **No massless spin 2** without a TT-specific tuning.
- **No Newtonian limit for slow matter:** the lapse has no k² stiffness (Thm E.1), and the conformal field is blind to rest energy.
- **Tuning toward long range is unstable:** pushing the lapse kernel toward long range leaves −k⁴.

**Q17. Can the same model reproduce gravitational entropy by an independent replica calculation?**
The replica calculation itself was done:
- area coefficients s₁ = 0.0239, s₂ = 0.0082, s₃ = 0.0062 (nearest-neighbour), and s₁ = 0.0273 (improved).

It is not gravitational entropy:
- the area term is exactly invariant under conformal rescaling of the couplings (Prop. G.1), so S = A_proper/4G needs a field-valued G;
- it is ordinary matter entanglement, not generalised entropy of a dynamical geometry.

**Q18. Do the spectral, action, entropy and response couplings agree?**
No.

| Coupling | Value (nearest-neighbour; improved) | Note |
|---|---|---|
| G_spectral | undefined | |
| G_TT | 15.1; 12.4 | |
| G_conf | −0.62; −0.66 | |
| G_entropy | 10.5; 9.2 | |
| G_response | 1.25 | tied to G_conf, so not independent |

G_TT/G_entropy is 1.44 and 1.35: close, regulator-dependent, and not an identity.

**Q19. Which assumptions prevent a complete derivation of GR?**
1. Lattice couplings as the geometric variables, so there is no gauge redundancy or diffeomorphism invariance.
2. Positive-norm matter with a physical cutoff (Thm E.2).
3. Matter linear in the clock rate (Thm E.1).
4. Ultralocal H_Q, since inserting gradients would insert the answer.
5. Species coupling functions supplied, not derived.
6. A supplied complex, a clock standard and lattice time.
7. The BO regime.
8. A Gaussian (non-interacting) matter sector, so no radiative universality.

Any route to GR must alter 1, 2 or 3, for example with a gauge redundancy acting on q, negative-norm regulator sectors, or constraints.

**Q20. What is the strongest original physical result of WP10?**
Two results of equal weight.

1. **Positive.** Quantum influence data alone recover intrinsic geometry, including nonzero interior Regge curvature from *local* operational cut systems. They also give a modular temperature equal to 2π times the operationally measured optical distance. The global-wall obstruction is evaded by locality, not by fitting.
2. **Negative, with proofs.** Two theorems hold for any lattice model whose geometric variables are local couplings coupled to positive-norm matter: BO kinetic positivity (λ ≤ 1/d) and clock-rate concavity (no induced Newtonian stiffness). Exact induced actions confirm the obstruction quantitatively: a wrong-sign TT/conformal ratio, a massive tensor mode, and an entropic G that is a field. This pins down which premise has to change for gravity to emerge.

## 4. What is new and what is not

**Not new:**
- inverse-eikonal and travel-time tomography;
- analogue metrics;
- Sakharov-type induced gravity and its regulator dependence;
- lattice BW entanglement Hamiltonians;
- Hořava-type λ;
- Chadha–Nielsen universality.

**New in this programme:**
- the operational, offset-free tomography of influence with Finsler and support controls;
- local spectral cut systems that produce interior Regge deficits from physical data;
- the BW comparison in an operationally measured optical coordinate with an impedance control;
- the two obstruction theorems (E.1 and E.2) and their exact lattice quantification;
- the uncalibrated four-constant comparison.

The two theorems are elementary. Their novelty lies in how they are applied, not in the mathematics.

## 5. Open problems

1. Convergence of local Regge at the curvature scale (o(a²) direction-dependent arrival bias).
2. Time-dependent tomography for K_ab.
3. 3+1 Lorentzian universality with interacting species.
4. V₂ with tomographic affine data.
5. A coupling space carrying a gauge redundancy (for example, link variables with a local symmetry) as the next principal model.
