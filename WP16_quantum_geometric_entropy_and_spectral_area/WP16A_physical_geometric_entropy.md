# WP16A — Physical geometric entropy

## Result and scope

There is no state-independent rule that converts the entropy of whatever subsystem has been named “geometry” into gravitational area. The defensible candidate is the entropy of actual physical interface degrees of freedom, together with the center and conditional-state contributions required by the specified regional algebra and gluing prescription. Even that candidate must pass an independent spectral-area test. A positive interface multiplicity is not a derivation of its area dependence.

This report fixes the entropy definitions, proves the finite-dimensional interface decomposition and its differential, and gives an obstruction to any proposed spectral entropy correspondence. The obstruction applies even when the selected resource invariants are genuine. It identifies information that the geometry discards and that the entropy can retain. It does not prohibit a more informative physical resource theory or a restricted geometric phase from satisfying an area law.

All logarithms are natural and entropies are dimensionless; restore Boltzmann's constant only as an overall multiplier. Area has the square of the independently calibrated length unit. Thus an entropy density has units of inverse area.

## 1. Nine quantities that must remain distinct

| Quantity | Definition and input | Why it is not automatically gravitational entropy |
|---|---|---|
| Geometric subsystem entropy | S_G=S(Tr_M ρ) for a physically specified geometry–matter factorization or algebra | The split can be internal, rather than spatial. Bulk occupation and shape distributions contribute. |
| Regional entanglement entropy | S(ρ_R) in a type-I regulator, or a specified finite subtraction/relative quantity for a continuum algebra | It depends on the region, state, cutoff and algebra. Bare type-III von Neumann entropy is not a finite observable. |
| Statistical microstate entropy | log Ω for a specified shell of distinguishable physical states, or the entropy of a specified measure | Shell, gauge quotient, resolution and ensemble are data. A count becomes the von Neumann entropy only for the corresponding uniform state. |
| Physical interface entropy | Entropy of actual boundary relationships or gluing states that remain after the physical constraints are imposed | Existence, independence and localization of the states must be established; an auxiliary label need not be a state. |
| Algebraic center entropy | H(p_z) for probabilities of the center sectors of a specified algebra | A different algebra can have a different center. Conserved charge sectors need not be central in the full exchange algebra. |
| Extended-Hilbert-space entropy | Entropy after a specified isometric embedding into regional tensor factors | The embedding introduces physical edge conventions. Different extensions cannot be silently identified. |
| Gauge representation term | Σ_z p_z log dim V_z when the reduced representation factor is maximally mixed | dim V_z is different from the dimension of a gauge-invariant intertwiner space and from a gauge orbit volume. |
| Renormalized generalized entropy | A consistently renormalized sum of gravitational/interface and matter terms | Only the sum is invariant under the chosen redistribution of local counterterms. A bare term alone is regulator dependent. |
| Effective-action gravitational entropy | The replica/conical variation of the same physical action and measure, with appropriate boundary/contact terms | A normalized conditional state or an ordinary partition function at replica number one does not determine this continuation. |

This classification is operational: each expression needs a preparation, algebra, comparison map and counting convention. It is not a list of nine independent contributions to be added. Several entries describe the same physical information in different representations, so adding all of them would double count it.

The finite gauge-theory decomposition into center, representation and conditional terms is established in Donnelly's analysis, especially Eqs. (27)–(32). Its boundary terms and bulk conditional term have different extensivity properties. [Donnelly, 2012](https://arxiv.org/abs/1109.0036).

## 2. Physical extension and exact entropy decomposition

Fix a regional observable algebra

\[
\mathcal A_R=\bigoplus_z B(\mathcal H_{R,z})
\]

and a physical extension whose reduced state, up to a state-independent regional unitary, is

\[
\rho_R^{\rm ext}=\bigoplus_z p_z\,\rho_z\otimes\tau_z. \tag{A1}
\]

Here p_z≥0, Σp_z=1, and ρ_z and τ_z are normalized positive matrices. The sector label is an actual distinguishable regional charge or relationship. The interface state τ_z must come from the physical gluing map, not from a degeneracy chosen after observing the desired area.

