# WP-M2 audit proofs and replacement statements

28 November 2026. These results correct or qualify WP-M without modifying it. They do not claim historical priority. Assumption classes: **Q** general quantum mathematics; **P** independently specified physical input; **D** structure already derived in the stated argument; **G** supplied geometry; **U** unresolved physical hypothesis. An assumption labelled P is supplied independently of the conclusion, not thereby universally true.

## AU1 — finite normalization cannot represent an unbounded metric

**Assumptions:** Q: the actual finite-party tensor restriction semiring on a finite set V, a normalized monotone semiring homomorphism F; P: one finite physical calibration λ>0. No continuum geometry is needed for the inequality.

For a nonempty S⊂V and integer q≥2, the full-party diagonal tensor D_V(q) restricts to D_S(q): at parties outside S apply the functional sending every standard basis vector to 1. Also the unit tensor restricts from D_S(q). Consequently

\[
1\le F(D_S(q))\le F(D_V(q))=q,
\qquad 0\le p_V(S)\le1.
\]

In particular d_V(i,j)=λp_V({i,j})≤λ. It cannot equal κ|x−y|, κ>0, on an unbounded Euclidean section. There is the additional elementary obstruction that a fixed finite party set does not label every point of that section. The argument is not a disproof of Euclidean-invariant length-metric rigidity. It rejects the simultaneous use of a fixed finite normalized resource system, a fixed finite λ, and an unbounded distance. ∎

For regional systems the consistent necessary law is λ_U=λ_V e_{UV}, where e_{UV}=log₂ F_V(D_U(2))>0. Whenever the normalized restriction is actually defined,

\[
F_U(T)=F_V(\iota_{UV}T)^{1/e_{UV}},\quad
λ_U\log_2 F_U(T)=λ_V\log_2 F_V(\iota_{UV}T).
\]

These equations require the real constructors and their restriction theorem. Padding is generally multiplicative but does not preserve the two different full-party coherent direct sums. Thus taking a nontrivial power of a semiring character is not justified by calling padding a semiring homomorphism. WP-M2F supplies the atlas formulation; AU1 alone supplies no extension theorem.

## AU2 — global relay schedules require more than pairwise existence

**Assumptions:** P: typed events with a strict grading and an admissible process/instrument class. Q: ordinary finite classical channels, a subclass of quantum channels.

The transitive closure of grade-increasing links is a partial order, whether or not schedules exist. The following is a counterexample to identifying that closure with implemented communication from pairwise feasibility alone. A fixed classical control s∈{1,2,3} disables exactly one of three successive binary transmission channels. An enabled channel is the identity; a disabled channel replaces its input by 0. The control can be prepared before the protocol but cannot be changed during it. Any chosen pair of channels is jointly enabled by a suitable s. Every individual link and both consecutive two-link relay tests therefore succeed. No preparation of s enables all three; the final output is independent of the initial input in every full three-stage protocol. Mixtures of s do not help, since each branch has already erased the initial bit. All these are finite stochastic channels and hence CP quantum channels on diagonal algebras. ∎

A sufficient replacement for WP-M B.3(R) is **prefix extension**: for each witnessed finite chain, every prefix has a compatible schedule and a retained designated binary carrier, and that schedule can be extended across the next edge while preserving its background, previous controls and a nonzero carrier contrast. Independent fresh preparations, explicit carrier adaptors, and absence of shared capacity conflicts are one way to verify it. The property must include every prefix, not only the two-edge base case.

For a concrete composable sufficient class, each edge is a binary channel whose stochastic matrix has nonzero determinant, with freely available output-to-input relabelling/preparation adaptors and a common independently prepared background. If the difference of the two input distributions is a(1,−1), its output difference is a det(K)(1,−1), up to the chosen bit convention. Along m edges the contrast is multiplied by the product of their nonzero determinants. It is nonzero for every finite m. Prefix extension and preservation of the background make the product a physically admitted schedule. Induction proves end-to-end signalling along every finite chain. This theorem gives no uniform lower contrast for arbitrarily long or scaling chains; that requires a separate quantitative bound. ∎

The phrase “with the same backgrounds” in WP-M B.3 is sufficient only if interpreted globally with this extension property. Its written two-link induction did not establish that interpretation.

## AU3 — a continuum repair of the chiral relay claim

**Assumptions:** G: an already given 1+1 chiral-product net in null coordinates u,v and time t=(u+v)/2; Q: local nonabelian chiral algebras, ordinary locality; P: the declared local operations below and a separating family of admissible background states. This is a comparison theorem, not manifold emergence.

