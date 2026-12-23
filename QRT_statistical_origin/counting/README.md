# How an interface can select the matter modular response

A matter excitation can consume a physical piece of an interface. If the number of possible completions of the interface grows exponentially with its area, this exchange can determine the excitation's equilibrium probability. The same completions have a measurable entanglement across the interface. This provides two independent ways to determine the coefficient in \(\delta S_D+\eta\,\delta A\).

## The material system and its vacuum

Use the earlier strip of identical, edge-glued triangular tiles. Its independent price calibration gives three equal sides of length 2 in material reference units. A branch containing \(n\) tiles has area \(a_0 n\), \(a_0=\sqrt3\), by the area of an equilateral triangle and additivity on the glued strip. The operational observable is the mean of these recorded branch areas. The geometry apparatus is in its ready states for statistical readout. This construction uses the earlier local spectral atlas and does not require a single price for distant endpoints. [Original strip and price calibration](../../WP17_physical_boundary_charges_and_connected_spectral_modular_equilibrium/WP17D_connected_spectral_geometry.md)

Here the **Hamiltonian and the statistical preparation are new**. There are \(m\) matter ports and \(Q\) available tile slots. The occupied slots form a prefix. Each occupied tile carries a flavor 0 or 1, and adjacent 1s cannot dock. Each word is stored in two readable endpoint registers, one on each bank. Each inside port contains a charge bit and a neutral register recording that bit. These correlations are specified physical degrees of freedom. They allow the matter reduction and the exterior reduction to be read on distinct algebras. Other choices of what each bank records can change the measured information. The matter lives at the interface and has no assumed relativistic stress tensor.

A basis state in the conserved sector is
\[
 |x\rangle_D|x\rangle_{\rm inside\ record}
 |w_n\rangle_{C_-}|w_n\rangle_{C_+},\qquad n+q=Q,\quad q=\sum_i x_i .
\]
The same physical charge is carried by an excitation and an assembled tile. Local moves flip a legal tile flavor, hop a matter excitation to a neighboring port, or exchange one excitation for the tip tile at the corresponding slot. Ports lie beside slots \(Q-m+1,\dots,Q\). Swaps update the inside records, and flavor moves update both endpoint labels. A local penalty or an invariant register encoding implements the matched pairs. Fixed \(Q\) is a symmetry of each move. There is no constraint on \(q\), area or entropy separately.

