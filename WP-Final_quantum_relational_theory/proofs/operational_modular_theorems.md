# Consolidated proofs for canonical Theorems IV–VI

All statements use the final status vocabulary. **D** means proved from explicit assumptions, **L** an imported theorem with its inspection boundary recorded, **C** an unverified physical application, **O** an exact obstruction. No historical priority is claimed for elementary proofs or established reconstruction theorems. The proofs below are self-contained except at expressly identified imported steps.

## IV. Operational influence, generation and schedules

**IV(a) [D].** Let \(T:\mathcal B\to\mathcal A\) be normal UCP, \(\mathcal N\subset\mathcal A\) a unital von Neumann control algebra, and let the admitted normal input states separate the effects \(\alpha(Tb)-Tb\). Suppose all \(\alpha=\operatorname{Ad}u\), \(u\in\mathcal U(\mathcal N)\), and separating output readouts are admitted. No influence means \(\rho(u^*T(b)u)=\rho(T(b))\) for every admitted \(\rho,u,b\). Separation gives \(u^*T(b)u=T(b)\). The linear span of the unitaries equals \(\mathcal N\), so \(T(b)\in\mathcal N'\cap\mathcal A\). Reversing the argument proves equivalence. A restricted intervention family gives its fixed-point space instead. If a conditional expectation onto this commutant exists, its range identity gives \(ET=T\) iff the same containment holds. No general expectation-existence theorem is used. ∎

**IV(b) [D/C].** For retained unitary histories, conjugation maps every actual output access algebra to an algebra on the common input representation. Taking joins of the windows proves isotony and state-restriction consistency. IV(a) identifies earlier-window influence with its failure to commute with the later output window. For general channels the pullback need not be multiplicative. A trine measurement/preparation map on a qubit has range \(\operatorname{span}\{1,X,Z\}\); \(XZ=-iY\) proves nonclosure. The multiplicative-domain theorem certifies homomorphic pullback when its hypotheses hold. An invertible depolarizing channel shows that algebraic range alone is weaker than multiplicativity. ∎

**IV(c) [D/C].** A strict grade on every elementary edge makes reflexive transitive graph closure a partial order. For equality with physical reachability, require globally extendable witnessed prefixes, preserving their actual backgrounds and nonzero carrier contrasts, and factorization of admitted relay schedules through the declared links. Induction then constructs every finite graph path as one physical protocol, while factorization gives the converse. Pairwise feasibility is insufficient: a fixed control disables one of three successive identity bit channels by replacement with zero. Any pair is enabled for some control, but the full chain never transmits. Coarse path lifting additionally requires that actual incoming ports can reach the selected outgoing ports with compatible schedules. ∎

**IV(d), aggregate error [D/C].** In a supplied chiral-product net, two increasing-time windows with radii \(r_j,r_{j+1}\) can have a commutator link only if one pair of null-coordinate intervals overlaps. With \(\delta_j=r_j+r_{j+1}\), overlap and \(\Delta u_j+\Delta v_j>0\) imply \(\Delta u_j,\Delta v_j\ge-\delta_j\). Summation and \(\sum_j\delta_j\to0\) imply nonnegative limiting null displacements. The counterexample \(k\) links of radii \(1/k\), increments \((-1/k,6/k)\), has vanishing maximum radius but spacelike total displacement. For the converse, assume an admitted \(M_2\) carrier in every small chiral interval, preparation/readout, a swap at the product laboratory and compatible composition. A timelike pair \(p,q\) uses the relay \((u_p,v_q)\): retain the first chiral carrier, swap into the second, then read it at \(q\). Null pairs use one shared carrier. Fixed finite schedules with shrinking widths have vanishing total error. No finite-energy bound is inferred. ∎

**IV(e), algebra reflection [D/C].** If \(\mathcal A(R_2)\) is a factor and every failure \(R_1\not\subset R_2\) admits a nontrivial \(\mathcal A(K)\subset\mathcal A(R_1)\cap\mathcal A(R_2)'\), then \(\mathcal A(R_1)\subset\mathcal A(R_2)\) is impossible: it would put \(\mathcal A(K)\) in the scalar center. A time-slice equality follows precisely when every regional window belongs to the join of slice windows. Maximal-antichain status alone is insufficient. ∎

## V. Affine reconstruction and accessible completion

**V(a) [L/C].** The Araki–Zsidó theorem supplies, for common-standard \(N\subset M\) with \(\sigma_t^M(N)\subset N\) for \(t\le0\), the nonnegative self-adjoint closure
\[
P=(2\pi)^{-1}\overline{\log\Delta_N-\log\Delta_M}
\]
on the domain intersection and the affine relations stated in F1. This is an imported analytic theorem; the nine-step proof and its analytic extension lemmas are not reproduced here. The sign can be checked independently in its affine representation: \(M\) dilates \(x\mapsto e^{-2\pi t}x\), \(N\) dilates \(x\mapsto1+e^{-2\pi t}(x-1)\), and the infinitesimal difference is \(2\pi\) times positive translation. The group product \(\Delta_M^{-it}\Delta_N^{it}\) is translation by \(e^{2\pi t}-1\). This coordinate check verifies orientation, not the unbounded-domain theorem. Properness is equivalent to nonzero \(P\), because \(P=0\) makes \(N=M\), while \(N=M\) makes the logarithm difference zero.

**V(b), positive compression [D using L].** Let \(T(a)=e^{iaH}\), \(H\ge0\), fix \(\Omega\) and satisfy \(T(a)MT(-a)\subset M\) for \(a\ge0\), with \((M,\Omega)\) standard. Borchers gives \(\Delta_M^{it}T(a)\Delta_M^{-it}=T(e^{-2\pi t}a)\). For \(a_0>0\) and \(N=T(a_0)MT(-a_0)\), unitary covariance of Tomita cores gives common standardness. For \(t\le0\), \(e^{-2\pi t}a_0\ge a_0\), proving half-sidedness. The product identity yields \(U(s)=T(a_0s)\) for \(s>-1\), hence all real \(s\) by the group law. The AZ closure therefore equals \(a_0H\). ∎

**V(c), operational chiral completion [D using L/C].** Assume the physical line net and translation hypotheses of F2. A bounded interval inside each half-line proves cyclicity; a bounded interval in its commuting complement proves separation. Its interval \((0,1)\) lies in \(M\cap N'\), so relative-commutant cyclicity follows independently of completeness. V(b) and GLW now give the strongly additive Möbius completion with
\[
\widehat{\mathcal A}(a,b)=T(a)MT(-a)\cap T(b)M'T(-b).
\]
Isotony and locality imply inner operational generation is contained in it. Equality follows if and only if this separately defined accessible algebra exhausts the completion. This exact criterion must not be counted as a derivation of its own physical premise.

There is an alternative sufficient test. If \(A=\mathcal A_{\rm op}(I)\subset B=\widehat{\mathcal A}(I)\) is invariant under the actual modular group of \((B,\Omega)\), Takesaki's theorem gives an \(\omega\)-preserving expectation \(E:B\to A\). For \(a\in A,b\in B\),
\[
\langle a\Omega,(b-Eb)\Omega\rangle
=\omega(a^*b)-\omega(E(a^*b))=0.
\]
Cyclicity for \(A\) and separation for \(B\) force \(E(b)=b\), hence equality. Independent generator covariance can establish the invariance premise. The argument cannot produce a proper common-cyclic inclusion by exact equilibrium coarse graining. ∎

**V(d), finite and spectator obstructions [D/O].** For finite-dimensional \(N\subset M\), cyclicity of \(\Omega\) for \(N\) and separation for \(M\) give \(\dim N\ge\dim\mathcal H\ge\dim M\), hence equality. In any dimension the preceding expectation argument gives equality under its expectation hypotheses. Exact dilation of a bounded self-adjoint \(P\) gives \(\|P\|=e^{-2\pi t}\|P\|\), hence zero. If a common-standard HSM pair is tensored with the same nontrivial standard factor \(R\), its affine group is \(U(a)\otimes1\), whereas
\[
(\widetilde N'\cap\widetilde M)=(N'\cap M)\otimes1.
\]
Indeed commutation with \(1\otimes R\) first restricts the second factor to its scalar center, and normal slice maps give the first-factor intersection. The vector orbit lies in \(\mathcal H\otimes\mathbb C\eta\), so relative cyclicity fails. Thus proper common-standard HSM is weaker than standard inclusion. ∎

## V. Gauge restriction and charge transport

**V(e), restriction lemma [D].** Let compact \(G\) act continuously, fix \(\Omega\) and preserve standard \(M\). Write \(P_0=\int U(g)\,dg\), \(\mathcal H_0=P_0\mathcal H\), \(E_G(x)=\int U(g)xU(g)^*dg\). Then \(E_G(x)\Omega=P_0x\Omega\) proves density of \(M^G\Omega\) in \(\mathcal H_0\). Restriction \(\pi_0\) is a normal homomorphism, and \(\pi_0(x)=0\) gives \(x\Omega=0\), hence \(x=0\). Gauge unitaries commute with the closed Tomita operator. Averaging a graph-core sequence in \(M\Omega\) shows the fixed graph core is exactly the Tomita core of \(\pi_0(M^G)\). Polar decomposition restricts; the commutant theorem gives
\[
\pi_0(M^G)'=J_0\pi_0(M^G)J_0=\pi_0((M')^G).
\]
For central parity, invariant operators are even, so a parity twist acts trivially on them. This proves twisted-field to ordinary-neutral duality for the full complementary field algebra. It is false as an unqualified equality of commutants on the unreduced charged Hilbert space. ∎

**V(f), neutral generation [D/C].** Under complementary field duality, let \(M_c=F(W_l)\vee F(W_r)\) and \(B_c=F(W_l)^G\vee F(W_r)^G\). Cyclicity of a component makes \(M_c\) cyclic; twisted locality with a cyclic diamond makes it separating. V(e) identifies the two candidate diamond algebras as \(\pi_0(M_c^G)'\) and \(\pi_0(B_c)'\). Since \(\pi_0\) is faithful normal on \(M_c^G\), the bicommutant theorem proves their equality iff \(B_c=M_c^G\).

For compact abelian \(G\), assume an isometry \(V_l,V_r\) of each occurring charge \(\chi\) in the two components. Fourier finite elements are ultraweakly dense; graded locality reorders words into left/right products. Gauge averaging selects opposite-charge products. Such a product factors as
\[
x_\chi y_{\bar\chi}
=(x_\chi V_l^*)(V_lV_r^*)(V_ry_{\bar\chi}).
\]
The outer factors are neutral and local. Therefore one neutral-generated transporter \(V_lV_r^*\) per charge suffices; necessity follows from invariance of that transporter. For split components with nontrivial matching charges, a gauge rotation on the left alone fixes \(B_c\) but changes \(x_\chi y_{\bar\chi}\ne0\), proving strictness. ∎

**V(g), specific conformal mechanism [D using L/C].** For the current net, its test-vector seminorm is proportional to \(\int_0^\infty p|\widehat f(p)|^2dp\). Remove a point with the trace of a radial upper-half-plane cutoff equal to one for \(r\le\epsilon^2\), to \(\log(\epsilon/r)/\log(1/\epsilon)\) for \(\epsilon^2<r<\epsilon\), and to zero thereafter. Its Dirichlet energy is \(\pi/\log(1/\epsilon)\) and its trace \(L^2\) norm is \(O(\epsilon)\). Smooth radial approximants preserve these estimates. Multiplication by fixed smooth \(f\) adds \(O(\epsilon^2)\) gradient energy. The Poisson trace bound implies \(f\chi_\epsilon\to0\) in the one-particle seminorm. Hence \(f(1-\chi_\epsilon)\) splits into test functions on the two remaining components and converges to \(f\); strong Weyl continuity proves strong additivity. Möbius covariance transports the point to conformal infinity.

Import the exact single-complex-fermion/current neutral-vacuum identification and the standard nontrivial type-III local factors of that free conformal net. Faithful restriction from V(e) transfers strong additivity to the uncompressed containing fixed-point algebra. For a nonzero charged partial isometry \(w\), its initial projection \(e=w^*w\) is neutral. Proper infiniteness supplies neutral \(v\) with \(v^*v=1,vv^*=e\); \(wv\) is a charged isometry. Charges \(\pm1\) generate all integers. Opposite-endpoint transporters belong to the neutral complementary circle interval and hence, by strong additivity, to the join of its neutral half-lines. Choosing one flavor/chirality embeds these transporters in the two complementary wedges of WP14's full diagonal-\(U(1)\) free net. V(f) proves ordinary neutral diamond localization for that specific limiting phase. No global neutral-net/current-product identity or massive split conclusion is inferred. ∎

## V. Bounded modular phases and their limits

**V(h) [D].** For positive contractions \(C_n\to C\) strongly with no limiting endpoint atoms, define \(f_s(x)=\exp[-is\log((1-x)/x)]\) on \(0<x<1\). Assign arbitrary approximating endpoint values uniformly bounded for \(n\) and \(|s|\le T\). Pick continuous \(\chi_\delta\) vanishing near the endpoints and equal to one on \([2\delta,1-2\delta]\). The compact family \(\chi_\delta f_s\) in \(C([0,1])\) has a finite uniform net, so continuous functional calculus gives compact-time strong convergence of its values. The remaining vector norm is at most
\[
M_T\|(1-\chi_\delta)(C_n)\xi\|+
\|(1-\chi_\delta)(C)\xi\|.
\]
First take \(n\to\infty\), then \(\delta\to0\). Endpoint-atom absence makes the tails vanish. Arbitrary bounded endpoint values need not be a unitary group; exponential phases do yield strong-resolvent convergence of the assigned logit generators. ∎

**Physical identification [L/D].** For antilinear CAR annihilators and faithful quasifree covariance \(C\), \(k=\log((1-C)/C)\) and \(\sigma_s(c(f))=c(e^{-isk}f)\). On spectral-cutoff analytic generators \(e^kC=1-C\) supplies the KMS relation in the chosen lower-strip convention; Wick extension and modular uniqueness identify the actual flow. In the common doubled Fock representation, the square-root covariance maps converge strongly, and fixed CAR fields converge in norm. Their finite products and bounded-time modular actions therefore converge. Regional implementer convergence further requires actual cyclic-space embeddings and density, as in WP14; it is not a conclusion about finite ambient common cyclicity.

For regular CCR use \(D=N(1+N)^{-1}\), the map \(j_Nf=((1+N)^{1/2}f,\overline{N^{1/2}f})\), and the imported Araki–Woods formula \(W_N(f)\mapsto W_N(D^{is}f)\). Uniformly bounded occupations converging strongly and injective limit suffice by the same cutoff argument and strong Weyl continuity. For unbounded occupations, convergence of both square-root forms on the physical test domain and bounded-time images must be established. Weyl continuity is generally not norm continuity.

**V(i), information that phases do not supply [D/O].** On \(\mathbb C^2\), let \(\Omega=e_1\), \(A_0=\operatorname{span}\{1,X\}\), and \(V_\theta=\operatorname{diag}(1,e^{i\theta})\). Then \(A_\theta=V_\theta A_0V_\theta^*\) remains standard with \(\Delta_\theta=1\), but \(J_\theta=\operatorname{diag}(1,e^{2i\theta})J_0\). Alternating \(\theta=0,\pi/2\) disproves conjugation convergence from phase convergence. For intersection continuity take diagonal \(D\), \(\Omega=(1,1)/\sqrt2\), \(U_\theta=e^{i\theta(X-I)}\). The algebras and conjugations converge as \(\theta\to0\), but \(D\cap U_\theta DU_\theta^*=\mathbb C1\) for sufficiently small nonzero \(\theta\), whereas the limiting intersection is \(D\). ∎

## VI. Metric compatibility and its resource obstruction

**VI(a), invariant length rigidity [D/C].** Assume a genuine calibrated regional atlas has independently produced a finite distance on a modular Euclidean section, invariant under the common physical Euclidean action, inducing its usual topology and equal to its intrinsic length metric. Invariance gives \(d(x,y)=f(|x-y|)\), continuous with \(f(0)=0\), positive away from zero and subadditive. For fixed \(r>0\), write \(r=n_hh+s_h\), \(0\le s_h<h\). Then
\[
f(r)\le n_hf(h)+f(s_h),\qquad
\liminf_{h\downarrow0}f(h)/h\ge f(r)/r.
\]
Taking the supremum over \(r\) yields \(\lim_{h\downarrow0}f(h)/h=c_*=\sup_{r>0}f(r)/r\), possibly infinite. Fine curve partitions give \(L_d\ge c_*L_E\); if \(c_*<\infty\), the global bound \(f(r)\le c_*r\) gives equality. If \(c_*=\infty\), every nonconstant curve has infinite length, contrary to finite length distance. Straight segments then give \(d=c_*d_E\), \(c_*>0\). Regional calibration avoids the separate exact bound \(c_Vp_V(\{i,j\})\le c_V\) of one finite normalized resource system. ∎

**VI(b), product-preserver theorem [D/O].** Let finite \(A,B\), \(\dim A,\dim B\ge2\), and \(H=H^*\). If \(e^{itH}\) sends every product vector to a product vector for every \(t\), differentiation at \(a\otimes b\) gives
\[
[(1-aa^*)\otimes(1-bb^*)]H(a\otimes b)=0.
\]
For orthogonal \(e_i,e_k\) and arbitrary \(b\), the off-diagonal block \(H_{ki}b\) is parallel to \(b\), so \(H_{ki}\) is scalar. Interchanging factors gives the analogous conclusion. Subtract local Hermitian off-diagonal matrices. The remainder is diagonal \(h_{ij}\). Testing the above equation on \((e_i+e_k)\otimes(f_j+f_l)\) against \((e_i-e_k)\otimes(f_j-f_l)\) gives \(h_{ij}-h_{il}-h_{kj}+h_{kl}=0\); hence it is the sum of a row and a column. Thus \(H=H_A\otimes1+1\otimes H_B\). Conversely such a sum exponentiates locally.

Apply this to \(H=\log\rho\) for a faithful normalized density. Exponentiation and trace normalization give \(\rho=\rho_A\otimes\rho_B\). A representative-compatible unital action of the full fixed-party tensor restriction semiring preserves every product preparation because the unit's mutual-restriction class is precisely rank one. Closure under block sums and tensor products is part of that semiring premise; one fixed format alone is not a semiring.

For \(\rho=e^{\beta ZZ}/(4\cosh\beta)\), \(|++\rangle\) is sent, up to phase, to the coefficient matrix \(\frac12\begin{pmatrix}e^{i\beta t}&e^{-i\beta t}\\e^{-i\beta t}&e^{i\beta t}\end{pmatrix}\), of determinant \(\frac i2\sin(2\beta t)\). Flattening rank is a genuine spectral point and jumps for generic \(t\). This is a finite fixed-party obstruction, not a no-go for all moving-region resource structures. ∎

**VI(c), independent directions [D/O/C].** Tensor \(d\ge3\) nontrivial HSM pairs. Each positive generator has spectrum \([0,\infty)\): dilation invariance carries any nonzero spectral value through all positive values, and closedness includes zero. Independent tensor spectral support is the full orthant. The commuting translation positivity cone is therefore \(\mathbb R_+^d\), with noncollinear flat boundary faces, unlike a Lorentz cone. Additional cross-relations are necessary for the proposed relativistic conclusion.

Conversely suppose a separately selected vector translation space has clock \(\tau\), rest vector \(e\), proper closed generating reachability cone \(C\), \(\tau(e)=1\), \(e\in\operatorname{int}C\), \(\tau\in\operatorname{int}C^\vee\), and a genuine measured positive quadratic spatial form \(h\) on \(\ker\tau\). The base \(\{x:e+x\in C\}\) is compact convex with zero in its interior. A common symmetry fixing \(e,\tau\), preserving \(C,h\), and transitive on the \(h\)-sphere makes its radial function constant. Hence \(C=\{te+x:t\ge0,\ h(x,x)\le c^2t^2\}\). These strong premises do not follow from generic spectral compatibility; full implementation of Lorentz transformations is still additional. ∎

## First-law interface

For faithful finite \(\sigma\) and a trace-preserving differentiable path \(\rho_\epsilon=\sigma+\epsilon X+o(\epsilon)\), \(dS=\operatorname{Tr}(-\log\sigma)X\). The resolvent derivative of the logarithm yields the positive Hessian
\[
D(\sigma+\epsilon X\Vert\sigma)
=\frac{\epsilon^2}{2}\int_0^\infty
\operatorname{Tr}X(\sigma+t)^{-1}X(\sigma+t)^{-1}\,dt+o(\epsilon^2).
\]
This is a response identity; it does not say \(dS=0\). On a full fixed-support linear constraint tangent, stationarity is equivalent to the compressed \(K\) lying in the span of the identity and constrained observables. Physical comparison, changing algebra, trace, boundary and central-population terms must be specified separately. In type III use a justified relative/regulated differentiable expression; no intrinsic finite entropy or local density operator is inferred. See [Audit 4](../audits/Audit_4_physical_modular_first_law.md).