An event window with centre z_j=(u_j,v_j) and radius r_j>0 has algebra
\(A_u((u_j-r_j,u_j+r_j))\bar\otimes A_v((v_j-r_j,v_j+r_j))\).
A direct commutator link with increasing centre time exists only when the two u intervals or the two v intervals overlap. Under nonabelian local algebras, overlap also gives a commutator witness: the intersection contains a nonabelian subalgebra. Thus if the link joins j to j+1 and δ_j=r_j+r_{j+1}, either |Δu_j|<δ_j or |Δv_j|<δ_j. Since Δu_j+Δv_j>0, in either case

\[
Δu_j\ge-δ_j,\qquad Δv_j\ge-δ_j.
\]

Define *vanishing-budget reachability* p≼₀q as follows: there is a sequence of physically implementable finite relay schedules with first/last centres tending to p,q, strictly increasing centre times, and

\[
E_k:=\sum_{j=0}^{m_k-1}(r_{k,j}+r_{k,j+1})\longrightarrow0.
\]

Include p=q by the empty schedule. Summing the displayed inequalities gives u(q)−u(p)≥−lim E_k=0 and v(q)−v(p)≥0. Therefore **no spacelike limit pair is admitted**. This proof allows m_k→∞; requiring only max_j r_{k,j}→0 is insufficient. For example, r_{k,j}=1/k, with k links Δu=−1/k, Δv=6/k, gives increasing times, overlapping u bands and the spacelike endpoint displacement (−1,6). E_k=2 does not vanish. The endpoint time supports can even be separated. The artificial drift comes from charging each finite laboratory's extent as zero at each relay.

For the converse add the following explicit control assumptions: each open chiral interval contains a unital M₂ carrier factor; all carrier unitary operations and their tensor-product swaps are admissible at the appropriate product laboratory; carrier preparation/readout and product backgrounds are admitted; the resulting finite schedule is a valid process composition. Properly infinite local factors admit the required M₂ factors, but mathematical containment does not establish physical admissibility or bounded energy.

For p≺q with both null differences positive, put r=(u_p,v_q). Choose arbitrarily small radii such that p,r,q have strictly ordered nonoverlapping time supports. A fixed M₂ factor in a small u interval around u_p is accessible at p and r. A second M₂ factor in a small v interval around v_q is accessible at r and q. These factors lie in distinct chiral tensor factors and commute. Prepare a bit in the first, swap the two carrier factors at r, and read it in the second at q. The swap is an element of their M₂⊗M₂ algebra in the relay window. The induced carrier channel is exactly the identity, on a single common background. There are two links and three windows, so E_k→0 with the radii. If one null difference vanishes, the same shared chiral carrier gives a one-link protocol. Hence

\[
p\preceq_0q\quad\Longleftrightarrow\quad
u_p\le u_q,\ v_p\le v_q.
\]

Finite concatenations are compatible in the declared full-control class by choosing the complete carrier protocol first (or using independent fresh carrier registers with finite capacity accounted for); one does not concatenate independently optimized incompatible witnesses. The proof of soundness applies to every admitted schedule, so alternative allowed relay choices cannot create spacelike limit paths. This is a continuum proof with explicit implementability hypotheses. It neither infers them from a bare algebra net nor claims a uniform energy bound for the shrinking controls. ∎

## AU4 — what chiral modular reconstruction adds to completeness

**Assumptions:** Q: a common Hilbert representation and vector Ω; G: a local isotone net on a supplied real line with intervals and half-lines; P: a strongly continuous unitary representation T of (R,+), T(a)Ω=Ω, positive generator, covariant action on the operational net, and Ω cyclic for every bounded interval. These are WP-M E1–E4 with continuity, group law and reference invariance made explicit.

The half-line algebras M=A_op(0,∞), N=A_op(1,∞) are standard: cyclicity follows from any bounded interval they contain; separation follows from cyclicity of a bounded interval in their commuting complement. Isotony gives T(a)MT(−a)⊂M for a≥0. Borchers then yields half-sided modularity of N⊂M. The bounded interval algebra A_op(0,1) lies in M∩N′ and has cyclic Ω, so that relative commutant is cyclic. **None of these steps needs E5.** The standard inclusion theorem constructs a strongly additive Möbius net with

\[
\widehat A(a,b)=T(a)MT(-a)\cap T(b)M'T(-b).
\]

