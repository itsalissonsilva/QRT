# WP3B: Spectral actions, discrete curvature and gravitational response

**Date:** 27 Nov 2026.
**Code:** `../03-causal-rewriting/B/` (`geometry_actions.py`, `curvature_calibration.py`, `matter_response.py`), results in `B/results/`.
**Labels:** [T] theorem, [PS] proof sketch, [C] conjecture, [N] numerical, [I] interpretation, [L] known literature.

---

## 0. Summary

1. **The GHY correspondence is classical integral geometry, with sharp limits [T, L].** W = (1/2π)∫tr K dA holds for convex bodies in flat ℝ³ (Steiner formula).
   - It holds *only* with the **unsubtracted** GHY term; the Gibbons–Hawking reference subtraction makes it vanish identically.
   - It holds *only* in **d = 3**, since in ℝ^d the curvature integral is ∝ V_{d−2}.
   - It holds *only* for the **convex hull**: for a non-convex L-prism the curvature integral gives 5 against 4.707 for the shared-label price.
   - It is **Euclidean only**: [EG] has no Lorentzian placements.
2. **Degree-1 obstruction [T].** Every [EG] price is positively homogeneous of degree 1 in the placement ([EG] Thm 1.1(3)). So **no functional linear in spectral prices can equal the 4D Einstein–Hilbert, GHY or Regge action**, all of which are homogeneous of degree 2. The mismatch is fundamental for linear constructions; it is not a normalisation issue.
3. **Spectral Regge identity in 3D [T, new as a statement about spectral prices].** Take the *alternating sum of shared-label prices* over the simplices of a 3D simplicial complex, with each simplex flat in a spectral space. Then 2π × (that sum) equals the 3D Euclidean Regge action plus the Hartle–Sorkin boundary term.
   - The identity holds to 10⁻¹³ on curved complexes, and dS/dℓ_e = ε_e/2π (Schläfli) to 2·10⁻⁸ [N].
   - Stationary points are exactly the 3D vacuum Regge solutions (flat).
   - The underlying geometric fact, that the total scalar curvature of a piecewise-flat space is an inclusion–exclusion of intrinsic volumes, is known (Cheeger–Müller–Schrader) [L].
4. **Spectral prices behave as free energies, not actions [T/I].** ⊕-additivity makes a spectral point a *partition function* over alternatives: H(T⊕U) is a log-sum-exp of H(T) and H(U) at "temperature" W(S). A history amplitude e^{iS_spec} has **no** justification from the axioms. Discrete histories escape Theorem A with respect to event counts but **not** with respect to continuous event parameters: flattening ranks are constant in the gate angle [N].
5. **Gorard's Einstein equations** are a *conditional variational argument*. Their key assumption, "asymptotic dimensionality preservation" imposed as δS/δg → 0, is equivalent to postulating the Einstein–Hilbert action. Our relational models do not satisfy its prerequisites: causal invariance fails (WP3A) and there is no Lorentzian manifold limit.
6. **Curvature-estimator calibration is a negative result at accessible sizes [N].**
   - The causal-set (Benincasa–Dowker/Dowker–Glaser) estimator at N ≈ 3600 recovers de Sitter (2.07 ± 0.31 against 2), biases Minkowski (+1.05 ± 0.34) and gets **anti-de Sitter wrong** (+0.51 ± 0.41 against −2).
   - Ollivier–Ricci curvature at unit scale fails to detect the curvature of a random sphere or a tree.
   - On emergent histories, the causal-set estimator returns numbers proportional to an *assumed* density: uninterpretable.
   - **Regge residuals are not definable**: emergent slices are not manifolds (7% of edges lie in two triangles; no vertex link is a cycle).
7. **Matter response [N].** A matter token whose rule competes for relations, with no coupling put in by hand, gives:
   - a **linear, species-independent** global expansion deficit (about 8.5 events per token);
   - a **local lapse-like slow-down** of 3–4% (0.959–0.970 ± 0.003), the same for two species whose activities differ by a factor of 2.

   The response tracks token *number*, not the independently defined matter *activity*. A natural stress-energy proxy therefore does not couple universally. Geometric (volume) measures remain confounded.

---

## 1. Auditing the spectral price–GHY correspondence (B1)

### 1.1 Conventions and verification

