# WP-S4 — Relational prices, information flow and auxiliary geometry

28 November 2026. **Result:** declared output windows support state-sensitive spectral evaluations and a reference-dependent information geometry. Neither construction selects spatial separation. A composition inequality requires a free wiring conversion and a comparison resource; it does not follow from writing logarithms.

## 1. The repeated-interaction resource

Use the WP6 collision mechanism with one memory qubit \(S\), three initially fresh probes \(Q_1,Q_2,Q_3\), and ordered collisions

\[
U_j=\exp[-i\theta(X_SX_j+Y_SY_j)/2],\qquad W=U_3U_2U_1.
\]

Input \(|1000\rangle\) gives the pure preparation

\[
|\Psi_\theta\rangle=\cos^3\theta|1000\rangle
-i\sum_{j=1}^3\sin\theta\cos^{j-1}\theta|1_j\rangle.
\]

All four outputs are retained for this preparation resource. The output-window algebra is \(\mathcal A_I=W^*\mathcal B(Q_I)W\), with the other factors acting trivially. It is a pullback of the declared probe interfaces, not an interface selection theorem. For an output window \(I\subseteq\{1,2,3\}\), the cut \(I|I^c\) has two nonzero Schmidt weights

\[
p_I=\sum_{j\in I}\sin^2\theta\cos^{2(j-1)}\theta,
\qquad 1-p_I.
\]

Thus \(f_{\alpha,I}=p_I^\alpha+(1-p_I)^\alpha\) is an established LOCC cut point evaluated on a physically produced preparation. The isolated reduced window is mixed and is **not** itself the pure bipartite resource. If the complementary outputs are inaccessible, the LOCC preparation interpretation must be replaced by a mixed-state or output-dichotomy task.

**Experiment 1 [N].** Five angles and five windows reproduce the independent one-excitation solution to \(1.67\times10^{-16}\). At \(\theta=0.5\), \(f_{1/2}\) is 1.35700810, 1.32791885 and 1.29856813 for probes 1, 2 and 3; windows \(\{1,2\}\), \(\{2,3\}\) give 1.40801258 and 1.38841999. Every generic listed cut has rank two, while these amplitude-sensitive values vary. The full input-reference versus all-output Choi cut of this isometry always has weights \((1/2,1/2)\); that choice of cut is blind to redistribution among probes. Results: [experiment_1.json](experiments/results/experiment_1.json).

## 2. Operational equivalence controls

**Experiment 2 [N].** Inserting a random unitary and its inverse leaves the final preparation unchanged to \(6.70\times10^{-16}\). A simultaneous global conjugation of state and window algebra preserves \(f_{1/2}=1.35700810\). Applying that conjugation to the state while retaining the original factor instead gives 1.40629081: it describes a different interface assignment.

For an amplitude-damping channel, a unitary rotation of the Kraus family and an enlarged inaccessible environment leave the Choi operator unchanged to \(2.03\times10^{-16}\). A nonlocal two-qubit gate and its inverse each have operator Schmidt rank 2; their composite has rank 1. The sum of their log gate ranks is therefore a decomposition cost, not an invariant of the operational process. No cost claim is made when implementation history has explicitly been made part of the resource. Results: [experiment_2.json](experiments/results/experiment_2.json).

## 3. Transmission prices and serial composition

For a resource \(R_{I\to J}\), the meaning of \(P=\log_2F(R)\) depends on its resource theory. For instance, a heralded identity \(K=\sqrt\eta I_d\) gives, in the normalized-Choi preparation experiment,

\[
F_\alpha=\eta^\alpha d^{1-\alpha},\qquad
P_\alpha=(1-\alpha)\log_2d+\alpha\log_2\eta.
\]

It can be negative. Its sign and identity value are inappropriate for a spatial distance. The nonnegative attenuation cost \(-\log\eta\) is additive for independent serial heralding probabilities, but it concerns loss, can be directed, and is infinite at zero transmission. It has not thereby acquired direct-sum additivity or a spacetime interpretation.

