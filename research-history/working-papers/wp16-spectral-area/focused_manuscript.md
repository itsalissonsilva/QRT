# Spectral Area and Statistical Equilibrium: Conditional Correspondence and a Compatibility Obstruction

28 November 2026

## Abstract

An operational geometry and a statistical entropy need not contain the same physical information. We investigate their compatibility using two explicit quantum systems with operational interfaces and exact first-variation criteria. A controlled erasure instrument selects reliable communication costs that admit a genuine three-party tensor-spectral completion and reconstruct a variable triangle area independently of entropy. Coupling its controllers to matter gives nonzero compensating entropy responses at common physical temperature. Nevertheless, the controller entropy fails an area-gradient test on the full independently constrained tangent space. A separate system of ordered, distinguishable, disjoint interface patches has independently calibrated areas and integer internal multiplicities. Renewal theory yields its exponential counting rate; a smooth shell preparation has actual von Neumann entropy with derivative approaching the same rate with respect to measured mean area. We prove the required derivative rather than differentiating a scalar asymptotic. General charge-sector and common-potential theorems identify the mechanism and limits of statistical compensation. A constraint-quotient criterion exposes the additional modular-charge requirement, while a replica counterexample shows that even identical ordinary partition functions need not determine entropy. The results establish a conditional statistical correspondence and a concrete compatibility obstruction. Neither model supplies a connected gravitational boundary, a physical three-volume, a universal area density, or derived gravitational entanglement equilibrium.

## 1. The compatibility problem

Proposals relating quantum relationships, geometry and gravitation often contain three individually plausible statements. Operational resource data can determine geometric quantities. The number or entropy of boundary states can grow with area. Statistical equilibrium can exchange entropy between geometry and matter. Their conjunction is stronger than any of them: the same independently defined geometry, entropy, state, measure and physical variations must satisfy all three relations.

This distinction is especially important when the word “geometry” names an internal quantum subsystem. Its entropy can count controller uncertainty, excitation locations or quantum shapes without being the entropy of a spatial interface. Conversely, a genuine geometric reconstruction may discard probabilities that entropy retains. A boundary count is therefore useful evidence only after the physical states being counted and the area being compared have been independently specified.