One sufficient construction starts with matched charge sectors in
\(\bigoplus_z\mathcal H_{R,z}\otimes\mathcal H_{\bar R,z}\),
embeds each sector with a fixed bipartite interface state χ_z, and uses orthogonal complementary sector spaces. Tracing the complement removes the off-diagonal sector blocks and leaves
\(\tau_z=\operatorname{Tr}_{\bar R}|\chi_z\rangle\langle\chi_z|\).
Merely writing a direct sum without this reduced-state property does not prove (A1). A coherent superposition in a single untraced system does not acquire Shannon entropy until the specified restriction or trace removes its coherence.

**Proposition A1 (interface decomposition).** Under (A1),

\[
S(\rho_R^{\rm ext})
=H(p)+\sum_zp_zS(\rho_z)+\sum_zp_zS(\tau_z). \tag{A2}
\]

If τ_z=I/d_z, the last term is Σp_z log d_z. For a general interface state it is at most that quantity.

**Proof.** Diagonalize ρ_z and τ_z with eigenvalues λ_zi and μ_zj. The nonzero eigenvalues of (A1) are p_z λ_zi μ_zj. Substituting these into −Σx log x, and using Σ_iλ_zi=Σ_jμ_zj=1, separates the three terms. Zero eigenvalues are treated by 0 log 0=0. The bound S(τ_z)≤log d_z follows from
\(D(\tau_z\Vert I/d_z)=\log d_z-S(\tau_z)\ge0\),
with equality precisely at maximal mixing. □

The algebraic entropy in this trace convention is

\[
S_{\rm alg}(\rho,\mathcal A_R)
=H(p)+\sum_zp_zS(\rho_z).
\]

For a fixed extension define

\[
L_R=\bigoplus_z S(\tau_z)I_z.
\]