**Proposition S4.1 — conditional composition bound [P].** Suppose a well-defined commutative resource product represents separate available devices; free wiring \(\Theta\) converts \(R_{I\to J}\boxtimes R_{J\to K}\) into the composed device; and this composed device can freely simulate the particular comparator \(R_{I\to K}\). For a positive monotone multiplicative \(F\),

\[
P_F(R_{I\to K})\le P_F(R_{I\to J})+P_F(R_{J\to K}).
\]

*Proof.* Apply monotonicity to both conversions and multiplicativity to the independent product, then take logarithms. ∎

The second conversion is essential. A poorly transmitting chain need not simulate a separately specified excellent direct link. The wiring may itself require a paid intermediate laboratory or memory. The inequality does not establish symmetry, nonnegativity, vanishing diagonal or separation of interfaces. An infimum over paths would construct an optimized cost, but would not prove that the original spectral evaluation equals that cost; no such shortest-path definition is used in these tests.

Causal reachability is the existence of an admissible intervention affecting a later output. It is directed and may only give a preorder before quotienting cycles. It carries no duration. A Lorentzian time separation can obey a reverse triangle inequality because it is a supremum of proper durations of causal curves: concatenating two allowed curves supplies a candidate for the supremum. Minimal resource costs use an infimum and give the opposite inequality. Neither interpretation is selected by changing a sign in \(\log F\). Finsler/asymmetric costs would need a calibrated infinitesimal control problem; a process order alone is insufficient.

## 4. A genuine but coarse positive geometry

Fix a declared laboratory partition \(C|\bar C\) and an LOCC cut point \(f_\alpha\). Evaluate the **normalized** shared-label preparation

\[
|\widehat\Delta_S(q)\rangle=q^{-1/2}\sum_{r=1}^q\bigotimes_{i\in S}|r\rangle_i.
\]

Its price is \((1-\alpha)\log_2q\) if \(S\) meets both sides, and zero otherwise. Therefore normalized Bell resources give

\[
d_C(i,j)=(1-\alpha)\,|\mathbf1_C(i)-\mathbf1_C(j)|.
\]

**[P]** This is a pseudometric. Its quotient has at most two points, embeds on a line, satisfies the squared four-point inequality, and its shared-label prices equal the first intrinsic volume of that segment times \(\log_2q\). A singleton or a set within one side has zero width. No supplied numerical distance is used; the only nonzero scale is set by the spectral parameter and bit normalization.

This positive result is deliberately modest: the partition is already declared, almost all sites collapse, the geometry is insensitive to collision strength, and the normalized resource family is not the semiring's unnormalized integer family. It is not a nondegenerate triangle, interior-site or tetrahedron realization. It does not choose a unique point \(\alpha\) or a physically preferred partition. The normalized-cut control independently reconstructs width 0.5 and computes full shared-label price 0.5. It is retained as a valid coarse resource quotient, not rejected because it is insufficient for spacetime.

## 5. A spectral route to auxiliary response geometry

The dichotomy sector provides a more informative, established kind of geometry. Fix an accessible retained algebra with a faithful normalized state \(\sigma\), and a Hermitian traceless perturbation \(X\). Assume \(\sigma+\epsilon X>0\) in a neighborhood of zero.

**Proposition S4.2 — quadratic response of a genuine spectral point [P; known information geometry].** The \(\beta=2\) dichotomy spectral point satisfies exactly

\[
\widetilde Q_2(\sigma+\epsilon X\|\sigma)
=1+\epsilon^2g_\sigma(X,X),\qquad
g_\sigma(X,X)=\operatorname{Tr}(X\sigma^{-1/2}X\sigma^{-1/2}).
\]

It is positive definite on Hermitian tangents and contracts under any common CPTP postprocessing for which the output reference is faithful. Simultaneous *-isomorphisms preserve it.

*Proof.* Put \(A=\sigma^{-1/4}X\sigma^{-1/4}\). Squaring \(\sigma^{1/2}+\epsilon A\) inside the trace gives constant 1, linear term \(2\epsilon\operatorname{Tr}X=0\), and quadratic term \(\operatorname{Tr}A^2\). This is positive unless \(X=0\). Apply the data-processing inequality for \(\widetilde Q_2\) to \((\sigma+\epsilon X,\sigma)\), subtract 1 and divide by \(\epsilon^2\). Covariance follows from functional calculus and trace invariance. ∎

