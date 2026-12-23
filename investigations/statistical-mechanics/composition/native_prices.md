# The entropy visible to a native transmission and the area of its neighboring ports

The starting operation is the manuscript's heralded qubit transmission. An attempt consumes one use whether it passes or erases. The objective is the original shared Bell label. Ideal local operations and classical messages are free. The output of the calculation is the price of edges and the area reconstructed from them. Neither the source nor the charge per attempt is specified using entropy or a target metric. [Original star calculation](../../../manuscripts/geometry-of-relationships/source/sections/s3_geometry.tex) · [Erasure-channel capacity](https://arxiv.org/abs/quant-ph/9701015)

## A quotient determined by the native process

Consider a physical shutter with two control states, pass and erase. The qubit and its local purifying path record are inside the device. With \(\Pi=|1\rangle\langle1|\) the controlled delivery or reflection and a publicly distinguishable herald induce the channel
\[
 {\cal E}_\sigma(\rho)=p\,\rho\oplus(1-p)|{\rm er}\rangle\langle{\rm er}|\operatorname{tr}\rho,\qquad
 p=\operatorname{tr}\Pi\sigma .
\]
This follows by tracing out the two paths after the controlled transformation. The herald probabilities can be measured on every attempted use. Charges are applied before the result is revealed. As in a channel capacity experiment, the client can encode inputs, relay, and use feedback, while the channel being priced is held fixed. A preparation of the device, or destructive tomography of its matter register on a separate specimen, is a physical operation distinct from invoking the channel. Both halves of the path-record purification can be on the device side of a transmission cut. No preparatory entanglement between terminal laboratories pays for the task.

For fresh devices on each call, substituting equal single-use channels in any adaptive circuit leaves every external probability unchanged. This follows by inserting the maps into the circuit in time order, including identity maps on quantum memories and the conditioned control after each classical result. Conversely a single public herald distinguishes any two different values of \(p\). The one-port process quotient is therefore exactly \(p\). Sequential unbuffered conduction on two independent ports multiplies their pass probabilities. Parallel heralds have joint product distributions. Buffered repeat-until-success transmission costs \(1/p\) attempts per delivered qubit. These are different physical compositions of the same instrument.

Let the chosen regional matter receiver include the physical shutter qubit. At a faithful reference its completion slope is \(\ell(X)=\operatorname{tr}X\log\sigma\) under the original pure-ground-state energy hypothesis. Every trace-zero Hermitian qubit tangent can be reached by smoothly varying a local purification of a faithful state. A fixed finite gap and a smooth normalized ground-state variation give \(O(s^2)\) original excess energy. Bounding the excited probability by that energy divided by the gap bounds the maximum total entropy change by \(O(s^2\log(1/|s|))\) at fixed dimension. Thus the derivative of the optimum contributes zero. This uses the original budget on the same full finite preparation. It need not hold under a finite-temperature or altered external budget.

For this device the exact part of infinitesimal statistical sufficiency can be decided:
\[
 \ell\ \text{descends to the full transmission process}
 \quad\Longleftrightarrow\quad
 \log\sigma \in {\rm span}_{\mathbb R}\{I,\Pi\}.
\]
Indeed the kernel of the process consists of \(\operatorname{tr}X=\operatorname{tr}\Pi X=0\). Its annihilator is the stated span. On the trace-norm unit ball of those invisible tangents the largest possible \(|\ell(X)|\) is the operator-norm distance of \(\log\sigma\) from that span, by duality. For the qubit it is the magnitude of the off-diagonal entry of \(\log\sigma\) in the pass/erase basis. The equivalences defining the quotient were fixed by testing complete transmission circuits, independently of any entropy or price–area equality.

Here there is a physical source of sufficiency. Prepare the control coherently with a path record
\[
|\Psi_{p,t}\rangle=\sqrt{1-p}|0\rangle|b_0\rangle+\sqrt p|1\rangle|b_1\rangle,\qquad
\langle b_0|b_1\rangle=t\quad\text{real}.
\]
A nondemolition copy to an initially blank orthogonal record gives \(t=0\), hence \(\sigma=\operatorname{diag}(1-p,p)\) by a partial trace. Therefore \(\ell=-H'(p)\,\delta p\) on **every** control tangent, including coherent ones, with \(H'(p)=\log[(1-p)/p]\). No finite statistical discrimination condition has been imposed. The reference probability and length unit are available before perturbation.

