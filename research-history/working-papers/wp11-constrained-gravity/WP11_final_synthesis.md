# WP11 — Final synthesis

28 November 2026.

**Authority.** The [supplementary sign audit](WP11_SIGN_AUDIT.md) and the revised [WP11C](WP11C_hypersurface_deformation_algebra.md), [WP11D](WP11D_constrained_microscopic_model.md), [WP11F](WP11F_covariant_induced_gravity.md), [WP11G](WP11G_einstein_dynamics_and_response.md) and [WP11H](WP11H_modular_gravitational_thermodynamics.md) supersede the pre-audit interpretations, which are kept in [the archive](archive/pre_sign_audit/).

**Withdrawn:**
- the H.1/H.2 "slope" no-go for a common measure;
- F.1/F.2 as a positive-norm obstruction;
- the claim of full lattice parametrised-field-theory closure.

**Status.** Nothing has been submitted, and no journal or external researcher has been contacted.

**Figure:** [code/figures/wp11_summary.pdf](code/figures/wp11_summary.pdf).

**Tests:** 18 pass (`python -X utf8 -m pytest code/tests -q`): 7 audit tests plus 11 for the pre-audit scripts.

## 1. Outcome in one paragraph

WP11 locates the WP10 failure precisely.
- **Diagnosis.** WP10's non-covariant induced action came from a cutoff density fixed in coordinate units. With the same discretised covariant operator, any regulator that is a function of that operator restores the static covariance ratio (−0.249 vs −1/4).
- **Induced coupling.** Evaluated as a covariant proper-time determinant, the same positive-norm scalar gives:
  - a positive induced Newton shift for minimal coupling;
  - a matching generalised entropy (cone vs action to 1.6×10⁻¹³, with nonminimal contact term and counterterm);
  - the four-dimensional two-derivative Einstein–Hilbert structure ⁽³⁾R + K_abK^ab − K², with independent temporal and spatial coefficients and all-component linearised Ward identities (residual ≤ 1.1×10⁻¹⁹).
- **What is not obtained.** Covariance and the geometry are *supplied*. The metric is not an independent canonical variable, and no microscopic gravitational constraints are derived.

The principal unresolved problem is therefore the **independent metric phase space and its constraints**, not positive physical norm.

## 2. Levels of unification

| Level | Outcome |
|---|---|
| I. Constrained relational foundations | **Achieved** in a finite constrained system. The four-spin singlet sector has a positive physical inner product, a noncommutative physical algebra M₂ and nontrivial SU(2)-invariant dynamics. Exact relations link WP5 protection, Haar group averaging and Dirac quantisation. The gauge interpretation rests on a stated principle: the admissible operations commute with the group. |
| II. Gauge-invariant spectral geometry | **Partial.** Spectral divergences descend to the quotient (Prop. B.2). The Petz identity takes a sector form under centre-preserving erasure (exact to 6×10⁻¹⁴). The arrival-time metric agrees with the fixed-metric matter-bracket coefficient to 1.7%. Independent multipartite Regge valuations in a curved constrained sector are not done. |
| III. Gravitational constraint structure | **Calibration only.** The lattice tests the fixed-metric matter normal–normal energy-density bracket (O(a) defect, O(a²) structure coefficient). Full PFT closure is a continuum assumption. No dynamical hypersurface-deformation algebra is derived. |
| IV. Covariant induced gravity | **Achieved as a supplied-covariance calibration.** The proper-time determinant of the positive-norm scalar gives the Einstein–Hilbert term with healthy sign for ξ < 1/6, through two derivatives in 4D. The geometry is supplied, though it is operationally reconstructable in the calibrations. |
| V. Einstein dynamics | **Not achieved.** Gate 7 is open. The Newtonian limit and two polarisations hold only in the conditional GR extension. |
| VI. Unified spectral and modular gravity | **Calibration only.** Spectral (arrivals), matter-bracket and modular (BW) metrics agree in 1+1 on a fixed metric. There is no dynamical sector. |
| VII. Complete common-measure consistency | **Partial.** Action and generalised entropy match in the scalar proper-time calibration (Gate 9). The spectral Regge functional still has no physical coupling calibration, and microscopic response is not independent. |

**Highest level achieved: IV**, as a supplied-covariance calibration. Levels III and VI hold only as calibrations on a fixed metric.

