# WP9G — Final scientific synthesis

28 November 2026.

**Manuscript:** [Quantum_Information_Flow_Asymptotic_Spectra_and_Cut_Geometry.pdf](paper/Quantum_Information_Flow_Asymptotic_Spectra_and_Cut_Geometry.pdf), 12 pages, titled *Quantum Information Flow, Asymptotic Spectra and Operational Cut Geometry*. The curvature-themed title suggested in the brief was not used, because Level IV was reached only conditionally.

**Code:** `code/` (8 tests).

**Status:** nothing has been submitted, and no journal has been contacted.

## Highest level of unification achieved

| Level | Outcome |
|---|---|
| **I. Exact spectral unification** | **Achieved.** The Petz influence family equals the preparation Rényi spectrum across directed cuts; JV segment α ∈ [1,2]; Strassen rank at α = 2; quadratic response at α = 0 |
| **II. Multipartite relational unification** | **Achieved.** Positive operator-support weights with Möbius reconstruction; the corrected composition law; operational walls whose all-subset valuations determine the cut measure |
| **III. Geometric unification** | **Achieved conditionally.** Arrival walls reproduce Euclidean distances *and* mean-width prices from one measure under isotropic far-field propagation, with independent multipartite prediction to ≤ 0.2% (continuum) and 3.3% (random 2D Clifford). The construction correctly flags anisotropic (11%) and all-to-all dynamics |
| **IV. Curvature unification** | **Mathematically bridged; not operationally derived.** Regge curvature equals the average Euler characteristic of cut sections for any measure realising simplex mean widths (theorem; exact on flat, curved and nonmanifold tests). Operational walls supply such realisations only in flat regimes, where the functional is pure boundary curvature |
| **V. Gravity** | **Not achieved** |

## Answers Q1–Q14

**Q1. Is the Petz–JV correspondence valid for arbitrary unitaries and multipartite interfaces?**
Yes, for every finite-dimensional unitary and every pair of interface sets (I, J), for all real α (powers on supports). It fails for non-unitary channels, whose Choi states are not flat.

**Q2. In what sense is Strassen's flattening rank recovered?**
Exactly: D̄_2 = log(d_I e_J r_IJ/d). The minimal rank holds iff there is no influence. The endpoint is discontinuous and records the support of influence, not its strength. Its smoothed asymptotic version is the CMI.

**Q3. Can multipartite information flow be characterised by a positive hierarchy of weights?**
Yes. The weights w_{S|J} ≥ 0 decompose quadratic influence exactly and are recoverable by Möbius inversion. They are not composable classically, because of interference.

**Q4. Does the dynamics select a measure on information cuts?**
Yes, operationally: arrival walls of spectral influence with the counting measure on sources and steps. Two caveats: the threshold η, and the counting-measure choice (canonical but still a choice).

**Q5. Can this measure give both binary distances and multipartite valuations?**
Yes, from the same measure. They are Euclidean length and mean width under isotropic far-field propagation, and a zonoid norm with its mean width otherwise.

**Q6. Do multipartite data resolve the underdetermination of the cut measure by pairs?**
Yes: the all-subset valuations determine the cut measure uniquely (Prop. 5.1), and arrival walls supply them.

**Q7. Can EG's compatibility conditions be derived physically?**
Partly.
- Derived from the single global wall measure: compatibility across site sets, padding, tensor additivity and restriction monotonicity.
- Not derived: direct-sum additivity. The construction is not a spectral point; EG's genuine spectral points F_S agree with it only on shared labels and hypergraph tensors.
- Assumed, as explicit hypotheses: the flat and isotropic conditions.

**Q8. Does interior-site freeness have a quantum relational meaning?**
Yes: arrival betweenness. No source reaches the site strictly first or strictly last. This is exact for the price and a far-field property.

**Q9. Is the alternating functional an integral of cut-section Euler characteristics?**
Yes, for any cut measure and any abstract complex (Thm 6.1). No embedding is needed.

**Q10. Is the 3D Regge identity now derived from quantum relational data?**
Only in the flat isotropic regime, where it yields boundary curvature V₁(|K|). Interior deficits require compatible realisations of curved complexes. These exist mathematically but are not produced by arrival walls, and the complex K itself is an input.

**Q11. Does the construction extend to four dimensions?**
Conditionally. Double walls give V₂ (degree 2), but only with affine data beyond cut-split spectra (counterexample). There is no purely spectral V₂.

**Q12. Is the spectral curvature functional a physical action?**
No. No action, measure or variational principle was derived.

**Q13. Indispensable assumptions:**
- unitarity, for exact Petz–JV;
- declared or control-selected interfaces;
- the threshold and counting measure for walls;
- isotropy and the far field, for the Euclidean law;
- a supplied complex K;
- compatible realisations in curved regimes;
- affine interpolation, for V₂;
- a calibration of step to length;
- any physical action principle.

**Q14. New contribution justifying the manuscript:**
1. An exact identity making the operational influence spectrum of a process equal to the Rényi spectrum of its own preparation across directed cuts, containing the Jensen–Vrana and Strassen points.
2. An operationally defined wall geometry that reproduces the Euclidean mean-width law and detects when it fails.
3. An embedding-free theorem expressing Regge curvature as the average topology of cut sections.

## Remaining obstacles

1. Dynamical selection of compatible cut realisations in curved regimes.
2. Characterisation of realisable piecewise-flat complexes.
3. A quantum origin of the affine data needed for V₂.
4. An action principle.