The same operations admit a different vacuum record. A controlled unitary on the local tag varies its overlap while fixing \(p\). The channel, all its adaptive compositions and all their Bell prices are then **exactly** invariant. But with \(D=[(1-2p)^2+4p(1-p)t^2]^{1/2}\),
\[
 \frac{d C}{dt}=\frac{2p(1-p)t}{D}\log\frac{1+D}{1-D}.
\]
This derivative is \(0.56784572\) at \(p=1/4,t=0.6\). It vanishes at the orthogonal-record reference. Both vacua may be selected by a finite local gap term \(I-|\Psi_{p,t}\rangle\langle\Psi_{p,t}|\); the source is an ordinary tag rotation under the **same original** energy test within each experiment. The switch itself is active in the channel. The statistic being lost is the coherence of the physical switch, as observed on separate preparations. If the observer is restricted to its classical herald algebra, its entropy instead is \(H(p)\) in both cases. Changing that observer is a physical change to the question.

## A connected graph with six independently priced strains

Put identical orthogonally recorded shutters on the bonds of the face-centred cubic (FCC) graph. The graph can be specified by even-sum integer triples and the twelve nearest displacements, comprising opposite pairs of \((1,\pm1,0),(1,0,\pm1),(0,1,\pm1)\). These are incidence labels. Lengths follow from costs. Each direction class has an independently preparable success probability \(p_e\). Copies are fresh for each attempt, and the explicit source family preserves this independence. A simultaneous correlated channel with memory would require its own capacity calculation.

The price of one shared bit between two vertices is the shortest path in weights \(1/p_e\). Along a path, creating Bell links then swapping attains this price asymptotically. For the converse take the distance-from-source potential \(f\) in those weights, truncated at the target distance. Integrate the Bell entanglement bound over cuts \(\{v:f(v)<t\}\) separating the two terminals. A use of edge \(uv\) crosses a set of thresholds of length \(|f(u)-f(v)|\). Its expected entanglement increase is at most \(p_{uv}\) ebits across each crossed cut, so its integrated contribution is at most one. A completed Bell label contributes the full distance. This proves the bound also for adaptive routing starting without shared consumable ebits. Memory inside the same local station is allowed. Every nearest edge is uniquely shorter than any alternative in a neighborhood of the uniform reference. Its measured length is \(l_e=\xi/p_e\), where \(\xi\) is a fixed length per attempt. Triangular face pair prices have a genuine local spectral realization using positive singleton-arm weights \((l_{ij}+l_{ik}-l_{jk})/2\) in length units. We use pair prices and local simplicial reconstruction. We make no spectral-point claim about all multipartite tasks on the full FCC graph.

Three primitive FCC vectors and their three differences make a tetrahedron with six operated edges. Its physical Gram is fixed by \(G_{ij}=(l_{0i}^2+l_{0j}^2-l_{ij}^2)/2\). Translation-invariant probabilities on the six classes give a compatible affine Gram for the lattice. This does not equate its flat simplicial metric to graph shortest-path distances for arbitrarily distant terminals. At the uniform reference, in an orthonormal frame reconstructed from that tetrahedron,
\[
 b_e^{\mathsf T}h b_e=-2\,\delta p_e/p
\]
for each of its six unit bond vectors \(b_e\). They span all symmetric spatial tensors. The solver perturbs each physical success probability and re-prices the six edges, then polarizes them. When the \(xz+\) and \(xz-\) drives are applied with opposite signs, every diagonal Gram derivative cancels. Only \(h_{xz}=h_{zx}=-2/p\) survives per unit differential drive. For \(p=1/4\) this is \(-8\). A screen along \(y\) has principal length slopes \(+4,-4\) and zero first area slope. The planes with normals \((x\pm z)/\sqrt2\) have opposite fractional area slopes \(+4,-4\). These are spatial sections of the reconstructed Gram. The null-clock interpretation requires an independent Lorentzian model. On this lattice the directly counted two-dimensional subgraphs below have axis or body-diagonal normals, not both of those tilted normals.

## Neighboring regions and the reference density

Use one physical matter receiver throughout: the control qubits of the actual bonds in the chosen material patch. Count each distinct bond once. At the reference, independent orthogonal records give
\[
 \delta C_R=-H'(p)\sum_{e\in R}\delta p_e .
\]
The modular derivative follows directly from the product-reference modular observable. Its statistical part also holds for correlated tangents with the same local marginals. The independent-link pricing calculation above defines the shared tested preparation space. The region is a material sheet observed through its native transmission controls. No matter wedge identification enters.

