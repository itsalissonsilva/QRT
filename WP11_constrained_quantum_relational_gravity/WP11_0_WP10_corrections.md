# WP11.0 — Corrections to WP10

28 November 2026.

**Code:** `code/wp10_corrections.py`.

**Results:** `results/wp10_corrections.json`.

The WP10 reports have been edited in place where the text was wrong; each such edit is marked "corrected in WP11".

| # | Issue | Resolution |
|---|---|---|
| 1 | Optical inverse metric | For ω² = n²G^{ab}k_ak_b, the eikonal n²G^{ab}∂_aa∂_ba = 1 means arrival tomography recovers the **inverse optical metric n²G^{ab} = v²h^{−1}** (covariant form h/v²). WP10A §A.4, WP10E §E.2, the WP10 synthesis, the ledger and the WP10 manuscript (Prop. 3.1) wrote the inverse incorrectly (v^{−2}h^{−1}, G/n²). All are now corrected. The degeneracy statement (lapse vs spatial conformal factor at fixed h/v²) was right. |
| 2 | Concavity and the k² term | Theorem E.1 gives Hess E₀ ⪯ 0 and e₂(0) = 0, hence a₂ ≤ 0. It does **not** imply a₂ = 0. The value a₂ ≈ −6×10⁻⁵ is numerical. WP10E's corollary and table, and the WP10H weak-field table, are reworded. |
| 3 | Scope of BO positivity | Theorem E.2 constrains unconstrained adiabatic kinetic terms. With first-class constraints, the indefinite DeWitt direction (trace) is pure constraint and the reduced TT kinetic metric is positive for every λ (WP11G, `constraint_dynamics.py`). BO positivity does **not** exclude gravity in a constrained positive-norm theory. WP10E now carries a scope note. |
| 4 | Large lapse perturbations | WP10 used E_s = 1, giving δn = −7.8 and a negative lapse: outside any controlled regime. **Replaced** by the full nonlinear BO minimisation with exact E₀[n], see below. |
| 5 | Local Regge "spectral" valuations | WP10B's V₁ values were computed from reconstructed edge lengths. They are **not** independently measured multipartite spectral valuations. WP10 Level II is downgraded to "geometric valuations from operational lengths". Independent multipartite wall valuations in curved 3D remain open (WP11E). |
| 6 | Commutators vs Choi-type influence | Controlled Gaussian extension, see below. |
| 7 | Near-cut modular agreement | It establishes the BW temperature profile in an operational coordinate. It does **not** establish Lorentz boosts as symmetries, nor half-sided modular inclusions, nor common standardness. WP11E §E5 states what is and is not implied. |
| 8 | Microscopic vs emergent gauge symmetry | The absence of microscopic diffeomorphism invariance does not exclude emergent low-energy gauge symmetry. The WP10 obstruction is sharper: **the regulator density fixed in coordinate units breaks it at the same order as the induced EH term**. With a spatially covariant regulator, covariance of the static functional is restored (WP11F). |
| 9 | Placeholders and modular conclusions | WP10C and the WP10 synthesis were completed before WP11. The WP10C verdict is: compatible geometry for slowly varying, impedance-matched media; failure at lattice-scale gradients; impedance is visible to modular data. |
| 10 | Exact vs approximate | See the classification table at the end of this file. |

## Item 4 — Weak-source lapse response

**The tadpole.** The vacuum energy ⟨h_x⟩ = 0.64 per site is a *linear* source for the lapse. Without a bare linear term in U(n), n = 1 is not an equilibrium. A tadpole-cancelling term −⟨h⟩Σ(n − 1) must be included. This is an explicit cosmological-constant-type tuning, not a derived result.

**Nonlinear BO solution.** N = 64, U₂ = 0.2, exact E₀[n] with Hellmann–Feynman gradients (checked against finite differences to 2×10⁻⁹):

| E_s | Peak δn (nonlinear) | Peak δn (linear) | Nonlinearity | Weight beyond 3 sites |
|---|---|---|---|---|
| 10⁻⁴ | −7.807×10⁻⁴ | −7.807×10⁻⁴ | 4×10⁻⁵ | 0.65% |
| 10⁻³ | −7.83×10⁻³ | −7.81×10⁻³ | 0.3% | 0.65% |
| 10⁻² | −0.0809 | −0.0781 | 3.7% | 0.65% |
| 10⁻¹ | hits the bound n ≥ 0.5 | −0.78 | — | — |

**Conclusions.**
- The linear-response kernel is controlled for E_s ≲ 10⁻². The WP10 qualitative conclusion (contact response, no tail) stands.
- The WP10 profile amplitudes at E_s = 1 are discarded.

## Item 6 — Gaussian extension of Choi-type influence

For a Gaussian chain, consider an energy-constrained erasure of site c: its mode is replaced by an uncorrelated Gaussian state with the same local moments.

**Exact structure.** The perturbation of site x's covariance at time t is linear in the propagators G_xc(t) = ⟨[φ_x(t), π_c]⟩/i and Ġ_xc(t), and in the removed correlations.

**Influence measure.** The relative entropy between the two reduced Gaussian states (α = 1, computed in closed form) is quadratic in them at weak influence. Petz-2 is not robust here: it is unstable under Fock truncation for these states, so it is not used.

| Distance | Peak time of influence | Peak time of kernel envelope | Correlation |
|---|---|---|---|
| 6 | 8.75 | 8.25 | 0.94 |
| 10 | 12.75 | 12.5 | 0.96 |
| 14 | 16.75 | 16.75 | 0.98 |

**Proposition 0.1.** For Gaussian dynamics and energy-constrained Gaussian erasure, Choi-type spectral influence at α = 1 is a quadratic form in the commutator kernel and its time derivative, up to cubic corrections. Commutator arrival times are therefore arrival times of a genuine spectral influence.

The finite-dimensional Petz–JV identity itself is not extended to infinite dimensions here.

## Item 10 — Exact vs approximate (WP10 and WP11)

| Status | Results |
|---|---|
| **Exact lattice computations** | WP10 induced E₀ coefficients (finite L, then extrapolated); WP10 BO Hessian; WP10 modular Hamiltonians (320 digits); WP11 protected algebras; WP11 constraint brackets (quadratic forms); WP11 linearised-constraint counting (symbolic) |
| **Controlled approximations** | derivative-expansion fits of e₂(k) (fit window k ≪ Λ); linear-response weak field (validated above); BO adiabatic kinetic terms (adiabatic order) |
| **Continuum statements** | heat-kernel coefficients (Thm F.1); HKT uniqueness (cited, conditional); BCFT modular profiles (cited) |
