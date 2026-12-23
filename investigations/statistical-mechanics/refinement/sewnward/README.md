# Refinement Ward identities for a realized quantum state

A finite relative-frame system gives an exactly redundant time subdivision and a measurable quantum entropy. A spatial edge can be split into two paths, their durations can be redistributed, and the conditional replica experiment can be repeated on the refined system. For the same exterior apparatus its entire spectrum is unchanged. When the apparatus resolves a new boundary degree of freedom, the spectrum can change. The distinction is detectable in a ground state, without using channel capacity as an entropy coefficient.

## 1. Deriving the internal weight from the frame operation

Let an oriented quantum link transmit a relative frame \(g\) of a finite group \(G\), with orthogonal basis \(|g\rangle\). Two links in series transmit the product \(ab\). If the middle system has no independently supplied frame, a change of its own convention by \(h\) acts as \((a,b)\mapsto(ah,h^{-1}b)\). Assume that this change is unobservable even in coherent tests at the external endpoints, that an internal split preserves the external quantum state reversibly, and that the frame acts in its ordinary, untwisted representation. The fibers \(ab=g\) are single transitive orbits. An invariant pure amplitude on each fiber is constant, and normalization of the embedding then gives
\[
 V|g\rangle=|G|^{-1/2}\sum_{a\in G}|a,a^{-1}g\rangle
\]
in the no-phase convention. Changes of external phase conventions must be carried with the port when testing this equation. Splitting either of two links first gives the same coherent amplitude \(1/|G|\) on every three-link realization of \(g\). The added relative-frame coordinate can be removed reversibly. Dephasing those summands is a physically different preparation.

This derives a particular statistical normalization from the operational frame hypothesis. It does not derive unobservability of an actual laboratory carrying a clock, a memory or a third reference. In a finite system the normalized Haar projector \(|G|^{-1}\sum_h U_h\) implements the constraint on the coherent subspace. A classical random twirl applied as a channel to an arbitrary input generally produces a mixture and must be distinguished from this projector.

## 2. Transport and energy under an invisible subdivision

Take \(G=S_3\) on a ring with no charges at its vertices. The retained global Hilbert space consists of class functions of the total holonomy \(g_1\cdots g_m\). An orthonormal basis is supplied by its three real characters, with representation dimensions \(d=(1,1,2)\). In a material register basis its wavefunction is \(\chi_R(g_1\cdots g_m)/6^{m/2}\). The kinetic term on link \(e\) is a symmetric transposition hop
\[
 r_e\left(I-\tfrac13\sum_{\tau\ {\rm transposition}}L_\tau^{(e)}\right).
\]
Add a measurable bias \(-s\chi_{\rm st}(g_1\cdots g_m)\), where \(\mathrm{st}\) is the standard two-dimensional representation. It is a global coupling to a probe transported around this small ring. The kinetic sum is local. This model has evolving electric-flux sectors and no claim to a local relativistic field of matter.

