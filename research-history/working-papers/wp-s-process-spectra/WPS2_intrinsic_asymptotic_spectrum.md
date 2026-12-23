# WP-S2 — Spectra that exist, and hypotheses that do not follow

28 November 2026. **Result:** nontrivial spectra exist in two established, explicitly restricted sectors. No general process semiring follows from the WP7 tuple. The distinction is structural, not a lack of numerical precision. Labels and operational context are defined in [WP-S1](WPS1_quantum_relational_resource_theory.md).

## 1. The theorem to be used

For a commutative semiring \(S\), a spectral point is a normalized semiring homomorphism \(f:S\to\mathbb R_{\ge0}\) that preserves the preorder. Under the Strassen hypotheses used by Jensen–Vrana—compatibility, the usual embedded order on \(\mathbb N\), and, for every nonzero \(a,b\), an integer \(r\) with \(a\preceq rb\)—one has

\[
a\lesssim b\ \Longleftrightarrow\ \forall f\in\Delta(S),\ f(a)\le f(b),
\qquad
a^n\preceq 2^{o(n)}b^n.
\]

Here \(2^{o(n)}\) means sublinear copies of the semiring's binary unit, not a generic small trace-distance error. The theorem separates an **asymptotic conversion order**, not all operationally inequivalent processes. An arbitrary family of monotones lacks this conclusion.