Gravitational state-counting constructions provide instructive precedents. The isolated-horizon treatment of Ashtekar, Baez, Corichi and Krasnov begins with gravitational boundary conditions and an area spectrum; later counting analyses demonstrate the importance of the admissible configurations and projection conditions. Those premises cannot be removed while retaining their entropy coefficient. [ABCK](https://arxiv.org/pdf/gr-qc/9710007); [Meissner](https://arxiv.org/pdf/gr-qc/0407052). Likewise, local horizon thermodynamics and detector arguments use additional physical energy, observer or boost data. [Ghosh–Perez](https://arxiv.org/pdf/1107.1320); [Bianchi](https://arxiv.org/pdf/1204.5122).

Our purpose is narrower. We isolate the mathematical conditions connecting independently reconstructed spectral area to actual statistical entropy and test them in two small systems. The first provides variable geometry and exact statistical compensation in one model, but their gradients are incompatible. The second provides a positive statistical area law, including its derivative, on a restricted preparation family. These are separate results; the successful ingredient of one is not inserted into the other.

Throughout, logarithms are natural and entropy is dimensionless. Resource exponents explicitly use log₂. Physical area carries the square of a separately fixed length calibration. Finite-dimensional states use the ordinary Hilbert trace after the stated constraints and embedding. References to continuum gravitational or modular results retain their own hypotheses. The entropy identities and imported capacity, spectral and renewal theorems have established antecedents; no historical priority claim is made for them.

## 2. Physical entropy and a spectral obstruction

Suppose a physical regional restriction produces

\[
\rho_R^{\rm ext}=\bigoplus_zp_z\rho_z\otimes\tau_z,
\qquad \sum_zp_z=1,
\tag{1}
\]

where z labels distinguishable sectors and both conditional matrices have unit trace. The interface state τ_z must arise from an actual gluing or extension map. It cannot be chosen after an area coefficient is desired. Diagonalizing the blocks gives

\[
S_R^{\rm ext}=H(p)+\sum_zp_zS(\rho_z)+\sum_zp_zS(\tau_z).
\tag{2}
\]

For τ_z=I/d_z the final term is Σp_zlog d_z. It differs from both the center entropy H(p) and the entropy of the regional algebra without that extension. Such distinctions are essential in gauge systems and code-based entropy decompositions. [Donnelly](https://arxiv.org/abs/1109.0036); [Harlow](https://arxiv.org/abs/1607.03901). A representation dimension, an invariant-subspace multiplicity and a gauge orbit volume are not interchangeable counts.

On a faithful fixed-rank stratum, differentiation of (2) yields

\[
dS_R^{\rm ext}=\sum_zdp_z[-\log p_z+S(\rho_z)+S(\tau_z)]
+\sum_zp_zdS(\rho_z)+\sum_zp_zdS(\tau_z).
\tag{3}
\]

Normalization removes the constant term in dH. Thus even a conditional relation log d_z=ηA_z does not identify the full entropy gradient with η times an area gradient. Sector populations, conditional states and changing embeddings remain visible.

**Theorem 1: spectral fiber obstruction.** Let \(\mathcal M\) be a smooth physical state/configuration manifold, T_x its independently allowed tangents, and Ψ its selected genuine spectral data, including any physical scale. Suppose area is reconstructed as A=a∘Ψ. If dS_x=ηdA_x on T_x, then

\[
dS_x(X)=0\quad\text{for every }X\in T_x\cap\ker d\Psi_x.
\tag{4}
\]

*Proof.* The chain rule gives dA_x(X)=da_{Ψ(x)}(dΨ_xX). It vanishes on the stated kernel, so the asserted correspondence forces dS_x(X)=0. ∎

One entropy-changing physical tangent invisible to all the selected geometry data disproves the correspondence on that domain. This is a necessary condition, not a statement that no richer resource theory can encode the missing information. If dS=ηdA with fixed η holds on the full tangent bundle of a connected domain, integration additionally gives S−ηA=constant. With restricted tangents, that conclusion concerns only their accessible components.

A concrete obstruction occurs for

\[
|\psi_p\rangle=\sqrt p\,|000\rangle+\sqrt{1-p}\,|111\rangle,
\qquad 0<p<1.
\]

Any two such tensors are interconvertible by invertible local linear maps. Every monotone of the ordinary tensor-restriction preorder, hence every point of its full asymptotic spectrum, has the same value throughout the family. A one-party entropy is h(p), which varies. The ordinary preorder ignores filtering probabilities; reliable physical conversion does not. There is no contradiction: the information discarded by one operational convention is retained by the other.

## 3. An actual service with genuine spectral area

Consider a hub and three peripheral parties. Each arm transports a logical qubit. Storage, local preparation and two-way classical communication are available; no shared entanglement is initially free. One resource unit is one attempted qubit transmission. A single fixed conversion ξ turns this count into a length convention.

A controller qubit C selects a fixed isometry

\[
V|z\rangle_C|\psi\rangle_S
=|z\rangle_C\left[\sqrt{\epsilon_z}|\psi\rangle_B|e\rangle_E
+\sqrt{1-\epsilon_z}|e\rangle_B|\psi\rangle_E\right],
\quad \epsilon_0=1,\quad\epsilon_1=\tfrac12,
\tag{5}
\]

with an erasure flag orthogonal to the signal space. Orthogonality proves V†V=I. Tracing C and E for controller excitation probability p gives the erasure channel

\[
\mathcal E_p(X)=(1-p/2)X\oplus(p/2)\operatorname{Tr}X|e\rangle\langle e|.
\tag{6}
\]

Controller coherences disappear from this reduced channel, not from the full dilation. Each link attempt uses a fresh independent copy of the global controller preparation, accesses its relevant controller, and discards the unused ones. Reusing correlated controllers in a multi-link memory experiment would define a different service. Preparation and storage costs are outside this explicitly declared attempted-transmission budget.

Write ε_i=1−p_i/2 and r_i=1/ε_i. The assisted erasure capacity is ε_i qubits per attempt. [Bennett–DiVincenzo–Smolin, equation (2)](https://arxiv.org/pdf/quant-ph/9701015). Consequently, for a q-valued shared-label state D_S(q), |S|≥2, the reliable asymptotic cost is

\[
C(D_S(q))=\log_2q\sum_{i\in S}r_i.
\tag{7}
\]

To achieve this, the hub prepares the state, accumulates heralded Bell pairs and teleports its local factors. Across each participating terminal cut, the target requires log₂q ebits and that arm is the only quantum channel crossing the cut; the exact assisted-capacity bound gives the matching converse. The service requires vanishing error and success probability tending to one. Ordinary nonzero-postselection restriction alone would ignore the r_i dependence.

We now state precisely the imported spectral input. On the complex three-party tensor semiring, with coherent full-party direct sum, grouped tensor product, local-linear restriction and integer normalization, the upper quantum functional for any distribution μ over the singleton cuts is a genuine spectral point. This is a special case of the noncrossing theorem of [Vrana–Zuiddam, Theorem 1.9](https://arxiv.org/html/2611.34664v1). Its values on shared labels are

\[
\log_2F^\mu(D_{ij}(2))=\mu_i+\mu_j,
\qquad F^\mu(D_{123}(q))=q.
\tag{8}
\]

Here the flat Schmidt spectra attain the defining entropy value and the weighted-rank upper bound. The genuine functional, rather than an arbitrary geometric average of ranks on all tensors, supplies the completion. No finite metric test is substituted for full semiring compatibility.

Choose s=Σr_i, μ_i=r_i/s and λ=ξs. The calibrated lengths and area are

\[
l_{ij}=\lambda\log_2F^\mu(D_{ij}(2))=\xi(r_i+r_j),
\qquad
A_{\rm spec}=\xi^2\sqrt{s r_1r_2r_3}.
\tag{9}
\]

All triangle inequalities are strict. Heron's formula gives the area; the full triple generator also agrees with the first intrinsic volume, half the perimeter λ. Thus the physical prices select genuinely extendible data and a Euclidean triangle, without using entropy. The scale ξ is separately declared, not selected by normalized spectral data.

At ξ=1, controller programs p=(0,0,0) and p=(1,0,0) give sides (2,2,2) and (3,3,2), with areas √3 and √8. Their shape ratios change. This is a physical change of channel capability in fixed units. It reconstructs an operational interface, not an independently verified gravitational metric or three-volume.

Finally, mixtures require a specified measurement. Mean recorded-branch area, area of mean branch lengths, and area inferred from an independently pooled channel generally differ. The finite controller model below uses the pooled marginal service (6). The patch model instead records its species and uses their conditional branch areas. We never replace one prescription by the other.

## 4. General statistical compensation

Statistical equilibrium can be established independently of area. Its exact form depends on the physical tensor embedding and reference weights.

**Theorem 2: charge-sector compensation.** Suppose a sharp total-charge support has the actual embedding

\[
\mathcal H_Q=\bigoplus_q\mathcal H_{G,q}\otimes\mathcal H_{M,Q-q},
\quad g_q=\dim\mathcal H_{G,q},\quad m_q=\dim\mathcal H_{M,Q-q}.
\]

Both sides locally distinguish different q. Let P project onto this support, D=Σ_qg_qm_q and σ=P/D. With K_G=−logσ_G and K_M=−logσ_M on their supports,

\[
B:=P(K_G\otimes I+I\otimes K_M)P
=\bigoplus_q\log\frac{D^2}{g_qm_q}I_q.
\tag{10}
\]

For independently fixed expectation budgets C_a, put

\[
\mathcal C=\operatorname{span}_{\mathbb R}\{P,PC_aP\},
\qquad \mathcal T=\mathcal C^\perp
\tag{11}
\]

in the real Hilbert space of supported Hermitian matrices. Then d(S_G+S_M)=0 on all of T if and only if B∈C. With normalization alone, this is equivalent to constant products g_qm_q.

*Proof.* Partial tracing a tensor-block identity gives m_qI_{g_q} and g_qI_{m_q}; taking logarithms proves (10). The entropy first law gives d(S_G+S_M)(X)=TrBX. Its vanishing on C⊥ is equivalent to B∈C. Faithfulness on P makes every sufficiently small σ+tX positive. Coherences between charge branches are included; their first derivative pairs to zero with the block-scalar B. ∎

The embedding assumption matters. A generic gauge-singlet subspace need not be a direct sum of locally distinguished tensor blocks. Its actual partial traces must be computed. Noncommuting expectation constraints are permitted in (11), whereas simultaneous sharp noncommuting charge sectors are not generally available.

Joint maximum entropy alone also need not extremize the marginal sum. For a faithful state on its physical support,

\[
B=K_\sigma+\mathcal L_\sigma,
\quad
\mathcal L_\sigma=\log\sigma-P(\log\sigma_G\otimes I+I\otimes\log\sigma_M)P,
\quad\langle\mathcal L_\sigma\rangle=I(G:M).
\tag{12}
\]

At a joint constrained entropy maximum, the remaining criterion is whether L_σ lies in C. Small mutual information as an expectation does not bound this operator on every tangent. For block-product states σ=⊕_qp_qα_q⊗β_q, the extra defect is precisely ⊕_q(−log p_q)I_q. Sector populations remain important even without conditional correlations.

**Theorem 3: common generalized potentials.** For a physical product reference

\[
\sigma_G=Z_G^{-1}e^{-\sum_a\lambda_aQ_{G,a}},\qquad
\sigma_M=Z_M^{-1}e^{-\sum_a\lambda_aQ_{M,a}},
\]

every tangent preserving the total charge expectations obeys

\[
dS_G+dS_M=0,\qquad
dS_G=\sum_a\lambda_a d\langle Q_{G,a}\rangle.
\tag{13}
\]

*Proof.* The marginal logarithms sum to Σ_aλ_a(Q_{G,a}+Q_{M,a})+log(Z_GZ_M)I. Pairing with the tangent proves both statements. This does not require equal dimensions or commutation among the charges on a given side. The product reference also has L_σ=0, explaining why joint and marginal-sum first derivatives agree. ∎

For energy exchange the multiplier is a physically prepared common inverse temperature β, giving dS_G=βdE_G=−βdE_M. This is not obtained by declaring a state thermal with respect to its own modular generator. For a true interacting Gibbs state, reduced modular generators generally involve Hamiltonians of mean force, so the bare-energy identity requires an additional argument. Symmetry may protect it; generic interaction does not.

## 5. The full area criterion and its failure in the shared hub

Let B_G represent the independently defined geometric entropy gradient at a faithful reference. For a fixed linear area observable A and affine physical constraints with span C, the exact criterion is

\[
dS_{\rm geom}(X)=\eta d\langle A\rangle(X)\quad\forall X\in\mathcal T
\quad\Longleftrightarrow\quad
P(B_G-\eta A)P\in\mathcal C.
\tag{14}
\]

This follows by the same annihilator proof as Theorem 2. For nonlinear reconstruction A(ρ)=f(TrρO_i), replace A by the derivative representative A'_σ=Σ_i(∂_if)_σO_i. For a general regular physical constraint manifold F_a(y)=constant, the coordinate-free statement is

\[
dS_{\rm geom}-\eta dA\in\operatorname{span}\{dF_a\}.
\tag{15}
\]

Changing regional maps, traces or interface states contribute to dS before applying this criterion. At singular levels or changing ranks, an integrable tangent cone must replace a nominal linear kernel. Freezing all interesting variations can make a first law vacuous.

The criterion also supplies a complete finite diagnostic. Set b=Π_TB_G and a=Π_TA'_σ. For a≠0,

\[
\eta_{\rm LS}=\frac{\langle a,b\rangle_2}{\|a\|_2^2},
\qquad
\min_\eta\|b-\eta a\|_2^2
=\|b\|_2^2-\frac{\langle a,b\rangle_2^2}{\|a\|_2^2}.
\tag{16}
\]

A nonzero residual excludes every coefficient on the domain. Its normalized direction is an explicit failing tangent. With trace-norm-controlled tangents the corresponding dual quantity is the quotient distance inf_{Y∈C}‖B_G−ηA'_σ−Y‖∞. A small relative or dimension-normalized Hilbert–Schmidt error in a growing space is not automatically a dimension-independent physical estimate; an absolute uniform Hilbert–Schmidt bound does bound the operator norm.

We apply this to the actual controllers of Section 3 and three resonant matter partners. Choose gaps E=(0.6,1.1,1.7), β=0.8, and one additional matter spectator of gap 0.9. The controller and matter dimensions are 8 and 16. Define

\[
Q_i=n_{C_i}+n_{M_i},\quad Q_4=n_{\rm spectator},\quad
H_0=\sum_iE_iQ_i+0.9Q_4,\quad \sigma=Z^{-1}e^{-\beta H_0}.
\tag{17}
\]

The physical exchange H_ex=Σ_iJ_i(σ^+_{C_i}σ^-_{M_i}+h.c.), with J=(0.21,0.29,0.37), commutes with H₀ and the charges. Thus σ is stationary for H=H₀+H_ex. It is Gibbs for H₀ and a stationary generalized equilibrium for H; it is not asserted to be the canonical Gibbs state of H. Nonequilibrium preparations can undergo real population and service-area changes under this interaction.

At σ the common-potential theorem gives exact entropy compensation on the full fixed-charge tangent space. For the area comparison also fix mean H and s=Σr_i, an independently measurable half-perimeter. This is not volume. Differentiating the independent reconstruction gives

\[
\frac{\partial A}{\partial p_i}=\frac A4\left(\frac{r_i^2}{s}+r_i\right),
\qquad \frac{\partial s}{\partial p_i}=\frac{r_i^2}{2}.
\tag{18}
\]

Two exact positive preparation paths are obtained from r(t)=r*+tv with v=(1,0,−1) or (0,1,−1), p_{C_i}(t)=2[1−1/r_i(t)] and p_{M_i}(t)=2p_i*−p_{C_i}(t). The spectator stays fixed. For sufficiently small t, populations remain strictly between zero and one. Both paths preserve every Q_i, s and mean H exactly: the exchange expectation is zero in these diagonal product preparations.

| Direction v | dS_G/dt | dS_M/dt | dA/dt |
|---|---:|---:|---:|
| (1,0,−1) | −1.56472600 | +1.56472600 | −0.10608204 |
| (0,1,−1) | −0.91100544 | +0.91100544 | −0.05300024 |

The two entropy/area ratios are approximately 14.75 and 17.19. Their incompatibility also has an exact rational certificate. Write x_i=βE_i, so r_i=2(1+exp x_i)/(1+2exp x_i). Along these fixed-s paths, dS_G(v)=2Σ_i x_i v_i/r_i² and dA(v)=(A/2)Σ_i v_i/r_i. The degree-40 Taylor polynomial T_40(x) bounds exp x from below, while
\[
T_{40}(x)+\frac{x^{41}}{41!}\frac{1}{1-x/42}
\]
bounds it from above for the positive rational x_i here: every subsequent tail-term ratio is at most x/42. Exact interval arithmetic and integer-square-root bounds then enclose the two ratios respectively in [14.7501495254, 14.7501495255] and [17.1887043015, 17.1887043016]. These terminating decimals are rational endpoints. Their disjointness proves failure independently of floating-point error; the executable saves the intermediate bounds.

The complete numerical quotient calculation gives η_LS=14.58058510 but residual norm 0.28899362, or 9.585305% of ‖b‖₂. By contrast, the projected marginal-entropy sum has residual about 1.98×10⁻¹², consistent with the exact theorem. The fit is a failure diagnostic, not an estimated gravitational density.

This establishes the compatibility obstruction in one common physical system: area varies and entropy compensates, yet no scalar area coefficient represents the controller entropy on the allowed domain. These are preparation variations, not unitary departures from a stationary equilibrium state. The tested entropy is internal controller entropy, whose identification with a spatial boundary entropy is itself unproved. The failure therefore excludes an automatic inference, not every possible gravitational entropy construction.

## 6. A separate physical shell model with an area law

We next construct an independent statistical system from the two pure controller programs of Section 3. A type-0 patch has recorded intrinsic area a₀=√3 and internal dimension d₀=1; type 1 has a₁=√8 and d₁=2. The service acts identically on the internal register states. These dimensions are specified before counting, without using a target entropy coefficient.

Physical ordered ports and an accessible end marker N distinguish permutations and particle number. The boundary space is

\[
\mathcal H_\partial=\bigoplus_{N\ge0}\ \bigoplus_{\alpha_1,\ldots,\alpha_N}
\bigotimes_{i=1}^N\mathbb C^{d_{\alpha_i}},
\qquad
\widehat A|_{\boldsymbol\alpha}=\left(\sum_i a_{\alpha_i}\right)I.
\tag{19}
\]

Its ordinary trace counts actual registers and distinguishable programs. Each sector uses a fixed pure preparation of the service hardware; other hardware/environment states are not silently added to the boundary count. The geometry is the intrinsic disjoint union of recorded conditional patches. The state is diagonal in those orthogonal sectors. Averaging Â is not reconstructing one geometry from unrecorded pooled channels. No connected gluing or enclosing three-volume is specified.

For general positive additive increments a_α and integer multiplicities d_α, the ordered count measure and its transform are

\[
\Omega=\sum_{N\ge0}\nu^{*N},\quad \nu=\sum_\alpha d_\alpha\delta_{a_\alpha},
\quad
\int e^{-sA}\Omega(dA)=\frac1{1-Q(s)},\quad
Q(s)=\sum_\alpha d_\alpha e^{-sa_\alpha},\qquad Q(s)<1.
\tag{20}
\]

Assume positive minimum increment, a convergent species sum, and an interior root η>0 of Q(η)=1 with finite tilted mean μ=Σ_αa_αd_αe^{−ηa_α}. These conditions ensure local finiteness. For the two species,

\[
e^{-\eta\sqrt3}+2e^{-\eta\sqrt8}=1,
\qquad \eta=0.4579677846\ldots.
\tag{21}
\]

**Theorem 4: actual smooth-shell entropy and area derivative.** Suppose the increments are nonarithmetic, meaning their support is not contained in hZ for any h>0. Let ψ≥0 be nonzero and compactly supported, with ψ and g=ψlogψ, extended by zero at ψ=0, both C¹. For sufficiently large shell center x, define

\[
W(x)=\operatorname{Tr}\psi(\widehat A-x),\qquad
\rho_x=\frac{\psi(\widehat A-x)}{W(x)},\qquad
\overline A(x)=\operatorname{Tr}\rho_x\widehat A.
\tag{22}
\]

Then

\[
S(\rho_x)=\eta x+c+o(1),\quad S'(x)\to\eta,
\quad \overline A(x)=x+c_A+o(1),\quad\overline A'(x)\to1.
\tag{23}
\]

Consequently \(S=\eta\overline A+\mathrm{constant}+o(1)\) and \(dS/d\overline A\to\eta\).

*Proof.* Tilt the count by p_α=d_αe^{−ηa_α}, a probability distribution. Its renewal measure U=Σ_{N≥0}p^{*N} satisfies Ω(dy)=e^{ηy}U(dy). Blackwell's theorem gives U((x,x+Δ])→Δ/μ for fixed Δ>0. Equivalently the translated measures converge against compactly supported continuous functions to Lebesgue measure divided by μ. We import this classical renewal result. [Blackwell](https://doi.org/10.1215/S0012-7094-48-01517-8); [Durrett, Theorem 3.13](https://sites.math.duke.edu/~rtd/EOSP/EOSP_beta.pdf).

For any h∈C_c¹, let T_h(x)=∫h(y−x)Ω(dy). Local finiteness permits differentiation. Translated renewal convergence and integration by parts give

\[
e^{-\eta x}T_h(x)\to C_h=\mu^{-1}\int h(u)e^{\eta u}du,
\quad
e^{-\eta x}T'_h(x)\to-\mu^{-1}\int h'(u)e^{\eta u}du=\eta C_h.
\tag{24}
\]

In particular C_ψ>0, so W is eventually positive and W'/W→η. The exact von Neumann entropy is

\[
S(\rho_x)=\log W(x)-\frac{T_g(x)}{W(x)}.
\tag{25}
\]

The ratio tends to C_g/C_ψ and its derivative tends to zero, by applying (24) separately to numerator and denominator. This proves the entropy claims. Finally \(\overline A=x+T_{u\psi(u)}/W\); the same calculation makes its offset asymptotically constant with vanishing derivative. ∎

This proof includes support changes: on a bounded interval of centers only finitely many eigenvalues can enter the support, and the C¹ extension of ψlogψ controls their entropy contribution. The state is not assumed faithful on the entire infinite direct sum. Its physically varying preparation parameter is the shell center; spectrum, multiplicities, ordering and resolution remain fixed.

For ψ(u)=[1−(u/4)²]³ inside |u|<4 and zero outside, the computation at x=320 gives \(dS/d\overline A=0.4581183823\). The log W slope is instead 0.4579925442; these are distinct observables. The finite agreement with (21) checks the implementation, not a universal convergence rate.

The state modular Hamiltonian on the support is K_x=−logρ_x=log W−logψ(Â−x), generally nonlinear in Â. This is distinct from a standard-form modular operator Δ. Theorem 4 therefore does not establish the all-tangent criterion (14). Nor does it supply the first model's matter compensation. It is a genuine restricted statistical area law, with its ensemble and geometric prescription exposed.

Statistics also matters. For finitely many integer increments a_α=a_*m_α with gcd m_α=1, the generating function has a unique smallest-modulus simple pole r, yielding Ω_n=r^{−n}/[Σm_αd_αr^{m_α}] with exponentially small relative error. There is no logarithmic entropy correction in that prescription. Fixed-number composition counts, finite bosonic modes and gauge projection give different results. For example, 2n distinguishable spin-half factors have SU(2)-singlet dimension binom(2n,n)/(n+1), rather than 4^n. Its −3/2 log n correction belongs to that specific projection and supplied spin-area model. [Livine–Terno](https://arxiv.org/pdf/gr-qc/0508085). It is an analytic comparison, not a third primary realization.

## 7. Counts, modular populations and replica normalization

A count coefficient is not yet a full modular coefficient. For σ=⊕_zp_zI_{d_z}/d_z,

\[
K|_z=\log d_z-\log p_z.
\tag{26}
\]

Uniform physical microstate counting sets p_z=d_z/Σd, making K scalar. The apparent area dependence in log d_z can cancel exactly. Nonmaximal conditional states add further terms. Thus a conditional count law must be combined with sector and state information before applying (14).

The ordinary partition function also loses relevant information. For a fixed positive statistical operator K, let Z_n=TrK^n, Γ_n=−ħlog Z_n and ρ=K/Z₁. Functional calculus gives

\[
S(\rho)=\frac{\partial_n\Gamma_n|_1-\Gamma_1}{\hbar}.
\tag{27}
\]

The trace and replica gluing are part of this statement. For a finite-rank projector P, Z_n=rank P and (27) gives the uniform-shell log count. For K=ψ(Â−x), it gives (25), including its nonuniform-weight correction.

**Proposition 5: identical Z₁, distinct replica entropies.** For m>1 and w>0, compare K₁=mw on C with K₂=wI_m on C^m. Their ordinary partition functions both equal mw, but

\[
Z_{1,n}=(mw)^n,\qquad Z_{2,n}=mw^n,
\qquad S_1=0,\quad S_2=\log m.
\tag{28}
\]

*Proof.* Evaluate the two traces and apply (27). ∎

A scalar weight appears once per replica sheet; real degeneracy appears once per closed trace cycle. These are different full physical systems, not gauge-equivalent presentations. More generally K↦e^φK shifts Γ_n by −nħφ without changing conditional entropy, whereas K↦K⊗I_m shifts it by −ħlog m and adds log m to entropy. Neither conditional modular data nor Z₁ alone selects the physical multiplicity prescription.

At a constrained ordinary-action saddle, (27) gives d_TS=ħ⁻¹d_T∂_nΓ|₁. On a fixed regular constraint manifold, assume Γ is C² and a differentiable constrained replica-saddle family q_n exists with constrained Hessian H_T. Differentiation of its saddle equation gives \(d_TS=-H_T\dot q_1/\hbar\). A common action/entropy origin therefore does not by itself imply common stationarity. A boundary-count theorem supplies no automatic reason for that mixed derivative to vanish.

## 8. Conditional gravitational implication and its remaining premises

The results can be composed only when the statistical and geometric statements act on the same physical tangent space. Suppose a single regional theory independently establishes dS_geom+dS_M=0 and dS_geom=ηdA there. Then dS_M+ηdA=0. This short subtraction contains a substantial compatibility requirement; our two models do not jointly realize it as a gravitational statement.

For a three-dimensional ball of radius ℓ in a flat time-symmetric reference slice, write w=(ℓ²−r²)/(2ℓ). Suppose the same theory has an independently realized weighted spectral-curvature variation

\[
dA-\frac2\ell dV=-2\pi d\mathcal S_{\rm spec}[w]
\tag{29}
\]

and the appropriate reference modular first law. On its physical fixed-volume tangents, the statistical identities then imply

\[
d\langle K_B\rangle=2\pi\eta\,d\mathcal S_{\rm spec}[w].
\tag{30}
\]

K_B here is the reference modular observable transported by the specified comparison. The first-law pairing is not an unrestricted derivative of a moving self-modular Hamiltonian. To extract the usual Einstein coefficient additionally requires the physical vacuum response \(d\langle K_B\rangle=(2\pi/\hbar)\int w\,\delta T_{uu}+o(\ell^4)\), η=1/(4ħG_eff), and the corresponding curvature normalization. Conformal ball formulas are specific supplied-field-theory results, not generic properties of finite modular operators. [Casini–Huerta–Myers](https://arxiv.org/abs/1102.0440); [Jacobson](https://arxiv.org/abs/1505.04753).

Since ∫_Bw=4πℓ⁴/15, all comparison defects must be o(ℓ⁴) uniformly on the chosen normalized perturbations. Scalar entropy remainders o(A) do not provide this: a bounded remainder sin(L²q) can have derivative L² at q=0. The shrinking-region and cutoff limits, reference-subtracted stress and the same perturbation across an open set of timelike normals are indispensable. One reference linearization is not nonlinear gravitational dynamics.

Even a valid area-density relation does not fix Newton's constant by definition. A conditional common-action argument gives A/(4ħG_eff) when the same measure and replica prescription has curvature term −∫√gR/(16πG_eff) and defect ∫R_n−n∫R₁=4π(1−n)A+O((n−1)²). This assumes that action and its normalization have independently been obtained. Nonminimal contacts, gauge boundary terms, counterterms and retained matter must be counted consistently. The known supplied-covariant-scalar benchmark preserves that equality with a matched regulator; it is not the trace of either model constructed here.

## 9. Discussion and reproducibility

The positive and negative results answer different questions. The hub gives a real operational change of genuine spectral geometry together with physical entropy compensation, yet fails the independent area certificate. The ordered patches give a noncircular entropy–mean-area asymptotic and derivative, yet only for disjoint branch geometry and a specified shell preparation. Its η is derived from declared data, but changes when those data, statistics or physical scale change. Neither result identifies a universal gravitational density.

The next useful construction is therefore a connected physical interface whose independently reconstructed geometry, actual boundary algebra, statistical measure and reference state pass the complete quotient test on a rich local domain. Its matter exchange and localization must belong to that same model. Adding larger Hilbert spaces, fitting an entropy slope or combining successes from separate examples cannot replace these checks.

The package's finite programs reproduce the instruments, constrained equilibrium and quotient residuals, exact counting controls, and weighted-shell entropy. In particular, `code/boundary_counting.py` passes 25 assertion executions and distinguishes log-count and actual state-entropy derivatives. `code/general_sector_equilibrium.py` supplies the physical hub paths and full constraint tests; `code/spectral_area_resources.py` supplies operational reconstruction. Source and baseline ledgers record exact inspection depths and inherited results. Numerical checks support the explicit realizations; the proofs above establish their mathematical scope. No complete relativistic local net, physical three-volume or gravitational response coupling has been derived in these models.

## References and verification scope

Primary references are linked at their use. The imported spectral-point result is Vrana and Zuiddam's noncrossing theorem; the communication input is the assisted erasure capacity of Bennett, DiVincenzo and Smolin. Their relevant theorem statements were inspected, while the full external proofs are not claimed as newly reproduced here. The original Blackwell theorem supplies the renewal input; its exact statement was also verified in Durrett's author-hosted text, and the weighted derivative consequences were proved above.

The gravity and gauge references provide scoped precedents, not premises silently transferred to the new systems. Detailed inspection records, including the Ghosh–Perez erratum's limited equation extraction and the retained common-regulator sign audit, appear in `ledgers/counting_sources.md` and the accompanying branch ledgers. The standalone manuscript draws on the independently reviewed A–J results without asserting historical novelty for standard entropy, equilibrium or generating-function identities.
