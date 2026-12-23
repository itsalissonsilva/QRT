# Audit 3 — Operational localization and modular reconstruction

Audit date: 28 November 2026. Canonical scope: **IV, V and VI**. This audit supersedes stronger readings of inherited prose; it does not edit inherited files. [The consolidated proof note](../proofs/operational_modular_theorems.md) contains the elementary proofs. Imported theorem statements, inspection depth and remaining source debt are recorded in [modular_sources.md](../ledgers/modular_sources.md).

## 1. Accepted canonical statement

Use \(\sigma_t^M=\operatorname{Ad}\Delta_M^{it}\). For \(N\subset M\) with a common cyclic separating vector and
\[
\sigma_t^M(N)\subset N\qquad(t\le0),
\]
the Araki–Zsidó theorem identifies the essentially self-adjoint logarithm difference on \(\operatorname{Dom}\log\Delta_N\cap\operatorname{Dom}\log\Delta_M\). Its closure divided by \(2\pi\) is positive. Write it \(P\), and \(U(a)=e^{iaP}\). Then
\[
\Delta_M^{it}U(a)\Delta_M^{-it}=U(e^{-2\pi t}a),\quad
N=U(1)MU(-1),\quad J_NJ_M=U(2).
\]
This is an affine representation. Proper inclusion is equivalent to \(P\ne0\). **L** for the imported mathematical theorem; **C** for its application to an independently selected physical inclusion. No relative-commutant cyclicity is required for this affine result.