- **Normalisation.** W is the mean width normalised so a segment of length ℓ has W = ℓ, equal to the first intrinsic volume V₁.
- **Steiner formula in ℝ³.** Vol(K + εB) = V₃ + 2εV₂ + πε²V₁ + (4π/3)ε³. The ε² coefficient gives π V₁ = ∫_{∂K} H dA, where H = (κ₁+κ₂)/2 is the *averaged* mean curvature.
- With the **trace** tr K = κ₁ + κ₂ = 2H (outward normal, so K > 0 for convex bodies): **W = (1/2π)∫_{∂K} tr K dA.**
- Polyhedra: W = (1/2π)Σ_e ℓ_e(π − θ_e), with θ_e the interior dihedral angle.
- Checks: ball of radius R gives W = 4R ✓; unit cube gives 3 ✓; regular tetrahedron gives 1.8245 ✓; random polytopes and an ellipsoid agree with the Gaussian Monte Carlo W to 5.5·10⁻⁴ (WP2).

### 1.2 What the correspondence is and is not

- **Dimension.** In ℝ^d, ∫_{∂K} tr K dA = c_d V_{d−2}(K). It equals a multiple of V₁ only for d = 3. In 4D the boundary term scales like an area (degree 2).
- **Reference subtraction.** The Gibbons–Hawking subtracted term ∫(K − K₀) vanishes identically for a region of flat space embedded in flat space. "Price = action" uses the *unsubtracted* term only. This is a convention-dependent statement, not a physical on-shell action in the usual normalisation.
- **Non-convex regions.** For a non-convex region, the curvature integral is the additive (valuation) extension of V₁, with reflex edges contributing negatively. The shared-label price depends only on the convex hull.

  Worked example: an L-prism, (L-polygon with vertices (0,0),(2,0),(2,1),(1,1),(1,2),(0,2)) × [0,1].
  - Curvature integral: vertical edges give 5·(π/2) − π/2 = 2π; top and bottom give 2·8·(π/2) = 8π. The total, 10π, divided by 2π gives **5**.
  - Hull price: per(conv)/2 + height = 3.707 + 1 = **4.707**.
- **Smooth versus polyhedral.** Both are covered by the Steiner and curvature-measure theory [L].
- **Lorentzian.** [EG] places tensor legs in a *real Hilbert space* only. Lorentzian GHY terms (timelike or spacelike boundaries, null boundaries with Lehner–Myers–Poisson–Sorkin joint terms) have no spectral counterpart in [EG]. Any extension is new mathematics, not implied.
- **What is classical versus new.** The identity itself is classical (Steiner, Hadwiger, Hartle–Sorkin). The new content is only the link to [EG]: by Thm 5.3, on Euclidean flats the price of a shared bit *is* V₁(conv S). Spectral prices of shared labels on flats are therefore unsubtracted 3D boundary curvature integrals. By Hadwiger's theorem this partly reflects uniqueness: every rigid-motion-invariant, continuous, degree-1 valuation is ∝ V₁.

### 1.3 Theorem H: the degree-1 homogeneity obstruction

> **[T]** Let Φ = Σ_k c_k H(T_k; x_k) be any finite linear combination of [EG] prices of tensors T_k at placements x_k. Then Φ(t·x) = t·Φ(x) for t ≥ 0. Hence no such Φ equals, on all dilations of a configuration, a functional homogeneous of degree 2. This covers the 4D Einstein–Hilbert action of a region, the 4D GHY term and the 4D Regge action Σ_h A_h ε_h.

*Proof.* [EG] Thm 1.1(3) gives H(T; tx) = t·H(T; x) for every nonzero T; linearity finishes it. ∎

Ways out require *non-linear* combinations (products or ratios of prices), which lose additivity under ⊗, or a different family of spectral points. **In three dimensions the scalings match:** 3D gravity is degree 1, with hinges being edges. That is precisely where §2 finds an exact correspondence.

---

## 2. Spectral actions of histories (B2)

### 2.1 Taxonomy

| Object | Definition | Composition | Gauge (re-foliation) |
|---|---|---|---|
| spectral point F | monotone, ⊗-multiplicative, ⊕-additive | F(T⊗U) = F(T)F(U), F(T⊕U) = F(T)+F(U) | depends only on the tensor |
| log price H = W log F | | additive under ⊗; log-sum-exp under ⊕ | same |
| operational conversion cost | inf over recipes | supremum over the spectrum (WP1) | – |
| quotient price | inf over lifts (WP2 §2) | not additive | invariant under G by construction |
| geometric valuation | V₁ and others | additive under ∪/∩ (valuation) | rigid-motion invariant |
| physical action | ∫ L | additive under gluing of regions | diffeomorphism invariant |