## 3. Gates

| Gate | Result | Basis |
|---|---|---|
| 1 Physical constrained sector | **pass**, with a stated principle | WP11A: positive physical space, M₂ algebra, nontrivial dynamics; the admissible-operation principle |
| 2 Gauge redundancy | **pass**, with a stated principle | WP11B: congruence criterion; WP10's arrival-time degeneracy correctly classified as non-gauge |
| 3 Constraint closure | **calibration only** | fixed-metric matter bracket; full PFT closure assumed; no dynamical structure function |
| 4 Geometric consistency | **calibration only** | three-metric agreement in 1+1 on a fixed metric |
| 5 Covariant fluctuation operator | **pass** (supplied covariance) | common operator, measure and regulator; WP10 non-covariance traced to the regulator |
| 6 Einstein–Hilbert action | **pass** (supplied covariance) | 4D two-derivative ⁽³⁾R + K_abK^ab − K², temporal = spatial coefficients, Ward identities |
| 7 Einstein dynamics | **open** | no gravitational field equations from the principal model's admissible variations |
| 8 Physical response | **conditional** | Newtonian ∇²ψ = −4πGρ, two TT polarisations and universality, all in the assumed GR extension with G_total > 0 |
| 9 Thermodynamic consistency | **pass** for the supplied-covariance scalar common-measure calibration | cone vs action with contact term and counterterm, to 1.6×10⁻¹³ |

## 4. Answers to Q1–Q20

**Q1. Can generalized einselection and protected quantum algebras supply a physically meaningful mechanism for selecting constrained observable sectors?**
They supply the *algebra* but not the gauge *interpretation*.
- The long-time limit of the WP5 double-commutator semigroup equals the Haar twirl onto {J_a}′ (10⁻¹⁴).
- Dirac quantisation selects only the invariant sector. For three spins it is empty although C ⊕ M₂ is protected; for four spins it is C² with algebra M₂.
- The extra principle that turns protection into gauge is that all admissible operations, including composites with ancillas, commute with the group.

**Q2. Can operational equivalence generate a genuine local gauge redundancy?**
Yes, as a criterion: equivalence under the maximal admissible class closed under composition is a congruence (Prop. B.1). Gauge means the admissible algebra lies in the commutant of the group.
- Restricted classes produce accidental degeneracies. WP10's arrival-time equivalence is split by modular data, so it is not gauge.
- Locality of the resulting group is not derived. It follows from the locality of the admissible class.

**Q3. Can physical constraints be derived from relational composition rather than supplied independently?**
- *Global:* yes. Page–Wootters gives C = P_T + H.
- *Local:* path independence across intermediate relational slices yields deformation generators that close with slice-dependent coefficients. This becomes the hypersurface-deformation algebra only with an additional embeddability principle (Teitelboim).
- *Gravitational:* no gravitational constraints with a dynamical structure function are derived.

**Q4. Does the constrained theory possess a nontrivial physical observable algebra and positive physical Hilbert space?**
Yes, in the finite SU(2) model: positive inner product, physical algebra M₂, nontrivial dynamics (eigenvalues 0.111 and 1.045). The 1+1 parametrised calibration has a positive Fock space of matter on the slice.

**Q5. Can the spectral influence framework be generalized to nonfactorizing gauge-invariant regional algebras?**
Yes, through a centre-preserving erasure on 𝒜_R = ⊕_q M_{d_q} ⊗ 1_{m_q}. Tensor-factor erasure of a link variable violates the Gauss law and is not admissible. Spectral divergences of admissible dichotomies descend to the quotient.

**Q6. Does the Petz–Jensen–Vrana–Strassen correspondence survive constraint reduction, and in what form?**
Sectorwise. With a centre-preserving erasure, e^{(α−1)D̄_α} = Σ_q p_q e^{(α−1)D̄_α^{(q)}}, each sector carrying its own flat-Choi identity. The Strassen endpoint becomes the sector-averaged rank Σ_q p_q d_I^q e_J^q r_q/d_q, which is not itself a spectral point. A centre-changing erasure adds the factor p_q^α p′_q^{1−α}. Verified to 6×10⁻¹⁴.