The modular translation is T: covariance gives Δ_N^{it}=T(1)Δ_M^{it}T(−1), while the Borchers relation gives Δ_M^{-it}Δ_N^{it}=T(e^{2πt}−1). Comparison with the canonical inclusion translation proves equality on (−1,∞) and hence everywhere by the group law.

Isotony/locality give A_op(a,b)⊂widehat A(a,b). WP-M E5 is exactly equality with this now identified right-hand side. It supplies the substantive *accessibility exhaustion* step; modular theory supplies the affine/Möbius representation, positivity, canonical implementers and geometric modular flow of widehat A. This preserves the theorem while avoiding a claim that modular theory independently proves operational completeness. Imported GLW uniqueness applies in its precise standard-inclusion/net category; factoriality or irreducibility must not be inferred when there are direct-integral components.

An alternative sufficient test for equality is useful. Assume for each I that the independently generated A_op(I) is invariant under the **reconstructed** interval modular group of widehat A(I). The latter's faithful vacuum state then has a preserving conditional expectation E:widehat A(I)→A_op(I), by Takesaki's theorem. Since Ω is cyclic for A_op(I) and separating for widehat A(I), for n∈A_op(I), x∈widehat A(I),

\[
\langle nΩ,(x-E(x))Ω\rangle
=ω(n^*x)-ω(E(n^*x))=0.
\]

Cyclicity and separation force E(x)=x. Hence equality. This replaces a direct intersection equality by an invariance test on independently accessible generators; it is constructive only if physical covariance of those generators is independently proved. It is not established here for arbitrary substrates. The use of Takesaki is an imported structural theorem, not a purported proof that free operational recovery selects the desired inclusion. ∎

## AU5 — the smooth-extension qualification for section metrics

**Assumptions:** G: a smooth conformal Lorentzian manifold (X,[g₀]) and spacelike embedded sections Σ_α; P: assigned smooth positive section factors f_α, h_α=f_α g₀|Σ_α.

The exact criterion for a smooth representative g=f g₀ is that the f_α are restrictions of **one smooth positive function f on X**. Agreement on intersections is necessary but not sufficient. For the full foliation Σ_t={t}×Rⁿ in flat spacetime, assign f_t=1 for t≤0 and f_t=2 for t>0. Every section metric is smooth; distinct sections have empty intersection; all overlap conditions hold. A continuous ambient f cannot have these restrictions. Even continuity would not imply differentiability.

Sufficient checkable replacements include: a smooth foliation with factors jointly smooth in (t,x), compatible under smooth coordinate changes; or factors already supplied on an open cover, smooth and equal on overlaps. For general closed unions one needs compatible extension jets and an appropriate extension theorem, not only scalar values. Any extension is unique on the union, and by continuity on its closure; freedom elsewhere must preserve smooth positive extension. A single spacelike section does not fix normal derivatives, lapse/shift conventions or extrinsic curvature. ∎

## AU6 — invariant length rigidity survives independently

**Assumptions:** G: Rⁿ with its usual topology and Euclidean action; Q: a finite metric d inducing that topology, invariant under translations and rotations/reflection, and equal to its intrinsic path metric.

Invariance gives d(x,y)=f(|x−y|), with f continuous, f(0)=0, f(r)>0 for r>0, and subadditive. Put κ=sup_{r>0} f(r)/r. Fix r>0 and write r=n_h h+s_h, 0≤s_h<h. Subadditivity yields f(r)≤n_h f(h)+f(s_h). Since f(s_h)→0 and n_hh→r, liminf_{h↓0} f(h)/h≥f(r)/r. Taking the supremum over r, and using f(h)/h≤κ, proves lim_{h↓0}f(h)/h=κ, allowing κ=∞.

For every continuous curve, fine partitions therefore give L_d(γ)≥κ L_Eucl(γ); if κ=∞ every nonconstant curve has infinite d-length. For κ<∞, f(r)≤κr gives the reverse inequality for curve lengths, so L_d(γ)=κ L_Eucl(γ). The straight segment realizes κ|x−y|. Since d is a finite length metric, κ is finite, strictly positive, and d(x,y)=κ|x−y|. ∎

The snowflake d(x,y)=|x−y|^{1/2} has κ=∞ and is not a length metric. This proof uses no spectral normalization. It applies to a compatible atlas only after that atlas has produced an unbounded length metric and a common physical Euclidean action; it cannot create either antecedent.

