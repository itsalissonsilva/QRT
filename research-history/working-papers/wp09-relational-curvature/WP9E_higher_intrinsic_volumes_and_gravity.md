# WP9E — Higher intrinsic volumes and gravity

28 November 2026. Manuscript §6 (four dimensions) and §7. Code: `code/regge_sections.py`.

## G1. Retained facts

- **4D V₂ identity:** Σ V₂(σ⁴) − Σ V₂(σ³) + Σ V₂(σ²) = (1/2π) Σ A_h ε_h + boundary terms (WP4C).
- **Homogeneity obstruction:** fixed linear combinations of degree-one prices cannot give a degree-two action.

## G2. Double cuts (proved for convex bodies; checked numerically)

**Construction.** The product of two independent hyperplane measures pushes forward to the Crofton measure on codimension-2 planes; the sin-angle Jacobian appears automatically. Hence

  ∫∫ χ(K ∩ H₁ ∩ H₂) dμ dμ ∝ V₂(K).

**Monte Carlo check.** Cube/tetrahedron ratio 3.39 ± 0.24, against exact 3.464 (10⁴ samples, LP-based line–hull incidence).

**Homogeneity.** The construction is quadratic in μ, so it is degree 2 and legitimately evades the linear obstruction.

## The obstruction

V₂ is **not** a function of cut-split (flattening-rank) data.

- **Counterexample (verified).** The triangles (1,1),(−3,1),(1,−3) and (1,1),(−1,2),(2,−1) have identical vertex sign patterns with respect to the two coordinate lines. Only the first contains their intersection point.
- **Consequence.** Joint section incidence requires affine (chirotope) data on each simplex, beyond the spectral flattening data.
- **With arrival walls,** the affine data are the linear interpolation of arrival times on simplices: the flat-simplex assumption of Regge calculus.

**Conclusion.** A degree-2 valuation is available from double operational walls under the same flat/isotropic hypotheses as WP9C, plus affine interpolation. It is not a purely spectral object. The three-dimensional cut-section bridge remains the strongest result.

## G3. Sections

For codimension-2 sections of a 4-complex in general position, χ(K ∩ L) is the alternating count of simplices met by L (dimension ≥ 2). By the Crofton formula its integral is V₂(|K|) in the embedded flat case.

**Abstract version:**
- Requires a pair of cuts **plus** the affine data, by the counterexample above.
- Gives a "double-section" analogue of Thm 6.1 conditional on affine interpolation.
- Not developed beyond this statement.

## G4. Graded structures

- The Wills generating function W_t(K) = Σ V_k t^k is multiplicative under Cartesian products.
- No quantum relational invariant was found whose grading is geometric. Graded modular moments (WP5F) have convolution laws but no positivity or degree interpretation.
- Double operational walls give the degree-2 piece but are not a spectral grading.
- No quantum Taylor coefficient is assigned an area.

## H. Physical action

**H1.** No action is selected. Candidate routes were not established:
- microscopic measure;
- partition function;
- fluctuation determinant;
- conversion duality;
- thermodynamic variational principle.

Additivity of spectral prices is not taken as evidence of an action.

**H2. Variations.** Not attempted, because there is no action to vary.

**H3. Induced gravity (WP5).** The benchmark is retained as a consistency target only:
- 1/G = (1−6ξ)J_ε/(12π);
- S/A = (1−6ξ)J_ε/(48π) = 1/(4G).

No common microscopic measure linking it to the wall geometry exists yet.

**H4. Lorentzian setting.**
- Arrival walls are intrinsically causal: they are built from influence fronts.
- The curvature identities are Euclidean.
- A Lorentzian version would need Lorentzian simplicial angles and a calibrated proper time. Neither is provided.

**Gate 6 (physical gravity): not passed.**