Because the average over transpositions is central, its action on an encoded character is the same whichever link carries the hop. The spectrum of \(I-\frac13\sum_\tau L_\tau\) on the three characters is \(0,2,1\). Multiplication by \(\chi_{\rm st}\) follows from ordinary representation products. With \(\lambda=\sum_e r_e\) the physical generator is
\[
 H(\lambda,s)=\lambda\,{\rm diag}(0,2,1)-
 s\begin{pmatrix}0&0&1\\0&0&1\\1&1&1\end{pmatrix}.
\]
This derives the spatial consistency of the transfer operator before temporal subdivision. The refinement comparison holds the integrated scattering rate \(\lambda\) fixed; subdivision into two independent full-strength scatterers would change the experiment. Coherent evolution \(e^{-itH}\) or positive Euclidean propagation \(e^{-TH}\) then compose at the state level. The two terms of the generator do not commute. Sector mixing and nonuniform vacuum probabilities are consequences of the specified energy and bias. Unmarked splits give \(Z(T_1,T_2,r;s)={\rm Tr}\,e^{-(T_1+T_2)H(\sum r_e,s)}\). Its temporal Hessian in \(\log Z\) is \({\rm Var}(H)\begin{pmatrix}1&1\\1&1\end{pmatrix}\). At \(\lambda=1,s=0.37,T=0.8\) its eigenvalues are 0 and 1.016570. A redistribution costs exactly zero, while changing the total elapsed time changes the preparation. The local frame entanglement formula and the pure two-dimensional gauge heat-kernel sewing law have precedents. [Gauge-theory entropy](https://arxiv.org/abs/1109.0036) · [Heat-kernel lattice sewing](https://arxiv.org/abs/2104.01824)

The direct check acts on the individual group registers for one, two and three links. The independently computed physical and embedded transfer generators agreed to \(1.4\times10^{-16}\), and Euclidean propagations agreed to \(8\times10^{-17}\). With an electric-flux operator inserted at the movable intermediate time, a tested matrix element changed from \(-0.130502\) to \(-0.150740\) when that time moved from 0.16 to 0.57 with total duration 0.80. The probe distinguishes its time because it fails to commute with \(H\). An observable total time and an unobservable intermediate subdivision coexist.

## 3. Sewing an actual source-selected vacuum

Prepare the unique ground state \(\sum_R a_R|R\rangle\) of \(H(1,0.37)\). It has \(p_R=|a_R|^2=(0.79969634,0.00559565,0.19470801)\); a source scan keeps \(\lambda\) fixed. For one connected interval with a nonempty complement, independent references at its two endpoints allow sewing the complete local link registers. Expanding \({\rm Tr}\,D_R(g_A)D_R(g_{\bar A})\) in matrix indices and using Schur orthogonality gives \(d_R^2\) equal Schmidt probabilities \(p_R/d_R^2\) in each sector. After splitting links strictly inside either bank, the embedding is a product of local isometries. More generally, with \(b>0\) interface endpoints, the reduced spectrum contains \(d_R^b\) copies of \(p_R/d_R^b\). Direct singular-value decompositions of register amplitudes verified this for rings with two to five links and for two disjoint measured intervals.

For two endpoints the actual vacuum entropy is
\[
 S_B=H(p)+2\sum_Rp_R\log d_R=0.796283\ {\rm nats}.
\]
The measured representation record contributes 0.526360 nats, and the realized endpoint entanglement contributes 0.269923 nats. Sewing only the central flux record measures \(H(p)\). In the endpoint-equipped experiment both parts are retained. [Representation and edge terms](https://arxiv.org/abs/1811.10785)

**An exactly attainable completion optimum.** Among all physical circle states giving this full interval marginal, the diagonal probabilities are fixed at \(p_R\). The global maximum entropy is \(H(p)\). Dephasing the vacuum by a nondestructive measurement of its native electric Casimir attains it, since that operator has three distinct eigenvalues here. No energy constraint is imposed on this completion problem. Thus
\[
 S_{\max}(E|B)=-2\sum_Rp_R\log d_R,\qquad
 Q_n^{\max}=\frac{\sum_Rp_R^n}{\sum_Rp_R^n d_R^{2(1-n)}}.
\]
The maximally compatible lift and the physical pure vacuum have the same regional marginal. For the latter, the numerator of \(Q_n\) is one and the conditional entropy is \(-S_B\). An energy-constrained preparation would have its own allowed extensions. The earlier fixed-energy compensation results require precisely that specification.

There is an independent operational price for the term in the maximum. Given the measured sector \(R\), endpoint-equipped banks actually share a pure maximally entangled state of rank \(d_R^2\). They can distill \(2\log d_R\) nats of pure entanglement per recorded copy and spend the same amount to prepare those copies again in the asymptotic iid protocol. A sector measurement gives the relative frequencies and makes the cost reversible conditional on the shared record. Thus \(-S_{\max}\) equals the distillable entanglement of the realized, flux-measured state in this instrument. This price concerns the correlations already present. Strictly gauge-invariant local operations without endpoint reference access need not distill the matrix-index resource.

Differentiation with respect to \(s\) gives a nontrivial comparison, in nats per source unit.

| Reading in the same preparation | Slope |
|---|---:|
| Regional modular expectation with reference generator held fixed | \(+2.901356\) |
| Whole pure vacuum conditional entropy from the replica ratio | \(-2.901356\) |
| Optimized conditional entropy from the replica ratio | \(-1.309169\) |
| Distillable endpoint entanglement conditioned on the flux record | \(+1.309169\) |
| Entropy of the flux record | \(+1.592187\) |

The source also has an ordinary energy response: \(\partial_s E_0=-\langle\chi_{\rm st}\rangle=-1.049919\), and \(\partial_s\langle\chi_{\rm st}\rangle=2.833438\). The source is a physical holonomy probe before it is used in either derivative. The whole-vacuum replica and the optimized one agree on which subdivisions are invisible while differentiating different statistical functionals.

## 4. What the Ward identity says

Let \({\cal D}_t=\partial_{T_1}-\partial_{T_2}\) at fixed time units, or \({\cal D}_r=\partial_{r_i}-\partial_{r_j}\) for two link pieces in series. Physical transfer intertwining and commuting the regional swap through the two local encodings imply, for either quotient just specified,
\[
 {\cal D}\log Z=0,\qquad {\cal D}\log Q_n=0,\qquad
 {\cal D}\,\partial_s\partial_n\log Q_n\big|_{n=1}=0 .
\]
For the ground-state preparation one may put the operator \(e^{-T H}\) before the cut and take \(T\to\infty\) at fixed source. For a finite transfer preparation the unmarked temporal identity already holds at finite \(T\). All nonzero supported spectra in the finite calculation specify the continuation in \(n\). The identity also holds for each integer swap separately. It follows because the ordinary and replica experiments both descend to the same quotient by the unmarked refinement. It states that a particular displacement is redundant. It imposes no numerical relationship between changing the holonomy bias and changing any physical metric. The family above exhibits physically distinct ordinary, vacuum and optimized derivatives all satisfying that Ward identity. Access to the intermediate time, to the interior reference or to a new endpoint changes the operational question.

## 5. A spatial boundary and a four-dimensional elementary move

A separate finite flat-frame check makes the dependence on the boundary detector explicit in three spatial dimensions. Use \(Z_2\) frames on vertices, link states \(x_{uv}=s_u\oplus s_v\), and the normalized coherent sum over all flat, gauge-equivalent assignments of a connected simply connected complex. Fixing one vertex avoids double counting. This is an exact vacuum of commuting vertex-average and triangular-flatness projectors in the trivial-boundary sector. Two tetrahedral three-balls meet on the triangle \(012\). The upper bank has its three spokes and the three interface links; the lower has its three spokes. Independent endpoint references allow the extended link-state readout. On either connected bank every boundary frame modulo one common shift is distinguishable. Its uniform Schmidt rank is \(2^{b-1}\) for \(b\) shared vertices. This follows by conditioning both pure regional vectors on their common relative boundary frame: different values have disjoint basis support, and the interior sums factor at fixed value.

Insert vertex 5 in that same triangular interface, triangulate both adjacent cells and extend the local register detector to the newly exposed endpoint. Old link products and all old Wilson-loop measurements are preserved. The regional purity drops from \(1/4\) to \(1/8\), increasing the *actual* vacuum entropy by \(\ln2\). Conversely, reversing the flat-link encoding gives the old registers plus one uniform relative coordinate. Tracing that coordinate and using the transported old cut gives \(1/4\) exactly on both triangulations. This coarsened logical readout may involve decoding across the new boundary; an observer restricted to the old unchanged primaries without a compatible inverse need not implement it by a simple partial trace. No identification of the number of vertices with proper area was used.

There is an independent bulk normalization test on a four-simplex. For the normalized topological flatness amplitude with a fixed external link assignment, stellar subdivision inserts one internal vertex and five relative links. The old boundary must already be flat. If it is, the only freedom is the new internal frame, which gives two lifts. Averaging its two unmarked values with normalized Haar weight cancels the multiplicity exactly. All \(2^{10}=1024\) assignments of the boundary were enumerated. Sixteen were compatible, each with two lifts, and every normalized amplitude equaled its coarse value. More generally on a simply connected complex with connected fixed boundary, every admissible boundary assignment extends in \(|G|^{V_{\rm int}}\) ways. Summing one normalized internal frame per vertex cancels that factor. This is a spacetime composition rule for the flat, no-excitation sector. Finite-energy propagating matter, finite-temperature fine-link defects, independently priced proper area and a gravitational curvature susceptibility have not been derived in this check.

The strongest constructive conclusion is that the same statistical organization can protect a transfer amplitude and the entire physical conditional replica from unmarked spatial and temporal subdivisions, even when the vacuum has a measurable entropy response. A detector that promotes an internal label to a boundary observable sees additional statistical information. To derive gravitational equilibrium one still needs an independently measured spectral curvature response on the surviving *physical* deformations and a dynamical identity connecting its coefficient to the realized replica insertion.

Run the [solver](ward.py) with Python, NumPy, SciPy, and threadpoolctl. Its default behavior prints the [measurements](ward.json); running with the optional \(\texttt{--write}\) flag regenerates the JSON.
