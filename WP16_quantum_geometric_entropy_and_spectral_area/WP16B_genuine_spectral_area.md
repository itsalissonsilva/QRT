# WP16B — Genuine spectral area from a physical service

28 November 2026. **Result:** a three-party heralded-transport experiment selects shared-label prices that admit a genuine spectral completion and determine a nondegenerate Euclidean triangle. Its area changes when physical channel capabilities change, with attempted-use units held fixed. No entropy enters the reconstruction. This is a two-dimensional interface construction, not a closed three-dimensional boundary or a gravitational area law. A theorem gives its calibration, probability requirements, nonlinear averaging distinctions and stability bounds.

P denotes a proof here; L an imported result; A a declared physical input; N an executable finite check; O an unresolved bridge. No historical novelty is claimed for the imported spectral or channel-capacity theorems. [Implementation](code/spectral_area_resources.py), [reconstruction ledger](ledgers/spectral_area_reconstruction.md), [sources](ledgers/spectral_sources.md), [baseline](ledgers/spectral_baseline.md).

## B1. The inherited genuine-extension requirement

Fix the complex three-party tensor semiring, with full-party coherent block sum, grouped tensor product, local-linear restriction and ordinary integer normalization. More generally let V be any fixed party set. Write D_S(q) for a q-valued shared label among S, padded by one-dimensional factors elsewhere. A singleton is equivalent to 1; D_V(q) is the integer q. For p({i})=0 and p(V)=1, a compatible point must satisfy F(D_S(q))=q^{p(S)}.

The exact retained criterion is

\[
\Delta_p\ne\varnothing\quad\Longleftrightarrow\quad
P(D(2))\preceq Q(D(2))\Longrightarrow P(2^p)\le Q(2^p)
\quad\text{for all }P,Q\in\mathbb N[x_S]. \tag{B1}
\]

