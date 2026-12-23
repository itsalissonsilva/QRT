# WP7D — Relativistic continuum, universality and modular consistency

28 November 2026. Manuscript §6 and Appendix B. Code: [dirac.py](../07-continuum/dirac.py), [universality.py](../07-continuum/universality.py).

## D1. Causal structure from influence

Events are (port, step) pairs. One-step influence generates a reflexive–transitive closure. Causal consistency (Q6) and step indexing make it antisymmetric, so it is a partial order.

The causal order is **derived** from dynamics plus interfaces. One-step influence itself is not an order (WP7B §B3).

For quantum cellular automata with radius r, the light cones are exact. **The cells, the graph and the time calibration are supplied.**

Port adjacency is recovered from transition weights w_ij = ½‖P_i U P_j‖²_F. These are sums of squares, so cancellation cannot hide influence. Results:

| Case | Degree per port |
|---|---|
| Physical walk, after random relabelling and global conjugation | 2 (invariance 2e-15) |
| Haar control | 11 |

## D2. Dirac walk (Theorem 6.2) [P,N]

The walk is U_a(k) = e^{−imaX} e^{−ikaZ}, with continuum Hamiltonian h = mX + kZ.

- **Error bound.** ‖(U_aⁿ − e^{−ith}) 1_{|k|≤K}‖ ≤ ta|m|K, obtained from a double Duhamel expansion and telescoping.
- **Dispersion.** cos(aE) = cos(am) cos(ak), so E² = m² + k² − a²m²k²/3 + O(a⁴).
- **Vacuum.** Covariances converge on each band; smeared quasifree polynomials converge to the free Dirac vacuum.
- **Causal support.** Exact.

**Supplied inputs (stated explicitly).**

- Adjacency (cells and neighbours).
- Directions: two components shifted oppositely.
- The coin.
- **Time calibration t = na.**
- No boost symmetry is imposed at finite a.

Independent code (matrix logarithm instead of the WP6 arctan formula) reproduces every WP6 number to all printed digits:

| a | Evolution error | Bound | Vacuum projector | Held-out boost | Mass shell |
|---|---|---|---|---|---|
| 0.2 | 0.119145 | 0.56 | 0.0668180 | 0.226307 | 0.0264495 |
| 0.025 | 0.0146961 | 0.07 | 0.00826020 | 0.0261323 | 0.000408410 |

The exact dispersion residual is ≤ 2.2e-16.

## D3. Species universality

**Prescription (fixed before computing).** c_i(μ) is the ratio of the spatial to the temporal coefficient of the 1PI two-point function at Euclidean scale μ, equivalently the dispersion slope at |p| ~ μ.

1. **Free walks (Proposition 6.3).** Shift speeds 1 and 2 give a residual that tends to 3.4559. Finite speed does not force a common metric.
2. **Exact negative result in 1+1 dimensions (Proposition 6.4) [P,N].**
   - Model: Gaussian two-species bosonised forward scattering, H = ½∫[Π² + (∂φ)ᵀ N ∂φ].
   - The couplings are exactly marginal, and the velocities u±² = eig(N) do not flow.
   - There is one cone iff v1 = v2 and g = 0. An interaction *splits* equal velocities: u±² = v² ± g.
   - A lattice check agrees to 1e-14.
   - This is a known physical phenomenon (spin–charge separation).
3. **One loop in 3+1 dimensions, Yukawa (Theorem 6.5) [P at one loop; N].**
   - Closed-form coefficients: a(r) = 1/(4π²v³r(1+r)²) and b(r) = (2r+1)/(12π²v³r(1+r)²).
   - Fermion flow: d ln v/dL = (g²/v³)(r − 1)/(6π² r(1+r)²).
   - Scalar flow: d ln c/dL = (g²/(8π²v³))(1/r² − 1).
   - Mismatch: dδ/dL = −(7/24π²)(g²/v³) δ.
   - With β_g = 5g³/16π² (standard), δ ∝ (1 + 5g₀²L/8π²)^{−7/15}.
   - Lorentz-invariant checks: a(1) = b(1) = 2γ_ψ = 1/16π², and the scalar coefficient equals 2γ_φ = 1/4π². Quadrature agrees with the closed forms to 7e-18.

**Quantitative verdict.** Over 19 decades (L = 43.7), δ falls from 0.182 to:

| g₀² | δ at L = 43.7 |
|---|---|
| 0.5 | 0.130 |
| 2 | 0.086 |

Universality is a **conditional, logarithmically slow** infrared attractor:

- it needs shared marginal couplings among all species;
- it does not predict the common value;
- it stops below the particle masses;
- it is fine-tuning-prone (Collins et al.);
- it fails exactly in 1+1 Gaussian models.

It is **not** the equivalence principle. This is consistent with Chadha–Nielsen, Anber–Donoghue and Roy–Juričić–Herbut (verified bibliographically and at abstract level in WP7). No priority is claimed.

## D4. Modular reconstruction: a conditional consistency test (§6.4)

The half-sided modular inclusion (HSMI) theorem (Wiesbrock; Araki–Zsidó; Borchers) is stated only as a conditional result. Three constraints apply:

1. **Finite dimension.** A bounded generator with the HSMI scaling must vanish.
2. **Expectations.** Theorem 5.1 forbids ω-preserving expectations between the algebras of a proper HSMI.
3. **Output windows.** In finite dimension they are not commonly standard.

**Calibrations.**

| Case | Outcome |
|---|---|
| Free field with supplied wedges | Valid HSMI (Bisognano–Wichmann; Brunetti–Guido–Longo); the geometry is an input |
| Energy-window Weyl selector | Type-I factor; vacuum neither cyclic nor separating [P] |

HSMI is **not forced**. The modular Lie-algebra fit from WP4 (script missing, residual ≈ 0.09, not converging) is **excluded** from all evidence.

## D5. Six levels of spacetime structure (Table 6)

| Level | Structure | Status |
|---|---|---|
| L0 | Process order | Primitive |
| L1 | Causal preorder from influence | Derived (dynamics + interfaces) |
| L2 | Bounded light cones on a graph | Derived given ports |
| L3 | Continuum causal structure | Controlled for a supplied 1+1 walk |
| L4 | Lorentzian metric (universal cone, calibrated clocks) | **Not achieved**; universality conditional and logarithmic |
| L5 | Dynamical geometry and gravitational response | **Not achieved** |