This is a standard quantum chi-square/monotone-metric construction, with precedents in [Temme et al.](https://arxiv.org/abs/1005.2358) and [Petz–Ghinea](https://arxiv.org/abs/1008.2417). The useful WP-S statement is the pullback to **declared process experiments**. For a differentiable family of output states \(\sigma(\lambda)\), use \(X=\sum_a d\lambda^a\partial_a\sigma\). Unobservable parameter changes give zero tangent length after the tester quotient. The reference family and retained algebra come from the operational experiment, not from fitting Euclidean coordinates.

On a commuting algebra this reduces to Fisher information,

\[
g_q(x,x)=\sum_z x_z^2/q_z=4\sum_z(d\sqrt{q_z})^2.
\]

It is a geometry of distinguishable preparations/capabilities. It does not assign a distance between sites merely by labeling the parameters as positions. Quantum monotone metrics are not unique; this metric is neither automatically the BKM relative-entropy Hessian nor the SLD metric. The chosen spectral point/discrimination task matters. This is a **limited Level-II auxiliary reconnection**, conditional on the output-pair sector, with established mathematics and no priority claim. The connection to Euclidean tensor flats remains absent.

## 6. Global tester geometry and its limits

Choose a finite distribution of admissible preparations/readouts and concatenate the resulting outcome probabilities, including the chosen test index, into a normalized vector \(p_X\). Define the Hellinger chord distance

\[
d_H(X,Y)=\|\sqrt{p_X}-\sqrt{p_Y}\|_2.
\]

**[P]** This is a pseudometric on processes, a metric on their distinct probability profiles, and a Hilbert distance. Classical postprocessing contracts it: Cauchy–Schwarz gives \(\sum_y\sqrt{(Kp)_y(Kq)_y}\ge\sum_x\sqrt{p_xq_x}\). Complete tomography separates channels; a finite incomplete tester need not. This global chord metric has Fisher's infinitesimal form up to the factor four just derived. It is not equal to \(\log\widetilde Q_2\), and its affinity parameter \(1/2\) is not on the dichotomy spectral branch \(\beta\ge1\).

**Experiment 4 [N].** Four classical procedures output the test index and one of two deterministic bits. Uniformly choose which bit to query. The four probability records form a Hellinger square with side 1, diagonal \(\sqrt2\), Gram rank 2 and width 2. The *same* records under total variation have side \(1/2\), diagonal 1 and violate the tensor four-point inequality by 1. Thus operational data can support distinct geometries for different tasks; Euclidean appearance alone does not select a tensor spectral geometry.

Normalized root-probability vectors lie on the unit sphere. A strict convex combination of distinct such vectors has norm below one, so it cannot represent another normalized record. In particular a distinct triangle-interior point is impossible for this chord embedding. This is a rigorous obstruction for this candidate, not for all process geometries. Geodesic Fisher distance instead lives on a curved sphere and is not the Hellinger chord distance.

## 7. Generic controls and physical interpretation

**Experiment 5 [N].** Twenty-four Haar-random four-qubit preparations have rank-four balanced cuts; the collision preparation has rank two. The amplitude-sensitive values distinguish those finite ensembles, but many nonlocal states also have low cut rank. No converse locality theorem follows. Six unrelated global two-qubit channels, tested with a fixed input and computational-basis readout, automatically produce a Euclidean Hellinger profile geometry of rank 4. Hence this method does not certify low-dimensional physical locality. Results: [experiment_5.json](experiments/results/experiment_5.json).

Classical records, quantum transmission and entanglement require different tasks. A dephased shared classical bit is separable; a normalized coherent shared label is a GHZ-type resource, with Bell entanglement at two parties. They yield \(\langle X\otimes X\rangle=0\) and 1 respectively. Full local-unitary equivalence nonetheless removes phases that fixed interference experiments can measure. Retention and admissible readout decide which distinction is relevant. No single rank, entropy, response metric or gate count measures all of them.
