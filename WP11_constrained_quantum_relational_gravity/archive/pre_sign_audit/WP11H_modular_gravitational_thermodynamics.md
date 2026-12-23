# WP11H — Modular gravitational thermodynamics

28 November 2026.

**Code:** `code/thermo_consistency.py`, `code/protected_algebras.py`.

**Results:** `thermo_consistency.json`.

## H1. Physical regional entropy

For a gauge-invariant regional algebra 𝒜_R = ⊕_q M_{d_q} ⊗ 1_{m_q}, the algebraic entropy is

S(ρ, 𝒜_R) = H({p_q}) + Σ_q p_q S(ρ_q),

i.e. superselection (Shannon) plus sector terms, with the trace normalised on each block.

The extended Hilbert space entropy adds edge terms Σ_q p_q log d_q^{edge}, depending on the boundary prescription (Casini–Huerta–Rosabal; Donnelly–Wall). For scalar matter in the constrained calibration the algebra is a factor, so S is the ordinary entanglement entropy.

**Generalised entropy** adds the gravitational (area) and Wald contact terms. These must be distinguished from ordinary matter entropy (retained from WP5).

## H2. Replica response from the same measure

The replica identity S = (n∂_n − 1)Γ(n)|_{n=1} requires a regulated *Euclidean* action on the cone. The spatially covariant positive spectral regulator of WP11F regulates *energies* (the static functional), **not the state**: it does not change the mode functions, so the entanglement of the ground state is unaffected by F.

A common-measure replica calculation therefore needs a regulator acting on both. Either:
- a covariant 4D Euclidean regulator (proper time or Pauli–Villars, as in the WP5 benchmark), or
- a covariant lattice (proper-density random lattice).

Neither was constructed in the positive-norm constrained model. **G_entropy in the common positive measure is not computed.** We do not manufacture a number.

## H3. What can be decided: the slope theorem

**Theorem H.1.** Assume positive spectral regulators and nonminimal coupling ξ.
- *Action side:* 1/(4G_ind) = −4πB_F = (ξ − 1/6)·Λ²F̄/(4π), so d(1/4G_ind)/dξ = Λ²F̄/(4π) = **+2π⟨φ²⟩_F**. The last equality is exact by the heat kernel: ⟨φ²⟩_F = Λ²F̄/(8π²).
- *Entropy side:* the Wald contact term gives S_gen/A = s_ent − 2πξ⟨φ²⟩, so dS_gen/dξ = **−2π⟨φ²⟩**.

The slopes are equal in magnitude and opposite in sign.

**Corollary H.2.** If s_ent takes its heat-kernel value (2π/6)⟨φ²⟩, then **S_gen = −A/(4G_ind)** identically. The magnitude agrees; the sign is reversed. No choice of ξ gives both G_ind > 0 and S_gen = +A/(4G_ind) under positive spectral regulators.

**Numerical confirmation** (same weights, flat lattice):

| Regulator | d(1/4G)/dξ measured (TT) | theory | 2π⟨φ²⟩_F (lattice) | theory/2π⟨φ²⟩ |
|---|---|---|---|---|
| Gaussian, Λ = 0.4 | +0.0145 | +0.0127 | 0.0112 | 1.14 |
| Gaussian, Λ = 0.6 | +0.0346 | +0.0286 | 0.0279 | 1.03 |
| power, Λ = 0.6 | +0.0175 | +0.0143 | 0.0133 | 1.08 |

In the WP5 proper-time benchmark, both slopes equal −J/(8π): consistent.

**Interpretation.**
- The WP5 action–entropy correspondence relies on a regulator whose spectral weight is **not positive**: proper-time subtraction, equivalently Pauli–Villars ghosts.
- A positive-norm physical cutoff reverses the relative sign.
- This is the thermodynamic face of Theorem F.1, and it is the central obstruction identified by WP11.

## H4. Modular energy and local horizons

**Calibration.** In the constrained 1+1 calibration, the half-line vacuum modular Hamiltonian is 2π times the normal deformation generator with linear lapse (BW; lattice verification < 1% near the cut, WP10C).
- The boost vector is the lapse profile.
- The normalisation is the BW 2π (calibrated).
- The clock is the unit lapse of the slice.

**Not achieved:**
- local causal horizons in a dynamical geometry;
- 3+1 modular boosts;
- modular energy fluxes for curved backgrounds.

## H5. Jacobson's route

| Ingredient | Status |
|---|---|
| Entanglement first law δS = δ⟨K⟩ | exact |
| BW modular energy | calibration |
| Universal area density η = 1/(4G) | **fails in sign** for positive regulators (H.2) |

The Clausius route therefore yields Einstein's equation with the wrong-sign coupling, or requires ξ > 1/6, where the generalised entropy density is negative. No independent matter–curvature relation is derived.

## H6. Comparison of couplings

| Coupling | Definition | Value (Gaussian, Λ = 0.4) | Independent? |
|---|---|---|---|
| G_action | 1/(32πa₂^TT), covariant regulator | −103 (ξ = 0); +105 (ξ = 1/3) | yes |
| G_response | Newtonian constraint, same coefficient | same as G_action | **no** (tied) |
| G_entropy | common positive measure | **not computed** (state not regulated by F) | — |
| −A/(4 G_entropy,gen) vs 1/(4G_action) | slope theorem | magnitudes equal to 3–14% | yes (ξ-slopes) |
| G_spectral | spectral Regge functional | undefined (unit constant only) | — |

## Verdict for Gate 9

**Not passed.** The common-measure correspondence of WP5 is not recovered with positive-norm regulators. It is recovered *up to sign* (Corollary H.2), and the sign is fixed by the positivity of the spectral weight. This is a precise, diagnosed obstruction.
