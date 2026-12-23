# What modular transport does to a finite tensor price

The archive already proves a classification for full modular-time symmetry with fixed parties. This note applies it to a physical gate that acts directly on a Bell pair, compares its exact spectral price with a success probability, and derives a uniform price bound for any transported finite tensor. [Earlier classification and two-qubit example](../../../../research-history/working-papers/wp-m2-modular-symmetry/WPM2C_genuine_resource_modular_compatibility.md) · [Earlier proofs C.1–C.8](../../../../research-history/working-papers/wp-m2-modular-symmetry/proofs/resource_proofs.md)

## Which transformation is being priced?

Write \(T\preceq S\) if local linear maps take \(S\) to \(T\). A spectral point \(F\) is unital, additive on coherent direct sums, multiplicative on grouped tensor products, and monotone for this order. The fixed-party resource classes identify tensors that can restrict to one another. The spectral price \(C_F(T)=\log_2F(T)\) is defined here for nonzero resources. In a two-party problem, a matrix of rank \(r\) is locally equivalent to the diagonal tensor \(\langle r\rangle=\bigoplus_{j=1}^r1\). Therefore every normalized spectral point on the entire two-party semiring equals matrix rank. A binary shared bit across an edge of a region with three or more parties is a different object. There its price can depend on the chosen spectral point. [Spectral-point axioms](https://arxiv.org/abs/1709.07851) · [Regional pair lengths in the QRT manuscript](../../../../manuscripts/geometry-of-relationships/source/sections/s3_geometry.tex)

With the Heisenberg convention in the request, \(A(s)=e^{isK}Ae^{-isK}\) for \(K=-\log\sigma\), expectations can be evaluated using the active preparation \(T(s)=U_sT\), \(U_s=e^{-isK}\), on a pure input vector \(T\). This requires access to a physical unitary lift on the preparation Hilbert space. A density operator, a pure preparation tensor and the standard-form modular operator of an algebra are different mathematical objects. The reference itself is stationary since \([K,\sigma]=0\). An independent probe state can change under the same gate.

Three price comparisons are distinct. An arbitrary gate can be applied to a representative and the output can then be priced in the original laboratories. If the gate lifts to an order-semiring automorphism \(\phi_s\), it acts on resource classes, and \(F(\phi_s T)=(F\circ\phi_s)(T)\) is a genuine spectral evaluation. If one also transports the spectral point by \(F_s=F\circ\phi_s^{-1}\), then \(F_s(\phi_s T)=F(T)\) identically. The last equality tests microscopic covariance only when the transported laboratory and pricing operations can be selected independently. Local reversible gates keep every price fixed. A permutation of identical parties can permute multipartite labels and spectral points. Preserving a set of points or one price level is a weaker property than fixing each point. [Common-action proof](../../../../research-history/working-papers/wp-m2-modular-symmetry/proofs/resource_proofs.md)

## A bound uniform over every modular time

Let \(T\ne0\) be a finite tensor of tensor rank \(r\). Contracting locally along a nonzero coefficient and taking a rank decomposition give
\[
1\preceq T\preceq\langle r\rangle.
\]
A unital order-semiring automorphism fixes \(\langle r\rangle\), since it is the sum of \(r\) copies of 1. Consequently, for **every** genuine normalized spectral point, every time for which the resource action exists, and every finite \(T\),
\[
0\ \leq\ C_F(\phi_s T)\ \leq\ \log_2 r .
\]
The same estimate holds if an independently chosen normalized \(F_s\) varies with time. The proof needs no continuity or recurrence assumption. An order isomorphism between regional semirings also obeys the estimate when it intertwines the units, coherent sums and restriction. In particular \(D_{ij}(2)\preceq\langle2\rangle\) even when there are additional parties. Its dimensionless price is bounded by one. A binary full-party label has exactly unit price at all times.

Hence a fixed finite resource of positive price cannot obey \(C_F(\phi_sT)=c e^{\lambda s}\) for all \(s\in\mathbb R\) with real \(\lambda\ne0\). Each side of the proposed reciprocal pair separately violates the bound in its growing direction. A short finite-window signal is not excluded by this argument. For \(c=C_F(T)>0,\lambda>0\), agreement to relative error \(\epsilon<1\) on \(0\le s\le S\) requires \((1-\epsilon)c e^{\lambda S}\le\log_2 r\). A fixed multiplicative calibration of lengths scales both ends of the same inequality. Translation parameters, differences or ratios involving vanishing denominators, and sequences with increasing rank budget require separate physical definitions before this test applies. This deduction uses the elementary order bound also used for shared labels in the manuscript. It carries no claim of priority. [Shared-label normalization](../../../../manuscripts/geometry-of-relationships/source/sections/s3_geometry.tex)

## Fixed-party classification

On a faithful finite bipartite reference, suppose the physical implementers \(U_s\) preserve the resource unit on **every** equivalent representative for every real \(s\). Then \(U_s\) must preserve the nonzero product vectors. An invertible linear map preserving them in both directions is a local product, possibly followed by interchange of equal-dimensional factors. A continuous one-parameter group starting at the identity lies in the local connected component. Its Hermitian generator therefore has the form \(K_A\otimes I+I\otimes K_B+cI\), and normalization of \(e^{-K}\) gives \(\sigma=\sigma_A\otimes\sigma_B\). Conversely a faithful product state implements local modular unitaries and leaves all ordinary prices unchanged. The archive contains a direct tangent-space proof. This assertion concerns a fixed tensor presentation with arbitrary local restrictions. The hypotheses differ from those of a modular inclusion of regional observable algebras. [Local proof C.2–C.3](../../../../research-history/working-papers/wp-m2-modular-symmetry/proofs/resource_proofs.md) · [Product-vector preserver theorem](https://arxiv.org/abs/2407.16767)

## An active gate on a binary shared pair

Two fixed qubit laboratories share a thermal reference for a switchable interaction. Set \(P=|1\rangle\langle1|\otimes|-\rangle\langle-|\), with \(|-\rangle=(|0\rangle-|1\rangle)/\sqrt2\), and choose \(\sigma=e^{-P}/Z\), \(Z=3+e^{-1}\). This reference is faithful and separable. The Gibbs probabilities of its four product-basis states do not factorize. A pulse generated by the same projector implements the active modular unitary up to a scalar phase,
\[
U_s=I+(e^{-is}-1)P .
\]
Specifically, preparing at inverse temperature \(\beta\) with \(H=JP\) and choosing \(\beta J=1\) gives this gate after physical pulse duration \(\hbar s/J\) for \(s\ge0\). Its inverse is available by periodicity. This is a model-specific implementation of modular flow. The interacting pulse is a separately supplied physical operation. The ordinary price of its input or output charges only the pure preparation under the declared local restriction order.

For the Bell seed \(B=(|00\rangle+|11\rangle)/\sqrt2\) and local seed \(L=|+\rangle|0\rangle\), the absolute determinants of the output coefficient matrices are
\[
|\det(U_sB)|=\tfrac12|\cos(s/2)|,\qquad
|\det(U_sL)|=\tfrac12|\sin(s/2)|.
\]
At \(s=\pi\) the gate is controlled-NOT and interchanges \(B\) and \(L\). The initially genuine binary Bell-pair price falls from one bit to zero; the local seed rises from zero to one. The equivalent product representative \(|00\rangle\) stays product for all \(s\). At every \(s\notin2\pi\mathbb Z\), equivalent product inputs can therefore give inequivalent outputs. The active gate fails to descend to the resource preorder at these times. At \(2\pi\mathbb Z\) it acts as the identity. Some entangling times preserve the rank of the Bell seed, demonstrating why testing a single representative is insufficient. With co-transported laboratory factors the same Bell seed and its output have identical coefficients in their respective product bases.

A probability-sensitive measurement distinguishes states with the same rank. The optimal probability of distilling one exact Bell pair by single-copy LOCC from a normalized two-qubit preparation with squared Schmidt coefficients \(\lambda_{\max},\lambda_{\min}\) is \(2\lambda_{\min}\). This is an operational success probability for the output. For the two pulses it yields \(p_B=1-|\sin(s/2)|\) and \(p_L=1-|\cos(s/2)|\). An independent supply of identical copies takes \(1/p\) attempts on average per success when \(p>0\). No transformation-success information is available from the ordinary price alone. [Vidal, optimal single-copy local conversion](https://arxiv.org/abs/quant-ph/9902033)

| Modular parameter | Bell seed price (bits) | Local seed price (bits) | \(p_B\) | \(p_L\) |
|---|---:|---:|---:|---:|
| \(0\) | 1 | 0 | 1 | 0 |
| \(\pi/2\) | 1 | 1 | 0.292893 | 0.292893 |
| \(\pi\) | 0 | 1 | 0 | 1 |
| \(2\pi\) | 1 | 0 | 1 | 0 |

There is a genuine two-probe invariant in the same experiment. With concurrence \(q=2|\det T|\), \(q_B(s)^2+q_L(s)^2=1\). It is the trigonometric identity for this periodic gate. A conserved combination alone therefore has little power to diagnose Lorentzian structure. The full group law and the independently calibrated resource interpretation of the coordinates carry the physical content.

The executable builds the reference density, diagonalizes it to obtain the generator, and checks the output singular values at 17 times over two periods. It compares with the exact rank formulas, the concentration probabilities and the squared-concurrence identity. The determinants supply the classification arbitrarily close to the isolated rank jumps, where a numerical tolerance would be an unreliable classifier. [Code](../code/finite_flow.py) · [Computed results](../results/finite_flow.json)