## AU7 — gauge reduction and the conformal transporter mechanism

**Assumptions:** Q: compact G acting continuously by unitaries fixing Ω; G-invariant von Neumann algebras in a common representation; local standardness; central parity element γ∈G when grading is present. G: the wedge/diamond arrangement only in the applications. P: the physical neutral access convention. No arbitrary fixed-point/localization interchange is assumed.

Let H₀=H^G, P₀=∫U(g)dg and E_G(x)=∫U(g)xU(g)*dg. For any standard M, E_G(x)Ω=P₀xΩ, so M^GΩ is dense in H₀. Restriction π₀:M^G→B(H₀) is normal and injective: π₀(x)=0 implies xΩ=0 and hence x=0. Gauge unitaries commute with the Tomita operator on MΩ. Averaging its graph core proves that the restricted Tomita operator is the Tomita operator of π₀(M^G). Its polar factors restrict, yielding

\[
\pi_0(M^G)'=\pi_0((M')^G).
\]

For a graded net let Z be the parity twist. If F(R)'=Z F(R′)Z*, fixed-point elements are even and twisting fixes them. Thus A(R)'=F(R′)^G|H₀. The complement on the right is the **neutral part of the full complementary field algebra**, not automatically the join of neutral component algebras.

For D′=W_l∪W_r put M=F(W_l)∨F(W_r) and B=F(W_l)^G∨F(W_r)^G. Twisted locality and cyclicity for F(D) make Ω separating for M; cyclicity for a wedge makes it cyclic for M. Twisted duality gives

\[
A_{op}(D)=\pi_0(M^G)',\qquad A^{ord}_{mod}(D)=\pi_0(B)'.
\]

Since π₀ is a faithful normal isomorphism on M^G, equality of these commutants is equivalent to B=M^G. This proves exactly WP-M D.11, including its necessity, without an interchange assumption.

For compact abelian G, assume each occurring charge χ has isometries V_l,V_r in the two local χ spectral subspaces. Finite Fourier sums are ultraweakly dense, and graded locality reorders words to products x_l y_r. Gauge averaging retains only opposite charges. For homogeneous x_l of charge χ and y_r of charge χ^{-1},

\[
x_l y_r=(x_lV_l^*)(V_lV_r^*)(V_ry_r).
\]

The outer terms are neutral. Thus B=M^G iff one transporter V_lV_r* per charge belongs to B. This verifies D.11′. In a graded split tensor product, the independent gauge action on the left fixes B but moves a nonzero opposite-charge product. Consequently B⊊M^G whenever a nontrivial charge occurs on both sides. This verifies D.12; a split inclusion by itself does not ensure any nontrivial charge.

**Strong additivity of the current net, filling WP-M D.13a's cutoff step.** Work first in a real-line chart and let W(f) be its Weyl generators with one-particle seminorm c∫₀∞p|f̂(p)|²dp. At the removed point 0 use the trace χ_ε of a radial function on the upper half-plane: it equals 1 for r≤ε², log(ε/r)/log(1/ε) for ε²<r<ε, and 0 for r≥ε. Its Dirichlet energy is π/log(1/ε), and its trace L² norm is at most 2ε. Smooth radial approximants preserve the same limiting bounds and the constant inner disk.

For f∈C_c^∞(I,R), extend f as f(x) on the small half-disk. The energy of f(x)χ_ε(x,y) is bounded by twice ||f||∞² times the cutoff energy plus O(ε²)||f′||∞². The Fourier/Poisson trace identity bounds the homogeneous H^{1/2} seminorm of fχ_ε by that energy. It tends to zero. Hence f_ε=f(1−χ_ε)→f in the current one-particle norm. The f_ε are smooth, vanish near 0, and split into smooth compactly supported functions on the two components of I\{0}. The Weyl relations put W(f_ε) in the join of the two component algebras, and strong continuity of Weyl operators gives W(f_ε)→W(f). The reverse inclusion is isotony. This proves strong additivity, and Möbius covariance moves the argument to the point at infinity. No claim that a sharp step-function cutoff has small H^{1/2} norm is used. ∎

