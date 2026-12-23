# WP14G — Microscopic gravitational equilibrium of emergent regions

28 November 2026. **Result:** independently specified covariance of the actual regional modular transformations, their operational embeddings and the QCA process does not imply entropy stationarity. A new operator-valued compatibility calculation leaves an explicit, integrable entropy-changing kernel. Requiring the unchanged full modular automorphism group instead can freeze the regional factor state; transporting the whole algebra/state diagram by a common unitary gives an isomorphic description with unchanged regional entropy. Neither alternative supplies the missing compensating geometric variation.

The main model has two independent complex fermion flavors per chirality, on the selected checkerboard wire component of the right/left shift QCA. Its incidence, process, operational ports and coarse reference covariance are declared before testing entropy. The calculation uses the actual logarithms of the regional covariances and tests finite modular unitaries. It does not reuse WP13's Gibbs or error-correction calibrations.

**Scope of the negative theorem:** exact process stationarity, spatial-translation covariance, compatible CAR embeddings and transformed regional modular groups are insufficient. These are genuine localization conditions, but weaker than preserving the entire conformal or half-sided modular inclusion structure for every perturbed state. We do not claim that every possible stronger localization condition is insufficient. No independently derived gravitational constraint, dynamical spectral area or nontrivial coupled geometry–matter equilibrium domain has been obtained.

Labels: **P** proof here, without historical-priority claim; **L** inspected primary literature; **N** finite numerical evidence; **A** supplied structure; **O** missing physical construction. Reproduction: [modular_compatibility_constraints.py](code/modular_compatibility_constraints.py). Raw data: [compatibility kernels](data/equilibrium_compatibility_kernel.json) and [modular controls](data/equilibrium_modular_controls.json). Audit scope: [baseline](ledgers/equilibrium_baseline.md), [sources](ledgers/equilibrium_sources.md).

## G1. The remaining physical question

WP13's regular-domain criterion is retained:
\[
dS_{\rm gen}\in\operatorname{span}\{dV,dC_a\}.
\tag{G.1}
\]
It determines whether an already specified physical domain has stationary entropy; it does not identify the physical constraints. This report therefore starts with process and embedding compatibility conditions that make no reference to entropy, differentiates them, and tests the entropy covector on their kernel.

The desired gravitational residual remains
\[
\mathcal E_B(X)=-2\pi\eta\,d\mathcal S_{\rm spec}[w_B](X)
 +d\langle K_B\rangle(X).
\tag{G.2}
\]
The sign is fixed by the independently established conditional area identity. No operator is defined by demanding (G.2) vanish, and no coefficient is fitted to its residual. In the present preparation experiment the independently supplied geometry is fixed, so the first term is zero for every predeclared \(\eta\). This diagnoses missing matter–geometry coupling; it does not test a completed gravitational theory on its true constraint surface.

WP13's exact complementary-recovery counterexample, regional/global Gibbs distinction, and conditional Gibbs maximum are preserved by reference to [WP13F](../WP13_spectral_modular_gravitational_equilibrium/WP13F_microscopic_entanglement_equilibrium.md). Their implementations are neither imported nor rerun. The present result concerns stronger, explicitly operator-valued regional compatibility.

## G2. Common QCA and actual regional algebras

### Reference and regulator

Let \(T\) translate a coarse wire by one site, with antiperiodic boundary condition on a ring of \(N\) sites. Write
\[
k_j=\frac{2\pi}{N}(j+\tfrac12-\tfrac N2),\qquad
F_{xj}=N^{-1/2}e^{ik_jx},\qquad T F_j=e^{-ik_j}F_j.
\]
One coarse step is the two-step evolution of the original checkerboard component. On each independent flavor take
\[
U=T_R\oplus T_L^\dagger,\qquad
P_R=F\,1_{\{k<0\}}F^\dagger,\qquad P_L=I-P_R.
\tag{G.3}
\]
There are two copies of this right/left pair. Thus the global one-particle dimension is \(4N\), with block ordering \(R_1,L_1,R_2,L_2\). Reordering to \(R_1,R_2,L_1,L_2\) changes no observable. Spatial translation \(S\) uses \(T\) on all four blocks. The covariance convention is \(C_{ij}=\langle c_j^\dagger c_i\rangle\).