Here the order is the **ambient inherited order on the actual generated image**, not a freely generated formal preorder. Necessity follows by evaluating a spectral point. Conversely two-way resource equivalences make polynomial evaluation well defined; the stated implications make it monotone. The order-embedding extension theorem supplies a full point. Comparing q^n to neighboring powers of 2 supplies all integer q. The imported extension step is [Wigderson–Zuiddam, Theorem 4.16](https://www.math.ias.edu/~avi/PUBLICATIONS/Wigderson_Zuiddam_Final_2025.pdf). This infinite characterization is not an algorithm and is not replaced by a finite list of triangle inequalities. **P/L, inherited from WP-S2C**

All completions agree on every polynomial expression in shared-label generators. An observable built from their calibrated values therefore need not select a unique point on arbitrary tensors. Full-fiber uniqueness remains unproved. The positive construction below uses the upper quantum functional for noncrossing cuts, a genuine full-semiring point by [Vrana–Zuiddam, Theorem 1.9](https://arxiv.org/html/2611.34664v1). Three singleton cuts are noncrossing. Its generator values follow by sandwiching flat Schmidt entropies between the upper functional and its weighted rank bound. This does not identify a geometric mean of flattening ranks with that functional on arbitrary sums. **L/P**

For example D_12(2) and D_13(2) have singleton rank profiles (2,2,1) and (2,1,2). Equal-weight geometric rank means give 36^{1/3} on their full-party direct sum, but 2·4^{1/3} for the sum of their separate values. The genuine functional obeys additivity. The implementation checks this finite distinction; it does not numerically compute the full spectrum.

## B2. Fixed physical channel; variable controller preparation

There are three peripheral parties and a hub that is not an output party. Each hub-to-party link transports a logical qubit. Storage, classical coordination and local preparation are available. Initially there is no shared entanglement. One resource unit is one attempted logical-qubit use; one fixed conversion factor ξ converts that count to a length convention. Neither ξ nor the attempt tariff changes between preparations. These are declared services and units, not consequences of abstract QRT. **A**

Each link has a controller qubit C and the same fixed isometry

\[
V|z\rangle_C|\psi\rangle_S
=|z\rangle_C\bigl[\sqrt{\eta_z}|\psi\rangle_B|e\rangle_E
+\sqrt{1-\eta_z}|e\rangle_B|\psi\rangle_E\bigr],
\qquad \eta_0=1,\quad\eta_1=\tfrac12. \tag{B2}
\]

The erasure flag e is orthogonal to the signal subspace. Orthogonality gives V*V=I. A dual-rail logical qubit with a vacuum erasure flag permits number-preserving routing of the signal excitation between B and E. The controller labels are unchanged. This is a finite channel model with a specified dilation, not an unimplemented price assignment.

For controller state ρ_C with p=⟨1|ρ_C|1⟩, discarding C and E gives

\[
\mathcal E_p(X)=(1-p/2)X\oplus(p/2)\operatorname{Tr}(X)|e\rangle\langle e|.
\tag{B3}
\]

The erasure probability is directly measurable using the flag. Coherences of ρ_C disappear from this reduced channel because the two output controller labels are orthogonal. They are not claimed to disappear from the full dilation or an experiment retaining coherent controller access. Four informationally complete signal preparations, five populations and three coherent phases verify (B3) in the executable. **P/N**

The memoryless service supplies a fresh independent copy of the controller preparation per attempt. More generally, for a correlated three-controller state, each individual link attempt uses an independent copy of that global preparation, accesses only C_i and discards the unused controllers. Thus marginal p_i still determine the service; simultaneous reuse of correlated controllers would be a different channel-memory experiment. Holding one unobserved branch z fixed across an entire run also produces correlated disorder. Re-preparing controllers may require work or fuel; this cost is outside the explicitly selected communication budget and must be included in a different combined resource task. The channel capability genuinely changes with p even though the wiring, isometry, physical energies and unit convention can remain fixed. Varying a modular reference while preserving this physical preparation does not change the channel or the area.

## B3. Reliable transport theorem and the success convention

Set η_i=1−p_i/2 and r_i=1/η_i. With two-way classical assistance, the qubit erasure channel has reliable quantum capacity η_i qubits per attempt; this is the exact erasure-capacity result of [Bennett, DiVincenzo and Smolin](https://arxiv.org/pdf/quant-ph/9701015), equation (2). One elementary achieving service sends Bell halves, keeps the heralded successful pairs in memory, and teleports. **L**

**Theorem B.1 — shared-label service cost.** For η_i>0, the asymptotic minimum total attempted qubit uses to prepare n copies of D_S(q), with global error tending to zero and success probability tending to one, is

\[
C_p(D_S(q))=\log_2q\sum_{i\in S}r_i\quad (|S|\ge2),\qquad C_p(D_{\{i\}}(q))=0.
\tag{B4}
\]

Costs are per output copy. For a tensor product of shared-label resources, their costs add.

**Proof.** The hub prepares the desired pure state locally, creates reliable Bell resources separately on each required link and teleports each local subsystem. Compressing the exact q^n-dimensional subsystem into ⌈n log₂q⌉ qubits has negligible rate overhead. Across the i-versus-rest cut the target has n log₂q entanglement, and link i is the only quantum channel crossing that cut. Its assisted erasure capacity gives at least n log₂q/η_i attempts to leading order. Summing the independent cut bounds yields the achieved total. A product of shared labels has cut entanglement equal to the sum of its incident log-label sizes, proving the extension. ∎ **P/L**

In the elementary Bell-half service, m attempts give Bin(m,η) successes. For mη>n,

\[
\Pr\{\operatorname{Bin}(m,\eta)<n\}
\le \exp[-2(m\eta-n)^2/m]. \tag{B5}
\]

Taking m=(n+n^{2/3})/η gives cost per success tending to 1/η and failure tending to zero. Alternatively unlimited retry until n successes has mean n/η attempts and almost-sure termination; an expected-budget convention alone does not impose a fixed deadline. The saved binomial probabilities illustrate the fixed-budget version.

Ordinary local-linear restriction retains any nonzero successful branch and ignores its probability. Under that convention a single non-erased branch exists for every η>0, so this loss-dependent reliable cost cannot be inferred from the ordinary tensor preorder. Treating rare filters as free erases the mechanism. The two-way classical side channel, memory, success criterion and charged attempts are indispensable physical assumptions. The construction links reliable costs to ordinary spectral **generator data**; it does not prove that every reliable operational cost on arbitrary coherent sums is the logarithm of one ordinary Strassen point.

## B4. Genuine spectral completion and triangle area

Let s=r_1+r_2+r_3 and μ_i=r_i/s. Choose the genuine singleton upper quantum functional F^μ. On every shared-label generator,

\[
\log_2F^\mu(D_{ij}(2))=\mu_i+\mu_j,
\qquad \log_2F^\mu(D_{123}(2))=1.
\tag{B6}
\]

The physical scale accompanying the normalized point is λ=ξs. Thus

\[
l_{ij}=\lambda\log_2F^\mu(D_{ij}(2))=\xi(r_i+r_j),
\qquad V_1(123)=\lambda=\tfrac12(l_{12}+l_{13}+l_{23}).
\tag{B7}
\]

λ varies with the measured total cost; ξ, the unit conversion, remains fixed. Because r_i>0, all triangle inequalities are strict. The lengths determine a Euclidean triangle up to rigid motions and reflection. For a planar convex body V₁ is half its perimeter; hence the full triple generator also agrees with the geometry, not only the three pair distances. The selected data admit a full genuine point and satisfy every inherited polynomial restriction automatically. **P/L**

Its reconstructed area is

\[
A_{\rm spec}(p)=\xi^2\sqrt{s r_1r_2r_3},\qquad
\frac{\partial A_{\rm spec}}{\partial p_i}
=\frac{A_{\rm spec}}4\left(\frac{r_i^2}{s}+r_i\right).
\tag{B8}
\]

The derivative follows from d log A=(ds/s+Σ_i dr_i/r_i)/2 and dr_i/dp_i=r_i²/2. This is a nonlinear observable of calibrated genuine spectral data. It is not itself a spectral homomorphism, an entropy, or an operator expectation without further choices.

With ξ=1, p=(0,0,0) yields sides (2,2,2), A=√3; p=(1,0,0) yields (3,3,2), A=√8. The side ratios change, excluding a pure change of units. The Hilbert dimensions and independently counted boundary registers can remain unchanged. The physical interpretation is a geometry reconstructed from this specified service. Agreement with an independently measured spatial metric, a gravitational area, or a universal area for all possible operational services has not been established. **P/N/O**

The shared controller model in E/F/G uses unequal controller energy gaps and resonant matter partners. Its state variations can change these same p_i and therefore this same area. A constraint on s is a constraint on half-perimeter/service budget; it is not three-dimensional volume. An independently supplied bulk-volume charge is logically separate.

## B5. Nonlinear reconstruction, mixtures and coherences

Three procedures must be distinguished. For a recorded branch z, one may reconstruct A_z from its channel. A specified branch-area operator is then Â=Σ_z A_zP_z; its expectation is E[A_z]. One may instead average calibrated edge lengths and compute A(E[l_z]). Finally one may pool independent attempts, measure the averaged channel and infer its reliable costs: r_i=1/E[η_{i,z}], generally different from E[1/η_{i,z}].

For equal probabilities of the branch geometries p=(0,0,0) and p=(1,0,0), with ξ=1,

\[
\mathbb E[A_z]=\frac{\sqrt3+\sqrt8}{2},\qquad
A(\mathbb E[l_z])=\frac{\sqrt{21}}2,\qquad
A(\mathcal E_{\rm pooled})=\frac{\sqrt{40}}3.
\tag{B9}
\]

They are three different, operationally specified numbers. A coherent superposition of controller branches and the diagonal mixture with the same populations have the same pooled reduced channel in (B3), while the full controller observable statistics can distinguish them. No general operation makes a nonlinear inference A(ρ) affine in ρ. Calling it an area operator requires a declared quantization/measurement prescription; the branch prescription and the pooled service prescription do not coincide. **P/N**

Geometric superselection is likewise an assumption, not a consequence of spectral values. For states with off-diagonal sector coherences, an accessible classical branch readout implements a dephasing instrument. Entropy of that readout, entropy of the original state and geometric area are distinct quantities. Nothing here recovers affine offsets or cut intersections from an encoding that discarded them; WP-S2F/WP9's data-processing obstruction remains intact.

## B6. General simplex reconstruction, overlap scales and stability

For an independently justified Euclidean simplex, calibrated edge lengths give

\[
G_{ab}=\tfrac12(l_{0a}^2+l_{0b}^2-l_{ab}^2),\quad
A_{012}=\tfrac12\sqrt{\det G_{2}},\quad
V_{0123}=\tfrac16\sqrt{\det G_{3}}. \tag{B10}
\]

Positive definiteness, appropriate dimension, incidence, orientability where needed and matching induced face metrics must be established before gluing. Equal face areas do not suffice. For a supplied three-dimensional shape-matched boundary, summing the reconstructed triangular face areas defines its area. This does not prove that arbitrary source costs supply the necessary simplex data or a physical boundary.

For a positive-width subregion U, e_U=log₂F_V(D_U(2)) and the inherited normalized restriction is

\[
F_U(T)=F_V(\iota T)^{1/e_U},\qquad
\lambda_U=\lambda_V e_U,
\quad\lambda_U\log_2F_U(T)=\lambda_V\log_2F_V(\iota T).
\tag{B11}
\]

Padding is not a homomorphism between the two full-party block-sum operations. Scale ratios must compose on nested overlaps; arbitrary independent normalizations can spoil gluing. Areas use λ², not λ. The explicit pair restriction of the triangle checks (B11). Zero-width/degenerated faces require a separate analysis.

For G positive definite,

\[
\delta A=\tfrac A2\operatorname{Tr}(G^{-1}\delta G).
\tag{B12}
\]

If E=G^{-1/2}δGG^{-1/2} has norm at most ε<1 in a two-dimensional face, then A(G+δG)/A(G)=√det(I+E) lies in [1−ε,1+ε]. This proves a finite stability bound; the code checks random deterministic-seed perturbations. Uniform control by absolute length error additionally needs a lower Gram eigenvalue bound. For measured transmissions η_i≥η_min and |δη_i|≤δ<η_min,

\[
|\delta r_i|\le\frac{\delta}{\eta_{\min}(\eta_{\min}-\delta)}.
\tag{B13}
\]

With N independent flag observations per link, a union Hoeffding bound gives simultaneous |η̂_i−η_i|≤√[log(6/α)/(2N)] with probability at least 1−α. Combining these bounds controls the inferred area on a nondegenerate compact shape class. The current data are exact synthetic experiments, not laboratory estimates. **P/N**

## B7. Scope boundaries and higher-degree obstructions

Four positive singleton weights still have a genuine spectral completion, but their pair distances do not automatically have the compatible Euclidean all-subset interpretation. Four equal r_i=1 give six edges 2 and full source cost 4. A Euclidean regular tetrahedron with those edges has V₁=6 arccos(−1/3)/π≈3.649, not 4. Thus the successful triangle construction cannot be advertised as a tetrahedral-volume realization. **P/N**

A normalized fiber is invariant under overall geometric dilation; an absolute area requires scale. Linear logarithmic prices have degree one under length scaling, whereas area has degree two. Squaring a price does not produce a spectral point: a unital point must send the integer 2 to 2, whereas F² sends it to 4. Products of points similarly fail direct-sum normalization. Moreover any unital coefficientwise-monotone map from the ordinary tensor semiring to nonnegative power series has zero positive-degree coefficients: T≼R(T) and the integer currency has only its constant coefficient. These inherited obstructions do not forbid nonlinear geometric reconstruction; they forbid mistaking it for a new ordinary additive spectral valuation.

The construction establishes actual variable reliable capability, a genuine compatible three-party fiber, calibrated generator lengths, an independent geometric area and explicit averaging/stability controls. It leaves open a physical three-dimensional boundary with full compatible resources, a universal service selection, an intrinsic quantum area observable, a state-counting area law and its gravitational first variation. C–G examine these separate bridges.
