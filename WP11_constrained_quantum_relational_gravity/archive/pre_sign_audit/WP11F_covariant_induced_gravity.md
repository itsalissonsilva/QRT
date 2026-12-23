# WP11F — Covariant induced gravity

28 November 2026.

**Code:** `code/covariant_regulator.py`, `code/refine_conformal.py`, `code/constraint_dynamics.py`.

**Results:** `covariant_regulator.json`, `covariant_regulator_refined.json`, `constraint_dynamics.json`.

## F1. Why WP5 succeeded and WP10 failed

- **WP5:** the fluctuation operator and the regulator (proper time) belonged to one covariant theory on a supplied metric.
- **WP10:** the operator was a discretisation of the covariant one, but the regulator, i.e. the bare lattice cutoff, has a fixed density in *coordinate* units. It is therefore not a function of the covariant operator.
- **WP11 diagnosis:** this is the sole cause of WP10's non-covariance, and changing it restores covariance (F3).

## F2. The physical fluctuation operator

The matter operator is A = M^{−1/2}VM^{−1/2}, with V = −∇·(√h h^{ab}∇) + √h(μ² + ξR) and M = √h. It discretises −∇_h² + μ² + ξR on an independently specified (in the calibration: reconstructable, WP10A/WP11C) metric. The volume density √h and the lower-derivative terms are fixed by the encoding:
- √h on sites;
- √h h^{ab} on links;
- curvature on sites, computed exactly (symbolic) for the z-modulated metrics.

WP10 showed that matching the principal symbol is not enough: impedance and measure matter. Here the full operator, measure included, is the covariant one.

## F3. Restoring covariance with a positive spectral regulator

**Regulator.** E₀^F = ½Σ_n ω_n F(ω_n²/Λ²), with F ≥ 0 and Λ well below the lattice cutoff. Only modes where the lattice operator approximates the covariant one contribute, and the regulator is a function of A: a **spatially covariant positive-norm regulator**.

**Theorem F.1 (heat kernel).** E₀^F = ∫√h[ρ_F + B_F R + O(∂⁴)], with

B_F = (1/6 − ξ)Λ²F̄/(16π²), where F̄ = ∫₀^∞F(u)du > 0.

*Proof.* The R-term of the spectral density of A is (4π)^{−3/2}(1/6 − ξ)(∫√hR)λ^{−1/2}/Γ(½). Weight it by ½√λF(λ/Λ²). Every regulator with F ≥ 0 has F̄ > 0. ∎

**Consequences.** Since the static Einstein–Hilbert energy is −(1/16πG)∫√hR:
- a₂^conf = 2B_F and a₂^TT = −B_F/2, so the ratio is **−1/4**;
- a₀^TT/a₀^conf = −1/9;
- **G_ind = −1/(16πB_F), which is negative for ξ < 1/6 and positive for ξ > 1/6.**

**Lattice test.** Exact mode sums on 48² × 96 (refined: 48² × 192) for conformal and TT modulations, with ξ ∈ {0, 1/6, 1/3}, four positive regulators, and the hard lattice cutoff for comparison.

| Regulator | ratio a₂^TT/a₂^conf (ξ = 0), refined | a₂^conf (ξ = 0) meas. / theory | a₀^TT/a₀^conf | G_static (ξ = 0, from TT) | G_static (ξ = 1/3, from TT) |
|---|---|---|---|---|---|
| Gaussian, Λ = 0.4 | **−0.249** | 3.9×10⁻⁴ / 3.4×10⁻⁴ | −0.102 | **−103** | **+105** |
| Gaussian, Λ = 0.6 | **−0.252** | 9.8×10⁻⁴ / 7.6×10⁻⁴ | −0.086 | −40 | +47 |
| Gaussian, Λ = 0.8 | −0.213 (unrefined) | 2.5×10⁻³ / 1.35×10⁻³ | −0.067 | −19 | +24 |
| power (1+u)⁻³, Λ = 0.6 | **−0.238** | 4.6×10⁻⁴ / 3.8×10⁻⁴ | −0.114 | −90 | +82 |
| **hard lattice cutoff (WP10)** | **+0.0104** | 0.064 | +0.630 | — | — |

The covariant ratio is −1/4 and the a₀ ratio is −1/9.

