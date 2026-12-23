# WP11G — Einstein dynamics and gravitational response

28 November 2026.

**Code:** `code/constraint_dynamics.py`, `code/pft_constraints.py`, `code/wp10_corrections.py`.

## G1. Field equations

**What is established.** Suppose:
1. the constraint algebra is the hypersurface-deformation algebra with dynamical structure function h^{ab} (**assumed**; WP11C conditional);
2. its representation satisfies the HKT assumptions (**assumed**).

Then the Hamiltonian constraint is uniquely (√h/16πG)(R − 2Λ) + H_matter, and the field equations are Einstein's equations with ⟨T_μν⟩ as source. G and Λ are free in this step and are supplied by WP11F: G_ind = −1/(16πB_F).

**What is not established.** Neither assumption is derived from the microscopic relational model. In the calibration h^{ab} is the induced metric of a fixed embedding, so the variations of h are not independent, and the "field equations" reduce to embedding equations, which are pure gauge in PFT. No unrestricted Einstein equations follow from admissible variations of the models built here.

## G2. Newtonian limit through the constraint

Take h_ij = (1 + 2ψ)δ_ij and the static linearised Hamiltonian constraint (1/16πG)·4∇²ψ + ρ = 0, i.e. **∇²ψ = −4πGρ**. The traceless ij equation then gives Φ = −ψ. The potential is determined by the constraint, not by a propagating lapse with a positive gradient term (the WP10 route, which fails: E.1).

With G = G_ind from the TT coefficient of the covariant computation:

| Regulator | ξ = 0 | ξ = 1/3 |
|---|---|---|
| Gaussian, Λ = 0.4 | G = −103: **repulsive** +\|G\|M/r, tachyonic TT gradient | G = +105: **attractive** −GM/r |
| Gaussian, Λ = 0.6 | −40, repulsive | +47, attractive |
| power, Λ = 0.6 | −90, repulsive | +82, attractive |

At ξ = 1/6, B_F ≈ 0 and G is undefined (the residual values are noise).

**Caveats.**
- G_response here is the *same* coefficient as G_action, so it is not an independent test.
- Slow massive matter enters through ρ, and the coupling is to rest energy, as required.
- The 1/r form follows from the constraint's Laplacian. It is not inserted and not tuned.
- The source normalisation (ρ = energy density, entering the constraint with unit weight) is an assumption of the constrained framework.

**Weak-source control (WP10 model).** Linear response holds for E_s ≲ 10⁻² (WP11.0). The WP10 propagating-lapse response stays a contact response.

## G3. Physical gravitational degrees of freedom

**Linearised constrained theory (symbolic):**
- four first-class constraints of rank 4;
- physical phase space 4, i.e. two polarisations, removed explicitly by constraints and gauge orbits (TT variables gauge-invariant), **not** by choosing a TT gauge.

**Dispersion.** With the induced static stiffness a₂^TT and a kinetic coefficient from a time-covariant regulator (not computed), ω² = c_g²k². With ξ > 1/6 the TT stiffness is positive and the modes are stable. c_g = 1 is not established (WP11F, F6).

**Common characteristic cone with matter:** forced by closure in the calibration (G4), not shown for the TT modes.

## G4. Universal coupling

**Closure test (WP11C).** Two matter species with different characteristic metrics violate closure onto a common tangential generator by an a-independent excess (0.097 in quadrature at mismatch 0.3). Equal metrics close up to O(a).

**Universality is therefore a consequence of a common deformation algebra.**

| Property | Status |
|---|---|
| Common propagation speed / characteristic metric | forced by closure (calibration) |
| Universal coupling to stress-energy | follows if all matter enters H_⊥ with the same lapse (constraint structure); assumed with the algebra |
| Weak equivalence principle | follows from the above at linear order; not tested dynamically |
| Nonlinear self-coupling (Deser) | not investigated |

The WP10 negative control is retained: in the unconstrained medium, species with different coupling functions violate universality (Eötvös-like 1–10%).

## G5. Conservation laws and Ward identities

**Constrained calibration.** Constraint propagation follows from first-class closure (exact at linear order, O(a) on the lattice). The matter stress tensor is conserved on the embedding background, because the PFT constraints imply ∇_μT^{μν} = 0.

**Contracted Bianchi identity.** ∇^μG_μν = 0 follows only in the conditional HKT step.

**Ward identity of the induced functional.**
- 1D diffeomorphism Ward identity: satisfied (k-dependence 5×10⁻⁶) with the covariant regulator, violated 110× with the coordinate cutoff.
- 3D linearised diffeomorphism identity: the covariant TT/conformal ratio is its static consequence and is satisfied to a few percent.

## Verdicts

- **Gate 7 — Einstein dynamics from admissible variations:** **not passed**. The step is conditional on an assumed HDA with dynamical structure function.
- **Gate 8 — physical response:**
  - Newtonian limit through the constraint: derived conditionally, attractive only for ξ > 1/6;
  - two polarisations: from constraint counting;
  - universality: forced by closure (calibration).

  Passed **conditionally**, on the constrained framework and on ξ > 1/6.
