# WP9D — Spectral cut valuations and Regge curvature

28 November 2026. Manuscript §5.1 and §6. Code: `code/cuts_geometry.py`, `code/regge_sections.py`.

## D1–D2. Cut-dependent spectral evaluations

**Definition.** P_μ(T) = ∫ log₂ r_C(T) dμ, a weighted average of flattening-rank spectral points.

| Property | Holds? |
|---|---|
| Monotone under local restriction | yes |
| Additive under ⊗ | yes |
| Padding-consistent | yes |
| Consistent when site sets change (global wall measure) | yes |
| P_μ(Δ_S(q)) = P_μ(S) log₂ q | yes |
| Additive under direct sums | **no** |

**Direct-sum obstruction (verified with explicit tensors).** EPR pairs on (A,C) and on (A,B) have flattening ranks (2,1) and (1,2) across the cuts AB|CD and AC|BD. Their direct sum has ranks (3,3). Hence F = 2^{P} gives 3 for the sum, against 2√2 for the separate tensors.

**Classification.** F_μ is a weighted geometric mean of spectral points: monotone, multiplicative and **superadditive**. It is therefore not a Strassen spectral point. It is a geometric resource valuation, and still an obstruction to asymptotic restriction.

**Relation to EG.**

- EG prices are W(S) log F_S(T) with F_S a genuine spectral point (existence via spectral flats).
- EG and the cut construction agree on shared labels and on their tensor products (hypergraph tensors).
- They need not agree on general tensors.

## D3–D4. Compatibility and interpretation

**Compatibility.** For arrival walls, compatibility across site sets is automatic: there is one global measure. The mean-width law, however, requires the far-field isotropic hypotheses (WP9C).

**Interpretation of P.** P is a wall-averaged log flattening rank, i.e. the average entanglement (rank) across operational information walls.

- It is a **lower bound on conversion** (a monotone), not a communication cost.

**Correction to WP8.** The statement "the gap between mean width and Steiner wiring measures asymptotic irreversibility" is **withdrawn**. EG's tree bound (2.1) already gives δ(S) ≤ (tree length). Crofton strictness for non-collinear sites shows only that wiring is not price-optimal. An irreversibility claim requires a specified conversion theory and a demonstrated operational gap; neither is available.

## F1. Three-dimensional identity (re-verified)

  Σ_T V₁ − Σ_F V₁ + Σ_e V₁ = (1/2π)[Σ_int ℓ_e ε_e + Σ_∂ ℓ_e ψ_e]

More generally, the bracket is Σ_e ℓ_e[2π − πχ(lk e) − Σθ].

- **Proof:** Steiner coefficients plus hinge counting (appendix).
- **Check:** independently computed for every test complex from intrinsic dihedral angles.
- **Antecedents:** classical (Regge; Cheeger–Müller–Schrader). No novelty is claimed.

## F2. Dictionary 𝔔 → (K, ℓ_e, P_σ)

| Component | Status |
|---|---|
| K (complex) | **Input.** Not dynamically selected. The control-algebra theorem selects interfaces, not simplices |
| ℓ_e | Operational: arrival-wall distances. Euclidean only under isotropic far field |
| P_σ | Operational: arrival-wall valuations. Equal to V₁(σ) under the same hypotheses |
| P_σ = V₁(σ) | Established only in the flat isotropic far-field calibration |

**Consequence.** On such flat domains, the relational functional equals V₁(|K|) = boundary curvature. **Interior deficits are not derived operationally.**

## F3. Cut-section Euler characteristic theorem (main new mathematics; proved)

**Statement.** For any abstract simplicial complex and any vertex bipartition C:

  χ(K_C) = Σ_{σ split} (−1)^{dim σ − 1} = χ(K[C]) + χ(K[Cᶜ]) − χ(K),

where K_C is the PL level set (no embedding needed). Hence, for any cut measure μ,

  Σ_σ (−1)^{dim σ−1} P_μ(σ) = ∫ χ(K_C) dμ.

**Corollary (Regge).** If μ realises the simplex mean widths, the Regge curvature functional equals the μ-average section Euler characteristic.

**Points the brief asked to address.**

- **Cuts through vertices:** not an issue. Combinatorial cuts are vertex bipartitions, and sections avoid vertices by construction.
- **Degenerate intersections:** none, for the same reason.
- **Boundaries:** contribute through χ(lk).
- **Disconnected sections:** χ adds.
- **Nonmanifold complexes:** the identity holds via the general link formula (verified).
- **No global hyperplane structure is needed.** The embedded case reduces to the classical Crofton–Hadwiger formula: hyperplane Monte Carlo gives 2.996 for the cube, against V₁ = 3.
- **Intrinsic vs extrinsic:** the deficits are intrinsic; realisations need not be hyperplane measures.

**Antecedents.** Banchoff's critical-point curvature (1967) and Crofton–Hadwiger. The combinatorial, embedding-free form with arbitrary cut measures and the Regge corollary appear new to us; no exhaustive search was done.

## F4. Curvature tests

Realisations were found by linear programming over vertex bipartitions.

| Complex | Alternating sum | Regge/2π | ∫χ dμ | Section χ values |
|---|---|---|---|---|
| Flat unit cube (6 tetrahedra; boundary) | 3.000000 | 3.000000 | 3.000000 | 1, 2, 3 |
| Edge star, 5 tetrahedra (ε = +0.128; boundary) | 2.622602 | 2.622602 | 2.622602 | 1, 2 |
| Edge star, 6 tetrahedra (ε = −1.103) | 2.947122 | 2.947122 | 2.947122 | 1, 2 |
| ∂Δ⁴ ≅ S³ (closed, curved) | 4.122602 | 4.122602 | 4.122602 | 2 (all spheres; total measure 2.0613) |
| Nonmanifold control | 4.473561 | 4.473561 | 4.473561 | 1, 2, 3 |

- No deficit angles enter the valuations; they enter only the independent Regge check.
- A locally flat complex with nontrivial topology (flat T³) was not tested, because its 2^26 bipartitions are infeasible for the LP. Analytically, ∫χ = 0 there.

**Operational status.**

- Arrival walls realise V₁ only in flat isotropic far field.
- In curved regions the fronts are curved at the curvature scale, so valuation errors are of the same order as the deficits.
- On compact curved spaces, the section integral counts the topology of arrival spheres.
- The realisations of curved complexes found by LP are not arrival walls. They are also not spectral wire metrics of one spectral space: EG Thm 4.3 makes those CAT(0).

## F5. Dependence on states and dynamics

- **States:** Choi-based walls are process-dependent and state-independent (maximally entangled reference). State-dependent geometry would need reference-state-dependent dichotomies or backreaction. Not attempted.
- **Dynamics:** changing the dynamics changes the arrival times, and hence μ, ℓ and P. For example, an anisotropic gate changes the geometry from near-Euclidean to normed.
- **Gravity:** no identification with gravitational backreaction is made.
