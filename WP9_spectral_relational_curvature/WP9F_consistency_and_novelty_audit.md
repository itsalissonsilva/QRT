# WP9F — Consistency and novelty audit

28 November 2026.

## I1. WP8 issues addressed

1. **Petz–JV identity.** Verified and generalised, with a precise resource interpretation: the JV spectrum on the preparation side, and the Petz operational divergences on the intervention side. The Petz quantities are not PVW spectral points.
2. **Pairwise causal composition.** Corrected. The claim holds for multiplicative (unitary) dynamics only; secret sharing is the counterexample, and the joint bottleneck inequality replaces it.
3. **Choi-entanglement witness versus capacity.** I_∞ > log d_I certifies that the Choi state is entangled across R_I \| rest, i.e. the process is not entanglement-breaking and preserves entanglement in one use. It does **not** certify positive quantum capacity: non-EB channels can have zero capacity, e.g. PPT or antidegradable channels. The WP8 phrase "transmits entanglement" must be read as one-shot entanglement preservation.
4. **Discontinuity of D_max at support changes.** Acknowledged. For amplitude damping, I_∞ jumps from 0 at η = 0 to ≈ 1.6 bits for small η > 0. The Petz rank endpoint is likewise discontinuous (WP9A). Smoothed or regularised versions are required for stability claims.
5. **Scope of the control-algebra theorem.** It requires exact irreducibility and exactly independent (commuting-ideal) controls. Approximate independence is not covered.
6. **Mean width versus irreversibility.** The WP8 statement is withdrawn (WP9D). EG's tree bound (2.1) already contains the inequality part.
7. **Common representation versus common semiring.** Retained explicitly: there is no single ordered semiring.
8. **Witnesses versus distances.** Influence measures are witnesses. Distances arise only through the explicit arrival-wall construction, and are Euclidean only under stated hypotheses.

## Proof verification

| Result | Check |
|---|---|
| Thm 3.1 | Flat Choi spectrum (unitarity); σ^{1−α} factorisation; numerical error 1.6e-13 |
| Cor 3.2 | Rank bounds from the marginals; χ_gen = e_J²(1 − e^{−D̄₀}) re-derived and checked to 7e-15 |
| Monotonicity in I | Purification plus majorisation of unitary mixtures (Uhlmann) re-derived; numerical minimum gap ≥ 0 |
| First-argument failure of Petz | Explicit counterexample |
| Thm 4.1 | Orthogonality of support sectors; Möbius inversion; error 1e-15 |
| Prop 5.1 | Möbius inversion on the Boolean lattice; numerical recovery error 2e-15 |
| Thm 5.2 | Far-field linearisation plus Crofton normalisation E\|u₁\| = κ_D; numerically ≤ 0.2% at R = 100 |
| Prop 5.3 | Positive-part decomposition; separating hyperplanes |
| Thm 6.1 | Cell counting; Mayer–Vietoris via deformation retraction onto full subcomplexes; exact on 200 random complexes |
| Cor 6.2 | Hinge counting re-derived; agreement on 5 complexes to 1e-9 |
| 4D counterexample | Barycentric containment check |

## Primary-literature comparison

| Ingredient | Antecedent | Status here |
|---|---|---|
| Petz conditional duality | Tomamichel–Berta–Hayashi 2014 | Used; specialised to the directed Choi cut (new reading) |
| JV / Strassen spectra; PVW | Jensen–Vrana; Strassen; Perry–Vrana–Werner | Used |
| Averaged OTOC ↔ Rényi-2 of Choi; Boolean influence; operator size | Hosur et al.; Montanaro–Osborne; Roberts et al. | Cited; support weights = operator-size distribution |
| Secret sharing | Cleve–Gottesman–Lo | Cited |
| Cut metrics; measured walls | Deza–Laurent; Cherix–Martin–Valette | Cited; arrival walls are a new instance |
| Crofton/Hadwiger; Kubota | Santaló; Klain–Rota; Schneider | Cited |
| Polyhedral curvature via sections or critical points | Banchoff 1967 | Closest antecedent of Thm 6.1. The embedding-free cut-measure form appears new to us |
| Regge / CMS | Regge; Cheeger–Müller–Schrader | Cited |
| EG preprint: prices, compatibility, CAT(0), tree bound | OpenAI 2026 | Definitions verified from the text: spectral points preserve 0 and 1, are restriction-monotone, multiplicative and additive; δ(S) bounds (2.1); flats and homogeneous prices (Lemma 5.1); CAT(0) (Thm 4.3) |

**Novelty statement (precise).** The new contributions are:

1. The reading of Petz influence as the preparation Rényi spectrum across directed cuts, with the JV and Strassen members identified, and its relation to the dichotomy spectrum settled.
2. The positive support-weight decomposition of influence with Möbius reconstruction. It is close to known operator-size ideas; what is new is the identification with erasure influence.
3. Arrival walls, as an operationally defined measured wall space whose far-field isotropic limit gives EG's mean-width law, together with arrival betweenness as operational interiority.
4. The embedding-free cut-section Euler-characteristic formula and its Regge corollary.

Each is modest, and items 1, 2 and 4 rest on classical tools.

## Counterexamples recorded

- Classical sharing: breaks pairwise composition.
- Petz first-argument monotonicity: fails.
- Rank endpoint: discontinuous.
- Cut underdetermination by pairwise distances.
- Direct sums: break additivity of geometric-mean valuations.
- Identical cut signs with different codimension-2 incidence.
- All-to-all 4-point subsets pass local multipartite tests (local tests are non-discriminating).

## Remaining mathematical issues

1. A characterisation of piecewise-flat complexes admitting positive cut realisations.
2. Stability and smoothing of arrival thresholds.
3. A rigorous error bound for the far-field approximation with discrete arrival times.
4. Whether arrival walls of any interacting dynamics realise V₁ on curved complexes.
