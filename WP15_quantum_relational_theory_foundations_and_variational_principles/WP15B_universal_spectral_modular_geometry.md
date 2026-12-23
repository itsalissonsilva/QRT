# WP15B — Universal spectral and modular geometry

28 November 2026. **Result:** WP14's analytic mechanism extends to arbitrary strongly convergent positive contractions on a fixed comparison Hilbert space, including cutoff endpoint spectra with arbitrary uniformly bounded endpoint assignments. Physical modular convergence additionally requires an actual state–algebra identification. This is proved for gauge-invariant CAR systems, with a regular bounded-occupation CCR extension and a conditional non-Gaussian standard-form criterion. Explicit counterexamples separate modular unitaries, unbounded generators, conjugations, states and algebra intersections.

The spectral sector retains genuine extension constraints and physically declared calibration. Neither the modular theorem nor a measured propagation cone selects a Strassen fiber automatically. The resulting localization-compatibility theorem is conditional on the same representation, support generators, duality and intervention maps. It has no preferred microscopic substrate.

P = proof below; L = imported theorem; N = reproducible finite illustration; A = physical input; O = open physical bridge. Established mathematical ingredients are credited; no historical priority is claimed. [Sources](ledgers/modular_equilibrium_sources.md), [baseline](ledgers/modular_equilibrium_baseline.md), [controls](code/universal_modular_equilibrium.py).

## B1. Genuine spectral geometry and its physical scope

Fix an actual Strassen-preordered resource semiring \((\mathcal S,\oplus,\otimes,\preceq)\), with full-party composition, inherited transformations and standard natural-number normalization. Its spectrum consists of normalized monotone semiring homomorphisms into \(\mathbb R_{\ge0}\). Ordinary successful-branch tensor restriction is one such resource convention; a probability-, communication- or energy-sensitive experiment generally defines a different preorder.

Let \(D_S(q)\) be the shared-label generators and \(A_V\) their actual generated image in the fixed-party tensor semiring. A prescribed normalized price assignment p has a genuine extension precisely when

\[
\Delta_p\ne\varnothing\quad\Longleftrightarrow\quad
P(D(2))\preceq Q(D(2))\ \Longrightarrow\
P(2^p)\le Q(2^p)
\quad\text{for every }P,Q\in\mathbb N[x_S].
\tag{B.1}
\]