For the Möbius-net conclusion, also require \(\Omega\) cyclic for \(N'\cap M\). “Common standard” and “standard inclusion” must not be interchanged. The operational line-net construction in V(b) supplies this extra cyclicity because its interval algebra is contained in the relative commutant and is already cyclic. The resulting canonical interval completion contains the operational net. Equality needs a separate reverse-accessibility proof. **D/L/C**.

Higher-dimensional reconstruction in this consolidation uses the inspected Brunetti–Guido–Longo theorem with its supplied Minkowski indexing, local cyclicity, additivity, separability and modular covariance. It reconstructs the canonical representation of a covering group under those hypotheses. It is not a derivation of Minkowski space, dimension, light cones, spectral resource compatibility or a physical vacuum from arbitrary algebras.

## 2. Correction register

Origins are sections in the immutable packages, not claims that every later package retained the error. “Already corrected” means the correction is preserved here.

| Origin | Correction retained in Final | Justification and consequence |
|---|---|---|
| WP-M B.3; WP-M2 AU2 | Pairwise scheduling is insufficient for arbitrary transitive operational reachability | A fixed switch followed by erasure can realize each adjacent link in different histories without one full communicating history. Require extension of the actual prefix protocol |
| WP-M B.5; WP-M2 AU3 | Internal early-to-late access does not imply coarse edge concatenation | Entry can occur after the available exit; require actual path lifting |
| WP-M H.1; WP-M2 AU1 | Vanishing maximal localization radius does not control a growing number of links | Require aggregate error tending to zero; the \(k\)-link spacelike counterexample survives radius \(1/k\) |
| WP-M C.1, additional Final clarification | Gauge-restricted non-influence proves ordinary commutation with the allowed neutral control algebra | It does not derive graded commutation of charged fields. Grading and twisted locality are separate field-net data |
| WP-M C, H; WP-M2 AU4 | Operational equality is distinct from modular completion | Positivity and interval cyclicity already produce the standard inclusion; completeness supplies the reverse inclusion only |
| WP-M D.4 | Nontrivial relative commutant is weaker than cyclic relative commutant | Tensor spectators can leave a nontrivial but noncyclic relative commutant. Use cyclicity, not a parenthetical identification |
| WP-M D/E; inherited finite example | \(M_2\otimes1\subset B(\mathbb C^4)\) is not a common-standard example on \(\mathbb C^4\) | No vector is separating for the full matrix algebra there. Standard Hilbert–Schmidt representations must be specified |
| WP-M E.3; WP-M2 AU5 | Wedge duality plus diamond intersection completeness are sufficient in the stated Borchers construction | An unrestricted converse also needs wedge exhaustion/additivity; it is not retained |
| WP-M E.4; WP-M2 AU8 | A geometric action on algebra labels does not establish all unitary group relations | Use the inspected central-extension/covering-group theorem; do not discard internal cocycles by assertion |
| WP-M counterexample discussion; WP-M2 AU8 | Failure of BW relative to a chosen covariant representation need not be failure of geometric modular covariance | Morinelli's two-representation example retains the canonical modular action |
| WP14 observable conclusion; WP-M F; WP-M2 AU7 | Fixed points do not generally commute with joins of disconnected components | The exact condition is neutral generation; bilocal opposite-charge transporters can violate it |
| Same gauge argument | WP14's corrected positive case is specific to its conformal free vacuum | Strong additivity through infinity supplies transporters. This is neither the full diagonal-neutral/current-product identity nor a massive split theorem |
| WP-M G; WP-M2 AU9 | Smooth overlap maps between spatial sections alone do not define a jointly smooth ambient spacetime | Require a jointly smooth atlas, clock and compatibility in the common geometry |
| WP-M channel discussion | A multiplicative-domain condition is sufficient, not necessary, for algebraic range | A depolarizing channel has scalar algebraic range despite a smaller multiplicative domain; UCP ranges are generally operator systems and need closure checks |
| WP-M localization lattice | A von Neumann algebra and its commutant need not be complements in an ortholattice | Their intersection is the center; point intersections also require local definiteness |
| WP-M E.2; WP-M2 AU10 | With the fixed \(\sigma_t\) convention, geometric modular velocity is \(-2\pi\zeta\) for future-pointing \(\zeta\) | The stress-tensor modular-energy pairing retains positive \(2\pi/\hbar\). These are different sign questions |
| WP-M causal uniqueness wording | Dimension and regularity hypotheses are essential | In \(1+1\), arbitrary increasing null-coordinate homeomorphisms preserve causal order without being smooth |
| WP-M final implication table; WP-M2 AU11 | Do not repeat a claim that all ordered nonimplications were proved | Retain only the named counterexamples with the premises they actually satisfy |
| WP9A A.5; corrected in WP13C | The verbal output monotonicity direction was reversed | Final uses the corrected pullback/order direction and separates Petz moments from PVW tensor functionals |
| WP15B and WP-M2 resource proof | Fixed-party product preservation forces a faithful modular reference to be product | This is an exact finite-format obstruction under full preparation compatibility, not a no-go for every moving-region resource theory |

The WPM2 audit already repaired most rows. Final's extra neutral-control clarification strengthens the distinction between operational observable locality and an imported graded field structure.

## 3. Gauge-sector proof obligation

For compact \(G\) fixing \(\Omega\), restriction of a standard invariant \(M^G\) to \(\mathcal H^G\) is faithful and its Tomita objects restrict. Thus the commutant of its restricted representation is the restriction of \((M')^G\). This is proved by gauge averaging on a Tomita graph core, not by assuming fixed points commute with arbitrary joins.

For complementary components define \(M_c=F(W_l)\vee F(W_r)\) and \(B_c=F(W_l)^G\vee F(W_r)^G\). Under the stated field duality and standardness, the two proposed observable diamond algebras are \(\pi_0(M_c^G)'\) and \(\pi_0(B_c)'\). Faithfulness and the bicommutant theorem give
\[
\mathcal A_{\rm op}(D)=\mathcal A_{\rm mod}^{\rm ord}(D)
\quad\Longleftrightarrow\quad B_c=M_c^G.
\]
Opposite-charge transporters explain both failure in split charged pairs and the corrected specific conformal mechanism. This is the accepted gauge criterion, not an automatic consequence of field twisted duality.

## 4. Scaling and representation audit

The endpoint-cutoff theorem for strongly convergent positive contractions proves compact-time strong convergence of bounded modular phases when the limiting covariance has no endpoint atoms. Arbitrary bounded endpoint assignments in approximants are harmless for that conclusion, but need not themselves form a group. CAR KMS uniqueness separately identifies the limiting flow as physical modular flow. Common doubled-Fock/GNS comparison and dense local polynomial vectors supply the representation statement in the verified free case.

CCR additionally needs occupation-form control; bounded transform convergence alone is insufficient. Relative modular operators for non-Gaussian states need actual standard-form/domain convergence. Modular phases do not determine \(J\); even convergence of \(J\) and algebra projections does not make intersections continuous. The finite rotated-MASA controls settle these nonimplications exactly.

No old numerical file is rerun here. None of these analytic conclusions is inferred from a small commutator, fitted lapse, a finite density logarithm or a numerical support-leakage plot.

## 5. Closure decision

**Retained:** IV's conditional influence/localization theorems; V's precise affine theorem and conditional operational completion; the corrected specific neutral conformal realization; VI's conditional length rigidity and finite product-preserver obstruction.

**Excluded from unqualified conclusions:** generic Lorentz emergence, all-dimensional operational-inner/outer equality, arbitrary gauge-subnet duality, generic interacting/non-Gaussian scaling, universally compatible fixed-party modular resource actions, and any identification of modular symmetry with gravity. No WP18 or WP-M3 completion is assumed.
