# WP-S5 — Independent geometric tests and the gravitational stopping point

28 November 2026. **Conclusion:** the investigation recovers coarse cut geometry and standard auxiliary information geometry. It does not reproduce the nondegenerate Euclidean tensor mean-width predictions from relational processes, and it derives no gravitational action. The earlier Regge identities remain intact as supplied-geometry results.

## 1. What the Euclidean theorem actually assumes

The full 86-page [OpenAI preprint](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) was read, including Parts II–III and references. Relevant definitions and theorem hypotheses were checked against the mathematical source; selected pages were visually inspected. This is not an independent verification of every compression/diagonalization proof or of the companion preprints cited there.

Its spectral prices use fixed-party tensors, **unrestricted local linear restrictions**, coherent block sums and tensor products. Nonzero scalars and local vectors have zero price. Prices must remain compatible under padding, moving/coinciding indices and grouping at sites. The paper proves an extension to a complete geodesic CAT(0) spectral space; it does not assert that every finite metric space is geodesic. On an **entire Euclidean flat embedded in a compatible spectral space**, shared-label price equals

\[
H(\Delta_S(q))=V_1(\operatorname{conv}S)\log_2q.
\]

A Euclidean distance matrix on four selected sites is not the flat-extension hypothesis. Four-point inequalities are necessary diagnostics, not sufficient certification of an entire compatible price system. The extensive algebraic approximation/error machinery in the later proof controls tensor restriction and spectral prices. It supplies no general trace-distance, diamond-norm or Born-success bound for a physical implementation.

## 2. Probability normalization obstructs literal transfer

**Proposition S5.1 [P; WP1 Proposition E antecedent].** Suppose a compatible family of scaled LOCC prices has
\(H_S(\psi)=w(S)\log_2f_S(\psi)\),
with scalar exponent \(\alpha_S\). Compatibility of a scalar resource across placements forces a common \(\kappa=w(S)\alpha_S\). Then

\[
H_S(\sqrt p\,\psi)-H_S(\psi)=\kappa\log_2p,
\qquad H(E_{ij}(2))\ge\kappa.
\]

*Proof.* Apply scalar compatibility and the LOCC scalar law. The unnormalized Bell state can be converted deterministically to a product vector of squared norm 2 by measuring, communicating and resetting locally. Its output price is \(\kappa\). Monotonicity proves the wire bound. ∎

If distinct sites admit arbitrarily small positive wire distances with a fixed probability calibration, the bound forces \(\kappa=0\). If literal tensor-space coincidence rules are also demanded, a wire placed entirely at one site must have price zero, while the LOCC norm-sensitive value is \(\kappa\); again \(\kappa=0\). This excludes a literal identification of fixed positive-probability prices with those continuum tensor prices. It does not exclude discrete minimal-length systems, rescaling limits with \(\kappa\to0\), other resource orders or auxiliary configuration geometry. This limitation was already found in WP1; it is not claimed as a new WP-S no-go.

Subtracting the scalar term does not solve the problem: WP-S3 proves loss of coherent-sum additivity. Normalized Bell resources instead give the valid but degenerate cut quotient in WP-S4. That different family must not be substituted for the unnormalized semiring integers while retaining the original theorem unchanged.

## 3. Binary reconstruction versus independent shared-label evaluation

**Experiment 4 uses no externally assigned distances.** A fixed LOCC cut \(\{0\}|\{1,\ldots,n-1\}\) evaluates each *unnormalized* Bell resource. Its pair price is 1 across the cut and \(\alpha\) within one side. We set the diagonal to zero to test the candidate distance; this diagnostic convention does not remove the nonzero coincident-wire price \(\alpha\). The full shared label crosses the cut, so its independently calculated log price is 1. Classical multidimensional scaling reconstructs a Gram matrix from these pair values; intrinsic volumes are then calculated from the reconstructed hull, using polygon perimeter or polyhedral exterior angles.

| Genuine cut point | Reconstructed binary geometry | Full shared-bit price | Reconstructed \(V_1\) | Interpretation |
|---|---|---:|---:|---|
| Three sites, \(\alpha=0\) | Two-point quotient | 1 | 1 | Degenerate agreement |
| Three sites, \(\alpha=1/2\) | Triangle with sides 1, 1, 0.5 | 1 | 1.25 | Mean-width law fails for this LOCC price |
| Four sites, \(\alpha=1/2\) | Nondegenerate tetrahedron | 1 | 1.3925390982 | Same failure, compatible tensor-flat hypotheses absent |
| Four sites, \(\alpha=1\) | Regular tetrahedron, edge 1 | 1 | 1.8245203439 | Norm alone creates false geometry |
| Six sites, \(\alpha=1/2\) | Rank-five Gram matrix | 1 | Not evaluated | No low-dimensional selection |

These are exact formulas plus finite reconstruction checks, not counterexamples to the OpenAI theorem. At \(\alpha=1\) every resource value is its norm squared; assigning a regular simplex to port names plainly does not recover the dynamics.

The seductive averaging construction is checked separately. Let \(\log F\) be the uniform average of all nontrivial cut log points. Three sites at \(\alpha=0\) give an equilateral edge \(2/3\), and the full shared price 1 happens to equal half its perimeter. Four sites give edge \(4/7\), shared price 1, and tetrahedral width 1.0425830537. But the averaged quantity already fails additivity: tensors with cut-rank profiles \((2,1)\), \((1,2)\) have geometric-mean values \(\sqrt2\) each, whereas their block sum has value 3. This mechanism is explicitly discussed in the OpenAI introduction. It is a **failed-candidate control**, not a spectral theorem or novel counterexample. It explains why fitting binary geometry first can hide an algebraic failure.