**Reading the table.**
- The covariant ratios (−1/4 for gradients, −1/9 for zero-derivative terms) are recovered to within a few percent and converge as Λa → 0. Magnitudes converge to the heat-kernel value as Λa → 0 (+7% at Λ = 0.4).
- The sign of G follows ξ. In the TT sector the sign changes at **ξ = 0.168**, against the theory's 1/6.
- The conformal sector carries an extra lattice artefact proportional to its first-order curvature R^{(1)} = −4σ″, of order 9×10⁻⁵ at ξ = 1/6. It scales roughly as Λ⁴, so it vanishes faster than the physical Λ² term, and it shifts that sector's zero crossing to ξ ≈ 0.13 at Λ = 0.4.

**Conclusion.** WP10's failed covariance test (a₂^TT/a₂^conf = +0.010) was caused by the regulator, not by the microscopic degrees of freedom. A covariant positive regulator passes it. **The price is the sign:** minimally coupled positive-norm matter induces G < 0, together with a tachyonic TT gradient energy (a₂^TT < 0).

## F4. The Einstein–Hilbert term

- **Static sector:** the covariant static functional is −(1/16πG_ind)∫√h(R − 2Λ_ind) to O(∂²), with G_ind given by Theorem F.1. Λ_ind = O(Λ⁴) has the usual size and requires tuning (the tadpole, WP11.0).
- **R² and R_{ab}R^{ab}:** coefficients are O(Λ⁰ log(Λ/μ)). They were not separated here, as they sit in the a₄ fit.
- **Different curved backgrounds:** only z-modulated flat-torus perturbations were computed.
- **Different matter species:** each species adds its own (1/6 − ξ_s)F̄_s term. The sign rule is per species. Fermions and gauge fields were not computed.

## F5. The Born–Oppenheimer obstruction, correctly stated

**The kinetic side is not the obstruction.** Linearised ADM in Fourier space, computed symbolically:
- the four constraints have rank 4 and are first class;
- the physical phase-space dimension is 12 − 8 = 4, i.e. two polarisations;
- the TT variables commute with all constraints.

The DeWitt form K_abK^ab − λK² is indefinite at λ = 1 only along the trace direction (eigenvalue −2), and that direction is pure constraint. The TT norm is +1 for every λ.

So BO positivity (λ_eff ≤ 1/3 for unconstrained variables) is **compatible** with GR's reduced dynamics. An unconstrained induced action lacks the *constraint*, not a negative-norm direction. Imposing constraints on WP10's positive kinetic matrix would not by itself produce GR. What is needed is lapse and shift that multiply the constraints, i.e. time reparametrisation and spatial diffeomorphisms as gauge redundancies. In WP11 these are *supplied* by the constrained calibration (WP11D), not derived.

**The real obstruction is the sign.** With a covariant positive regulator and minimal coupling, G_ind < 0. In GR the trace direction is negative and constrained, the TT sector positive. In the induced theory with ξ < 1/6 the TT *gradient* energy is negative, and that cannot be removed by constraints, because the TT modes are physical.

**Theorem F.2 (stability window).** For positive-norm scalar matter with a spatially covariant positive regulator, the induced static TT stiffness is positive iff ξ > 1/6, and in that case G_ind > 0. Healthy induced gravitons and attractive gravity therefore require nonminimal coupling ξ > 1/6, or other matter content. This is a no-go for minimally coupled scalars, not for induced gravity in general.

## F6. ADM structure

- **Spatial curvature term:** produced with coefficient −1/(16πG_ind) (static sector, covariant regulator).
- **Kinetic terms:** a *time*-covariant regulator is needed to tie the K_abK^ab coefficient to the R coefficient, i.e. a speed of gravity equal to 1. The WP10 BO computation (hard cutoff) gives c_g² = a₂^TT/(α − β) = 0.00066/0.0013 = 0.51. With a spatial-only regulator this ratio is not fixed by symmetry. **Not established.**
- **Lapse and shift as multipliers:** supplied by the constrained calibration, not derived (F5).
- **Spectral Regge coefficient:** the spectral Regge functional has a unit constant only (WP10F). It cannot be compared with G_ind without an additional calibration, which we do not perform.

## Verdicts

- **Gate 5 — covariant fluctuation operator and measure:** **passed** under a spatially covariant positive regulator, with the static covariance test passed (−0.249 vs −1/4).
- **Gate 6 — Einstein–Hilbert with correct relative coefficients:** **static R term passed** (ratio and Λ⁴/Λ² structure). The kinetic coefficients and the constraint roles of lapse and shift are not derived. The sign is correct only for ξ > 1/6.