**[T] Free-energy reading.** With β_S := 1/W(S), ⊕-additivity reads e^{β_S H(T⊕U) ln 2} = e^{β_S H(T) ln 2} + e^{β_S H(U) ln 2}. So F_S is a *partition function* over the direct-sum alternatives, and H = W·log₂ F is a free energy at "temperature" W(S). A shared q-label (q equal alternatives) has H = W log q, temperature × entropy. **[I]** Spectral prices therefore behave like **free energies of ensembles of alternatives, not actions of single histories**. The natural weight 2^{−H} (or F) composes like a Euclidean partition function. A real-time phase e^{iS_spec/ħ} has no counterpart in the axioms (spectral points are positive reals) and is not justified.

### 2.2 Escape from the Zariski obstruction: precise statement

- **Event counts [PS].** For a history whose format *grows* (rewriting), prices of the produced state grow with the number of events, bounded by history min-cuts (WP2 Prop. A′, verified in WP3C). Theorem A, which concerns a fixed format and continuous t, does not apply.
- **Continuous event parameters [T + N].** For a *fixed* causal graph whose event tensors depend analytically on parameters θ, the produced state is an analytic family in a fixed format, and Theorem A applies. Spectral prices take their generic value on a Zariski-open set of θ. Numerically, flattening ranks across all cuts of a 6-site, 3-layer XX/ZZ history are [2, 4, 8, 4, 2] for every resolvable θ ∈ {0.01, …, 1.3}.

  **Discrete histories escape the obstruction only combinatorially.** Spectral history functionals see causal structure and bond dimensions, not amplitudes.

### 2.3 Candidate intrinsic functionals S_spec[𝓗]

1. **Rank functional:** Σ_e log₂ OSR(T_e), the operator Schmidt rank of each event across in/out. Additive under composition; gauge invariant (depends on the trace only); combinatorial.
2. **Min-cut functional:** min-cut_𝓗(A) for boundary regions A. Gauge invariant; subadditive; bounds flattening prices.
3. **Alternating simplicial functional (3D):** for a history whose events are simplices of a 3D complex, with each simplex's vertex set flat in a spectral space,
   S_spec = Σ_T δ(T) − Σ_F δ(F) + Σ_e δ(e).

> **[T] Theorem R (spectral Regge identity).** For a 3D simplicial complex K with edge lengths in which every tetrahedron is realisable, with δ(σ) := V₁(σ) for the flat simplex σ:
> 2π·S_spec = Σ_{interior e} ℓ_e ε_e + Σ_{∂ e} ℓ_e (π − Σ_{T∋e} θ_{e,T}),
> where ε_e = 2π − Σ_T θ_{e,T} is the deficit angle.

*Proof.* Use V₁(T) = Σ_{e⊂T} ℓ_e(π − θ_{e,T})/2π, V₁(F) = ½·per(F), V₁(e) = ℓ_e, V₁(v) = 0, and collect by edges.
- An interior edge in n tetrahedra and n faces gets ℓ_e[(nπ − Σθ)/2π − n/2 + 1] = ℓ_e ε_e/2π.
- A boundary edge in n tetrahedra and n+1 faces gets ℓ_e[(π − Σθ)/2π]. ∎

**Numerics.** On jittered Kuhn triangulations with 1% length perturbations (deficits up to 0.19 rad) the identity holds to 1.0·10⁻¹³. The Schläfli identity dS_spec/dℓ_e = ε_e/2π holds to 1.8·10⁻⁸. Flat complexes give ε ≡ 0 and S_spec = V₁(region).

**Status.** This is **Route II in 3D Euclidean signature**: the stationary points of an alternating spectral functional satisfy the 3D vacuum Regge equations ε_e = 0. Caveats:
- (i) The simplicial structure and flatness of simplices are *supplied*, not derived from a history.
- (ii) 3D gravity has no local degrees of freedom; flatness is the whole content.
- (iii) Lorentzian signature and 4D are excluded by Theorem H and §1.2.
- (iv) It is a valuation identity, not a spectral-point identity: the alternating signs are not tensor operations.

---

## 3. Discrete gravitational frameworks (B3)

