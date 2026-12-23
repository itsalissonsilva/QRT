# WP10E — Microscopic dynamical geometry

28 November 2026.

**Code:** `code/induced_action.py`, `code/dynamics.py`.

**Results:** `induced_action.json`, `dynamics.json`.

## E.1 The principal model

On the cubic lattice (spacing 1, ħ = 1):

H = H_Q(q, p) + H_matter(φ, π; q) + H_int

- H_matter = Σ_x n_x[π_x²/(2m_x) + μ²m_xφ_x²/2] + Σ_ℓ n_ℓ J_ℓ(∇_ℓφ)²/2.
- H_Q = Σ_A p_A²/(2M_A) + U(q). This is **ultralocal**: no gradient, Einstein–Hilbert or Regge term is inserted.
- The geometric variables q = {m_x, J_ℓ, n_x} are couplings: site inertia, link stiffness and local clock rate. **No metric is declared.**
- H_int consists of the matter couplings to q contained in H_matter, plus a heavy matter species used as a localised source. It couples through n like all matter, H_s = n_{x₀}E_s.

## E.2 Reconstruction of g[q]

**Principal symbol.** At long wavelength the matter dispersion is ω² = n_x² G^{ab}(x) k_a k_b, with G^{ab}(x) = Σ_{ℓ∋x} J_ℓ e_ℓ^a e_ℓ^b/m_x. The characteristic cones are those of the optical metric:

g[q] = −n² dt² + (G⁻¹)_{ab} dx^a dx^b.

**What is operationally recoverable.**
- From arrivals alone, only the optical inverse metric n²G^{ab}, equivalently the covariant optical metric G⁻¹/n² (WP10A, A.4). (Corrected in WP11: an earlier version wrote G/n².)
- With a clock, n separately: the local frequency of a massive mode, ω = μ·n at k = 0.
- A uniform scale only with a standard.

The reconstruction is the WP10A tomography applied to this model. **Status: g[q] is reconstructed, not assumed.**

## E.3 Classification of q-changes

| Class | Example | Seen by arrivals? | Seen by modular data? | Seen by the induced action? |
|---|---|---|---|---|
| Optical (geometric) | conformal σ: m = e^{3σ}, J = e^{σ}; TT links | yes | yes (BW in optical coordinate) | yes |
| Clock (lapse) | n_x | only in the optical combination | yes | yes (no positive k² stiffness; numerically a₂ ≈ 0) |
| Impedance (non-geometric) | (m, J) → (λm, λJ) | **no** (principal symbol unchanged) | **yes**: BW deviates at mismatched interfaces (WP10C) | not as a gradient term |
| Dispersive (lattice-scale) | next-nearest-neighbour couplings | only as Finsler residual / uniform scale | weakly | O(k⁴) |
| Continuum diffeomorphism | δG = L_ξG | covariantly | — | **not a symmetry** of the lattice |

The last row is the decisive structural fact. Configurations of q related by a continuum diffeomorphism give unitarily inequivalent lattice dynamics. There is no gauge redundancy, so no constraints and no reduction of the propagating components.

## E.4 Born–Oppenheimer regime

When M_A ≫ (matter frequency scale)⁻² × (coupling derivatives), q is slow. Eliminating the matter adiabatically then gives:
- a static BO energy E_BO[q] = U(q) + E₀[q] + (adiabatic excitation energies);
- a BO kinetic metric M^BO_AB.

**Theorem E.1 (lapse concavity).** If H_matter depends linearly on a set of couplings n, as it does for the clock rate, then E₀[n] = min_ψ⟨ψ|H[n]|ψ⟩ is a minimum of linear functions, hence concave. It follows that Hess E₀ ⪯ 0, with equality along uniform rescaling (E₀ is homogeneous of degree 1).

*Numerical check:* the Hessian eigenvalues lie in [−0.120, −4×10⁻⁸] (1D, 64 sites). The 3D lapse kernel has e₂(0) = 0 exactly, a₂ = −6×10⁻⁵ (consistent with 0), and leading term −9.6×10⁻⁴ k̂⁴.

**Corollary (corrected in WP11).** Vacuum polarisation can only *soften* a clock-rate field. Since e₂(0) = 0 and e₂(k) ≤ 0, the quadratic-gradient coefficient obeys a₂ ≤ 0. The theorem does **not** imply a₂ = 0: the value a₂ ≈ −6×10⁻⁵ is a numerical finding for this lattice. A positive (Newtonian-sign) stiffness for an *independently propagating* lapse can only come from H_Q. This does not exclude a Newtonian limit in a constrained theory, where the lapse is a multiplier and the potential is fixed by a constraint (WP11G).

**Theorem E.2 (BO kinetic positivity).** The BO kinetic metric is

M^BO_AB = 2Σ_{n≠0} Re⟨0|∂_A H|n⟩⟨n|∂_B H|0⟩/(E_n − E₀)³.

It is a Gram matrix with positive weights, hence M^BO ⪰ 0. Written in ADM form, K_abK^ab − λK² is positive semidefinite only for λ ≤ 1/d (DeWitt supermetric). Therefore **λ_eff ≤ 1/3 in three dimensions for any positive-norm matter with a physical cutoff**.

*Numerical check:* λ_eff = −0.872 (nearest-neighbour) and −0.773 (improved regulator), against a continuum isotropic value of −1/2. GR requires λ = 1.

**Scope (corrected in WP11).** Theorem E.2 constrains *unconstrained* adiabatic kinetic terms of independent configuration variables. It does not exclude gravity in a positive-norm theory with gauge redundancy and constraints. There the indefinite DeWitt supermetric lives on the unreduced configuration space, the conformal and longitudinal directions are fixed by first-class constraints, and only the reduced (transverse-traceless) kinetic metric must be positive. WP11F gives the corrected analysis.

## E.5 Genuine backreaction

The lapse responds to a heavy matter excitation through the static BO equation (U₂ + Hess E₀)δn = −E_s e_{x₀}, in which the vacuum readjusts adiabatically. This is genuine backreaction: q is a dynamical variable solving its own BO equation, not a prescribed coupling change.

| U₂ | Stable | Weight of δn beyond 3 sites | Peak δn (BO / ultralocal) |
|---|---|---|---|
| 0.5 | yes | 0.11% | −2.28 / −2.00 |
| 0.2 | yes | 0.65% | −7.81 / −5.00 |
| 0.24 (≈ 2 × the largest \|Hess E₀\| eigenvalue) | yes | 0.30% | −5.81 / −4.15 |

**Result.** Backreaction is real and softens the response, but it is a **contact response** confined to a few lattice spacings, with no long-range tail. This follows from Theorem E.1 together with the absence of a k² term.

## E.6 Status

- **Achieved:** a principal model with q not declared to be a metric; g[q] reconstructed from the matter principal symbol; a classification of q-changes; a controlled BO regime; and genuine backreaction computed exactly.
- **Not achieved:** a q-dynamics whose induced geometry obeys Einstein-like equations. The two theorems above show why in this model class:
  1. vacuum polarisation cannot stiffen the lapse;
  2. BO kinetic terms cannot reach λ = 1.

  Lattice diffeomorphism non-invariance supplies no constraints.
