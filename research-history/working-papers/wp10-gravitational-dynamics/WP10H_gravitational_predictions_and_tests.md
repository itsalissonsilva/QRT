# WP10H — Gravitational predictions and tests

28 November 2026.

**Code:** `code/dynamics.py`, `code/induced_action.py`.

**Results:** `dynamics.json`, `induced_action.json`.

## H.1 Linearised modes

The q-fluctuations obey (M^tot ω² − U″ − e₂(k))δq = 0, with M^tot ⪰ 0 (Theorem E.2). Mode content by sector:
- **conformal:** massive, stiffness a₀ = 0.598, a₂ = 0.064;
- **TT:** massive, a₀ = 0.377, a₂ = 0.00066;
- **lapse:** no gradient stiffness;
- **impedance and dispersive directions:** additional massive fields.

**Spin 2?** A TT sector exists, but it is massive. Making it massless needs its own tuning, U″_TT = −a₀^TT, independent of the conformal tuning, because no symmetry relates them. Even when tuned, the TT mode is accompanied by propagating scalar and vector modes. There is no isolated massless spin 2.

**Ghosts?** None: the BO kinetic metric is positive. The price is that the conformal mode also has positive kinetic energy, unlike GR, where it is constrained and enters with the opposite sign.

## H.2 Static weak field

The point-source response comes from the measured kernels K(k) = U″ + a₀ + a₂k̂². The 1/r is **not inserted**: it is read off the lattice Green function and appears if and only if U″ + a₀ = 0.

| Sector | U″ | Behaviour | Fitted 1/r coefficient vs 1/(4πa₂) |
|---|---|---|---|
| conformal | 0 | Yukawa, range 0.33 lattice spacings | — |
| conformal | −a₀ (tuned) | 1/r | 1.320 vs 1.247 (+5.9%, finite-box and lattice corrections) |
| TT | 0 | Yukawa, range 0.042 | — |
| TT | −a₀ (tuned) | 1/r | 127.8 vs 120.7 |
| lapse | any stable value | contact (WP10E) | no positive k² stiffness (a₂ ≤ 0 by Thm E.1; ≈ 0 numerically): never 1/r as a propagating field |

**Poisson equation?** A Newtonian ∇²Φ = 4πGρ for **nonrelativistic** matter requires a long-range field coupled to rest energy. In this model:
- The lapse couples universally to energy (H = Σnh) but has no induced k² stiffness (Theorem E.1).
- The conformal field is long-range only after tuning, and it does not couple to rest energy. A massive mode at k = 0 has frequency μ independent of σ, so only kinetic and massless energy feel σ.

**Result: no Newtonian limit for slow matter.** The only 1/r interactions are fine-tuned scalar or tensor forces between relativistic excitations.

## H.3 Conservation identities

**Lattice level.** The matter energy is conserved when q is static. With dynamical q, total energy H is conserved. The matter stress tensor is not separately conserved: energy flows into q. This is the analogue of ∇_μT^{μν} = 0 holding only on-shell for the full system.

**What is missing.** No Bianchi identity constrains the q-equations, because there is no diffeomorphism invariance. Consequently q is sourced by non-conserved combinations: the BO force −∂E/∂q includes impedance directions.

## H.4 Universality and equivalence-principle tests

**Two species.** Species A couples to links through J and species B through J^p. Their speed ratio is v_B/v_A = (1 + h)^{(p−1)/2}, with the following Eötvös-like violations (`dynamics.json`, key `species`):

| p | h = 0.05 | h = 0.1 | h = 0.2 |
|---|---|---|---|
| 1.5 | 0.0122 | 0.0241 | 0.0466 |
| 2 | 0.0247 | 0.0488 | 0.0954 |

Universal characteristic cones require identical coupling functions (p = 1). Neither the Gaussian dynamics nor BO backreaction equalises them, and per-species rescaling is not allowed.

**Massive vs massless coupling.** In the conformal sector massless excitations feel σ while massive ones at rest do not. This is a violation of the weak equivalence principle inside a single species.

## H.5 Negative controls

| Control | Construction | Outcome | Lesson |
|---|---|---|---|
| prescribed media | WP10A calibrations | full metric and curvature recovery | recovery ≠ gravity |
| scalar speed field | lapse-only q | universal coupling, no k² stiffness, contact response | a scalar clock field alone cannot give Newton |
| species metrics | p ≠ 1 | non-universal cones | universality is an input |
| no backreaction | U₂ only (ultralocal) | δ-function response | |
| backreaction | BO Hessian | softened contact response | backreaction alone ≠ propagation |
| unstable modes | tuned lapse (U₂ → 0) | −k⁴ kernel: unstable | fine-tuning toward long range destabilises |
| preferred frame | lattice | λ_eff = −0.87, non-covariant a₂ ratio | Lorentz violation at O(1) in the induced action |

## H.6 Status

Gate-level tests were performed and **failed** against GR:
- no massless spin 2 without independent tuning;
- no Newtonian limit for slow matter;
- no universality without input;
- no covariant action.

The positive results are structural theorems that explain the failure (E.1, E.2, G.1) and exact numbers for every coefficient.