**Q7. Can the physical relational transformations reproduce the hypersurface-deformation algebra?**
Not derived.
- The fixed-metric matter normal–normal bracket closes onto the tangential generator with structure coefficient h^{ab}, with an O(a) lattice defect.
- Full PFT closure (with embedding momenta) is a continuum framework assumption.
- A dynamical HDA requires an independent metric phase space, which is not constructed.

**Q8. Does its structure function determine the same spatial metric as operational spectral propagation?**
Yes, for matter on a fixed metric. The matter-bracket coefficient converges to the hidden metric at O(a²) (6.7×10⁻⁵ at n = 256). Arrival tomography agrees with it to 1.7%. This is a theorem whenever the normal generators are matter energy densities, so it is a calibration, not emergence. A second species with a different characteristic metric leaves an a-independent closure excess of about 0.10.

**Q9. Do modular generators independently support the same geometric and causal structure?**
In 1+1, near the cut and in smooth impedance-matched media, yes:
- the BW modular temperature equals 2π × the operational optical distance (< 1% near the cut; ≤ 2.3% for smooth media);
- the half-line modular Hamiltonian is a normal deformation with linear lapse.

But the modular generators of one state span only the conformal-Killing subalgebra, not the full deformation algebra (Prop. E.1). Boosts as symmetries, half-sided inclusions and common standardness are not established.

**Q10. Can the constrained theory produce a covariant physical fluctuation operator and quantum measure?**
Yes, as a supplied-covariance calibration. The common operator −∇² + m² + ξR (half-density measure), with a covariant regulator, passes:
- the static covariance test (TT/conformal −0.238 to −0.260 across regulators, vs −1/4; the hard lattice gives +0.010);
- the 1D diffeomorphism Ward identity (110× better than the coordinate cutoff).

**Q11. Does the WP5 induced-gravity mechanism now operate on independently reconstructed dynamical geometry?**
- **On a reconstructable but supplied geometry: yes.** 1/G_ind = (1 − 6ξ)J_ε/(12π) in proper time, with matched entropy.
- **On a *dynamical* geometry: no.** The metric is not a canonical variable of the model.

**Q12. Can the Born–Oppenheimer kinetic obstruction be resolved without negative-norm physical degrees of freedom?**
Yes, and no negative-norm matter is used.
- *Constraints:* the indefinite DeWitt direction is the trace, which the Hamiltonian constraint removes. The reduced TT kinetic metric is positive for every λ.
- *Sign:* the proper-time determinant of positive-norm matter gives the correct relative kinetic and curvature coefficients. The spectral-energy sign is prescription-specific.
- *Remaining issue:* actual constraints must justify the reduction, and these are not derived.

**Q13. Do the effective lapse and shift acquire the correct gravitational constraint roles?**
Not derived. The 4D induced action contains N√h(⁽³⁾R + K_abK^ab − K²) with lapse and shift in the correct combination, and its quadratic form has four gauge null directions. But constraint roles require the metric to be an independent canonical field, which it is not.

**Q14. Is the Einstein–Hilbert action recovered with the appropriate relative curvature and kinetic coefficients?**
Yes, through two derivatives in the supplied-covariance calibration: temporal = spatial TT coefficients = −B_PT/4, and one overall coefficient 1/(16πG_ind). Higher-curvature, nonlocal and nonlinear quantum metric dynamics are not established.

**Q15. Do Einstein's equations follow from admissible physical variations?**
No. The principal model's admissible variations are embeddings of a fixed target. They give embedding (gauge) equations, not field equations for an independent metric. Gate 7 is open.

**Q16. Does the theory possess the correct weak-field response and physical gravitational polarizations?**
Conditionally. In the assumed GR extension with G_total > 0:
- the static constraint gives ∇²ψ = −4πGρ and Φ = −ψ, an attractive 1/r;
- symbolic constraint counting gives two TT polarisations.

The response coupling is the action coefficient, not an independent measurement. In the unconstrained WP10 medium the lapse response remains contact, and it is linear for E_s ≲ 10⁻² once the vacuum tadpole is cancelled.

**Q17. Is gravitational coupling universal across physical matter sectors?**
Conditional. A common deformation algebra forces a common characteristic metric: the two-species excess is a-independent, about 0.10. Universal coupling to stress-energy requires a common covariant matter action, which is assumed. Nonlinear self-coupling is not reconstructed.

