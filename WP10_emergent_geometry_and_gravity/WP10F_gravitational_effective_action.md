# WP10F — Gravitational effective action

28 November 2026.

**Code:** `code/induced_action.py`.

**Results:** `induced_action.json` (sections `sectors`, `covariance_test`, `bo_kinetic`, `newton_constants`, `regulator_improved`, `regulator_dependence`).

## F.1 Effective action and measure

Γ[q] = I_bare[q] + ½ Tr log L[q] (Euclidean), where L[q] = m_x ∂_τ² + V[q].

For static q, Γ = β(U[q] + E₀[q]) with E₀ = ½Σω.

**Measure.** The matter measure ∏dφ_x and the canonical measure ∏d(√m_x φ_x) differ by a local Jacobian, β·Σ_x f(m_x) times a time-cutoff constant. This affects only the **zero-derivative coefficient a₀**. Gradient coefficients (a₂, a₄) are measure-independent at this order. Every a₀ quoted below is therefore defined up to the choice of local counterterm in U.

## F.2 Derivative expansion (exact lattice mode sums)

**Method.** E₀ is computed for z-modulated q = q̄ + εc(z), separating transverse momenta. The second-order coefficient is e₂(k) = [E₀(+ε) + E₀(−ε) − 2E₀(0)]/(2ε²V⟨c²⟩), fitted to a₀ + a₂k̂² + a₄k̂⁴ (L = 32, N_z = 64, μ² = 0.01). The finite-size check at L = 48, N_z = 96 changes a₂ by 0.3% (conformal) and 0.5% (TT).

| Sector | a₀ | a₂ | a₄ | Covariant prediction |
|---|---|---|---|---|
| conformal (m = e^{3σ}, J = e^{σ}) | 0.5975 | **+0.0638** | +0.0011 | a₀ = 9ρ/2 = 5.377; a₂ = 2B |
| TT (h_xx = −h_yy) | 0.3767 | **+0.00066** | −0.00006 | a₀ = −ρ/2 = −0.597; a₂ = −B/2 |
| lapse (H = Σnh, n = 1 + h) | 0 (exact) | −0.00006 (≈ 0) | −0.00096 | 0 identically (E linear in N) |

The vacuum energy density is ρ = E₀/V = 1.1949 per site.

**Covariance test.**
- A diffeomorphism-invariant E₀ = ∫√h(ρ + BR + …) forces a₂^TT/a₂^conf = −1/4. The lattice gives **+0.0103** (nearest-neighbour) and **+0.0132** (improved): the wrong sign.
- The zero-derivative coefficients violate the covariant pattern as well: a₀^TT > 0 is a positive **mass for the TT mode**, where covariance would give −ρ/2 from √h.
- **No covariant action, Einstein–Hilbert or otherwise, reproduces the induced static functional.** Λ, the EH sign, the Lorentz-violating terms and the extra modes are each determined separately below.

**Λ.** ρ ∼ O(1) in cutoff units, and it cannot be separated from the measure counterterm.

**Einstein–Hilbert sign and coefficient.**
- Identified through the TT sector: E ⊃ (1/64πG)∫(∂h)², giving G_TT = 1/(32πa₂^TT) = **15.08** (nearest-neighbour) and 12.41 (improved), in lattice units.
- Identified through the conformal sector: E ⊃ −(1/8πG)∫(∇σ)², giving G_conf = −1/(8πa₂^conf) = **−0.62** and −0.66. This is negative.

The two identifications disagree in sign and by a factor of about 24. The EH coefficient is not defined.

**R² and higher.** |a₄| ≪ a₂ in the conformal sector. The lapse sector's leading term is −k⁴, a negative (destabilising) higher-derivative term.

**Lorentz violation.** λ_eff ≠ 1 (F.4). The lapse is not a Lagrange multiplier. The lattice rest frame is preferred.

**Extra modes.** Every component of q propagates (F.5).

## F.3 Comparison with the spectral Regge functional

The WP9/WP10B identity 2π𝒮 = Σℓε is an identity between valuations. Its only constant is the wire calibration κ (= 2 in 3D, fixed by pairs), which is a unit conversion, not a coupling.

For the induced Γ to coincide with κ′·Σℓε, Γ would have to be of Regge form, and hence covariant in the continuum limit. F.2 shows it is not. **No single κ relates them, and "G_spectral" is not defined.** WP10G records this as one of the four constants.

## F.4 ADM kinetic terms

The BO kinetic metric for homogeneous slow link modulations is M_ab = (1/V)Σ_k s_a s_b/(32ω_k⁵), with α = M_aa and β = M_{a≠b}. Matching it to K_abK^ab − λK² gives λ_eff = −β/(α − β).

| Regulator | α | β | Eigenvalues | λ_eff |
|---|---|---|---|---|
| nearest-neighbour | 2.428×10⁻³ | 1.131×10⁻³ | (1.30, 1.30, 4.69)×10⁻³ | **−0.872** |
| improved (J₂ = −1/12) | — | — | positive | −0.773 |
| continuum isotropic | — | — | — | −0.5 |

GR has λ = 1. Theorem E.2 forbids λ > 1/3 for BO kinetic terms.

**Lapse and shift.**
- The lapse has its own bare kinetic term and a non-vanishing (−k⁴) induced energy, so it is not a constraint multiplier.
- The principal model has no shift. The moving-medium extension (WP10D) introduces one as a coupling, but its induced action was not computed.
- **No Hamiltonian or momentum constraints arise.**

## F.5 Equations of motion and the span of metric variations

Linearised: (M_A^tot ω² − U″ − a₀ − a₂k̂² − …)δq_A = −J_A(k), with M^tot = M^bare + M^BO ⪰ 0. Each component is an independent, generically massive, positive-kinetic field.

**Span.**
- With axis links, a site mass and a lapse, q has 5 components per site. Adding face-diagonal links (needed for off-diagonal G^{ab}) brings the count to 11.
- Metric variations (6 spatial components plus the lapse) are all realised. The q-space is **over-complete**, containing non-geometric (impedance and dispersive) directions.
- Spatial diffeomorphisms are not redundancies, so "modulo gauge" does not apply: the would-be gauge directions are physical, massive modes.

## F.6 Status

- **Achieved:** an exact induced effective action of the coupling field at a physical regulator, with Λ, both EH-like coefficients, higher terms, the ADM λ and the measure dependence computed and tested against covariance.
- **The decisive negative result:** the induced action is **not** generally covariant (wrong-sign TT/conformal ratio, positive TT mass, λ_eff ≤ 1/3, a clock rate without stiffness). Both of the checked regulators give the same signs.