Take the positive Hamiltonian \(\sum_{c\sim c'}t_{cc'}(|c\rangle-|c'\rangle)(\langle c|-\langle c'|)\), on the physical sector. Each undirected edge is one of the local moves, with positive rates depending only on its neighborhood. Summing over untouched exterior configurations gives a local term. Flavor flips reach the zero word at fixed length. Hops move a vacancy or a charge to the tip and allow every successive exchange between neighboring lengths. The configuration graph is connected. Its finite-volume ground state is therefore unique in the sector and has equal amplitudes on all legal configurations, independently of the positive move rates. This is the detailed-balance ground-state construction. It supplies a reciprocal exchange and an independently selected reference. We have no size-independent gap estimate. [Henley's construction](https://arxiv.org/abs/cond-mat/0311345)

## From complete relative entropy to a reduced variational principle

Let \(g_n=F_{n+2}\) be the number of legal words, including \(g_0=1\). The recursion \(g_n=g_{n-1}+g_{n-2}\) follows by conditioning on the last flavor. Write \(Z=\sum_x g_{Q-q(x)}\). The matter marginal of the ground state is diagonal with
\[
 p_x^0=g_{Q-q(x)}/Z,\qquad K_D(x)=\log Z-\log g_{Q-q(x)} .
\]
The same distribution is obtained by tracing the **maximally mixed state of the complete physical charge sector**, \(\sigma=I_Q/Z\). For any prescribed matter distribution \(p\), relative entropy to this faithful complete reference satisfies
\[
 \min_{\rho:\rho_D=p}D(\rho\Vert\sigma)
 =D(p\Vert p^0),\qquad
 S_D(p)+\sum_xp_x\log g_{Q-q(x)}=\log Z-D(p\Vert p^0).
\]
Indeed dephasing any joint state in the configuration basis preserves its matter marginal and increases its entropy. At fixed \(p\), uniform conditional probability for the \(g_{Q-q}\) allowed words then maximizes that entropy. The constrained search derives the completion term. It assumes no conservation of a reference modular sum. The mixed reference and the pure ground state have different complete relative entropies and identical matter marginals. Relative entropy to a pure ground state would be infinite away from its support.

On an independent strip held at length \(n\), the endpoint words form a maximally entangled pair of Schmidt rank \(g_n\). With the inside matter assigned to \(X\), outside bank \(Y\), and no exterior matter, the usual \(E=[I(X:Y)-I(M_X:M_Y)]/2\) equals \(\log g_n\) in the calibration. This uses all endpoint flavors. Its flat coefficient per material area is
\[
 \eta_{\rm strip}=\lim_{n\to\infty}\frac{\log g_{n+1}-\log g_n}{a_0}
 =\frac{\log\varphi}{a_0},\qquad \varphi=(1+\sqrt5)/2 .
\]
The code calibrates with lengths 64 and 65 before varying any matter source. This readout is of a material interface. It has no independently defined proper collar width in three space dimensions.

With \(r_n=\log[1-(-\varphi^{-2})^{n+2}]\), the exact matter gradient gives
\[
 \boxed{\delta\langle K_D\rangle+\eta_{\rm strip}\delta A=-\sum_x\delta p_x\,r_{Q-q(x)}.}
\]
For \(n\ge n_{\min}\) the absolute right side is bounded by \(\|\delta p\|_1\,\varphi^{-2(n_{\min}+2)}/[1-\varphi^{-2(n_{\min}+2)}]\). This applies to any differentiable virtual preparation in the physical sector at the reference, including perturbations outside the detailed-balance family. It also quantifies the error in extending the reduced entropy maximum from completion count to independently measured area. The sign follows from physical exchange, \(\delta n=-\delta q\). The matter modular cost per charge and the entropy per unit area both follow from the same count. Earlier WP17 selected its chemical potential independently and noted that it could differ from the counting coefficient. Here the finite total charge reservoir selects the subsystem populations even though the unbounded grand-canonical strip would diverge at \(\lambda=\log\varphi\). [Earlier distinction between the two coefficients](../../WP17_physical_boundary_charges_and_connected_spectral_modular_equilibrium/WP17I_common_measure_and_gravitational_normalization.md)

## The full detector measures the fluctuating length too

There is a correction visible with the existing statistical observable. For a ground-state source weighting a configuration by \(e^{t f(x)/2}\) in amplitude, the exterior can distinguish the value of \(n\) and its word. The full state is pure and \(E=S(Y)\). Exactly,
\[
 E=H(q)+\sum_xp_x\log g_{Q-q(x)},\qquad
 S_D+E=\log Z-D(p\Vert p^0)+H(q).
\]
Here \(H(q)\) is the entropy of the **one** fluctuating total matter charge. The \(m\) matter bits themselves retain their full Shannon entropy in \(S_D\). The extra term has been retained in all measurements. At the unbiased reference the first-order formula \(\delta(S_D+E)=\delta H(q)\) extends to any smooth pure-state variation in the encoded sector: the two reference marginal logarithms are diagonal, and their sum on a configuration is \(-\log p^0(q)\) plus a constant. At this reference the full information can change even when the independently calibrated area prediction for matter is accurate.

For an equilibrium source \(f\), the tilted parent is obtained by making each move annihilate the locally weighted amplitudes. For example the two components of an edge vector are proportional to \(e^{t(f(c')-f(c))/4},-e^{-t(f(c')-f(c))/4}\). A bounded function of one or two nearby sites changes only nearby Hamiltonian terms. Each readout is on the ground state of its own Hamiltonian. These source derivatives are virtual static susceptibilities. The time derivative in any fixed ground state is zero.

Set \(Q=2m\). For a local source \(f=x_1\), the distribution of the bits approaches a product of Bernoulli variables of probability \(p=1/(1+\varphi)\); the completion remainder above is uniformly exponentially small. At the unbiased reference exchangeability gives the one-site entropy slope of the total charge as \(1/m\) times the uniform-source slope. For a binomial distribution the interior asymptotic \(H(q)=\tfrac12\log[2\pi e m p(1-p)]+O(m^{-1})\) gives
\[
 \delta H(q)=\frac{1-2p}{2m}+O(m^{-2})\quad(f=x_1).
\]
The differentiable expansion follows by Taylor-expanding log-binomial coefficients on the central window and using exponential tails, uniformly for \(p\) bounded away from 0 and 1. The script uses the finite charge distribution directly. With a source on both adjacent occupied ports, it uses \(E[x_1x_2\mid q]=q(q-1)/[m(m-1)]\).

| Ports \(m\) | Local source | \(\delta S_D\) | \(\delta E\) | \(\delta(S_D+E)\), nats per source unit |
|---:|---|---:|---:|---:|
| 4 | one port | +0.113591 | −0.075064 | +0.038527 |
| 32 | one port | +0.113599 | −0.109822 | +0.003777 |
| 512 | one port | +0.113599 | −0.113368 | +0.000231 |
| 2048 | one port | +0.113599 | −0.113541 | +0.000058 |
| 2048 | adjacent pair | +0.086782 | −0.086622 | +0.000159 |

The area and matter terms individually retain a finite nonzero limit under each local source. With the **uniform** source \(f=q\), the full statistical residual tends to \((1-2p)/2=0.118034\) nats per source unit even though its relative size vanishes. These different limits follow from the spatial support of the source. No entropy or residual has been divided by the number of ports.

There is also an exact coherence control. Dephase the entire encoded ground state in the physical configuration basis, and apply that same dephasing before reading out each tilted preparation. At zero source this gives the maximally mixed charge sector that entered the complete relative-entropy calculation. The matter marginal, exchange count and rod areas are identical to those in the coherent experiment. On the dephased flat strip the two banks are classical copies of a word, so their half mutual information is \(\tfrac12\log g_n\). At variable length \(Y\) is determined by the record in \(X\), giving \(E=\tfrac12 S(Y)\). Repeating the independent calibration after dephasing leaves the large-strip one-site **area** defect \(+\tfrac12\log\varphi\,p(1-p)=+0.05679935\). Thus the complete trace extremum determines the matter marginal, while the coherence of the physical relationship records determines whether the information meter gives the same coefficient. The dephased-source experiment is a preparation/readout control, not adiabatic evolution of the pure vacuum.

We separately applied ordinary longitudinal potentials \(-h x_1\) and \(-h x_1 x_2\), changing no transition rates in the parent. In a 144-state sector, direct ground-state diagonalization and the excited-state susceptibility agreed. The two sources gave \(\delta S_D=0.40870819,\ 0.18684898\); the signed defects using the flat-calibrated area were \(-0.00028927,\ +0.00001593\). The **full** statistical slopes were \(-0.11519479,\ +0.07033361\). The large-size local-source result in the table is for the specified solvable source family. The ground-state gap and ordinary-field susceptibility have not been extrapolated for the full interacting Hamiltonian. [Diagonalization and fields](ground.py) · [Ground-state data](ground.json)

## A change of the microscopic weights that distinguishes pressure from entropy

Allow the amplitude of a word containing \(k\) ones to be proportional to \(z^{k/2}\). This is a local flavor bias in the same detailed-balance construction; every charge exchange and all rod prices are unchanged. From the transfer recursion \(Z_n(z)=Z_{n-1}(z)+zZ_{n-2}(z)\) the matter modular cost per lost tile tends to \(\lambda=\log\nu,\ \nu=(1+\sqrt{1+4z})/2\). However the independently measurable entanglement of the two banks at fixed \(n\) is \(s_n=\log Z_n-\log z\,\partial_{\log z}\log Z_n\). Its limiting slope per tile is
\[
 s_{\rm flat}=\log\nu-\log z\,\frac{z}{\nu\sqrt{1+4z}} .
\]
At \(z=2\) a one-port source leaves an absolute **original-equation** defect of \(+0.05134424\) nats in the large strip. The flat calibration is repeated with the biased vacuum, so this failure survives using the correct coefficient for that state. Detailed balance and the exchange symmetry alone permit it. It isolates a physical requirement for this route: the incremental log statistical weight of the available completions must equal their independently measured incremental sharing of information. In this model equal-amplitude sampling gives that equality. The experiment does not establish that a relativistic vacuum enforces equal weights.

[Counting solver and finite-source protocol](completions.py) · [Raw responses, both biases and all sizes](results.json)