## 4. Coverage of the requested configurations

| Requested configuration | What was independently obtained | Status of the spectral prediction |
|---|---|---|
| Three sites | Genuine-cut triangle; normalized-cut quotient; aggregate equilateral control | Nondegenerate LOCC price mismatch; degenerate agreement only |
| Four coplanar sites in convex position | Four physical record procedures yield a Hellinger square | Auxiliary geometry exists; no compatible shared-label spectral evaluation identified |
| Equilateral triangle plus interior site | No admissible instance in the tested spectral families | Cut quotient lacks a triangle; normalized Hellinger interior is obstructed by strict convexity; prediction not tested by fabricating coordinates |
| Regular tetrahedron | Norm point gives edge-one simplex; cut aggregate gives another simplex | Genuine norm point fails mean width; aggregate fails additivity |
| Higher-dimensional sites | Six-site cut matrices have Gram rank five | Demonstrates failure to select low dimension; no uncomputed width reported |

The original network results are retained **only as inherited negative controls**: for unit equilateral ABC with central D, network shared-bit cost is \(1+1/\sqrt3=1.5773502692\), while flat width is 1.5; for the unit regular tetrahedron the network cost is 2 and width 1.8245203439. No network, XXZ or large hypergraph benchmark was rerun. Their geometric inputs were supplied, unlike the pair-resource diagnostics above.

Failure to realize the interior-site test is a meaningful limit of the proposed candidates, not evidence that the prediction holds. An acceptable future positive result must first supply a single compatible process-price system and then realize all these configurations without inserting the desired lengths.

## 5. Dual certificates versus selected geometry

A monotone multiplicative point bounds conversions: if \(X^{\otimes n}\) freely supplies \(Y^{\otimes m}\), then \(m\log F(Y)\le n\log F(X)\), with declared scalar/catalyst/error overheads. In the complete semiring settings, established duality makes all such inequalities characterize the specified asymptotic order. A binding point can depend on the source, target and success exponent. It may be nonunique.

That is a principled role for a spectral **certificate**. It is not an equation between a particular point and total preparation cost. Optimizing over all points gives a task-dependent bound; it does not pick one compatible Euclidean field of prices for every region. Extremality, continuity, thermodynamic limits and variational selection remain candidate physical principles, not results. The Q2 response metric has a specified discrimination meaning, but it selects a configuration-space metric, not a spatial embedding.

## 6. The gravitational dictionary remains missing

The required map is

\[
\mathfrak Q_{\rm op}\longrightarrow(K,\{l_e\},\{P_\sigma\}).
\]

This package supplies output resources, known spectral evaluations and auxiliary response metrics. It supplies neither a selected simplicial complex \(K\), calibrated physical edge lengths, nor simplex prices with the required compatible mean-width/higher-volume law. Choosing a triangulation of the tester-state manifold would triangulate a statistical configuration space, not establish spacetime or matter coupling.

The exact existing identities are preserved:

\[
2\pi\Bigl(\sum_TV_1(T)-\sum_FV_1(F)+\sum_e l_e\Bigr)
=\sum_{e\in\mathrm{int}}l_e\epsilon_e+\sum_{e\in\partial}l_e\psi_e,
\]

and, in four dimensions under the earlier manifold/boundary hypotheses,

\[
2\pi\Bigl(\sum_{\sigma^4}V_2(\sigma^4)-\sum_{\sigma^3}V_2(\sigma^3)+\sum_{\sigma^2}V_2(\sigma^2)\Bigr)
=\sum_{h\in\mathrm{int}}A_h\epsilon_h+\sum_{h\in\partial}A_h\psi_h.
\]

These are supplied piecewise-flat curvature identities; the four-dimensional statement includes the previously established hinge-link correction outside manifolds. Existing degree-one prices remain unable to represent a nonzero degree-two curvature functional by a fixed linear combination on all dilations. State moments and relative response coefficients have no derived length homogeneity. Squaring a price would not establish the missing dictionary or preserve log-product additivity.

The Wills polynomial \(\mathcal W_t(K)=\sum V_k(K)t^k\) and the quantum generating functions both have product convolution. Their domains, addition operations, order and units differ. For example, a rectangle's \(V_2=ab\) is a cross term of two segments, whereas an additive scalar degree-two log price would be zero on their product if zero on each segment. No new map resolves that inherited obstruction.

## 7. Action and replica stopping rule

No microscopic probability measure or amplitude functional in this model selects a curvature action. The log-sum-exp identity does not supply a Hamiltonian, temperature, phase, \(\hbar\) or a gravitational coupling. A real-time weight \(e^{iS/\hbar}\) therefore remains unjustified.

For a specified density matrix, \(\operatorname{Tr}\rho^n\) uses cyclic gluing, and \((n\partial_n-1)(-\log Z_n)|_{1}\) gives its entropy with correct normalization. Independent spectral copies alone satisfy \(\log F(X^{\otimes n})=n\log F(X)\), whose replica combination vanishes. The present relative moments are state response functions, not an induced action on a reconstructed geometry.

WP4's geometric replica identity and WP5's common-measure induced-gravity benchmark are useful acceptance standards. They are not rerun or appended as if the current process model had derived their background. **Level III is not achieved.** Stopping here follows the user's condition to investigate gravity only after the physical spectral dictionary exists.