Then \(S(\rho_R^{\rm ext})=S_{\rm alg}+\langle L_R\rangle\).
The operator belongs to the center of the logical regional algebra. The same structure arises in complementary-recovery quantum codes. Harlow derives a central entropy operator and the corresponding entropy and modular identities; that result alone does not identify it with an independently reconstructed spatial area. [Harlow, 2017, §5.2](https://arxiv.org/abs/1607.03901).

The physically relevant question is therefore whether \(L_R\), the whole boundary entropy, or some consistently renormalized combination has the required area differential. Calling L_R an “area operator” before that test would assume the bridge that WP16 investigates.

### 2.1 Gauge representation dimension versus invariant multiplicity

For a compact gauge group, a representation decomposes as
\(\mathcal H=\bigoplus_z V_z\otimes N_z\).
Gauge invariance of a reduced state can force identity on V_z by Schur's lemma, producing log dim V_z. The multiplicity space N_z contains another set of physical choices. Imposing a global singlet constraint selects \(\operatorname{Inv}(\bigotimes_i V_i)\); its dimension is generally neither \(\prod_i\dim V_i\) nor the number of representation labels.

For 2n spin-half factors, the singlet multiplicity is the Catalan number
\[
\dim\operatorname{Inv}[(\mathbb C^2)^{\otimes2n}]
=\frac{1}{n+1}\binom{2n}{n}.
\]
The unrestricted dimension is 4^n. Treating these as the same count misses a constraint contribution of order \(\frac32\log n\). Section D proves this counting statement and explains why a supplied spin area eigenvalue is not yet genuine spectral area.

## 3. The differential contains more than the edge count

Work on a faithful stratum where p_z>0, the ranks are fixed and the extension varies smoothly. Differentiating (A2) gives

\[
dS_R^{\rm ext}
=\sum_z dp_z[-\log p_z+S(\rho_z)+S(\tau_z)]
+\sum_zp_z\,dS(\rho_z)
+\sum_zp_z\,dS(\tau_z). \tag{A3}
\]

The constant −1 in dH drops out because Σdp_z=0. At fixed interface states the last sum vanishes. If the embedding itself changes, it must be included; a unitary mixing regional and complementary degrees of freedom is not a harmless coordinate change.

For a fixed rank-d_z maximally mixed interface, log d_z is a fixed number. Changing d_z is usually a discrete change of Hilbert space, requiring a comparison construction or a thermodynamic limit. It cannot be differentiated as if an arbitrary real dimension were available. A smooth spectral area varying while all d_z and p_z are fixed has no entropy response from this term.

Even if \(\log d_z=\eta A_z+c\) happens to hold, the full entropy need not obey \(dS=\eta\,d\langle A\rangle\). Sector weights give the independent −log p_z term; the conditional states contribute their own modular gradients. Conversely a first-law relation at one reference can hold without an exact finite count relation in every sector. The complete necessary-and-sufficient condition is the quotient-gradient certificate in WP16F.

**One-sector example.** A qubit interface with τ=diag(p,1−p) has entropy h(p), while its support count is log 2. The support and maximal possible entropy do not change with p. At p≠1/2, dh/dp=log[(1−p)/p] is nonzero. Neither the rank nor the existence of two gluing labels determines the actual entropy.

**Two-sector example.** Take one-dimensional conditional spaces, p=(1/3,2/3), and maximally mixed edge dimensions d=(2,3). Then
\[
S_R^{\rm ext}=h(1/3)+\tfrac13\log2+\tfrac23\log3.
\]
The center term survives even if both sectors have the same independently measured area. If all probability-transfer tangents are physical, that immediately tests the proposed identification.

## 4. Why WP15's geometric entropy is insufficient

In the inherited fixed-volume spin example, geometric cells have an empty state and a two-dimensional intertwiner space. At fixed total volume, the number of occupied cells is fixed while vacancy location and internal shape remain physical. For the two exchange branches,

\[
S_G(p)=h(p)+\log v+p\log g,\qquad
S_M(p)=h(p)+(1-p)\log m.
\]

At the balanced reference g=m and p=1/2,
\[
dS_G=(\log g)\,dp,\qquad dS_M=-(\log g)\,dp.
\]

Those are real responses on a substantial constrained state space. But the supplied face Casimirs remain fixed. This refutes \(dS_G=\eta\,dA_{\rm face}\) for that area and that tangent domain. It does not refute the existence of an appropriate boundary entropy or another independently measured geometric observable.

Five distinct diagnoses must remain available:

1. **Wrong entropy:** the geometry–matter split is not the inside–outside spatial split.
2. **Insufficient area observable:** fixed face areas can miss internal shape and other relational information.
3. **Bulk versus interface:** vacancy and excitation multiplicities are physical without being boundary multiplicities.
4. **Small representation sector:** low-spin discreteness limits smooth geometric interpretation, but increasing spin cannot by itself erase independent probability entropy.
5. **A structural obstruction:** any spectral description that stays fixed along an entropy-changing physical direction is insufficient for that entropy on that domain.

WP16 pursues the last point abstractly and then tests a different small common model in which the genuine spectral area actually varies. It does not enlarge WP15 until a desired area law appears.

## 5. A vertical-fiber obstruction to spectral entropy

Let \(\mathcal M\) be a smooth manifold of physical states or configurations with fixed comparison conventions. Let T_x be the allowed tangent space at x, fixed by independently specified physical constraints. Let
\[
\Psi:\mathcal M\longrightarrow\mathcal Y
\]
be the selected genuine spectral data, and let
\(A_{\rm spec}=a\circ\Psi\)
be an independently calibrated area reconstruction. The data may contain many spectral points and a physical scale; this proposition does not reduce them to one chosen invariant.

**Theorem A2 (fiber obstruction).** If
\[
dS_x(X)=\eta\,dA_{{\rm spec},x}(X)
\quad\hbox{for every }X\in T_x,
\]
then
\[
dS_x(X)=0\quad
\hbox{for every }X\in T_x\cap\ker d\Psi_x. \tag{A4}
\]
Consequently one physical entropy-changing direction invisible to all the selected spectral data disproves the proposed first law on that tangent domain.

**Proof.** The chain rule gives
\(dA_x(X)=da_{\Psi(x)}(d\Psi_xX)\).
For \(d\Psi_xX=0\), this is zero. The claimed first law then forces dS_x(X)=0. □

**Corollary A3 (integrated correspondence).** On a connected smooth physical domain, a fixed η and the identity dS=η dA on its full tangent bundle imply S−ηA is constant.

**Proof.** Connected manifolds are path connected by piecewise smooth paths. Integrating d(S−ηA)=0 along such a path yields equal endpoint values. If the allowed tangents form only a distribution, the conclusion holds on its accessible components, not automatically on the entire manifold. □

This theorem is elementary but decisive: reconstructing area faithfully within a chosen resource geometry does not make that geometry informationally complete for every entropy.

### 5.1 Full ordinary spectral blindness along an invertible-filter orbit

Consider
\[
|\psi_p\rangle=\sqrt p\,|000\rangle+\sqrt{1-p}\,|111\rangle,
\qquad0<p<1.
\]
Every pair of these states is related by invertible local linear filters in both directions. For the ordinary tensor-restriction preorder, any monotone spectral homomorphism F therefore has the same value on them: monotonicity in both directions gives equality. The reduced entropy of one party is h(p), which changes except at p=1/2.

Thus no area depending solely on this *full ordinary spectral profile* can reproduce that regional entropy on the full p-family with a nonzero constant η. This is stronger than the observation that a small list of invariants misses some shapes.

There is no contradiction with probability-sensitive entanglement theory. Physically scaled filtering succeeds only with a particular probability, and success probabilities matter for reliable asymptotic protocols. The ordinary preorder deliberately forgets them. Nor is this a proof that the shared-label Euclidean spectral sector is invalid. It is a proof that its use must be accompanied by the physical information needed for the entropy under examination.

The p→0 endpoint changes tensor rank and is excluded from the smooth stratum. The test does not use a rank-changing singularity.

### 5.2 Same geometry, different physical multiplicity

Suppose a transport experiment fixes Ψ. Add an actual d-level interface factor invisible to that experiment, with state I/d. The operational geometry of the selected transport sector remains the same, but its extended entropy increases by log d. Conversely vary the transport controller while keeping the dimension and chosen state of that factor fixed; the interface count does not change while area can.

These are two different complete physical theories or preparations. They are not gauge transformations of one full theory, and they need not have identical enriched resource spectra. They prove underdetermination from the selected geometric sector, which is exactly the data claimed to determine area. An assertion that a fuller theory fixes both requires that fuller theory and its measure.

## 6. Absolute, asymptotic and first-variation area laws

The following statements have different strengths:

* **Absolute law:** S=ηA+c throughout a physical phase.
* **Leading asymptotic law:** \(S_N=\eta A_N+o(A_N)\) along a specified sequence.
* **First law at a reference:** \(dS=\eta\,dA\) on all allowed reference tangents.
* **Uniform asymptotic first law:** the normalized derivative of the remainder tends to zero uniformly on a prescribed compact family and tangent norm.

An absolute smooth law implies the first law. A leading asymptotic law by itself does not. For example,
\[
S_N(q)=\eta N a(q)+\sqrt N\sin(Nq)
\]
has a uniformly subextensive remainder, but its derivative is \(N^{3/2}\cos(Nq)\). This analytic example isolates the inference failure; WP16E gives statistical qualifications and WP16D treats discrete counts. Physical counting functions are often step functions, so a smoothing/window prescription and its scale must precede any derivative.

If \(\log\Omega_N(q)=\eta A_N(q)+r_N(q)\), uniform differentiability requires control of dr_N as well as r_N. If the physical state is not uniform on the counted shell, one also needs control of the entropy deficit \(\log\Omega_N-S(\rho_N)\) and its derivative. Small relative entropy density alone is not derivative control.

## 7. Which entropy should enter the gravitational test?

WP16 does not select a unique universal formula from kinematics alone. It selects a procedure:

1. Specify the physical regional algebra and gluing/extension map.
2. Identify genuine physical interface states and their measure after constraints.
3. Decide which entropy is held distinct from matter, with an explicit counterterm and cutoff convention.
4. Reconstruct area independently from genuine operational spectral data, including scale.
5. Test the full entropy differential against that area on the complete physical tangent space.
6. Check that the same decomposition and density work on overlapping regions and under the continuum/coarse-graining limit.

The working candidate is the physical, consistently renormalized interface contribution required by that construction. A statistical multiplicity of compatible boundary relationships is a plausible microscopic source, not a definition of area. Its suitability is conditional on Gates 3–8. Ordinary subsystem entropy remains useful as a diagnostic and as the entropy in an independently proved compensation theorem; identifying it with gravitational geometric entropy requires an additional result.

The remaining reports supply independent spectral reconstruction (B), information-theoretic limitations (C), actual boundary counts (D), generalized statistical compensation (E), the exact area certificate (F), local transfer (G), common-measure normalization (H), and the final common-model audit (I–J).

## Reproduction and verification

The finite entropy and filter controls are reproduced by code/entropy_fiber_obstruction.py. The proofs above do not depend on a numerical fit. The entropy ledger records which quantities have been defined or realized and which remain physical hypotheses. The primary-source ledger distinguishes inspected equations from background references; no historical priority is claimed for the elementary decomposition, first law or resource-theoretic facts.