[Fritz's polynomial-growth generalization](https://arxiv.org/abs/1810.08667) relaxes the boundedness setting, but still starts with a preordered semiring. It does not construct an addition operation for a category. For the dichotomy application, the precise generalized theorem quoted by Perry–Vrana–Werner additionally has conditions M1/M2 on a bounding subsemiring. These are verified there, not inferred here for arbitrary channels.

## 2. Conditional pure-preparation theorem

**Theorem S2.1 [L + P, application of Jensen–Vrana].** Fix \(k\ge2\) independent output laboratories. Assume:

1. The resource is a pure preparation \(\psi\), including its positive weight \(\|\psi\|^2\), with all its declared output factors retained. Unobserved purifying environments are not silently promoted to free laboratories.
2. Arbitrary finite local operations and classical communication are free, and successful conversion is represented by a trace-nonincreasing LOCC map on \(|\psi\rangle\langle\psi|\). Output/input squared-norm ratio is the conversion probability.
3. Independent repetitions and coherent block alternatives at every laboratory belong to the resource domain. Weights are not restricted to at most one: they are relative intensities. An individual experiment with probability at most one is recovered by fixing a normalization. Coherent sum is a resource operation, not an assertion that creating a GHZ label is free.
4. Resource equivalence is local-unitary equivalence with unused zero dimensions, after quotienting implementation descriptions that give the same preparation.

Then the evaluated preparation classes form exactly the established LOCC semiring \(S_k\), and its asymptotic spectrum pulls back to these preparations. There is no new spectrum in this identification.

*Proof of the application.* The output evaluation sends a preparation to its vector class. Independent product maps to the grouped tensor product. Coherent branching maps to \(\psi\oplus\phi\), with each laboratory's space enlarged by a direct sum. Changes of a branch's overall phase are removable by a free local flag unitary, so the operation is well defined on resource classes. If the physical domain realizes all such preparations and the induced conversion relation is exactly LOCC, evaluation is an isomorphism of preordered semirings. If only some preparations or conversions are accessible, it supplies only an order-preserving restriction, and the full conversion-duality conclusion does not follow automatically. ∎

**[L]** [Jensen–Vrana](https://arxiv.org/pdf/1807.05130), Propositions 2.14–2.15 and Theorem 2.16, verify the nontrivial coherent-sum order compatibility, GHZ integer normalization and boundedness. Their construction does not replace coherent alternatives by measured classical records. In particular, extending a multi-outcome LOCC protocol coherently across a spectator block requires matching branch weights; simply dephasing the flag would not prove compatibility.

## 3. Explicit points, normalization and rate meaning

For two parties the complete spectrum is

\[
f_\alpha(\psi)=\sum_i\lambda_i^\alpha,
\qquad 0\le\alpha\le1,
\]

where \(\lambda_i\) are the **unnormalized** Schmidt weights, \(f_0\) counts nonzero weights, and \(f_1=\|\psi\|^2\). For multipartite systems, grouping laboratories into a nontrivial cut gives examples, not a classification of all points. Grouping allows more free operations on each side, so monotonicity for that larger bipartite operation class implies monotonicity for the original partywise LOCC class. Both sum and product survive grouping on the occupied block subspaces.

**[P]** Block sums concatenate the Schmidt weights and products multiply them. Thus addition and multiplication are immediate in this formula. The same calculation gives

\[
f_\alpha(\sqrt p\,\psi)=p^\alpha f_\alpha(\psi).
\]

For normalized entangled bipartite input/output states, and positive success exponent \(r\), exact-target asymptotic extraction has the known rate

\[
E^*(r;\psi,\phi)=\inf_{0\le\alpha<1}
\frac{r\alpha+\log_2 f_\alpha(\psi)}{\log_2 f_\alpha(\phi)}.
\]

The denominator is positive for an entangled target and \(\alpha<1\); zero-denominator endpoints impose inequalities rather than undefined ratios. At success probability tending to one, the bipartite exact-target rate is \(\min_{\alpha\in[0,1]}H_\alpha(\psi)/H_\alpha(\phi)\), under the source theorem's nontrivial-target convention. This is **not** the vanishing-output-error entanglement rate with a different error criterion. We use the safer all-spectral-inequalities form in multipartite cases and do not claim a closed classification. The \(\alpha=0\) correspondence and its limits are proved in [WP-S3](WPS3_tensor_spectrum_correspondence.md).

For fixed finite dimension and \(\alpha>0\), power traces are continuous in the state. Constants deteriorate near rank changes and with growing dimension. At \(\alpha=0\) rank is discontinuous. Consequently an exact-order spectrum cannot be advertised as complete for arbitrary vanishing-error simulation without a separate continuity/regularization theorem.

## 4. A second sector: process-output dichotomies

**[A]** Specify two hypotheses \(P_0,P_1\), a common admissible input/test procedure \(\eta\), and its retained quantum output. Let \(\rho=\eta[P_0]\), \(\sigma=\eta[P_1]\), with \(\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma\). The pair includes reference and tester data. It is not determined by a single channel alone.

**[L]** On unnormalized positive pairs, [Perry–Vrana–Werner](https://arxiv.org/pdf/2004.10587), Definitions 3.1–3.3 and Theorem 4.4, use block sum, tensor product and the order witnessed by a CP trace-nonincreasing \(T\) satisfying
\(T(\rho)\ge\rho'\), \(T(\sigma)=\sigma'\).
Besides \(\operatorname{Tr}\sigma\), their spectral points are

\[
\widetilde Q_\beta(\rho\|\sigma)=
\operatorname{Tr}\left(\sigma^{(1-\beta)/(2\beta)}\rho\sigma^{(1-\beta)/(2\beta)}\right)^\beta,
\quad\beta\ge1.
\]

Support inverses act on the support. The only zero pair is \((0,0)\). Their polynomial-growth duality uses the power-universal scalar pair \((3,2)\), not ordinary integer boundedness. These \(\beta\) values are unrelated to the LOCC parameter range.

**Proposition S2.2 — pullback condition [P].** Suppose a free process transformation induces the *same* admissible postprocessing map on the two retained outputs, independently of the unknown hypothesis. Then it induces a valid dichotomy conversion (with equality on both outputs in the exact deterministic case). Evaluation of \(\widetilde Q_\beta\) is therefore a process-comparison monotone. If independent experiments and block experiments map to the corresponding pair operations, their algebraic laws also pull back. Full duality transfers only if the resulting output sector and allowed conversions realize the hypotheses of the established pair theory. ∎

Arbitrary preprocessing changes the chosen input \(\eta\); a fixed-input evaluation then need not be monotone. Optimizing over inputs/testers may restore an operational bound, but a supremum of homomorphisms need not preserve addition or multiplication. Channel divergences, amortization, adaptive tests and memory restrictions require their own theorem; [Yuan](https://arxiv.org/abs/1807.05958) is a relevant precedent, not a license to assume exact product laws here.

This sector keeps distinguishability even when a single density spectrum is blind to orientation. It cannot give a canonical scalar value of a process without specifying the reference and tester. No tensor-restriction quotient of arbitrary dichotomies is established.

## 5. Graded extension of WP5F, now tied to a relational task

For a retained output algebra and faithful reference preparation \(\sigma\), the Petz relative-modular generating function is

\[
G_{\rho,\sigma}(t)=\operatorname{Tr}\rho^{1+t}\sigma^{-t}
=\langle\rho^{1/2},\Delta_{\sigma|\rho}^{-t}\rho^{1/2}\rangle_{HS},
\quad \Delta_{\sigma|\rho}=L_\sigma R_{\rho^{-1}}.
\]

The displayed modular expression assumes faithful finite matrices; use support limits separately. **[P]** Functional calculus on tensor products gives \(G_{12}=G_1G_2\), and orthogonal blocks give \(G_{1\oplus2}=G_1+G_2\). Its Taylor coefficients therefore obey convolution. For normalized states,

\[
G(0)=1,\qquad G'(0)=D(\rho\|\sigma),
\quad G''(0)=\operatorname{Tr}\rho(\log\rho-\log\sigma)^2.
\]

The last identity follows by differentiating both matrix powers; cyclicity and commutation of \(\rho\) with \(\log\rho\) combine the two cross terms. In the commuting case, coefficient \(k\) is \(\sum_i p_i\log^k(p_i/q_i)/k!\). Unlike WP5F's absolute modular energies, log likelihood ratios can have either sign. Graded composition does not imply coefficientwise order or an area interpretation. For unnormalized pairs even the first coefficient can be negative (scalar \(p<q\)).

The sandwiched generating family \(\widetilde Q_{1+t}\) also has block addition and tensor multiplication, and belongs to the dichotomy spectrum for \(t\ge0\). It agrees with \(G\) for commuting pairs, but they generally differ for noncommuting matrices. The two families must not be equated just because their derivative at zero is relative entropy. Here the reference could be a replacement/no-transmission experiment or a calibrated equilibrium preparation on the **same accessible output algebra**. This provides a concrete relational response task, not a new gravitational observable. The experiment verifies the classical convolution and noncommuting sandwiched data processing separately.

The normalized classical example \(p=(0.2,0.8)\), \(q=(0.4,0.6)\) already has third Taylor coefficient \(-0.0079263085661\), while its first is \(D(p\|q)=0.0915162218494\). This directly rules out treating the full relative series as a positive graded object with these raw coefficients. The same data give \(\widetilde Q_2=7/6\), falling to 1 under complete erasure. These are independently generated values in [experiment_3.json](experiments/results/experiment_3.json).

## 6. Algebraic verdict

| Requirement | Contextual general processes | Pure preparation sector | Output-pair sector |
|---|---|---|---|
| Physical exact preorder | Yes, once free supermaps are declared | LOCC | Common postprocessing/relative submajorization |
| Independent product | Conditional on operational independence | Yes | Yes |
| Canonical unweighted addition | Not supplied | Coherent block addition, extra assumption | Unnormalized block experiments |
| Nontrivial spectral points | Not established in general | Established; explicit cut examples | Established; sandwiched quasi-entropies |
| Strong asymptotic duality | No general claim | Established theorem under full sector assumptions | Established generalized theorem under full pair assumptions |
| Complete operational separation | No | No; free local unitaries already identify distinguishable states | No; chosen tests/reference can lose information |
| Intrinsic selection of a point | Missing | Task/exponent selects a bound, often not uniquely | Reference and discrimination task select the comparison |

These are partial Level-I reconnections using known mathematics. The missing common semiring is not repaired by calling a family of relative entropies “the intrinsic spectrum.”
