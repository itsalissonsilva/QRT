# WP11E — Spectral and modular geometry of constrained systems

28 November 2026.

## E1. Operational influence on physical algebras

**When erasure is inadmissible.** Under a *local* gauge constraint (Gauss law), the tensor-product erasure (1/d_I) ⊗ Tr_I is not admissible: it moves physical states out of the constraint sector (B2).

**The admissible generalisation.** A **centre-preserving erasure** on the regional physical algebra 𝒜_R = ⊕_q M_{d_q} ⊗ 1_{m_q}: replace the state on each block by the block's tracial state while keeping the superselection weights p_q (the boundary charges). This is a conditional expectation onto the centre-weighted tracial states. It is well defined on the physical sector and respects the constraint.

An erasure that changes the centre is admissible only if charges can be created, i.e. if the boundary charge is not a constraint.

## E2. The Petz–JV–Strassen correspondence after reduction

**Proposition B.3 (sector form).**
- A centre-preserving erasure gives e^{(α−1)D̄_α} = Σ_q p_q e^{(α−1)D̄_α^{(q)}}. When each sector is a unitary dichotomy with flat Choi state, D̄_α^{(q)} = log(d_I^q e_J^q/d_q) + S_{2−α}(τ_q).
- The Strassen endpoint becomes the sector-averaged flattening rank, Σ_q p_q d_I^q e_J^q r_q/d_q.
- *Numerical check:* exact to 6×10⁻¹⁴, including the classical correction factor p_q^α p′_q^{1−α} for centre-changing erasure.

**Consequence.** The geometric spectral theory must be formulated **sectorwise**. A single tensor-spectrum point is replaced by a p-weighted mixture of sector points, which is itself not a spectral point: it is additive under ⊕ only sector by sector.

## E3. Gauge-invariant geometry

In the 1+1 calibration (WP11C), with scope fixed by [the sign audit](WP11_SIGN_AUDIT.md), section 6:
- **Constraint side:** h_constraint is the structure coefficient of the *fixed-metric matter* normal–normal energy-density bracket. It is extracted from the exact lattice quadratic-form Poisson bracket, with an O(a) closure defect. It is not a dynamical gravitational structure function, and full parametrised-field-theory closure with embedding momenta is a continuum framework assumption.
- **Spectral side:** arrival tomography gives h_spectral.
- **Agreement:** to 1.7%, with h_constraint converging to the hidden metric at O(a²).

Coordinate components transform under the tangential (diffeomorphism) generators, while invariants do not. The **1D Ward identity** shows this: with a spatially covariant spectral-energy regulator the vacuum functional depends only on proper length (k-dependence 5×10⁻⁶), whereas the coordinate cutoff violates it 110-fold.

The WP10A inverse-eikonal reconstruction is chart-covariant by construction (WP10 Prop. A.1).

## E4. The spectral Regge bridge

**Retained:** the 3D identity Σ_T V₁ − Σ_F V₁ + Σ_e V₁ = (1/2π)Σℓε (WP9 Thm 6.1; WP10B operational lengths).

**Correction (WP11.0 item 5).** WP10B's valuations were computed from operational edge lengths. They are not independently measured multipartite valuations.

**Not done in WP11:**
- independent local multipartite wall valuations (local isotropic sources around each simplex) in a curved, constrained sector;
- improvement of curvature-scale convergence.

Both remain open. Whether the spectral curvature functional transforms correctly under the relational gauge redundancy holds trivially for spatial diffeomorphisms, since Regge data are edge lengths and therefore invariants. It was not tested for normal deformations.

## E5. Relative modular vs physical modular operators

| Object | Status |
|---|---|
| Relative modular spectrum of an operational dichotomy | Petz family = Laplace transform of one scalar measure of Δ_{σ\|ρ} (WP10C, exact) |
| Modular flow of a physical regional algebra | for gauge-invariant algebras with centre: Δ = ⊕_q Δ_q (sectorwise); the centre is fixed by modular flow |
| Modular Hamiltonian of a reduced state | lattice half-chains: local, BW profile in the operational optical coordinate (WP10C) |
| Physical boost generator | **not established**: near-cut BW agreement is not a boost symmetry (WP11.0 item 7) |
| Gravitational constraint | distinct object; see E6 |

The WP5–WP6 conditional-expectation obstruction is retained: calling a projection a gauge average does not create a preserving conditional expectation for a proper common-standard inclusion. Common standardness and half-sided modular inclusions for operational regions are **not established**.

## E6. Modular generators as relational deformations

**Half-line.** In the 1+1 calibration the vacuum modular Hamiltonian of a half-line is K = 2π H_⊥[N = x − x_c]: a **normal deformation generator with linear lapse**. This is the BW form, verified on the lattice in an operational coordinate to < 1% (WP10C).

**Intervals.** Vacuum modular Hamiltonians of intervals are normal deformations with **quadratic** lapse. Their commutators close on sl(2, ℝ) ⊕ sl(2, ℝ), the conformal isometries.

**Proposition E.1.** The modular generators of *one* state's operationally selected regions span only the finite-dimensional subalgebra of deformations that are (conformal) Killing for the state. Arbitrary local lapses N(x) are modular only for *different* states (conformal maps of the vacuum). The global conformal algebra, and a fortiori the Poincaré algebra, is not the hypersurface-deformation algebra; the latter cannot be inferred from modular data of a single state.

**Three metrics compared (1+1 calibration, control J3).**

| Pair | Agreement |
|---|---|
| h_spectral (arrivals) vs h_constraint (fixed-metric matter-bracket structure coefficient) | 1.7% |
| g_modular (BW profile) vs h_spectral | < 1% near the cut; ≤ 2.3% for smooth media (WP10C) |

A three-way agreement holds for matter on a fixed 1+1 geometry. It is **not** evidence of gravity. It is the first instance in the programme where spectral, matter-bracket and modular reconstructions coincide.

The constraint member of the triple is the fixed-metric matter-bracket coefficient. It is not a closure of a dynamical gravitational deformation algebra.

## Verdict for Gate 4

**Passed as a calibration only**, with all three geometries agreeing for matter on a fixed 1+1 metric. Not established in a dynamical-geometry sector, where the constraint structure function would itself be a canonical variable.