| Framework | Fundamental data | Dimension / manifold assumptions | Signature | Curvature | Equations of motion | Continuum limit | Compatible with WP3A histories? |
|---|---|---|---|---|---|---|---|
| **Gorard (Wolfram model)** | hypergraph + causal graph | assumes asymptotic dimensionality preservation and a continuum limit | mixed (Lorentzian notation, Riemannian formulas) | ball and cone volume deficits; Ollivier–Ricci at unit scale | δS/δg → 0 imposed (eq. 87), identified with vacuum EFE | assumed (weak ergodicity) | prerequisites fail: no causal invariance, no manifold limit, OR unreliable at unit scale (§4) |
| **Lorentzian Regge** | simplicial complex + squared lengths | piecewise-flat manifold | Lorentzian (complex angles) | deficits on codimension-2 hinges | Σ ε_h ∂A_h/∂l_e = 0 | convergence under refinement (with known subtleties) | needs a simplicial reconstruction we do not have |
| **Causal sets (Benincasa–Dowker)** | partial order | faithful embedding in a Lorentzian manifold (sprinkling) | Lorentzian | layer counts N_i(x) → R(x) | stationary S_BD = N − 2N₁ + 4N₂ − 2N₃ (2D) | mean converges; fluctuations large; needs smearing | our orders are not sprinkling-like (MM mismatch) |
| **Interval-statistics curvature** | interval abundances | manifold-like | Lorentzian | deviations of N_k from flat | none | yes for sprinklings | not applicable (non-manifold abundances) |
| **Ollivier–Ricci** | graph + random walks | none (but needs scale separation) | Riemannian | transport contraction | Ricci flow analogues; no EFE | known for random geometric graphs at mesoscopic scales | applicable, but unit-scale values reflect degree heterogeneity (§4) |
| **Spin foams (EPRL)** | 2-complex + group labels | combinatorial, often triangulated | Lorentzian / Euclidean | via semiclassical Regge asymptotics | amplitudes; flatness issue in the large-j limit | debated | consistent-amplitude (pentagon-like) structure matches WP3A §2.2, but these are topological or constrained data |
| **Discrete Raychaudhuri** | congruences on graphs / causal sets | manifold-likeness for expansion/shear | Lorentzian | focusing of causal futures | dθ/dλ ≤ −θ²/(d−1) − R_ab k^a k^b | – | local volume growth (B5) is the nearest analogue |

### 3.1 Gorard's derivation, reconstructed

Source: `arXiv:2004.14810`, read in full for §§1–3.4.
1. Causal invariance is assumed, defined as eventual isomorphism of causal graphs (Def. 9), a limiting statement.
2. Global discrete hyperbolicity (an integer time function) is assumed.
3. Dimension is defined from ball and cone growth N(r) ∝ r^n, with curvature from the deficit N(r) = a rⁿ(1 − R r²/(6(n+2)) + …). The expansion is asymptotic but is evaluated at unit hyperedge length (ε = δ = 1), with non-parallel hyperedges assumed orthonormal.
4. The spacetime cone formula (eq. 84) is postulated "by analogy".
5. **"Asymptotic dimensionality preservation" is imposed as δS[g]/δg^{ab} → 0**, with S = Σ dμ_g R.
6. Weak ergodicity is assumed to replace the sum by ∫√−g R.
7. Vacuum EFE follow from the standard variation, assuming zero surface terms.
8. Matter: T_ab is identified with causal-edge flux, and C_M = 16π is chosen by convention, which fixes the 8π.

Also noted: a Λ sign slip (eqs. 101–102), and a "Riemannian" continuum limit in a Lorentzian setting.

**What our models satisfy and what they do not.**
- *Satisfied:* the causal graph is defined from dependency.
- *Not satisfied:* causal invariance (WP3A §2.4) and a manifold limit (WP3A §4). Dimension stability under the foliations tested is only statistical.
- *Would require independent derivation:* the dimensionality-preservation condition, which is where the Einstein–Hilbert action enters, together with the ergodicity and continuum assumptions.

**[I]** In Gorard's construction the gravitational action is effectively imposed (Route II with the answer assumed), not derived from the rewriting dynamics.

---

## 4. Discrete Einstein-equation consistency tests (B4)

### 4.1 Calibration first (`curvature_calibration.py`)

The causal-set estimator is the ε-smeared 2D form R_ε(x) = −2B_ε1(x), with Poisson density ρ = 1200 and three sprinklings per geometry, using points in a central late window.

| Geometry | Exact R | ξ = 0.15 (ε = 0.037) | ξ = 0.25 (ε = 0.013) |
|---|---|---|---|
| Minkowski | 0 | +0.68 ± 1.88 | **+1.05 ± 0.34** |
| de Sitter, H = 1 | +2 | −1.95 ± 1.57 | **+2.07 ± 0.31** ✓ |
| AdS, ℓ = 1 | −2 | −4.0 ± 2.4 | **+0.51 ± 0.41** ✗ |

The single-point standard deviation is 11–63, matching the published "enormous fluctuations". **At N ≈ 3.6·10³ the estimator separates de Sitter from Minkowski but fails for anti-de Sitter.** Plausible reasons are past-boundary truncation and region shape. It is not calibrated well enough to be applied blindly.

**Ollivier–Ricci (lazy α = ½, 200 edges each).**