**Charged isometries and lifting from the neutral sector.** For the complex free fermion net, the U(1)-fixed subnet in its own neutral vacuum space is the U(1)-current net (Bischoff–Tanimoto, Proposition 3.8, with §§2.2, 3.2–3.3). Its proper-interval algebras are type III₁ factors. Here is the dependency explicitly: the irreducible vacuum Weyl representation gives an irreducible nontrivial current net; its vacuum standardness and Möbius covariance, together with the strong additivity just proved, give a standard half-sided inclusion. GLW Corollaries 1.7–1.8 identify irreducibility with factoriality and classify its nontrivial factors as type III₁. This uses the imported GLW classification, not a fresh proof of the classification of factors. Möbius covariance transfers the half-line result to every proper circle interval. The property transfers to the uncompressed fixed-point interval algebra by the faithful restriction just proved. For any nonzero charged partial isometry w, e=w*w is a nonzero neutral projection. Type III factoriality gives a neutral v with v*v=1, vv*=e; then wv is a charged isometry. A normalized CAR field and its adjoint supply nonzero charge ±1 partial isometries. Powers of the resulting isometries supply all integer charges.

Take two half-lines J_>,J_< adjacent at infinity inside the proper complementary circle interval J′. Strong additivity of the neutral vacuum current net lifts to the full single-flavor fixed-point algebra **inside F(J′)^G**, because restriction is a faithful normal isomorphism on that containing algebra. Therefore each V_>V_<* belongs to F(J_>)^G∨F(J_<)^G. In WP14's two-chirality, two-flavor net, choose these fields in one flavor of one chirality. Their integer charge is also the diagonal global charge, and their neutral algebras embed in the corresponding complementary wedge neutral algebras. The transporter criterion gives ordinary neutral diamond localization on the global H₀. Wedge duality follows directly from the restricted Tomita argument.

This establishes the D.14 mechanism conditional on the **specific free chiral vacuum limit and its established standard-net properties**. It does not replace the whole globally neutral net by one current net. The single-flavor subnet supplies transporters; the full neutral diamond algebra still contains cross-flavor and cross-chirality observables. It does not imply the massive split result, where the complement does not connect through conformal infinity.

## AU8 — action, lifting and the corrected status of WP-M E.4

Q: standard wedge pairs on a separable Hilbert space; G: a supplied Minkowski double-cone index set, its wedge incidence and boost actions; P/U: local isotone operational net, cyclic Ω for every bounded local algebra, wedge algebras generated by their bounded local algebras, and geometric wedge modular covariance. These are geometric and physical hypotheses, not derived from algebra-first data.

The missing group-theoretic step has an established solution: Brunetti–Guido–Longo, *Group Cohomology, Modular Theory and Space-time Symmetries*, Theorem 2.3. Under the above local-precosheaf assumptions in spacetime dimension >2, the theorem supplies a canonical strongly continuous vacuum-preserving positive-energy unitary representation of the universal covering Poincaré group whose wedge boosts equal the modular groups. Its proof proceeds through a central weak Lie extension (Lemma 2.6), the weak Lie lifting theorem (Theorem 1.7/Corollary 1.8), and essential duality, which eliminates a remaining central boost factor. This is an imported theorem, not a new elementary proof by formal commutators.

For comparison the elementary ambiguity is explicit. If implementers W_g fix Ω and only satisfy net covariance, then W_gW_hW_{gh}^{−1} fixes each local algebra, but need not be a scalar or the identity. A unitary fixing Ω and normalizing each standard wedge algebra commutes with each wedge modular group by Tomita uniqueness. Thus inside the modularly generated unitary group the kernel is central once a genuine action homomorphism has been established. Strong continuity of the individual boost one-parameter groups alone is not a proof of all Poincaré relations; the cited extension theorem supplies that step.

Consequently WP-M E.4's one-paragraph proof is incomplete, but its representation conclusion has a correct conditional replacement when the full precosheaf hypotheses are stated. The guaranteed group is the universal cover. Descent to the ordinary group requires the covering kernel to act trivially. Uniqueness of this canonical modular representation is distinct from uniqueness among **all** covariant positive-energy representations; the latter needs additional conditions, such as the distal split hypothesis in BGL's Corollary 2.8. Identifying a previously supplied positive translation representation with the canonical translations is checked along the one-sided light-ray compressions using AU4's uniqueness argument.

The BGL93 projection construction and Morinelli's examples do **not** prove failure of geometric modular covariance. Morinelli explicitly has two covariant representations, with the modular one satisfying BW and a Lorentz-twisted one failing that identification. BGL93's added hidden-direction translations are internal symmetries of the projected net; the original modular boost action remains. A modification of one boost subgroup is also not by itself a construction of a full higher-dimensional Lorentz representation. The inspected BGL93 preprint's final paragraph does not demonstrate that extension; the full-group example used here is Morinelli's explicit Lorentz-representation construction. Therefore the claimed WP-M implication counterexample to O4-4 is withdrawn; the physical derivation of O4-4 remains unestablished by this package.

