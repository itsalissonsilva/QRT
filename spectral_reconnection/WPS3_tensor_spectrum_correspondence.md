# WP-S3 — The tensor sector and the price of forgetting probability

28 November 2026. **Result:** the probability-insensitive face of the established LOCC spectrum is exactly the tensor spectrum over \(\mathbb C\), for the fixed-party pure-preparation sector. This is a precise algebraic reconnection with known antecedents. It is not a functor from arbitrary channels to pure tensors, nor a derivation of physical geometry.

## 1. An actual monotone semiring map

Let \(S_k\) be the unnormalized pure-preparation semiring of WP-S2, and \(T_k\) the fixed-party tensor semiring under local linear restriction. Define

\[
q:S_k\longrightarrow T_k,\qquad [\psi]_{LU}\longmapsto[\psi]_{GL}.
\]

The target can instead be quotiented by mutual restriction; the conclusions are unchanged. This forgets inner-product normalization in the resource order, not numerical tensor coefficients as an array. A change of orthonormal basis is a permitted local invertible change, so the map is well defined. It preserves coherent block addition, grouped tensor multiplication, zero and unit.

**Proposition S3.1 [P, established correspondence].** The map \(q\) is monotone for finite successful LOCC pure-to-pure conversion. Conversely, every nonzero local tensor restriction is realizable by local contraction filters up to a positive scalar factor, with nonzero success probability.

*Proof.* Resolve an LOCC protocol into terminal branches. Each branch has a product Kraus operator \(A_1\otimes\cdots\otimes A_k\). If the successful output density matrix is rank one, every nonzero successful branch vector is collinear with the target: positivity forbids cancellation of components orthogonal to it. At least one branch therefore witnesses a local linear restriction, after absorbing a nonzero scalar in one local map. Conversely, rescale each local map by a sufficiently large operator norm so that \(B_i^*B_i\le I\). Complete it to a local instrument. Joint success yields a nonzero scalar multiple of the target; its norm determines the retained probability. ∎

The converse does **not** prove conversion with a specified probability, duration, energy or admissible restricted control. Forgetting those costs is precisely the operation that makes the tensor preorder coarser. A proof at the level of a preordered semiring is sufficient here; no functor preserving every typed serial process composition is claimed.

## 2. Identification of the zero-exponent face

**Theorem S3.2 [L + P].** Pullback by \(q\) identifies tensor spectral points with the \(\alpha=0\) face of the LOCC spectrum.

*Proof.* A tensor spectral point is invariant under nonzero scalar multiplication because scalar multiplication and its inverse are local restrictions. Its pullback is multiplicative and additive by the previous map, and LOCC monotone by Proposition S3.1. It thus has scalar exponent zero. Conversely, for an LOCC point with \(f(\sqrt p\psi)=f(\psi)\) for every \(p>0\), each tensor restriction is an LOCC conversion to a rescaled output. Probability insensitivity removes that rescaling, proving restriction monotonicity and invariance under reversible local filters. Addition/product descend to the tensor quotient. ∎

