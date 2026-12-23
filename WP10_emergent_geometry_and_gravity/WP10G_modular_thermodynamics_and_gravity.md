# WP10G — Modular thermodynamics and gravity

28 November 2026.

**Code:** `code/replica.py`, `code/induced_action.py`, `code/modular.py`.

**Results:** `replica.json`, `induced_action.json`, `modular.json`.

## G.1 The WP5 induced-gravity benchmark (retained)

WP5D–E established a benchmark. For a minimally coupled relativistic scalar on a supplied background, with one covariant regulator (heat kernel and conical replica), the induced curvature coefficient and the generalised-entropy area coefficient match. Nonminimal coupling (ξ ≠ 0) requires contact terms.

This benchmark is retained unchanged. Its premise is a covariant regulator on a given metric. WP10 tests what happens when the regulator is a physical lattice and the metric is a reconstruction of couplings.

## G.2 Replica partition functions in the principal model

Z_n/Z₁ⁿ = Tr ρ_Aⁿ for the half-space vacuum, computed exactly from the symplectic spectra of the transverse-momentum blocks (`replica.json`). Area coefficients, per unit lattice area:

| Regulator | s₁ | s₂ | s₃ | G_entropy = 1/(4s₁) |
|---|---|---|---|---|
| nearest-neighbour | 0.02387 | 0.00820 | 0.00621 | **10.47** |
| improved | 0.02726 | 0.00965 | 0.00731 | 9.17 |

**Exact invariance (Proposition G.1).** A canonical rescaling φ → √λ φ shows that (m, J) → λ(m, J) leaves X_AP_A invariant, and so does the speed rescaling V → μV. Every Rényi entropy is therefore unchanged. *Numerical check:* deviation 4×10⁻¹⁴.

**Consequence.** Consider a uniform conformal change of q. It multiplies the reconstructed proper area of the entangling surface by e^{2c} but leaves S unchanged. So S = A_proper/(4G) holds only with G ∝ e^{2c}: the entropic Newton constant is a **field** set by the proper lattice spacing (Brans–Dicke-like), not a constant of the effective geometry. The induced-action constants scale the same way, so their ratio is invariant.

## G.3 Modular energy and stress tensor

The exact Gaussian modular Hamiltonian of a half-chain, computed at 200-digit precision, is local: 1–5% off-diagonal weight in K_π. Its inverse-temperature profile equals 2π × (operational optical distance), in the BCFT form for a chain with walls (WP10C).

The modular energy ⟨K⟩ is therefore the boost energy 2π∫u T₀₀ in the reconstructed optical geometry. This is derived, not inserted: only the 2π normalisation is calibrated.

The stress tensor T₀₀ is the local matter energy density h_x. The spatial components follow from the response of H to J_ℓ, i.e. T^{ab} ∝ ∂H/∂G_ab.

## G.4 The Jacobson Clausius route

The route needs four ingredients:
1. local Rindler horizons in an emergent Lorentzian geometry;
2. δQ equal to the boost-energy flux, i.e. BW;
3. S = ηA_proper with universal η;
4. the first law δS = δ⟨K⟩.

| Ingredient | Status in the principal model |
|---|---|
| (4) first law | exact (identity for any state) |
| (2) BW | verified for impedance-matched media in 1+1 (≤ 2% median); fails at impedance mismatch |
| (1) local horizons | only within an impedance-matched optical sector; no dynamical horizons |
| (3) η universal | **fails**: η ∝ e^{−2σ} (G.2); η is regulator-dependent (s₁ changes 14% between regulators) |

**Conclusion.** The Clausius route cannot be completed. Even if it could, it would yield equations for a metric whose "G" is a field.

## G.5 Four Newton constants, no cross-calibration

| Constant | Definition (independent observable) | Nearest-neighbour | Improved |
|---|---|---|---|
| G_spectral | coefficient of the spectral Regge functional as an action | **undefined** (F.3) | undefined |
| G_action (TT) | 1/(32πa₂^TT), static TT stiffness | 15.08 | 12.41 |
| G_action (conformal) | −1/(8πa₂^conf), static conformal stiffness | **−0.62** | −0.66 |
| G_entropy | 1/(4s₁), half-space area law | 10.47 | 9.17 |
| G_response | 1/(4πa₂^conf), tuned conformal point source | 1.25 (same a₂ as G_conf: not independent) | — |

**Ratios.**
- G_TT/G_entropy = 1.44 (nearest-neighbour) and 1.35 (improved). Same order of magnitude, but not equal, and regulator-dependent.
- G_conf has the opposite sign.
- G_response is tied to G_conf by construction and is not an independent prediction.
- Nothing is calibrated to anything else. The equality G_spectral = G_action = G_entropy = G_response **fails**.

## G.6 Status

- **Achieved:**
  - replica partition functions and Rényi area coefficients in the new model;
  - an exact invariance theorem for the area term;
  - a derived (BW) modular energy in an operational optical coordinate;
  - a full, uncalibrated comparison of four Newton-like constants.
- **Negative:** no consistent G exists. The entropic and TT constants agree to within a factor of 1.4 but differ in principle, because the induced action is not covariant.