Necessity follows from monotonicity. Conversely, two-way resource equalities make evaluation well defined on the **actual** image A_V; polynomial operations make it a semiring homomorphism, and (B.1) makes it monotone. The order-embedding spectral extension theorem then supplies a full point. Comparing q^n to consecutive powers of two supplies \(F(D_S(q))=q^{p(S)}\) for every integer q. The imported extension step is [Wigderson–Zuiddam, Theorem 4.16](https://www.math.ias.edu/~avi/PUBLICATIONS/Wigderson_Zuiddam_Final_2025.pdf), as verified in WP-S2C. This is an infinite characterization, not a finite feasibility algorithm. **P/L, retained**

For complex tensors, positive weights on pairwise noncrossing cuts have a genuine completion by the **upper** quantum functional of [Vrana–Zuiddam, Theorem 1.9](https://arxiv.org/html/2611.34664v1). On shared-label hypergraph products the lower entropy and upper rank bounds coincide, fixing the generator prices. A geometric mean of flattening ranks is not thereby additive on arbitrary sums. Euclidean compatible prices have a separate existence theorem; arbitrary crossing wall measures need not. The crossing-square assignment has squared diagonals totaling 2 and squared sides totaling 1, violating the necessary spectral four-point condition. Even a positive graph-cut tariff can therefore have an empty spectral fiber. WP-S2C and WP14B preserve the proofs and exact hypotheses. **L/P, retained**

Full-fiber uniqueness is unnecessary for an observable built from fixed generator evaluations. All completions agree on their generated subsemiring; a fixed function of calibrated values therefore agrees throughout the fiber. With an independently realized nondegenerate Euclidean simplex, these values determine edge Gram matrices, angles, areas and volumes. Gluing requires matching the full induced face metric, not only its area. Overlaps require both compatible generator data and physical algebra/scale transport. Zero-width regions need separate treatment.

The normalized prices lose overall scale. For a positive-width subregion U, the correct normalized restriction has

\[
e_U=\log_2F_V(D_U(2)),\quad F_U(T)=F_V(\iota T)^{1/e_U},\quad
\lambda_U\log_2F_U(T)=\lambda_V\log_2F_V(\iota T).
\tag{B.2}
\]

Padding is not a homomorphism for the two different full-party coherent block sums. The exponent and local scale cannot be discarded. The cocycle of positive scale ratios must be compatible on overlaps; it is not fixed by an uncalibrated spectrum.

WP14B supplies a positive **declared-service** realization: counted logical channel crossings on a homogeneous path select laminar prices, and independently measured first arrivals agree after one calibration. It explicitly includes encoded non-Gaussian Bell preparation, product resource ancillas, coherent block-sum composition and nonzero recorded successful branches. Its correlated modular reference is not free consumable entanglement. Changing tariffs at unchanged propagation changes the selected fiber; including retry probability or communication deadlines changes the cost problem. Thus accessibility, symmetry and measured resource costs can select an operationally meaningful compatible fiber after the service and units are specified. No model-independent theorem selects that resource convention or a universal physical length from arbitrary \(\mathfrak Q\). **A/P/O**

For an independently realized shape-matched pure three-dimensional piecewise-flat complex with the required manifold links and boundary subtraction,

\[
2\pi\mathcal S_{\rm spec}^{\rm int}=\sum_{e\,\rm int}l_e\epsilon_e,
\qquad \mathcal S_{\rm spec}^{\rm int}\to\frac1{4\pi}\int R^{(3)}dV.
\tag{B.3}
\]

The second statement requires metric calibration, nondegenerate controlled refinement and the proper curvature-measure limit. The quantity can be a collective geometric observable if q and its prices are physically measurable. Turning it into a statistical cost requires a specified measure/ensemble; turning it into an action requires dynamics, units and a physical variation domain. None follows from the resemblance of (B.3) to a curvature action. Relative entropy and passivity do not supply these identifications; see C and E.

## B2. Universal bounded modular-phase theorem

**Theorem B.1.** Let \(0\le C_n\le1\) be positive contractions on a common Hilbert space \(\mathfrak h\), with \(C_n\to C\) strongly and
\(\ker C=\ker(1-C)=0\).
For \(0<x<1\) define

\[
f_s(x)=\exp\!\left[-is\log\frac{1-x}{x}\right].
\]

At the two endpoints assign arbitrary scalar values \(b_{n,0}(s),b_{n,1}(s)\), subject only to
\(\sup_n\sup_{|s|\le T}|b_{n,j}(s)|<\infty\)
for every finite T. Let \(f_{n,s}\) equal f_s in the interior with those endpoint values. Then for every \(\xi\in\mathfrak h\),

\[
\sup_{|s|\le T}\|(f_{n,s}(C_n)-f_s(C))\xi\|\longrightarrow0.
\tag{B.4}
\]

The endpoint values for C are irrelevant because its endpoint spectral projections vanish. No uniform cutoff spectral gap, norm convergence of C_n, continuity of b in s, or lattice structure is required. A uniform bound on b is essential to the stated proof.

**Proof.** Choose a continuous cutoff \(\chi_\delta\) vanishing near 0,1 and equal to one on \([2\delta,1-2\delta]\). On its support, \(g_s=\chi_\delta f_s\) is jointly continuous in \((s,x)\). The compact family \(\{g_s:|s|\le T\}\subset C([0,1])\) has a finite uniform ε-net. Strong polynomial/continuous functional calculus for C_n and this finite net imply
\(\sup_s\|(g_s(C_n)-g_s(C))\xi\|\to0\).
Writing \(f_{n,s}=g_s+(1-\chi_\delta)f_{n,s}\), the remainder is bounded uniformly by

\[
M_T\|(1-\chi_\delta)(C_n)\xi\|
+\|(1-\chi_\delta)(C)\xi\|,
\quad M_T=\max(1,\sup_{n,j,s}|b_{n,j}(s)|).
\]

The first tail converges to the corresponding C tail for fixed δ. The limiting tails tend to zero as δ→0 by the spectral theorem and absence of endpoint atoms. First take n→∞, then δ→0. ∎ **P**

For unitary endpoint phases \(b_{n,j}(s)=e^{-is\lambda_{n,j}}\), with arbitrary finite real \(\lambda_{n,j}\), define the self-adjoint logit k_n by this value on its endpoint eigenspaces and by the logarithm on the interior. Equation (B.4) is compact-time strong unitary convergence and hence strong-resolvent convergence \(k_n\to k\). Arbitrary bounded endpoint functions need not form a unitary group; in that case no generator conclusion is asserted. These endpoint assignments are comparison devices. A physical endpoint occupation represents a nonfaithful CAR state and does not automatically have a faithful-state Tomita group on the full matrix algebra.

**Three sharp limitations.** If \(C_n=(1+e^n)^{-1}I\to0\), its phase at s=π alternates ±1, so the endpoint condition on C cannot be dropped. If \(C=I/2\) on \(\ell^2\) and C_n differs only on the nth basis vector, its phase can have operator-norm distance 2 from the identity while converging strongly. Taking the exceptional logit to be n² and \(\xi_n=\sqrt6/(\pi n)\) gives \(\|k_n\xi\|=\sqrt6 n/\pi\to\infty\), even though every bounded-time modular phase converges strongly. Strong-resolvent convergence does not mean convergence on every vector in the limiting generator domain. **P/N**

## B3. Physical CAR identification and convergence

Theorem B.1 is functional analysis until C_n is identified with the **actual** covariance of a declared state and algebra. Let \(c(f)\) be antilinear CAR annihilators, \(C_{ij}=\omega(c_j^\dagger c_i)\), and use the gauge-invariant quasifree state with covariance C. If C and 1−C are injective, its standard quasifree representation has modular automorphism

\[
\sigma_s(c(f))=c(e^{-is k}f),\qquad k=\log[(1-C)/C].
\tag{B.5}
\]

The sign convention is \(\sigma_s=\rho^{is}(\cdot)\rho^{-is}\) at finite dimension. On spectral-cutoff analytic generators, \(e^k C=1-C\) gives the Tomita KMS relation with lower strip boundary
\(F(t-i)=\omega(\sigma_t(B)A)\) for \(F(t)=\omega(A\sigma_t(B))\). Wick's rule extends it to the CAR polynomial algebra, and modular uniqueness identifies the actual state flow. This is the quasifree KMS theorem of [Araki, §6](https://content.ems.press/assets/public/full-texts/serials/prims/6/3/2511/online/10.2977-prims-1195193913.pdf), with conventions explicitly translated. Covariance convergence alone would not justify the word “modular” for nonquasifree states.

On common doubled fermion Fock space use

\[
\pi_C(c(f))=a((1-C)^{1/2}f\oplus0)
+a^\dagger(0\oplus\overline{C^{1/2}f}).
\tag{B.6}
\]

Strong convergence of C_n gives strong convergence of its square roots. Since CAR field norms equal test-vector norms, fixed represented fields and finite products converge in operator norm. Combining B.1 with B.6 gives compact-time norm convergence of the modular action on each **fixed** field/polynomial. It is not a uniform operator-norm estimate over all normalized test functions or all algebra elements.

Different physical one-particle spaces can be compared with explicitly supplied isometries V_n whose range projections Q_n→1 strongly. Embed the actual covariances and add, for example, occupation 1/2 on the orthogonal complement. Those modes serve only the common comparison. For a regional physical algebra use its own GNS cyclic subspace. If its limiting local polynomial vectors are dense in the physical limit GNS space and their actual modular actions satisfy the above convergence, the moving-polynomial argument proves strong convergence of regional modular implementers, extended by identity off their finite cyclic subspaces. One must verify this density/local standardness and actual embedding provenance separately. No proper finite common-standard inclusion is inferred.

This separates three useful statements: bounded-contraction convergence; actual quasifree modular identification; and local-net/GNS convergence. WP14 verified all three for one component-resolved shift reference. The QCA is an example, not an axiom of QRT.

## B4. Bosonic Gaussian extension and its additional regularity

Use Weyl operators \(W(f)=e^{i(a(f)+a^\dagger(f))/\sqrt2}\), with vacuum characteristic function \(e^{-\|f\|^2/4}\). A gauge-invariant bosonic quasifree state has occupation N≥0 and

\[
\omega_N(W(f))=e^{-[\|f\|^2+2\|N^{1/2}f\|^2]/4},
\quad f\in\mathrm{Dom}(N^{1/2}).
\tag{B.7}
\]

Its Araki–Woods realization uses the real-linear map
\(j_N f=((1+N)^{1/2}f,\overline{N^{1/2}f})\)
into doubled boson Fock space. Set
\(D=N(1+N)^{-1}\), so \(N=D(1-D)^{-1}\).
If \(\ker D=\ker(1-D)=0\), the standard modular group acts by
\(W_N(f)\mapsto W_N(D^{is}f)\).
The occupation-domain, standardness and modular formulas are explicit in [Dereziński, §9.3, Theorem 40](https://arxiv.org/pdf/math-ph/0511030); they originate in Araki–Woods theory. The test-domain requirement is part of the statement, not an infrared detail to suppress.

**Theorem B.2 — a sufficient regular CCR extension.** If bounded positive N_n→N strongly on a common complex one-particle space, with \(\sup_n\|N_n\|<\infty\), and N injective, then the represented fixed Weyl operators and their actual modular actions converge strongly, uniformly on compact modular-time sets, provided each physical approximating modular pair is faithful. Endpoint assignments can be used only for comparison or after a stated faithful regularization.

**Proof.** Continuous functional calculus gives D_n→D strongly and both square-root components of j_Nn converge strongly. B.1, or its simpler one-endpoint proof for \(x^{is}\), gives compact-time strong convergence of D_n^{is}. Uniform boundedness of the square-root factors and compactness of each limiting unitary orbit imply \(j_{N_n}D_n^{is}f\to j_ND^{is}f\) uniformly in s. Weyl operators are strongly continuous in the Fock test vector, and this continuity is uniform on compact vector sets when applied to a fixed Fock vector. Hence the claimed strong operator convergence. Actual modular identification uses the stated Araki–Woods theorem. ∎ **P/L**

For unbounded occupations a sufficient replacement is a common physical test space on which **both** square-root components converge, including their images under bounded-time modular flows. These conditions must be verified; strong-resolvent convergence of N or strong convergence of D alone does not imply them. An explicit failure uses

\[
N=I,\quad N_n=I+(n^4-1)|e_n\rangle\langle e_n|,
\qquad f_j=\frac{\sqrt6}{\pi j}.
\tag{B.8}
\]

D_n→I/2 strongly and their modular phases converge, but
\(\langle f,N_nf\rangle=1+(n^4-1)6/(\pi^2n^2)\to\infty\).
Thus \(\omega_{N_n}(W(f))\to0\), whereas \(\omega_I(W(f))=e^{-3/4}\). Even the states fail to converge on this fixed Weyl observable. Moreover Weyl continuity is generally **not norm continuity**: for nonzero displacement f−g the corresponding Weyl difference has norm 2 in a regular Fock representation, because the displacement generator has full real spectrum. The CAR fixed-field norm conclusion must not be copied to CCR. **P/N**

## B5. Relative modular and non-Gaussian versions

For a fixed finite matrix algebra in its Hilbert–Schmidt standard form, let faithful normalized states \(\rho_n\to\rho\), \(\sigma_n\to\sigma\), with all eigenvalues bounded below by m>0. Then

\[
\Delta_{\sigma_n|\rho_n}=L_{\sigma_n}R_{\rho_n^{-1}},\quad
\Delta_{\sigma_n|\rho_n}^{is}(X)=\sigma_n^{is}X\rho_n^{-is},
\]
\[
\sup_{|s|\le T}\|\Delta_{\sigma_n|\rho_n}^{is}-\Delta_{\sigma|\rho}^{is}\|
\le\frac{T}{m}(\|\sigma_n-\sigma\|+\|\rho_n-\rho\|).
\tag{B.9}
\]

The integral formula for the logarithm gives its norm Lipschitz bound 1/m on positive matrices ≥m, and Duhamel gives the unitary bound. Left and right actions commute. Here the canonical conjugation \(JX=X^\dagger\) is fixed by the standard form; no moving algebra comparison has been solved by this finite fact. Nonfaithful limits require support/domain analysis and can violate the phase conclusion. **P**

For a general common Hilbert space, suppose the **actual** positive self-adjoint relative modular operators A_n and A have \(A_n\to A\) in strong resolvent sense and \(\ker A=0\). The bounded transforms
\(C_n=A_n(1+A_n)^{-1}\to C=A(1+A)^{-1}\)
converge strongly. C has no endpoint atoms: zero is excluded by \(\ker A=0\), and one cannot be an eigenvalue of this bounded transform of a self-adjoint operator. B.1 therefore proves

\[
A_n^{is}\to A^{is}\quad\text{strongly, uniformly on compact }s.
\tag{B.10}
\]

For cutoff kernels assign arbitrary bounded endpoint phases as in B.1. This is a conditional non-Gaussian theorem. It does not infer strong-resolvent convergence of actual relative modular operators from a two-point covariance or from abstract algebra isomorphism.

One useful sufficient route is convergence of the actual closed quadratic forms
\(q_n(\xi)=\|A_n^{1/2}\xi\|^2\) in the Mosco sense: (i) weakly convergent vectors obey the lower-limit inequality; (ii) every vector admits a strongly convergent recovery sequence with the upper-limit inequality. To see the resolvent consequence, minimize
\(q_n(x)+\|x\|^2-2\operatorname{Re}\langle y,x\rangle\).
The lower/recovery conditions identify every weak limit with its unique limiting minimizer \((1+A)^{-1}y\), and convergence of the minimum plus uniform convexity gives strong convergence. This supplies (B.10) if the forms arise from the actual relative Tomita data and all changing-system embeddings are independently constructed. No general non-Gaussian existence theorem for those hypotheses is proved here. **P/O**

## B6. Conjugations and intersections require more information

Even exact agreement of modular operators does not determine modular conjugations for moving algebras. On Hilbert–Schmidt M2, use normalized Hermitian Pauli basis \((I,X,Y,Z)\), vacuum \(\Omega=I/\sqrt2\), left matrix algebra M, \(\Delta=1\) and coefficient conjugation J. Let \(U=\mathrm{diag}(1,i,1,1)\), which fixes Ω, and alternate \(M_n=M\) and \(UMU^*\). Every modular operator remains 1, but the conjugations alternate J and \(UJU^*\), with distance 2. The corresponding algebra embeddings do not converge; the example proves that modular phases alone cannot replace them. **P/N**

A sufficient extra condition can be stated precisely. For actual Tomita operators \(S_n=J_n\Delta_n^{1/2}\), define the bounded antilinear transforms

\[
T_n=S_n(1+\Delta_n)^{-1/2}
=J_n[\Delta_n/(1+\Delta_n)]^{1/2}.
\tag{B.11}
\]

If T_n→T strongly and the bracketed positive factors converge strongly to R^{1/2} with dense range, then J_n→J strongly: on a dense vector \(R^{1/2}\eta\), subtract \(R_n^{1/2}\eta\), use the isometry of J_n and convergence of T_n, then extend by boundedness. Thus convergence of the polar modulus alone is insufficient; a controlled bounded transform of the **antilinear Tomita operator** supplies the missing phase. **P**

Even this does not make intersections continuous. On \(\mathbb C^2\), let D be the diagonal algebra, \(\Omega=(1,1)/\sqrt2\), and

\[
U_\theta=e^{i\theta(X-I)},\quad D_\theta=U_\theta D U_\theta^*,\quad\theta\downarrow0.
\]

U fixes Ω; all these pairs are cyclic and separating, with modular operator 1. Their conjugations converge, and their finite-dimensional algebra-space projections converge in norm. Nevertheless
\(D\cap D_\theta=\mathbb CI\) for small nonzero θ, whereas \(D\cap D=D\).
The intersection dimension jumps from one to two. Hence no rule commuting a scaling limit with intersections is justified by these convergence data alone. The four saved angles demonstrate the exact algebraic calculation. **P/N**

## B7. A substrate-independent localization-compatibility theorem

The correct general statement includes the physical identifications that an abstract Hilbert space lacks. Suppose an operational relational diagram supplies regional generators, embeddings, a reference state and admissible instruments. Assume:

1. Declared scaling maps give a common limiting representation in which the operational generators and their state correlations converge, and their limiting von Neumann closures are specified.
2. Their actual regional modular actions converge by an independently verified theorem such as those in §§B2–B5, with the required local cyclicity and separation.
3. In this **already constructed** limit the field or observable net has the exact duality/additivity or other localization property needed to identify the proposed modular intersections with those generator closures.
4. The identifications intertwine regional embeddings, reference states and the declared accessible operations. Any grading, compact gauge action and vacuum-sector compression are the same on both descriptions.

Then operational and modular localization agree as state-equipped algebra diagrams, with precisely the ordinary, graded or fixed-point formulation justified by assumption 3. **Proof:** generator convergence identifies the operational limiting closures; physical modular convergence identifies the modular actions of those closures; the verified limiting localization property identifies the intersections; intertwining of embeddings and instruments gives the diagram equivalence. Fixed points can then be applied to an established field equality. No intersection-limit interchange is used. ∎ **P, conditional**

This is a checkable compatibility theorem, not a way to define the operational algebra to equal a desired modular answer. In WP14 its nontrivial hypotheses were established for the same actual characteristic generators and the free Hardy vacuum net, yielding
\[
\mathcal A_{\rm op}(D)=
[\mathcal F_{\rm mod}^{\rm twisted}(D)]^{U(1)}|_{\mathcal H_0}.
\]
It did not prove the ordinary relative-commutant version for the full global neutral two-chirality net. In another realization a different duality theorem and operation class may be appropriate. Causal diamonds can be distinguished limiting regions when controlled reachability and relativistic modular covariance have both been established; they are not primitive objects of the abstract relational data. Causal order, a calibrated Lorentzian continuum and a dynamical gravitational metric remain separate levels.

The universal theorem target is therefore achieved at the level of B.1, with explicit CAR/regular-CCR applications and a conditional standard-form extension. Universal physical fiber selection, arbitrary non-Gaussian scaling and automatic localization-intersection convergence remain open. The controls are small analytic examples, not another large fermionic simulation.