## AU9 — qualifications for algebraic examples and intersections

The finite common-standard no-go, expectation obstruction and bounded-dilation obstruction of WP-M D.4–D.6 are valid as proved. A faithful finite density matrix gives a standard pair in its GNS/Hilbert–Schmidt representation, not a common standard vector for arbitrary subalgebras in their original physical representation. In particular the illustrative vector-state inclusion M₂⊗1⊂M₂⊗M₂=B(C⁴) in WP-M A.2 cannot be common standard: B(C⁴) has no separating vector there. The intended example of different modular data can instead use a single bipartite factor with different faithful Schmidt spectra, or faithful states in a fixed standard form.

The tensor spectator example D.7 is valid: for factors R, (N₀⊗R)′∩(M₀⊗R)=(N₀′∩M₀)⊗1, and Ω₀⊗ξ is not cyclic for it when dim K>1. Separate standardness therefore does not imply standard intersections. A common separating vector stays separating for a subalgebra, but cyclicity is lost by intersections. No nontriviality or standardness is inferred from a formal meet.

The D.3 conjugation action preserves intersections, joins and commutants. The algebra lattice with commutant is not generally an ortholattice: M∩M′=Z(M) need not be C1. Use “lattice with order-reversing involution” unless all orthocomplement axioms are separately checked. Normality of the stabilizer kernel is asserted only when the physically selected family is invariant and hence an actual action exists. The infinite-product example is meaningful as the incomplete tensor product relative to the specified product vector, with local modular factors fixing that vector; it supplies no physical spacetime interpretation.

The assertion that every point intersection is C1 also needs a local-definiteness/regularity hypothesis on an already localized continuum net. It is not a theorem about arbitrary abstract algebra families; a common spectator algebra can survive every such intersection. Neither a trivial nor a nontrivial point intersection by itself supplies a physical point topology.

## AU10 — sign convention and two-dimensional order regularity

With σ_t=Ad Δ^{it} and K=−log Δ, σ_t=Ad e^{−itK}. For an interval (a,b), if y=(x−a)/(b−x), the point action satisfies y↦e^{−2πt}y. Differentiating gives

\[
\left.\frac{dx(t)}{dt}\right|_0
=-2\pi\frac{(x-a)(b-x)}{b-a}.
\]

The positive displayed field in WP-M E.2 is the future-oriented K/2π generator, not the σ_t point velocity. The diamond field ζ_D is similarly future-oriented; the modular point velocity is −2πζ_D. WP14E makes this distinction correctly. The Araki–Zsidó logarithm difference and negative half-sided convention remain consistent with it.

In 1+1 dimensions the causal order alone does not force a smooth conformal identification. On R² in null coordinates take f(u)=u for u≤0 and f(u)=2u for u≥0. Then (u,v)↦(f(u),v) is a causal-order homeomorphism, preserving both null-coordinate inequalities and chronological inequalities, but is not differentiable along u=0. Thus WP-M B.7/G.1 must either use the appropriate higher-dimensional causal-uniqueness theorem with its regularity hypotheses or assume sufficient regularity for a 1+1 comparison. Neither route proves manifold existence. ∎

## AU11 — the coarse-graining hypothesis needs entry-to-exit lifting

P: four graded events p,x_e,x_l,q at grades 0,1,2,3. Admit links p→x_l, x_e→x_l and x_e→q only. Put x_e,x_l in one coarse cell X and leave p,q singleton cells. X satisfies WP-M B.5's “internally relayed whenever grades increase” condition, and the links p→X and X→q are grade-separated. Yet p cannot reach q: it enters X at the late event and the only exit to q leaves the early event. The coarse path is spurious.

The sufficient replacement is a **compatible entry-to-exit path-lifting condition** for each coarse route: choose actual endpoints of its inter-cell edges so that every incoming representative can be connected, with the declared schedules, to the chosen outgoing representative in the same cell. Globally extendable schedules from AU2 must still be checked. Concatenating those fine paths proves the lifted reachability; strict coarse acyclicity follows from a separate grade ordering of the cells. This repairs B.5 without assuming that chronological ordering within a cell automatically aligns the incoming and outgoing ports. ∎