In the triangular layers, each face is an equilateral triangle of side \(l=\xi/p\). In the square layers, two orthogonal pairs of native directions give elementary squares of the same side. The plane, angle and areas come from the price Gram. For a patch made of either face family, internal edges are shared twice and boundary edges once. Write \(A_\triangle=\sqrt3\,l^2/4\). Differentiation of Heron's formula on the triangle and of the parallelogram Gram on the square gives the two **bulk** densities
\[
 \eta_\triangle=\frac{3pH'(p)}{4A_\triangle}
               =\frac{\sqrt3\,pH'(p)}{l^2},\qquad
 \eta_\square=\frac{pH'(p)}{l^2}.
\]
For every compatible small homogeneous strain, and also for arbitrary individual triangle-edge first variations in the piecewise flat triangular patch, the finite boundary identity is
\[
 \delta C_R-\eta_{\rm family}\delta A_R
       =-\frac{H'(p)}2\sum_{e\in\partial R}\delta p_e .
\]
For example the derivative of one triangle is \((2A_\triangle/3)\sum_{e\in f}\delta l_e/l\). Multiplying by the bulk coefficient gives half of the sum of its three link completion slopes. For a square the corresponding derivative is \((l^2/2)\sum_{e\in f}\delta l_e/l\). Summing either expression proves the identity. Hence a shared physical edge cannot be counted as two fresh independent registers. For bounded source strength the boundary remainder per area decays as perimeter divided by area. The equality is exact for changes supported away from the boundary in the triangular case. Increasing the physical patch at fixed link size is a thermodynamic limit, distinct from replacing each link by a finer device at a fixed proper size.

Both coefficients can be read without perturbations. The number of distinct bulk bonds per proper area is \(2/l^2\) in a square layer and \(2\sqrt3/l^2\) in a triangular layer. At \(p=1/4,\xi=1\) the two densities give \(0.0171658170\) and \(0.0297320672\) nats per area. Their ratio is \(\sqrt3\). Both families occur in the **same connected vacuum** with exactly the same shutter, task, probability and physical length unit. The difference survives increasing patch size and using the full six-dimensional space of homogeneous strains. For example, a uniform change of all six successes gives the same fractional area response on every plane, but gives different completion densities. A pure \(xz\) drive gives opposite signs on body-diagonal triangular planes with opposite \(n_xn_z\). Thus the calculation retains angular information.

## What one can test on an unperturbed vacuum

For a homogeneous affine spatial perturbation of a matched planar bank of these native binary links, define from reference counts alone
\[
 K_n=\frac1{A_0}\sum_{\text{distinct links in the plane}} b_e b_e^{\mathsf T},
 \qquad P_n=I-nn^{\mathsf T}.
\]
Ignore or explicitly subtract the boundary excess as above. Substitution of the physical link derivative gives the exact pair of bulk responses
\[
 c_n=\frac{pH'(p)}2 K_n:h,\qquad d_n=\tfrac12 P_n:h.
\]
For this family with full six-dimensional priced strain, a single \(\eta\) across planes is possible precisely when \(K_n=(\rho/2)P_n\) with a common \(\rho\), provided \(pH'(p)\ne0\). Then \(\eta=pH'(p)\rho/2\). This is a microscopic, independently measurable vacuum test: count resolved native links and record their directions in the price frame. It uses no perturbed entropy, no stress tensor, and no fit. Here each plane has equal tangential second moments by its own lattice symmetry, but the two total densities differ. This locates the failed implication in this construction. It neither requires a pair description of a general entangled phase nor supplies a gravitational stress-to-strain response. No orientation-dependent cutoff or adjusted coefficient has been used to make the tests agree.

The sign is positive for \(0<p<1/2\), zero at \(p=1/2\), and negative for \(p>1/2\). The value is finite for positive finite \(l\) and faithful \(p\). At fixed \(p\) it scales as \(l^{-2}\). A common finite continuum limit would require physical information on the density and spectrum of resolved records as the operational cutoff changes.

The numerical archive contains all seven planes, six elementary drives, a signed shear, a mixed drive, and three patch sizes. It differentiates the entropy and exact finite Gram areas and counts the boundary registers from actual graph incidence. [Solver](planar_ports.py) · [Data](planar_ports.json)