| Graph | Mean κ | Fraction negative |
|---|---|---|
| square torus | 0 | 0 |
| triangular torus | 0 | 0 |
| random sphere triangulation (400 points) | **−0.019** | 0.55 |
| binary tree | **−0.010** | 0.52 |
| random 3-regular | −0.32 | 0.98 |
| WP2 slice | −0.125 | 0.65 |

At unit scale, OR curvature reflects local degree structure rather than coarse curvature. It does not distinguish sphere from tree here. This directly affects Gorard-style unit-scale curvature.

### 4.2 Application to emergent histories

- **Causal-set estimator on the WP2 history.** Means are 1.50, 0.054, 14.96 and 0.54 for (ρ_assumed, ξ/l) = (1, 2), (1, 4), (10, 2), (10, 4). The output scales linearly with the *assumed* density: the history has no intrinsic discreteness scale and is not a sprinkling. **Uninterpretable.**
- **Simplicial (Regge) reconstruction of the WP2 slice.** The slice has 1660 vertices, 3320 edges and 886 triangles. Edges by number of incident triangles (0, 1, 2, 3): 906, 2173, 238, 3. So **7%** of edges lie in exactly two triangles, and **0%** of vertices have a cycle link. There is no 2-manifold triangulation, so Regge residuals 𝓔_e are undefined. The ambiguity is total, not a matter of choice.
- **Route I (gravitational consistency of independently specified dynamics): not achievable with current models.** The obstruction is the lack of manifold-likeness (WP3A), not a missing computation.
- **Route II:** achieved only in 3D Euclidean form via Theorem R, with the simplicial structure supplied.

---

## 5. Geometric response to matter (B5) (`matter_response.py`)

**Model.**
- Geometry rule on vacuum relations: {{x,y}₀,{x,z}₀} → {{x,z}₀,{x,w}₀,{y,w}₀,{z,w}₀}.
- Matter rule: {{x,y}_m,{y,z}₀} → {{x,y}₀,{y,z}_m} (a token hopping along relations).
- Both rules compete for relations inside each maximal update. Species B accepts a match with probability ½ but still occupies the matched relations.
- 5 seeds; tokens are seeded at generation 9 and the run continues to generation 13.

| | K = 10 | K = 20 | K = 40 |
|---|---|---|---|
| expansion deficit, species A (geometry events) | 95 | 172 | 329 |
| expansion deficit, species B | 96 | 164 | 341 |
| matter activity per token, A / B | 0.55 / 0.27 | 0.60 / 0.33 | 0.51 / 0.27 |
| **local lapse** (capacity-normalised near/far event rate), A | **0.965 ± 0.003** | 0.959 ± 0.002 | 0.966 ± 0.002 |
| local lapse, B | 0.970 ± 0.002 | 0.968 ± 0.004 | 0.964 ± 0.002 |
| ball volume r = 3 (matter / degree-matched control), A | 1.10 ± 0.02 | 1.08 ± 0.02 | 1.07 ± 0.01 |

**Findings.**
1. **[N] Linear global response.** The deficit is about 8.2–9.5 geometry events per token, linear in K. The baseline is 3192 ± 215 events, so individual differences at K = 10 are within 1σ of the run-to-run spread, but the trend across K is systematic.
2. **[N] Universal local lapse.** Relational update rates near matter are 3–4% lower than far away, independent of K and of species. This is a discrete analogue of gravitational time dilation (lapse N < 1 near matter).
3. **[N] Universality is per token, not per activity.** Species B has half the activity but the same response. An "energy density" defined from matter dynamics (activity) therefore does *not* control the response, while occupancy (token number, like rest mass) does. **No independently motivated T_μν has been found whose coupling is universal.**
4. **[N] Confounded geometric measure.** Ball volumes around matter-visited vertices exceed degree-matched controls by 7–10%. The sign is opposite to positive curvature, and it is most likely a residual sampling bias of degree-biased random walks. It is not interpreted.
5. **No analogue of 8πG_eff T_μν yet.** The lapse response is the only clean signal. A Raychaudhuri-type focusing test needs manifold-like causal futures, which are absent.

---

## 6. Recommendations

1. Treat spectral functionals as **3D Euclidean actions only** (Theorem R) unless a non-linear or new spectral construction evades Theorem H.
2. Before any Einstein-residual test, obtain manifold-like histories (WP3A §6). Calibrate the causal-set estimators at N ≥ 2·10⁴ with boundary-corrected regions.
3. Pursue the matter-lapse effect. Derive a conserved matter current from the rule, test whether the response follows it rather than occupancy, and measure the lapse profile against distance (a Newtonian-potential analogue).
