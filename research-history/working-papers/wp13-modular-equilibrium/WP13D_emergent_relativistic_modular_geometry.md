# WP13D — Relativistic modular geometry: an exact reference and its missing microscopic bridge

28 November 2026. **Result:** the requested half-sided sign is correct. A specified chiral current net supplies an exact, proper, common-standard continuum inclusion and reproducible finite approximations to its modular products and localization. These computations do not establish that the principal hopping or Wilson–Dirac lattice models converge to that inclusion. Full \(3+1\) reconstruction remains conditional on additional algebra positions, continuity, locality and spectrum assumptions.

Labels: **[L]** inspected primary literature; **[P]** derivation here without historical novelty claimed; **[N]** numerical diagnostic; **[A]** supplied model structure; **[O]** open bridge. Source inspection depth is recorded in [modular_sources.md](ledgers/modular_sources.md); inherited reading in [modular_baseline.md](ledgers/modular_baseline.md).

## D1. Exact theorem, orientation and domains

Let \(N\subset M\subset B(\mathcal H)\) be unital von Neumann algebras and let the *same* unit vector \(\Omega\) be cyclic and separating for each. Set \(S_Mx\Omega=x^*\Omega\), close it, and write \(S_M=J_M\Delta_M^{1/2}\), similarly for \(N\). Assume
\[
\sigma_t^M(N)=\Delta_M^{it}N\Delta_M^{-it}\subset N,\qquad t\le0. \tag{D1}
\]
Then
\[
P=\overline{\left.(\log\Delta_N-\log\Delta_M)/(2\pi)
\right|_{\operatorname{Dom}\log\Delta_N\cap\operatorname{Dom}\log\Delta_M}}\ge0,\qquad U(s)=e^{isP}. \tag{D2}
\]
The intersection domain, essential self-adjointness and closure are part of the theorem, not assumptions licensed by arbitrary differences of unbounded operators. Its finite product identities are
\[
\Delta_M^{it}U(s)\Delta_M^{-it}=U(e^{-2\pi t}s),\quad
\Delta_N^{-it}\Delta_M^{it}=U(1-e^{2\pi t}), \tag{D3}
\]
\[
N=U(1)MU(-1),\quad J_MU(s)J_M=U(-s),\quad
J_NJ_M=U(2),\quad U(s)MU(-s)\subset M\ (s\ge0). \tag{D4}
\]
**[L]** These are the vector-state specialization of [Araki–Zsidó, Theorem 2.1](https://arxiv.org/pdf/math/0412061). Their more general weight statement requires a faithful normal semifinite weight, semifinite restriction, and compatible standard representations. Their proof supplies the domain justification missing from the original argument.

**[P]** Differentiating D3 on the invariant smooth-vector domain gives
\[
[\log\Delta_M,P]=2\pi iP.
\]
If \(K_M=-\log\Delta_M\), this becomes \([K_M,P]=-2\pi iP\); switching to \(K\) without switching this sign is an error. In a tensor-product faithful-state standard representation, \(\log\Delta\) is the left logarithm minus the right logarithm, whereas a subsystem modular Hamiltonian is \(-\log\rho_A\). They are different operators. Also \(J_NJ_M\), not its reverse, gives \(U(2)\) in these conventions.

**[P]** Properness is exactly the nontriviality condition here: \(N=M\) implies \(P=0\); conversely \(P=0\) and D4 imply \(N=M\). Positivity means nonnegative spectrum, not strict positivity: \(P\Omega=0\). For any bounded \(P\), D3 gives \(\|P\|=e^{-2\pi t}\|P\|\), hence \(P=0\). A nontrivial continuum generator must therefore be unbounded.

“Common-standard” will mean cyclic/separating for \(M,N\). A **standard inclusion** additionally requires \(\overline{(N'\cap M)\Omega}=\mathcal H\). Separation for the relative commutant follows from that for \(M\). Faithful reduced density matrices in two different GNS spaces establish neither common standardness nor this stronger condition. In [Guido–Longo–Wiesbrock, §1](https://arxiv.org/pdf/hep-th/9703129), D1 is called **+hsm**, because their definition uses \(\sigma^M_{-t}\) for \(t\ge0\). We state the inequality rather than relying on a sign label.

The converse Borchers route starts with positive-energy translations, vacuum invariance and a one-sided endomorphism of a standard algebra; it derives the dilation relation. It does not derive endomorphism localization from an arbitrary Hamiltonian. [Borchers, Theorem 4.1](https://www.numdam.org/item/AIHPA_1995__63_4_331_0.pdf) also distinguishes the bounded-generator obstruction.

The Bisognano–Wichmann route starts with relativistic local quantum fields and the vacuum. The original scalar treatment separates analytic continuation of field-polynomial vectors from identification of bounded wedge algebras: §VI, Condition III and Theorem 4 assume a local covariant self-adjoint extension. Its boost identification cannot be applied to an arbitrary matrix subsystem merely because its dispersion is approximately relativistic. [Original scalar paper](https://denebola.if.usp.br/~jbarata/leituras-recomendadas/BisognanoWichmann-01-DualityConditionHermitianScalarField_985_1_online.pdf).

## D2. Equilibrium expectations remain obstructed

**[P; retained WP5/WP6 argument]** Let \(E:M\to N\) be a unital conditional expectation onto the ordinary subalgebra \(N\), with bimodularity and \(E|_N=1\). If \(\omega E=\omega\), then for \(x\in M,y\in N\),
\[
\langle y\Omega,(x-E x)\Omega\rangle
= (\omega-\omega E)(y^*x)=0.
\]
Cyclicity for \(N\) and separation for \(M\) force \(E x=x\), hence \(N=M\). This argument does not assume normality of \(E\). A generalized recovery map need not be a projection or fix \(N\), so it need not satisfy the premise.

With the **full functional norm** \(\epsilon=\|\omega-\omega E\|\), not half trace distance,
\[
|\langle y\Omega,(x-E x)\Omega\rangle|\le\epsilon\|y\|\|x\|.
\]
Writing \(a=\|(x-E x)\Omega\|>0\), a normalized target \(\psi=(x-E x)\Omega/a\) and \(\|y\Omega-\psi\|\le\eta<1\) yield the operator-norm bound below. For its success-probability consequence, additionally take a contraction Kraus operator \(K\in N\), \(p_{\rm success}=\|K\Omega\|^2>0\), and \(y=K/\sqrt{p_{\rm success}}\). Thus \(y\Omega\) is the **normalized conditional output**, \(\|y\Omega\|=1\), and the stated approximation bound is imposed on that output, with a specified phase. Then \(\|y\|\le1/\sqrt{p_{\rm success}}\) gives
\[
\|y\|\ge\frac{a(1-\eta)}{\epsilon\|x\|},\qquad
p_{\rm success}\le
\min\!\left(1,\frac{\epsilon^2\|x\|^2}{a^2(1-\eta)^2}\right) \tag{D5}
\]
If instead only an **unnormalized** approximant \(y\Omega\) satisfies the error bound and is implemented by \(K=y/\|y\|\), then \(p_{\rm success}=\|y\Omega\|^2/\|y\|^2\); the conservative right-hand side in D5 acquires a factor \((1+\eta)^2\), since \(\|y\Omega\|\le1+\eta\). These are the distinct conventions in WP6A §A3. Both cost statements require a uniform nonzero \(a/\|x\|\); properness alone supplies no uniform numerical bound.

For a **fixed** proper common-standard inclusion and fixed normal vector state, the infimum of \(\|\omega-\omega E\|\) over expectations is strictly positive if that set is nonempty. Point-ultraweak compactness of contractive positive bimodule projections and lower semicontinuity of the norm attain a minimum, which the preceding exact proof forbids from being zero. A positive unital map preserving a faithful normal state is automatically normal, by testing increasing positive nets. Thus loss of map normality alone is not an escape. These proofs and the hypotheses for changing-system limits are retained from [WP6A](../../experiments/reports/WP6A_quantitative_equilibrium_obstruction.md).

**[N]** The new finite control takes \(M=M_4\) on its 16-dimensional Hilbert–Schmidt GNS space and \(N=M_2\otimes I_2\). A faithful product state makes \(N\) modularly invariant in *both* time directions, but \(\dim N\Omega=4<16\). A correlated Gibbs state gives algebra leakage \(0.2373\) at both \(t=\pm0.2\). There is no proper common-standard inclusion in either case. In finite dimension, an injective automorphism mapping a finite-dimensional \(N\) into itself maps it onto itself by dimension; one-sided invariance is then two-sided. Faithfulness or small leakage does not repair the cyclicity failure. Data: [modular_finite_obstruction.json](data/modular_finite_obstruction.json).

## D3. A controlled continuum reference and the actual regulator

### Exact algebraic construction

**[A,L]** We supply a chiral positive-energy current theory. Its one-particle realization uses
\[
\mathcal H_1=L^2(\mathbb R,d\theta),\quad
(P_1\psi)(\theta)=e^\theta\psi(\theta),\quad
(D(t)\psi)(\theta)=\psi(\theta-2\pi t),\quad J_1\psi=\overline\psi.
\tag{D6}
\]
Let \(\Delta_1^{it}=D(t)\), \(L=\log\Delta_1=2\pi i\partial_\theta\), and
\[
H=\{\psi\in H^2(0<\operatorname{Im}\theta<\pi):
\psi(\theta+i\pi)=\overline{\psi(\theta)}\}.
\tag{D7}
\]
This is the explicit standard pair in [Lechner–Scotford, §4.1, equations (4.3)–(4.7)](https://arxiv.org/pdf/2111.03172). Their second quantization supplies a standard inclusion with nontrivial bounded-interval algebras; the same paper's deformations demonstrate that common-standard half-sided inclusions can instead have trivial relative commutants.

**[P, checks of the supplied formulas]** The domains are \(\operatorname{Dom}P_1=\{\psi:e^\theta\psi\in L^2\}\) and \(\operatorname{Dom}L=H^1(\mathbb R)\). \(C_c^\infty(\mathbb R)\) is a common invariant core for \(P_1,L,U_1(s)=e^{isP_1},D(t)\). It is a generator core, **not a subset of the Hardy real subspace**. One has \(J_1\Delta_1J_1=\Delta_1^{-1}\). The closed antilinear involution \(S_1=J_1\Delta_1^{1/2}\) has fixed real subspace \(H\), with \(H\cap iH=0\) and dense \(H+iH=\operatorname{Dom}S_1\). The decomposition is \(\xi=(\xi+S_1\xi)/2+i(\xi-S_1\xi)/(2i)\).

For \(s\ge0\), multiplication by \(\exp(is e^{\theta+iy})\) has modulus \(\exp(-s e^\theta\sin y)\le1\) on the strip. It preserves D7, so \(U_1(s)H\subset H\). This bounded-strip argument fails for negative \(s\). Set \(H_N=U_1(1)H\), \(L_N=U_1(1)LU_1(-1)\). On the common core,
\[
L_N-L=2\pi e^\theta,\qquad
D(t)U_1(s)D(-t)=U_1(e^{-2\pi t}s).
\tag{D8}
\]
The multiplication operator \(e^\theta\) is essentially self-adjoint on the indicated core, identifying the closure of the log difference.

On symmetric Fock space \(\mathcal F_s(\mathcal H_1)\), define \(W(q)=\exp i(a^\dagger(q)+a(q))\), \(\mathcal R(H)=\{W(q):q\in H\}''\). With Fock vacuum \(\Omega\),
\[
M=\mathcal R(H),\quad N=\mathcal R(U_1(1)H),\quad
\Delta_M^{it}=\Gamma(D(t)),\quad U(s)=\Gamma(U_1(s)).
\tag{D9}
\]
The translation generator is \(d\Gamma(P_1)\), not the unitary second-quantization functor applied to a generator. \(\Omega\) is cyclic/separating for \(M,N\), and the undeformed reference has cyclic relative commutant. These are properties of the continuum current net, not numerical ranks inferred at a cutoff.

For real compactly supported \(f\), use \(q_f(\theta)=i e^\theta\widehat f(e^\theta)\), with Fourier sign \(+ipx\). The overall minus relative to \(\widehat{f'}=-ip\widehat f\) does not change the real subspace. Its norm is \(\int_0^\infty p|\widehat f(p)|^2dp\). Local algebras are the von Neumann closures of Weyl smearings supported in each interval. Translation sends support \(I\) to \(I+s\); D6 sends it to \(e^{-2\pi t}I\). Thus \(M=\mathcal A(0,\infty)\), \(N=\mathcal A(1,\infty)\), and \(t\le0\) preserves the smaller half-line. This identifies an **algebra** inclusion through the Weyl functor, rather than treating momentum support as a local algebra.

There is a continuum fermionic realization: \(j=:\!\varphi^*\varphi\!:\) in the complex chiral CAR vacuum theory, with current Weyl unitaries and CCR as in [Rehren–Tedesco, §3.1](https://arxiv.org/pdf/1205.0324). We use the **vacuum cyclic subspace of the current algebra**, not the full direct sum of charged fermion sectors. Odd fermion fields have graded locality; the current observables used here have ordinary locality. This embeds the reference in a continuum free-fermion family. It is not a demonstrated scaling map from the principal lattice's accessible algebras.

### Scaling, topology and what is actually approximated

The numerical cutoff has \(n=64,128,256,512\), rapidity radius \(R_n=5+\frac12\log_2(n/64)\), and spacing \(h_n=2R_n/n\). Hence \(R_n\to\infty\), \(h_n\to0\). Momenta \(p=e^\theta\) have an expanding infrared/ultraviolet range. The displacement of the two half-lines is one supplied length unit. Physical momentum is \(\hbar p/\ell_0\) after choosing that unit \(\ell_0\); neither \(\ell_0\), a speed, nor \(\hbar\) is selected by this computation.

Use the isometric embedding of grid vectors into trigonometric polynomials on \([-R_n,R_n)\), extended by zero, with the quadrature normalization included. For fixed \(\psi\in C_c^\infty\), its sampled/interpolated vector tends to \(\psi\) in \(L^2\). Periodic Fourier differentiation and shifts converge on this core as \(h_n\to0,R_n\to\infty\): for any fixed compact set of times and translations the transported support stays away from the box boundary, and Fourier coefficient decay controls each fixed derivative. The same argument applies after multiplication by \(e^{is e^\theta}\) on those compact supports. Thus the *explicit finite products of supplied modular groups* have strong vector limits on a dense set, extended by unitarity to fixed vectors. This is not operator-norm convergence.

The derived matrix
\[
P_n=(U_n(1)L_nU_n(-1)-L_n)/(2\pi)
\]
has core consistency with \(P_1\), but is globally traceless. Its negative high-cutoff modes prevent positivity and global HSMI at every \(n\). The additional tests of \(e^{isP_n}\) are numerical evidence on the declared packets; this report does not claim a strong-resolvent theorem for that sequence.

For localized current vectors \(q_f\), cutoff approximants converge in \(\mathcal H_1\), and Weyl strong continuity transports that convergence to fixed Fock vectors. Disjoint-support symplectic pairing is the exact limiting locality statement. The local test profiles have eight vanishing powers at their endpoints, finite Sobolev regularity and controlled Fourier tails; they are not the smooth generator-core packets.

**Crucial scope:** this regulator approximates **known continuum modular generators**. It does not construct local matrix algebras whose own Tomita operators equal \(L_n\), nor prove convergence of their relative commutants, standardness or stress tensors. Even finite-mode Bose Fock space is infinite dimensional until occupation is also cut off. Emerging common standardness from the finite matter model remains **[O]**. Establishing that bridge needs comparison maps for the lattice observable net and states, a limiting GNS representation, convergence of bounded local observables, faithful local restrictions, dense local vacuum orbits and control of modular domains. A fit to one commutator supplies none of these.

### Reproducible diagnostics beyond a Lie commutator

[modular_continuum.py](code/modular_continuum.py) tests three normalized compact rapidity packets, with centers/widths/phases \((-0.5,0.75,0)\), \((0.2,0.8,0.6)\), \((0.7,0.65,-0.4)\). Their initial physical momentum support lies in \([e^{-1.25},e^{1.35}]\). Errors below maximize over those packets, \(t=\pm0.06,\pm0.12\), \(s=0.2,0.45\). No \(2\pi\), sign, or translation coefficient is fitted.

| \(n\) | D3 covariance | D3 cocycle | Relative \(P_n-P_1\) packet error | \(e^{isP_n}-U_1(s)\) | Cocycle commutator |
|---:|---:|---:|---:|---:|---:|
| 64 | 0.01503 | 0.04235 | 0.4701 | 0.02388 | 0.04130 |
| 128 | 0.003316 | 0.005542 | 0.1049 | 0.004403 | 0.005629 |
| 256 | 0.0000990 | 0.0001363 | 0.01195 | 0.0004399 | 0.0000675 |
| 512 | 0.0000283 | 0.0000514 | 0.002397 | 0.0000451 | 0.0000333 |

The cocycle commutator compares \(V(-0.09)V(0.06)\) and its reverse, where \(V(t)=\Delta_N^{-it}\Delta_M^{it}\). The wrong-sign covariance remains above 0.1 in each finest-grid test. The finite \(P_n\) has negative minimum eigenvalues from \(-36.25\) to \(-242.19\), despite positive expectations in all three declared finest-grid packets. Improvement on these packets is compatible with failure in global norm.

For an observable localization diagnostic choose \(f(x)=(1-(x-3)^2)^8\) on \((2,4)\) and zero elsewhere; normalize \(q_f\). Probe smearings have supports below 1. In our Weyl convention,
\[
\|[W(q),W(g)]\|=2|\sin\operatorname{Im}\langle q,g\rangle|.
\]
The maximal witness at \(t=-0.12,-0.06,0\) drops from \(2.82\times10^{-2}\) to \(2.04\times10^{-9}\). At \(t=0.20,0.25\), the support crosses below 1 and selected witnesses converge to 1.060 and 1.330. The finest negative-time flow-vector discretization error remains \(6.55\times10^{-4}\); that is a separate error from the much smaller symplectic locality witness. Zero witnesses for finitely many probes alone do not prove inclusion; the exact support/standard-subspace argument above does.

Fourteen assertions check relation convergence, the wrong sign, nonpositive finite generators, packet positivity, localization, tensor-factor translations and the finite cyclicity counterexample. Run from the repository root:

~~~powershell
python -X utf8 research-history/working-papers/wp13-modular-equilibrium/code/modular_continuum.py
~~~

Results are [modular_continuum.json](data/modular_continuum.json) and [modular_finite_obstruction.json](data/modular_finite_obstruction.json). No inherited script is executed.

## D4. From one null direction to spacetime: each extra assumption

| Target | Sufficient structure used or checked | Status here |
|---|---|---|
| One positive translation | Proper common-standard inclusion D1, with theorem domains | Exact supplied continuum reference |
| Affine light-ray group | D3 finite relations and strong continuity | Exact reference; regulated packet diagnostics |
| Möbius net | Cyclic relative commutant in addition to D1 | Reference current net; absent lattice proof |
| Two null directions / \(1+1\) Poincaré | Opposite dilation laws, strongly commuting translations, positive joint null generators, compatible localization | Explicit tensor-product construction below |
| Full \(3+1\) Poincaré | Independent spacetime translations, boosts/rotations and all cross-relations, spectrum cone, suitable algebra incidences and continuity | Not derived |
| Curved spacetime and gravitational dynamics | Local covariant nets, state/metric response and constraints beyond flat-space symmetry | Not implied |

**[L]** One precise alternative to loose “modular intersections” is a GLW +hsm factorization: three pairwise commuting \(N_i\), a common cyclic/separating \(\Omega\) for each, and \(N_i\subset N_{i+1}'\) satisfying \(\sigma_t^{N_{i+1}'}(N_i)\subset N_i\) for \(t\le0\), cyclically. Their Theorem 1.2 constructs the Möbius net; Corollary 1.7 uses a standard half-sided inclusion. These are exact algebra-position requirements, not generic intersections. [Primary theorem](https://arxiv.org/pdf/hep-th/9703129).

Wiesbrock's earlier conformal construction also uses cyclicity for an intersection and a modular-conjugation compatibility, not merely two self-adjoint matrices with an affine fit. Its historical theorem statements were inspected; the readable GLW formulation above is the precise sufficient configuration used here. [Wiesbrock, §3](https://scispace.com/pdf/conformal-quantum-field-theory-and-half-sided-modular-dpssauu0ze.pdf).

**[A,P]** For a concrete two-direction example take two independent copies of the current net, with right-wedge algebra
\[
M_W=\mathcal A_+(0,\infty)\bar\otimes\mathcal A_-(-\infty,0),\quad
\Omega=\Omega_+\otimes\Omega_-.
\]
The modular group is \(D_+(t)\otimes D_-(-t)\), so \(P_+\) and \(P_-\) scale by \(e^{-2\pi t}\) and \(e^{+2\pi t}\). They strongly commute because they act on separate factors. With \(B=(L_+-L_-)/(2\pi)\), \(H_{\rm phys}=P_++P_-\), \(p_{\rm phys}=P_+-P_-\),
\[
[B,P_\pm]=\pm iP_\pm,\quad [B,H_{\rm phys}]=ip_{\rm phys},\quad
[B,p_{\rm phys}]=iH_{\rm phys},\quad [P_+,P_-]=0,
\]
on the algebraic tensor product of smooth cores. Joint positivity gives \(H_{\rm phys}\ge|p_{\rm phys}|\). The code checks opposite-chiral finite covariance and commutation of separately applied translations on an entangled two-particle wavefunction. Tensor independence is supplied; its roundoff-zero cross-error is an implementation check, not discovered independence. Arbitrarily juxtaposing two inclusions does not imply their translations commute. Borchers's two-dimensional analysis treats precisely this additional compatibility. [Borchers, §6](https://www.numdam.org/item/AIHPA_1995__63_4_331_0.pdf).

For \(3+1\), the verified alternative of Buchholz–Dreyer–Florig–Summers starts with a net indexed by **Minkowski wedges**, appropriate order/intersection correspondence, common standardness, modular conjugations acting transitively on that net, and net continuity. Membership of modular unitaries in the conjugation-generated group is an additional modular-stability condition. Their Theorem 5.1.2 yields a future **or** past translation spectrum; an orientation must be chosen. This supplies Minkowski incidence at the outset. [Primary theorem](https://arxiv.org/pdf/math-ph/9805026).

Kähler–Wiesbrock's four-dimensional finite-algebra theorem is relevant, but this audit obtained bibliographic/abstract information only; its detailed relative-position hypotheses remain unverified. We therefore do not invent a count of algebras or treat it as a proved route for this model. [Publisher DOI](https://doi.org/10.1063/1.1327597). Neither the chiral reference nor the principal three-dimensional lattice's approximately Euclidean dispersion verifies a full \(3+1\) modular reconstruction configuration.

## D5. Spectral and modular geometry require a common comparison

The principal model's lattice tomography and the supplied reference above have deliberately separate evidential roles. An operationally selected one-dimensional subsystem family can support a spatial spectral comparison. A three-dimensional graph-distance control can retain an \(L^1\) metric even where a low-energy Wilson–Dirac cone is approximately Euclidean. Neither observation identifies a complete spectral price fiber with the modular net.

| Information | What it can identify | Missing datum |
|---|---|---|
| Propagation principal symbol | Characteristic cone; spatial optical metric after clock choice | State, impedance, regional algebra and volume measure |
| Operational spectral prices | Distances/valuations on the actually identifiable physical fiber | Lorentzian time and modular covariance |
| Modular inclusions | Affine/conformal relations conditional on algebra position and state | Independent physical units and gravitational field equation |
| Local volume/counting measure | Scale once compatible conformal geometry exists | Proof of compatibility with the reconstructed geometry |
| Stress-energy response | State-dependent modular lapse if independently identified | Why it agrees with spectral geometry outside tested regimes |

WP10C's impedance controls remain relevant: the same leading propagation speed can coexist with different covariances and modular kernels. Conversely an overall canonical field rescaling can change raw matrices while preserving symplectic spectra and entropies. A valid comparison must use the *same* Hamiltonian, state, observable normalization, region embeddings and physical clock; fit-free or held-out modular responses are preferable to fitting the predicted lapse on the same data.

Modular Berry curvature is a further observable, not an automatic metric identification. For a family \(K(\lambda)\), the off-zero-mode transport solves \(\partial_\lambda K-P_0(\partial_\lambda K)=[V_\lambda,K]\), leaving a zero-mode gauge freedom. A finite spin family can have nonzero eigenline holonomy even with a fixed scalar volume operator, as WP12G demonstrated. Such holonomy does not by itself satisfy spatial curvature, torsion or metric-compatibility identities. The holographic interpretation in Czech–de Boer–Ge–Lamprou uses a semiclassical code subspace, bulk/boundary modular relation and smooth extremal surfaces. Those inputs are absent here; the formal infinite-time zero-mode projection also needs its stated domain/convergence qualifications. [Primary definitions, §2.2, and bulk assumptions](https://arxiv.org/pdf/1903.04493).

WP13's chain and three-dimensional Gaussian response experiments address that comparison separately. Our reference establishes no \(3+1\) ball modular weight, microscopic Jacobson equilibrium, entropy stationarity under all allowed dynamics, or equality of independently defined gravitational couplings. The attained result is an exact conditional continuum example with nontrivial finite diagnostics, and an explicit list of the still-unproved microscopic-to-continuum requirements.