**Q18. Do microscopic generalized entropy and modular thermodynamics independently reproduce gravitational dynamics?**
- **Action–entropy:** yes for the common-measure scalar calibration. The generalised entropy is ordinary matter entropy plus the Wald contact term, (1 − 6ξ)J_ε A/(48π) = A/(4G_ind), with the same counterterm. This is the WP5 correspondence recovered with positive physical norm.
- **Modular route:** no independent derivation of field equations. Jacobson's route lacks local horizons in a dynamical geometry, and the first law plus BW alone do not derive gravity.

**Q19. Do the spectral, effective-action, entropy and response definitions of Newton's constant agree?**
- G_action = G_entropy (proper-time calibration).
- G_response is tied to G_action, so it is not an independent test.
- G_spectral is still undefined: the spectral Regge functional has only a unit constant.
- The spectral-energy prescription gives the opposite induced sign. It is a different functional with no covariant replica extension constructed.

**Q20. What is the strongest established connection between the original asymptotic tensor spectrum and gravitational dynamics?**
The connection is indirect and runs through operational geometry, not through spectral points:
- tensor-spectral influence (the Petz–JV identity, now in sector form on constrained algebras) → arrival-time tomography of the characteristic metric → in calibration, equality with the matter-bracket structure coefficient and the modular BW profile → a covariant induced Einstein–Hilbert action with matching generalised entropy on that metric.

No step derives gravitational dynamics from the tensor spectrum itself.

## 5. Strongest achievements

1. **Diagnosis of WP10's failure.** It is the regulator density in coordinate units, restored by any regulator that is a function of the covariant operator (static ratio −0.249; 1D Ward identity 110× better).
2. **Prescription-dependence of the induced sign** (audit). On identical eigenvalues, positive spectral energy and the proper-time determinant give opposite induced R coefficients. Proper time yields the healthy minimal-scalar sign, the matching generalised entropy, and the full 4D two-derivative Einstein–Hilbert structure with Ward identities.
3. **Protection vs gauge vs Dirac** (exact). One algebra arises from three constructions with different physics, plus the operational principle separating them.
4. **Sector form of the Petz–JV–Strassen identity** under constraint-preserving erasure.
5. **Three-metric agreement** (arrival tomography, matter-bracket coefficient, BW modular profile) in 1+1 on a fixed metric.

## 6. Remaining assumptions and open problems

- **An independent metric phase space** (h_ab, π^ab) and its gravitational constraints, closing with a *dynamical* structure function. This is the principal open problem. Neither the matter bracket, nor PFT embeddings, nor the induced effective action supply it.
- **Microscopic constraints:** derived constraints with anomaly control. The lattice Schwinger term was inconclusive.
- **The admissible-operation class** that makes a redundancy gauge (WP11A/B principle).
- **Embeddability** of relational slices (needed for the HDA from path independence).
- **Supplied covariance** of the operator, measure and regulator, and a finite renormalised G (only induced shifts are compared).
- **Independent multipartite Regge valuations** in curved constrained sectors.
- **Hydrodynamic route:** the perfect-fluid control has a full-rank velocity Hessian and no primary constraints, so conservation laws are not gravitational constraints.

## 7. Publication recommendation

**No standalone manuscript yet.**
- **Established theory.** The gravitational results are the induced Einstein–Hilbert coefficient and its sign, matched generalised entropy with the Wald contact term, the 4D two-derivative structure with Ward identities, and the GR Newtonian limit and polarisations. All of these are calibrations of established induced-gravity and canonical-gravity theory: Sakharov; Vassilevich's heat-kernel coefficients; Larsen–Wilczek and Solodukhin on cones and nonminimal entropy; ADM; Hojman–Kuchař–Teitelboim (see [LITERATURE_AUDIT.md](LITERATURE_AUDIT.md)). They are correct and useful checks, but not new physics.
- **Not yet decisive.** The genuinely programme-specific items are the regulator diagnosis of WP10, protection vs gauge, the sector Petz identity and the three-metric calibration. They are not yet tied to a dynamical-geometry result that would make a coherent new physical claim.
- **When to write.** A manuscript becomes appropriate if the independent metric phase space and its constraints are obtained from relational structure, or if a rigorous obstruction to that step is proved.
- **Interim option.** Fold the regulator diagnosis and the optical-metric correction into a revised WP10 manuscript.

No submission or journal contact without explicit approval.