This identification is explicitly recognized after Theorem 3.1 in [Jensen–Vrana](https://arxiv.org/pdf/1807.05130). The proof here makes its operational scope visible. It is not a new discovery of the LOCC spectrum or its tensor boundary.

For bipartite resources,
\(\lim_{\alpha\downarrow0}\sum_i\lambda_i^\alpha=\operatorname{rank}\psi\).
The rank-one-to-rank-two filtering obstruction is therefore resolved by changing which conversions are free, not by keeping filtering reversible and adding an incompatible entropy label. We do not prove that **every multipartite** tensor point lies on a continuous path of positive-\(\alpha\) points. An identified face is weaker than such a deformation theorem.

## 3. Probability sensitivity and a nonuniform limit

For \(\psi_p=\sqrt p|00\rangle+\sqrt{1-p}|11\rangle\), \(0<p<1\), all tensor spectral evaluations equal their rank-two value. The LOCC cut point gives

\[
f_\alpha(\sqrt\eta\,\psi_p)
=\eta^\alpha[p^\alpha+(1-p)^\alpha].
\]

For \(0<\alpha<1\), it retains both imbalance and success. At \(\alpha=1\) it retains only total weight; at zero it retains only rank. These losses are properties of the selected resource task, not missing numerical precision.

**Proposition S3.3 [P].** Convergence as \(\alpha\downarrow0\) is not uniform near rank-deficient states. Set \(p_\alpha=e^{-1/\alpha^2}\). Then \(p_\alpha^\alpha=e^{-1/\alpha}\to0\), \((1-p_\alpha)^\alpha\to1\), and \(f_\alpha(\psi_{p_\alpha})\to1\), whereas every state on this path has exact rank two. On a fixed finite rank stratum with all nonzero weights in \([m,M]\), \(0<m\le M<\infty\), convergence is uniform because \(|\lambda^\alpha-1|\le e^{\alpha\max(|\log m|,|\log M|)}-1\). ∎

The experiment evaluates the singular path analytically through log probabilities; it does not confuse floating-point rank thresholding with a mathematical rank drop. Matrix rank tests elsewhere declare a \(10^{-12}\) tolerance and exclude this singular path.

## 4. Tempting interpolation and renormalization failures

**[P]** Multiplying a tensor point by a norm factor does not generally manufacture an LOCC spectral point. In the bipartite example
\(g_\alpha=\operatorname{rank}^{1-\alpha}\|\psi\|^{2\alpha}\),
take two rank-one vectors with squared norms 1 and 4. Then

\[
g_\alpha(\psi\oplus\phi)=2^{1-\alpha}5^\alpha,
\qquad g_\alpha(\psi)+g_\alpha(\phi)=1+4^\alpha.
\]

At \(\alpha=1/2\) these are \(\sqrt{10}\) and 3. The actual LOCC point uses the individual Schmidt weights. The failure is addition, even though the proposed expression has tensor multiplicativity and correct endpoints.

Dividing out probability also changes the algebra. The scale-invariant expression
\(\widehat f_\alpha(\psi)=f_\alpha(\psi)/\|\psi\|^{2\alpha}\)
is tensor multiplicative but not coherently additive. Two normalized product vectors have values 1 each, while their coherent block sum has value \(2^{1-\alpha}\). Subtracting \(\alpha\log\|\psi\|^2\) from a log price cannot restore tensor-space normalization while preserving the old sum rule.

## 5. Why channels and inaccessible environments require another map

The Choi **operator** is canonical after a convention and interface are fixed, and Kraus/environment presentations give the same operator. It is generally mixed. Picking a purification and treating its environment as an accessible tensor party adds a resource. Its pure-state entanglement can therefore depend on an implementation the operational channel intentionally identifies.

A single Kraus operator \(K:A\to B\) has a pure vectorization \(|K\rangle\rangle/\sqrt{d_A}\). Its norm squared is the success probability on the maximally mixed input, not a universal input-independent success probability. It can be used in a declared input-reference experiment. It is not an all-input channel resource equivalence.

Serial composition is a link contraction. For square \(d\)-dimensional Kraus operators \(A,B\), contracting the normalized Choi vectors with a normalized Bell bra gives

\[
\langle\Phi_d|\bigl(|A\rangle\rangle/\sqrt d\otimes|B\rangle\rangle/\sqrt d\bigr)
=\frac1d|BA\rangle\rangle/\sqrt d
\]

with the appropriate middle-leg ordering. For unitary inputs this particular Bell branch has success \(d^{-2}\). Deterministic teleportation with corrections can use all branches in special cases; there is no claim that physical composition universally pays this factor. The point is that parallel tensor multiplication and serial channel composition are different operations, with probability conventions that cannot be discarded unnoticed.

## 6. Other forgetting maps

For a channel with Kraus operators \(K_i\), the noncommutative confusability graph is \(\operatorname{span}\{K_i^*K_j\}\). It is independent of Kraus representation and preserves independent tensor composition. It retains a zero-error communication task, rather than amplitudes. The explicit qubit depolarizing family \(N_\epsilon(\rho)=(1-\epsilon)\rho+\epsilon I/2\) has full graph \(M_2\) for every \(0<\epsilon<1\), although its noise strength varies; the identity endpoint has graph \(\mathbb C I\). This is a useful exact counterexample to using this quotient for continuously varying transmission quality. The known graph spectra are not the tensor spectrum under a different name.

Taking relative modular moments or quantum dichotomies retains inner-product and reference information. No map from their entire order to the tensor restriction semiring is established here. Mapping each positive pair to a chosen purification would fail implementation independence unless extra accessible interfaces were declared.

## 7. What information survives

| Feature | Tensor quotient | LOCC preparation spectrum | Declared output-pair/tester data |
|---|---|---|---|
| Nonzero scalar/success weight | Forgotten | Retained for \(\alpha>0\) | Retained in unnormalized pair |
| Schmidt imbalance | Forgotten at fixed bipartite rank | Retained for \(0<\alpha<1\) | Depends on reference/tester |
| Local-unitary phase | Free equivalence | Free equivalence | Can be observed against fixed interventions/reference |
| Coherent versus dephased alternatives | Pure tensor sector excludes the mixed object | Different resource domains; coherent GHZ is entangled | Distinguished if permitted interference test exists |
| Duration/implementation complexity | Absent | Absent unless added as resource data | Absent unless task/budget records it |
| Inaccessible environment | Must not be added silently | Retained factors must be declared | Quotiented at the channel/output level |

The legitimate correspondence is therefore narrow and useful: contextual pure preparations → established LOCC semiring → probability-forgetting tensor quotient. Extending the first arrow to arbitrary relational processes remains a separate problem.