The pure reference \(P=P_R\oplus P_L\oplus P_R\oplus P_L\) is a supplied quasifree vacuum candidate of this component. It is not selected from process composition alone. On the original uncorrected one-site half-band reference, restriction to every second wire has
\[
C_{2a,2b}=\tfrac12\delta_{ab},
\]
because every nonzero even Fourier separation integrates to zero. Its selected regional modular flow is trivial. The nontrivial component reference therefore requires the explicitly revised preparation, equivalent to independent half-band states on the two checkerboard components. This model-selection input is not hidden by calling the restriction a vacuum. The associated continuum and operational localization construction belongs to WP14C/E; the present finite regulator supplies no independent continuum theorem.

For \(m<N\), the rectangular isometry \(E_0:\mathbb C^{4m}\to\mathbb C^{4N}\) selects the first \(m\) coarse sites in each block. Put \(E_x=S^xE_0\). These are the actual operational embeddings, including the antiperiodic phase when crossing the regulator seam. The regional bounded field algebra is generated by the corresponding finite CAR modes. Nested mode inclusions compose; disjoint even observables commute. If charged fields are inaccessible, the same calculations restrict to the declared neutral algebra of number-preserving observables. This restriction is stated separately whenever it affects identifiability.

For a faithful regional covariance \(0<C_R=E_R^\dagger C E_R<I\),
\[
k_R=\log(I-C_R)-\log C_R,\qquad
K_R=d\Gamma(k_R)+c_R I,
\tag{G.4}
\]
\[
S_R=-\operatorname{tr}[C_R\log C_R+(I-C_R)\log(I-C_R)].
\]
Diagonalizing \(C_R\) gives independent occupation probabilities and proves these formulas. They are standard free-fermion results, not a new reconstruction theorem; [Peschel](https://arxiv.org/abs/cond-mat/0212631) is a primary antecedent. With \(\sigma_t(a)=\rho_R^{it}a\rho_R^{-it}\), the column of annihilation operators transforms by \(e^{+itk_R}\). The numerical sign follows this convention.

For neutral access on \(r\) regional modes, the algebra is \(\bigoplus_{q=0}^rM_{\binom rq}\), with ordinary matrix trace in each block. The number-conserving Gaussian density is already block diagonal, so its algebraic entropy \(H(p_q)+\sum_qp_qS(\rho_q)\) equals the full Fock-density entropy in (G.4). There is no extra boundary representation multiplicity in this neutral restriction. Discarding the Shannon term or adding an edge factor would define another entropy prescription. The separately supplied gluing multiplicities in G6 are not part of this QCA entropy.

### Independently chosen compatibility conditions

The tested conditions are
\[
U C U^\dagger=C,\qquad
k_x(C)=k_0(C)\quad(x=1,\ldots,N-1),
\qquad \operatorname{tr}C=\operatorname{tr}P.
\tag{G.5}
\]
The second relation uses each region's translated local frame. In the common ambient representation it is covariance under \(S^x\), and implies the corresponding equality of finite modular unitaries for every modular time. It asserts compatibility of actual actions on embedded CAR generators, not equality of scalar modular spectra. Overlap restrictions agree automatically because every regional state comes from one global covariance.

The regional modular operators are allowed to change with the physical state. Requiring every excited state to retain the reference's exact Möbius generator would be a different, much stronger condition. No HSMI, conformal covariance or geometric action of the perturbed modular flow is inferred from (G.5).

The preparation family preserves each flavor/chirality block and contains all Hermitian within-block covariance variations. This gives \(4N^2\) real directions. Excluding interblock coherences is a declared preparation restriction, not an inferred superselection law. A failure already within this smaller legitimate domain also rules out stationarity on any larger domain containing it.

## G3. A new exact compatibility counterexample

**Proposition G.1 — Covariant preparation with nonstationary regional entropy.** Let \(P\) be a quasifree projector invariant under the declared process and spatial translations. For each faithful nonmaximally mixed regional restriction \(P_R\), define
\[
C_\epsilon=(1-\epsilon)P+\frac{\epsilon}{2}I,\qquad 0\leq\epsilon\leq2.
\tag{G.6}
\]
This is a genuine global quasifree preparation satisfying process and translation covariance. Its regional modular transformations obey their translated-embedding covariance exactly. At \(\epsilon=0\),
\[
\boxed{\frac{dS_R}{d\epsilon}\bigg|_{0+}
=\sum_\nu(\tfrac12-c_\nu)\log\frac{1-c_\nu}{c_\nu}>0,}
\tag{G.7}
\]
where \(c_\nu\in(0,1)\) are the eigenvalues of \(P_R\). Mean number is unchanged when the global projector is half filled. The process, ports, spectral service rules and volume are fixed. **P**

**Proof.** The eigenvalues of \(C_\epsilon\) are \(\epsilon/2\) and \(1-\epsilon/2\); hence it defines a quasifree density for the stated interval. It commutes with every symmetry commuting with \(P\). Regional restrictions transform covariantly, and matrix functional calculus gives the same covariance for their \(k_R\) and exponentials. Differentiating (G.4) gives (G.7). Each term is nonnegative and is zero only when \(c_\nu=1/2\). ∎

This is a family of Gaussian states whose covariance is an affine interpolation. It is generally **not** the density-matrix mixture of the vacuum and a maximally mixed Fock state. It can be prepared by independently choosing mode occupations, or by a Gaussian attenuation channel with half-filled auxiliary modes. Preparation access and those auxiliary resources are supplied; the same process \(U\) subsequently leaves every member invariant. Process stationarity does not mean that the process alone creates the family.

At the pure global endpoint this is a **one-sided physical tangent cone**. Negative \(\epsilon\) is not permitted, even though a regional density may remain positive for a small negative parameter. We do not confuse regional faithfulness with a two-sided global vacuum neighborhood. At any \(0<\epsilon_0<2\), the global covariance is faithful and (G.6) extends to a two-sided regular physical family. These nearby mixed references are not reidentified as the vacuum.

The branch energy \(h_R=F\,\operatorname{diag}(k)F^\dagger\), \(h_L=-h_R\), is separately declared for a ground-energy check. It increases along (G.6), as the raw data record. An exact fixed energy equal to the unique full Fock ground energy would remove all excitations and freeze the state. The QCA unitary by itself does not determine this logarithmic branch; a claim of fixed physical energy would require this additional convention. The experiment imposes fixed mean number and volume, not fixed ground energy.

### Numerical verification at the vacuum endpoint

The script retains both generator and finite-unitary covariance errors, and uses a second-order forward entropy difference at the pure endpoint.

| \(N\) per chiral/flavor wire | \(m\) per region | Smallest regional covariance gap | \(dS_R/d\epsilon\) | Forward finite difference |
|---:|---:|---:|---:|---:|
| 6 | 3 | 0.02859548 | 13.2954717897 | 13.2954717955 |
| 8 | 4 | 0.00427757 | 25.0567463522 | 25.0567463387 |
| 10 | 5 | 0.00055759 | 40.2617003354 | 40.2616992532 |

The step is \(10^{-6}\). Across \(\epsilon=0,0.001,0.08,0.3\), the largest finite modular-unitary covariance error is \(6.17\times10^{-13}\), while mean-number derivatives are below \(5\times10^{-16}\). All four chiral/flavor factors are included in the tabulated entropies. These are finite regulator diagnostics and do not claim a finite-energy continuum limit of the uniformly heated path. **N**

Thus the exact compatibility constraints are satisfied on a genuine path with nonzero residual (G.2) for every fixed \(\eta\). The zero geometric term is a structural limitation of this model, not an area response inferred from a fitted entropy coefficient.

## G4. Linearizing the actual modular constraints

For \(C_R\) with eigenvalues \(c_i\), the derivative of the modular matrix is
\[
(Dk_{C_R}[X_R])_{ij}
=-\left[
\frac{\log c_i-\log c_j}{c_i-c_j}
+\frac{\log(1-c_i)-\log(1-c_j)}
{(1-c_i)-(1-c_j)}
\right](X_R)_{ij}.
\tag{G.8}
\]
Coincident eigenvalues use the continuous reciprocal limits. All bracketed coefficients are positive; this derivative is invertible as a linear map on Hermitian matrices.

Let \(F(C)\) collect the process matrix defect, every translated regional modular-matrix defect and the number constraint in (G.5). The exact Jacobian is
\[
DF_C[X]=
\left(
UXU^\dagger-X,\ 
Dk_{C_x}[E_x^\dagger X E_x]
-Dk_{C_0}[E_0^\dagger X E_0],\
\operatorname{tr}X
\right)_x.
\tag{G.9}
\]
This is the requested linearization of operator-valued compatibility, with fixed operational embeddings. No row of this map was chosen by examining \(dS_R\).

**Proposition G.2 — Integrable kernel in the declared QCA family.** At a faithful process-invariant covariance, the kernel of (G.9), within the \(4N^2\)-dimensional block-preserving preparation space, has dimension \(4N-1\). Every direction in it integrates to an actual two-sided family satisfying (G.5), for sufficiently small parameter. **P**

**Proof.** Each antiperiodic shift block has \(N\) distinct eigenvalues. Its Hermitian commutant therefore has real dimension \(N\), consisting of arbitrary real momentum occupations. The four independent blocks give dimension \(4N\). Such matrices also commute with spatial translation and satisfy every regional modular covariance condition, so those extra rows impose no further occupation restriction. The independent total-number equation removes one dimension. At a faithful reference, \(C+tX\) remains between zero and identity on an open interval; it commutes with the same process and translations exactly. Functional calculus then proves the nonlinear regional constraints for the entire path. ∎

The redundancy of the regional covariance rows is itself a physical conclusion: once these process symmetries are imposed, actual modular covariance does not choose the occupation function. Compatibility is stronger information than a scalar spectrum, but it is not a vacuum-selection or gravitational constraint in this model.

For the finite numerical test, take \(\epsilon_0=0.08\), generate a full Hilbert–Schmidt orthonormal within-block Hermitian basis, and compute the null space of (G.9). Nonzero rows are normalized before SVD; the relative rank threshold is \(10^{-9}\). Let \(Z\) contain orthonormal kernel columns and let \(g\) be the entropy gradient in that basis. The diagnostic
\[
R=ZZ^\mathsf T g,\qquad
X=R/\|R\|,\qquad dS_R(X)=\|R\|
\tag{G.10}
\]
tests stationarity on the complete declared kernel.

| \(N,m\) | Ambient real dimension | Jacobian rank | Kernel dimension | \(\|R\|\) | Direct entropy derivative |
|---|---:|---:|---:|---:|---:|
| 6,3 | 144 | 121 | 23 | 4.3190034069 | 4.3190034073 |
| 8,4 | 256 | 225 | 31 | 5.7207113358 | 5.7207113366 |
| 10,5 | 400 | 361 | 39 | 6.9523255794 | 6.9523255794 |

The last column uses a central difference at step \(10^{-5}\). Global positivity is checked by whitening both \(C\) and \(I-C\). The exact open intervals for the unit Hilbert–Schmidt directions are approximately
\[
(-0.138564,3.325538),\quad
(-0.177989,4.271733),\quad
(-0.209540,5.028963).
\]
No eigenvalue clipping is used. The largest Jacobian finite-difference relative error is \(1.72\times10^{-9}\); the post-perturbation nonlinear modular-unitary defects are below \(1.3\times10^{-14}\). Smallest nonzero singular values are 1.0000, 0.7654 and 0.6180; largest null singular values are below \(1.8\times10^{-14}\). These ranks do not depend on a marginal numerical threshold choice. **N**

These regular reference tests establish more than a formal linearized direction: actual positive states obey the full compatibility relations. They are not vacuum equilibrium proofs because the references are explicitly mixed, and they contain no dynamical geometric coordinate.

## G5. Stronger modular requirements: product states, freezing and frame equivalence

### Exact nesting intertwiners are too strong for the entangled finite reference

**Proposition G.3 — Gaussian nesting product obstruction.** Let \(j:\mathcal H_C\to\mathcal H_B\) be a fixed inclusion and let \(0<C_B<I\), with \(C_C=j^\dagger C_Bj\). If the actual full CAR modular actions obey
\[
e^{itk_B}j=j e^{itk_C}\quad\text{for every }t,
\tag{G.11}
\]
then \(C_B\) is block diagonal on \(j\mathcal H_C\oplus(j\mathcal H_C)^\perp\). The quasifree state factorizes between those mode sets. Conversely a block product covariance satisfies (G.11). **P**

**Proof.** Differentiation gives \(k_Bj=jk_C\). Hermiticity makes the range of \(j\) reducing for \(k_B\). Applying \(C_B=(I+e^{k_B})^{-1}\) gives the claimed block decomposition and the Gaussian product state. The converse follows by functional calculus. ∎

For \(N=8,m=4,\epsilon_0=0.08\), include the first two regional sites in each chiral/flavor factor. The generator intertwining defect is 4.51208 and the finite-unitary defect at \(t=0.23\) is 1.01633. The cross-block part of \(k_Bj\) has norm 4.37888. The actual reference fails the proposed overly strong constraint before its tangent kernel could be interpreted.

This condition is **not** half-sided modular inclusion. HSMI permits a larger region's flow to move a smaller algebra within a nested family in only one time direction; it neither identifies the two regional modular groups nor fixes the smaller region at all times. The obstruction above is a concrete warning against imposing an incorrect nesting equation in place of that theorem.

### Keeping the entire factor flow unchanged freezes the state

**Proposition G.4 — Fixed-flow rigidity and central freedom.** For normalized faithful densities on a finite factor \(M_d\), equality of their modular automorphism groups on every observable implies equality of the densities. On \(\bigoplus_zM_{d_z}\), it determines each normalized conditional block but leaves central probabilities unrestricted. **P**

Differentiate equality of the automorphisms: \([\log\rho-\log\sigma,a]=0\) for every \(a\). The difference is scalar in a factor, and normalization fixes that scalar. In a direct sum it can have a different scalar in each central block. Consequently, requiring all fixed factor regional flows to equal the reference freezes their local states; any remaining global variation is invisible to those regions. This cannot establish cancellation between nonzero regional geometric and matter responses.

For number-preserving Gaussian observables, \(k\mapsto k+\mu I\) adds \(\mu N\), invisible to the **neutral** modular automorphism action, while charge probabilities can change. This is not a blind direction of the whole even CAR algebra: even pair creation/annihilation operators can detect it. The physical algebra must be specified before claiming rigidity.

### Transporting a common diagram is an isomorphism

**Proposition G.5 — Common-unitary transport.** Let \(W(t)\) act on the ambient system and transport the state, every regional algebra, each embedding, the process and the intervention labels together. All algebraic inclusion/intersection/covariance relations are preserved, and each transported regional density has the same spectrum. Regional entropies are unchanged. **P**

For quasifree one-particle transport,
\[
C(t)=W C W^\dagger,\quad E_R(t)=WE_R,\quad U(t)=WUW^\dagger,
\quad E_R(t)^\dagger C(t)E_R(t)=C_R.
\tag{G.12}
\]
At \(W=e^{itA}\), the three terms from \(\dot E^\dagger C E+E^\dagger\dot C E+E^\dagger C\dot E\) cancel exactly. The test finds norm \(4.13\times10^{-17}\) for this tangent and zero entropy change. This transports abstract localization; a generic \(W\) need not preserve the original fixed-port locality. If the ports and process are transported as well, it is an equivalent description. If they are held fixed, it is a different physical intervention and the equivalence proof no longer applies. Neither reading derives a new spectral metric or a compensating area response.

## G6. Full modular annihilation and boundary gluing

### The pure-state identity is a difference, not the proposed gravitational sum

For a full-Schmidt-rank pure state
\[
|\Omega\rangle=\sum_i\sqrt{p_i}|i\rangle_R|i\rangle_{\bar R},
\]
the standard modular operator and full generator are
\[
\Delta=\rho_R\otimes\rho_{\bar R}^{-1},\qquad
-\log\Delta=K_R\otimes I-I\otimes K_{\bar R},
\qquad (-\log\Delta)|\Omega\rangle=0.
\tag{G.13}
\]
Every Schmidt term has the same modular eigenvalue ratio one. This is true for arbitrary \(p_i>0\), not just an equilibrium vacuum. Take \(p=(0.2,0.3,0.5)\) and \(dp=(0.1,-0.1,0)\), a genuine two-sided pure-state path with positive Schmidt probabilities. Then
\[
dS_R=dS_{\bar R}=0.1\log(3/2)=0.04054651081,
\qquad d\langle K_R-K_{\bar R}\rangle=0.
\]
The last equality holds even with the reference generators fixed, since both diagonal Schmidt charges agree term by term. The numerical test verifies exact annihilation and this nonzero regional derivative. Identifying \(-K_{\bar R}\) with a geometric charge would add an unsupported physical postulate; it would not prove the independently measured spectral-area relation.

| Object | Meaning here | What it does not establish |
|---|---|---|
| \(K_R=-\log\rho_R\) | Regional statistical generator, including normalization | A separately conserved physical energy |
| \(-\log\Delta\) | Standard generator involving region and complement | A geometric-plus-matter constraint |
| Central \(L\) | State-counting contribution to entropy | Nontrivial intrinsic automorphisms |
| Physical symmetry charge | Generator derived from a specified dynamics/symplectic structure | Equality to a modular charge without another argument |
| Gauge constraint | Generator whose physical states obey a justified reduction | Automatic entropy stationarity |

### Central-weight kernel of a glued modular diagram

Consider a supplied sector-preserving regional diagram
\[
\mathcal A_R=\bigoplus_z\mathcal A_{R,z},\qquad
\omega_R=\bigoplus_z p_z\,\widehat\omega_{R,z},
\]
with compatible conditional states and embeddings that preserve \(z\). Assume physical gluing matches opposite interface charges sector by sector. Every intrinsic modular automorphism on every such region is independent of the common \(p_z\). All equations built only from these automorphisms and these embeddings therefore have zero differential in the central-weight directions. Charge matching also holds throughout any smooth probability variation supported on the same matched sectors. **P**

This is a localization-compatibility kernel, not merely a one-region entropy observation. It remains visible to sector-counting measurements; intrinsic modular-flow consistency does not set those counts. Relative modular cocycles or separately specified probability laws can carry extra information, but none is silently added to the constraints.

For an explicit gluing realization use opposite \(U(1)\) charge labels \(z,-z\) and neutral boundary degeneracies \(d_z\). A vector
\[
\sum_z\sqrt{p_z}\,|z,-z\rangle\,
d_z^{-1/2}\sum_{e=1}^{d_z}|e\rangle_R|e\rangle_{\bar R}
\]
obeys the total-charge constraint for every \(p\). Fixed conditional bulk states can be appended. On the gauge-invariant regional algebra the charge labels are central. The entropy includes \(H(p)+\sum p_z\log d_z\), but the conditional modular action does not depend on \(p\).

With \(p=(1/3,2/3)\), \(dp=(1,-1)\), and actual supplied neutral degeneracies \(d=(2,3)\),
\[
dH=\log2,\qquad d\langle L\rangle=\log(2/3),\qquad
d(H+\langle L\rangle)=\log(4/3)=0.28768207245.
\tag{G.14}
\]
The action on a noncentral conditional probe changes by only \(1.76\times10^{-16}\) numerically. The gluing residual vanishes sectorwise by construction. These integer dimensions do not vary smoothly; the probabilities do. They are not dimensions of nontrivial \(U(1)\) irreducible representations, which are one dimensional. They are neutral multiplicities supplied as additional physical boundary degrees of freedom.

This finite gauge extension is not an irreducible continuum vacuum net, and its multiplicities have not emerged from the QCA. The example does not call the edge term a measured area. It proves that gluing plus intrinsic modular compatibility does not by itself determine that term or its coefficient.

The primary boundary construction of [Donnelly–Freidel, §2.5](https://arxiv.org/html/1601.04744v2#S2.SS5) distinguishes gauge generators from physical surface charges and glues regions by matching charges and reduction. Its gravitational application starts with a gravitational symplectic theory; it does not derive that theory from a fermion QCA. Likewise, [Kabel–Brukner–Wieland, §§3–4](https://arxiv.org/html/2302.11629v2) obtains bulk–boundary reference-frame constraints from perturbative Einstein–Cartan equations. The authors explicitly qualify first-class closure at finite distance. These are useful templates for a future independently derived interface mechanism, not available nongravitational proofs of (G.2). **L/O**

## G7. Null-plane Markov structure: a real identity with a different conclusion

[Casini–Testé–Torroba](https://arxiv.org/html/1703.10656v3), equations (1.5), (1.9)–(1.10) and §7, derives local null-surface vacuum modular Hamiltonians and their Markov relation. The null-cone version uses conformal symmetry; generic spacelike regions do not inherit that local formula. The relevant identity is
\[
K_A+K_B-K_{A\cap B}-K_{A\cup B}=0,
\tag{G.15}
\]
with the required normalization/regularization conventions. It controls a four-region entropy combination, rather than stationarity of each region. The paper also distinguishes full generators from regional logarithms and discusses finite-cutoff purity subtleties. **L**

At a faithful finite reference satisfying the normalized operator identity, the quantum first law gives, for any compatible differentiable state family,
\[
dS_A+dS_B-dS_{A\cap B}-dS_{A\cup B}=0.
\tag{G.16}
\]
Individual derivatives need not vanish. This implication follows by tracing (G.15) against the global state tangent; it supplies no spectral-area term.

The new finite control uses a nonproduct classical Markov chain \(a\leftarrow b\rightarrow c\), with
\[
p_b(t)=(0.4+t,0.6-t),\quad
p(a|b)=\begin{pmatrix}.8&.2\\.3&.7\end{pmatrix},\quad
p(c|b)=\begin{pmatrix}.6&.4\\.1&.9\end{pmatrix}.
\]
It is faithful on \(-0.4<t<0.6\), and satisfies the diagonal matrix-log identity exactly. For \(A=ab,B=bc\), the derivatives of \((S_{ab},S_{bc},S_b,S_{abc})\) are
\[
(0.295003230,\ 0.753393802,\ 0.405465108,\ 0.642931923).
\]
Their signed combination is below \(6\times10^{-12}\), while each component changes. The modular identity error is \(6.76\times10^{-16}\). This is an elementary control of the identity's logical consequence, not a discretization of the null-plane quantum field theorem.

Markov localization can constrain a family of regional descriptions substantially. To establish gravitational equilibrium it would still have to yield the particular geometric–matter cancellation on independently allowed fixed-volume variations. No such link is obtained here. A central/UV entropy contribution and its regulator cannot be assigned to spectral area merely because a mutual-information combination cancels.

## G8. Coupled variations and decision

The principal model fixes its process network and operational geometric budgets. It therefore has nontrivial matter directions but no independent physical coordinate with the required nonzero area/curvature response. Its one-dimensional spatial geometry does not itself instantiate the nontrivial three-dimensional spectral Regge curvature term in the gravitational target. The central extension changes an entropy-counting term, but no measured geometry is tied to it. The common-unitary construction changes a description and leaves all transported regional spectra fixed. These are three different situations, not a coupled gravitational variation domain.

Consequently, this work does **not** exhibit the desired nontrivial family
\[
dV=0,\qquad dS_{\rm geom}\ne0,\qquad dS_{\rm matter}\ne0,\qquad
dS_{\rm geom}+dS_{\rm matter}=0.
\]
Adding freely adjustable link costs would create another independent input, not a reason for the last cancellation. A mechanical equilibrium imposed on an arbitrary network would not establish gravitational equilibrium. We therefore leave the missing mechanics explicit rather than adding an area-dependent statistical weight.

The WP13 joint-geometry force condition remains an unresolved physical requirement. If a common model independently specifies \(L(q),Q_a(q)\), its conditional statistical ensemble still requires
\[
\operatorname{Tr}\sigma\left(dL-\sum_a\lambda_a\,dQ_a\right)=0
\]
on allowed geometric variations. Neither (G.5), the pure full-modular identity, charge matching alone, nor Markov saturation provides this condition. The inherited Gibbs result is not repeated as a new WP14 achievement.

| Proposed mechanism | Established result | Remaining limitation |
|---|---|---|
| Process and translated modular compatibility | Exact invariant preparations; complete Jacobian kernel and integrable counterexamples | Does not couple matter to geometry or enforce the entropy covector condition |
| Identical modular flows at every fixed factor region | Local state rigidity | Freezes the tested responses |
| Full nesting intertwiner | Gaussian product covariance | Excludes the entangled reference; not HSMI |
| Common unitary transport of the whole diagram | Exact covariance and invariant entropies | Equivalent description, not compensating geometry |
| Gauge/interface charge matching | Sectorwise consistent gluing | Central probabilities and entropy-counting freedom remain |
| Null-plane Markov identity | Controlled entropy combination | No independently measured area or fixed-volume balance |
| Boundary reference frames in gravitational literature | Genuine supplied-theory bulk–boundary constraints | Gravitational field equations are antecedents |

The new contribution is the explicit operator-compatibility failure certificate and its integrability audit, alongside the separation of weak compatibility, frozen flows and frame equivalence. The finite mathematics uses established modular and Gaussian tools; historical novelty is not claimed. Theorem target 4's independently motivated **gravitational** sufficient conditions are not attained. The missing object is a common dynamical geometry–matter constraint with nonzero, compensating physical responses.

Run from the workspace root:

~~~powershell
python -X utf8 WP14_emergent_causal_diamonds_and_gravitational_equilibrium/code/modular_compatibility_constraints.py
~~~

The script writes only two equilibrium JSON files, uses NumPy/SciPy, records all tested failures and positive paths, and imports no preceding work-package implementation. The calculations completed with all assertions passing. No nonequilibrium dynamics, entropy production or induced-action determinant has been investigated.
