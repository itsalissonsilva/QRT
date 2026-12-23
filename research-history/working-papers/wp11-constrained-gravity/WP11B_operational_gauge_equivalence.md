# WP11B — Operational gauge equivalence

28 November 2026.

**Code:** `code/protected_algebras.py` (sector identity), `code/pft_constraints.py` (path-independent deformations).

## B1. Physical equivalence of descriptions

**Definition.** q ∼_𝓔 q′ iff Pr(E | q) = Pr(E | q′) for every experiment E in an intervention class 𝓔.

**Proposition B.1 (composition).** Suppose 𝓔 is closed under sequential composition, under tensoring with admissible operations on other systems, and under classical post-processing. Then ∼_𝓔 is a congruence: q ∼ q′ implies q ⊗ r ∼ q′ ⊗ r and Φ∘q ∼ Φ∘q′ for admissible Φ.

*Proof:* any experiment on the composite is an experiment in 𝓔 applied to q.

**Corollary.** An equivalence defined by a *restricted* class is not automatically a congruence for the full class. Enlarging 𝓔 can only split classes.

*Example (WP10).* Impedance-matched and mismatched chains have identical arrival-time data, so they are equivalent for the class "arrival measurements". They differ in modular data and entanglement: the modular temperature deviates by 2.6–4.7% at the cut (WP10C). The arrival-time equivalence is an **accidental degeneracy of a restricted measurement class, not gauge**.

**Taxonomy.**

| Kind | Criterion |
|---|---|
| Representation covariance or passive coordinate change | relabels descriptions; acts trivially on all statistics by construction (chart covariance of WP10A) |
| Global symmetry | commutes with dynamics; its charges are *measurable* (admissible), so it is not gauge |
| Gauge redundancy | the admissible algebra lies in the commutant of the transformation group, for the maximal admissible class closed under composition (A2) |
| Physical local symmetry | local group, but its generators are admissible observables |
| Accidental degeneracy | equivalence for a restricted class only |

## B2. Descent of spectral quantities to the quotient

**Proposition B.2.** Suppose every admissible process Φ commutes with the gauge action and the dichotomy is built from admissible operations. Then every divergence of the dichotomy is gauge-invariant: Petz, sandwiched, multipartite support weights, arrival walls, local valuations and relative modular spectra all descend to the quotient.

*Proof:* the divergences are unitarily invariant, and gauge-related inputs produce unitarily related (indeed equal, on the admissible algebra) outputs.

**Insufficiency of scalar invariants.** Equality of scalar spectral invariants does **not** imply operational equivalence. WP10C exhibits pairs with equal Petz families for every α but different relative modular operators (dimensions 2 vs 3). Separation of classes requires the full family of admissible process comparisons, which is the class 𝓔 itself.

**Admissible erasure under constraints.**
- The WP9 erasure ρ ↦ (1/d_I) ⊗ Tr_I ρ is covariant under *collective* (global) groups.
- For *local* gauge groups (Gauss law at a vertex), replacing a link variable by its maximally mixed state moves weight out of the Gauss-law sector (for ℤ₂, charges appear at the link's endpoints with probability ½). It is therefore **not an admissible intervention**.
- The admissible replacement is a **centre-preserving** erasure: the tracial state on each block of the regional algebra 𝒜_R = ⊕_q M_{d_q} ⊗ 1_{m_q}, keeping the sector weights.

**Proposition B.3 (sector form of the Petz identity).** Let ρ = ⊕_q p_q ρ_q and σ = ⊕_q p_q σ_q, with the same weights since the centre is preserved. Then

Q_α(ρ‖σ) = Σ_q p_q Q_α(ρ_q‖σ_q),

so e^{(α−1)D̄_α} = Σ_q p_q e^{(α−1)D̄_α^{(q)}}.

If each sector is a unitary dichotomy with flat Choi state, D̄_α^{(q)} = log(d_I^q e_J^q/d_q) + S_{2−α}(τ_q). The Strassen endpoint becomes the sector-averaged rank:

e^{D̄_2} = Σ_q p_q d_I^q e_J^q r_q/d_q.

A centre-changing erasure (p_q → p′_q) adds the classical factor p_q^α p′_q^{1−α}. *Numerical check:* both forms hold to 6×10⁻¹⁴.

## B3. Constraints from relational composition

**Global case (Page–Wootters).** Requiring that a clock-plus-system description be independent of the clock reading gives one constraint, C = P_T + H. It is abelian and closes trivially. This is a global reparametrisation, not local gravity.

**Local case.** Require that the composite process between two relational slices be independent of the *intermediate* sequence of local deformations (path independence; Tomonaga–Schwinger integrability). The local generators must then close under commutation, with coefficient functions that depend on the slice.

When the slices are kinematically hypersurfaces in some Lorentzian manifold, Teitelboim's derivation shows these coefficient functions are exactly the hypersurface-deformation structure functions. **This is the only place where a geometric assumption enters**, and it is stated as a principle: path independence plus embeddability.

What is *derived* in WP11, rather than assumed (scope fixed by [the sign audit](WP11_SIGN_AUDIT.md), section 6):
- **Normal generators as energy densities, on a fixed metric.** If the normal generators are the matter energy densities on a *specified* spatial metric, the structure coefficient of their normal–normal bracket equals the matter's characteristic metric (Prop. C.2). On the lattice, only this fixed-metric matter bracket is tested: closure defect O(a), structure coefficient converging at O(a²). "h_constraint" means this structure coefficient. It is not a dynamical gravitational structure function.
- **Universality.** In the same scalar ansatz, a second matter species with a different characteristic metric destroys closure onto a single tangential generator (C.3).

**Status by item.**
- *First-class constraints:*
  - The *assumed* linearised GR constraints are first class (symbolic count, WP11G).
  - The lattice code tests only the fixed-metric matter energy-density bracket (O(a) defect).
  - Full parametrised-field-theory closure, with embedding momenta, is a continuum framework assumption, not a lattice result (WP11C).
- *Second-class constraints:* none arise.
- *Commuting conserved charges* (collective J_a) are not gravitational constraints: they form a global, finite-dimensional algebra with no structure functions.

## Verdict for Gate 2

- **Passed in principle,** with an explicit criterion: gauge means that the admissible operations commute with the group, for the maximal class closed under composition. The WP10 arrival-time degeneracy is correctly classified as non-gauge.
- **Not derived from first principles:** the admissible class itself, and the embeddability of relational slices.
- **Not constructed:** an independent metric phase space whose gravitational constraints close with a *dynamical* structure function. The fixed-metric matter bracket does not supply it (audit section 6).
