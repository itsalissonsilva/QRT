# WP-M2 modular and algebra-first proofs

28 November 2026. These are self-contained proofs or explicitly marked applications of imported theorems. No historical priority is claimed. Assumption classes are **Q** general quantum mathematics, **P** independently specified physical input, **D** structure derived at an earlier step, **G** geometric input, and **U** unresolved physical selection hypothesis. A theorem's mathematical hypotheses being precise does not establish that a selected physical system satisfies them.

## M2A.1 — Finite control factors (inherited result re-proved)

**Assumptions.** Q: finite-dimensional complex Hilbert space H; unital full matrix factors B_i⊂B(H), finitely many, pairwise commuting and jointly generating B(H). P: these factors are the experimentally declared control algebras if a physical interpretation is intended. G: none. U: their selection from less detailed microscopic data is not asserted.

**Statement.** There is a unitary H≅⊗_i C^{d_i} carrying B_i to the corresponding full tensor factor, where B_i≅M_{d_i}. The freedom is local unitary frames and permutations of indistinguishable factors.

**Proof.** Multiplication defines a unital *-homomorphism Φ:⊗_i M_{d_i}→B(H). Commutation ensures multiplicativity and preservation of the adjoint. The domain is a simple full matrix algebra, so its kernel is zero. The image is a finite-dimensional algebra containing every B_i, hence equals their joint generated algebra B(H). A *-isomorphism of full matrix algebras is spatial: choose matrix units and transport a minimal-projection orthonormal frame. This gives the unitary and dim H=∏d_i. An automorphism fixing the named tensor factors restricts to an inner automorphism on each; removing their product leaves an operator commuting with B(H), hence a scalar. ∎

**Control excluded.** Bare global state/dynamics ambiguity is excluded by the additional control data, not disproved. Commuting factors that do not jointly generate B(H), or algebras with a common centre, do not satisfy the theorem.

## M2A.2 — Finite families of infinite type-I control factors

**Assumptions.** Q: H is a Hilbert space, B_1,…,B_k⊂B(H) are nondegenerate unital type-I factors, commute pairwise, and have join B(H). P: declared independent control algebras. G: none. U: physical accessibility does not follow from the algebraic hypotheses.

**Statement.** There are Hilbert spaces K_i and a unitary H≅⊗_{i=1}^k K_i with B_i=B(K_i)⊗1 in that representation.

**Proof.** The spatial representation theorem for a type-I factor gives H≅K_1⊗L and B_1=B(K_1)⊗1. One elementary construction chooses matrix units e_ab in B_1, puts L=e_aa H, and sends e_baξ to e_b⊗ξ; nondegeneracy makes the resulting isometry onto. Each B_j, j>1, lies in B_1'=1⊗B(L). Write it 1⊗C_j. The C_j are commuting type-I factors, and their join is B(L), since otherwise B_1∨⋁_{j>1}B_j could not equal B(H) (equivalently apply normal slice maps). Induct on k. No infinite tensor product or choice of reference tensor product is involved. ∎

For non-type-I factors the same proof fails at its first step. A split inclusion can supply a type-I interpolating factor, but does not select it uniquely. Gauge-invariant algebras may decompose over central sectors; an algebraic direct integral is not unrestricted independent preparation across those sectors.

## M2A.3 — Finite common-standard proper inclusions are impossible

**Assumptions.** Q: finite-dimensional unital algebras N⊂M on the same H, Ω cyclic for N and separating for M. P/G/U: none for the mathematical result.

**Statement.** N=M. In particular, separate faithful states or unrelated GNS spaces cannot produce a proper inclusion to which the common-vector half-sided theorem applies.

**Proof.** The map M→H, x↦xΩ, is injective by separation, hence dim M≤dim H. Cyclicity for finite-dimensional N says NΩ=H, hence dim H≤dim N. Since N⊂M, all three dimensions coincide and N=M. This proof also shows H is finite-dimensional if the algebra M is finite-dimensional and Ω is cyclic for it. ∎

## M2A.4 — Reference-preserving expectations obstruct common cyclicity

**Assumptions.** Q: N⊂M are von Neumann algebras on H; Ω is separating for M; E:M→N is a conditional expectation (unital positive N-bimodule projection); ω(x)=⟨Ω,xΩ⟩ satisfies ωE=ω. P: E represents the proposed selection operation if used physically. G: none.

**Statement.** If Ω is cyclic for N, then N=M. Normality of E is not needed for this direct implication.

**Proof.** For x∈M and y∈N,
⟨yΩ,(x−E(x))Ω⟩=ω(y*x)−ω(y*E(x))=ω(E(y*x))−ω(y*E(x))=0.
Density of NΩ gives (x−E(x))Ω=0; separation gives x=E(x). Therefore every x lies in N. ∎

This preserves WP5C and WP6's stronger quantitative qualifications. A Petz recovery map need not be a bimodule projection, so its state-preserving property alone is outside these hypotheses.

## M2B.2 — Covariance of modular objects and its limited physical meaning

**Assumptions.** Q: standard pairs (M_i,Ω), a unitary or antiunitary V with VΩ=Ω and VM_iV^{-1}=M_j. D: the selected algebra family is invariant under V if this is to define a permutation. P: preservation of instruments, costs and resources is a separate assumption. G: none.

**Statement.** J_j=VJ_iV^{-1}, Δ_j=VΔ_iV^{-1}, and
VΔ_i^{it}V^{-1}=Δ_j^{ε(V)it}, where ε(V)=+1 for unitary V and −1 for antiunitary V. Inclusion is preserved under conjugation. None of these facts ensures that V preserves the chosen physical family or its operations.

**Proof.** On the dense Tomita core M_jΩ, write y=VxV^{-1}. Then VS_iV^{-1}(yΩ)=V(x*Ω)=y*Ω=S_j(yΩ). Closure and the inverse equality identify the closed Tomita operators. Uniqueness of polar decomposition gives the assertions about J and Δ. Real spectral calculus commutes with unitary or antiunitary conjugation; complex spectral calculus is conjugated in the antiunitary case, yielding the sign on it. Set inclusion is preserved by any bijective conjugation. The last claim follows because the mathematical set of all von Neumann algebras contains many algebras outside any chosen control family; a counterexample is an entangling unitary acting on two fixed-party control factors. ∎

Thus the physically relevant modular subgroup is the preimage of automorphisms of the entire operational/resource diagram, not every operator in the raw generated group.

## M2B.3 — Common standardness does not force a Lie modular group

**Assumptions.** Q: countable family allowed; strong-operator closure is the topology used. P/G: none. This is a negative control, not a proposed physical phase.

**Statement.** A countable family of von Neumann algebras with a common cyclic separating vector can have a modularly generated strong closure containing the compact group T^N. That closure is not a finite-dimensional Lie group with its inherited topology.

**Proof.** Let h=HS(C²), ρ=diag(2/3,1/3), ξ=ρ^{1/2}, and L=M_2 acting by left multiplication. Then ξ is cyclic separating and Δ_L(x)=ρxρ^{-1}; Δ_L^{it} has eigenvalues 1,1,e^{it log2},e^{-it log2}. Its group is a faithfully represented circle.

Choose an orthonormal basis of h in which ξ has four strictly positive real coordinates and let D be the algebra diagonal in this basis. Such a basis exists by unitary transitivity on unit vectors (map ξ to (1,1,1,1)/2). Then ξ is cyclic separating for D and Δ_D=1.

Set H=⊕_{n≥1}h and Ω=⊕_{n≥1}c_nξ for positive c_n with Σc_n²=1. For each j define M_j as the bounded direct product of L in summand j and D in every other summand, acting diagonally on H. Separation holds blockwise. To prove cyclicity, approximate any vector by a finite-support vector, realize each of its finitely many components by a block-algebra operator on c_nξ, and set the other operator blocks to zero. The finitely many operator norms have a finite maximum, so this is an element of M_j.

Tomita theory decomposes blockwise; positive scalar c_n cancels from each modular operator. Therefore Δ_j^{it} is the identity off block j and Δ_L^{it} on block j. The unitary group they generate consists of independent finite-support circle rotations. Its strong closure is exactly the block-diagonal product T^N: truncating the rotations gives strong convergence because vector tails have square-summable norms; conversely blockwise convergence fixes each limit in its closed circle. This subgroup is compact in the strong topology, since its product parameterization is continuous and injective from compact T^N into a Hausdorff space. Hence it is closed also in the larger modular closure containing conjugations.

A finite-dimensional Lie group has no small subgroups. T^N does: every basic neighborhood of its identity constrains finitely many coordinates and contains the nontrivial circle in any other coordinate. By the closed-subgroup theorem, a closed subgroup of a finite-dimensional Lie group is itself a finite-dimensional Lie group, contradicting this fact. ∎

This example has centres. It refutes inference from common standardness alone; it does not refute a theorem with additional factoriality, irreducibility and physically selected finite modular relations. Those stronger hypotheses still require proof in the candidate system.

**Orbit-family refinement.** If bare family invariance is also demanded, replace the family by all gM_jg^{-1}, where g runs through its algebraically generated modular group. Every g fixes Ω, so every new pair is standard. M2B.2 puts each new modular unitary and conjugation back in the original generated group (with time reversal for antiunitaries). Thus this enlargement changes neither the generated group nor its strong closure, and makes the algebra family invariant under it. This is a mathematical closure construction, not an independently justified physical selection of access. Even that weak algebra-family invariance cannot force Lie closure. ∎

## M2B.4 — Spectators preserve half-sided flow while spoiling standard localization

**Assumptions.** Q: a common-standard half-sided inclusion N⊂M on H with Ω; a nontrivial factor R in standard form on K with standard vector η. P: adjoining an inaccessible spectator is allowed by the weak proposed axioms. G: none.

**Statement.** Ñ=N⊗̄R⊂M̃=M⊗̄R is common-standard and has the same half-sided sign; its reconstructed translation is U(a)⊗1. Its relative commutant is (N'∩M)⊗1, and Ω⊗η is not cyclic for it when dim K>1. If η is tracial, the modular unitary flows are Δ_N^{it}⊗1 and Δ_M^{it}⊗1, even though bounded localization has lost common cyclicity.

**Proof.** Tensor products of cyclic separating vectors are cyclic separating (use dense algebraic tensor products for cyclicity and the commutant for separation). Their modular flows are tensor products, proving half-sidedness. The positive semigroup U(a)⊗1 implements the inclusion and obeys the canonical modular identities; uniqueness in the half-sided theorem identifies it as the reconstructed translation. Equivalently the common logΔ_R summand cancels on tensor cores, with closure justified by that theorem.

For X∈M⊗̄R commuting with N⊗̄R, first commutation with 1⊗R implies X∈M⊗̄Z(R)=M⊗1; this follows from normal slice maps and factoriality. Commutation with N⊗1 then gives X∈(N'∩M)⊗1. The reverse inclusion is immediate. Its vacuum orbit is contained in H⊗Cη, a proper closed subspace. Tracial Δ_R=1 gives the last statement. ∎

The spectator need not make the relative commutant zero; it makes it incomplete on the full physical Hilbert space. Singular inclusions with scalar relative commutants are a separate, stronger literature control.

## M2B.5 — Bounded generators and pure modular-flow convergence

**Assumptions.** Q only.

**(a) Statement and proof.** If bounded self-adjoint P obeys V(t)PV(t)*=e^{-ct}P for c≠0 and some t≠0, norm invariance implies ||P||=e^{-ct}||P||, so P=0. A finite cutoff may approximate the group relation on selected vectors but cannot realize exact nontrivial dilation in operator norm. ∎

**(b) Statement.** Convergence of every modular unitary flow need not imply convergence of conjugations or standardness of intersections.

**Proof.** On H=C² let Ω=e_1 and let A_0 be the algebra diagonal in basis (e_1+e_2)/√2,(e_1−e_2)/√2. It is cyclic separating on Ω with Δ_0=1 and J_0 the usual complex conjugation. Let V_θ=diag(1,e^{iθ}), A_θ=V_θA_0V_θ*. Then Ω stays fixed and standard, Δ_θ=1, whereas J_θ=diag(1,e^{2iθ})J_0. Alternating θ=0 and π/2 gives constant modular flows but nonconvergent J. Also A_0=span{1,X} and A_{π/2}=span{1,Y}, so their intersection is C1, whose Ω-orbit has dimension one. ∎

## M2B.6 — The modular-intersection commutation step

**Assumptions.** Q: N,M and R=N∩M share a cyclic separating Ω; R⊂N and R⊂M satisfy the negative-time half-sided condition stated in B2. Let their positive translations be U_1,U_2, with R=U_1(1)NU_1(−1)=U_2(1)MU_2(−1). P/U: the physical system would have to select this configuration and the further identity J_NSJ_N=S*, where S=s-lim_{t→+∞}Δ_N^{it}Δ_M^{−it}. G: that identity is a substantial cross-relation, although no coordinate space is assumed.

**Statement.** U_1(a) and U_2(b) commute for all real a,b. Consequently V(a)=U_1(−a)U_2(a) is a strongly continuous unitary group, V(1)MV(−1)=N, and both Δ_N^{it} and Δ_M^{it} scale V(a) to V(e^{−2πt}a). The generator of V need not be positive. This is the commutation argument of Wiesbrock, *Symmetries and modular intersections*, Theorem 2, reproduced explicitly; it is not a new theorem.

**Proof.** The imported HSM theorem supplies the common scaling law Δ_R^{it}U_j(a)Δ_R^{−it}=U_j(e^{−2πt}a). Put q=e^{−2πt}. Conjugation of modular objects gives

Δ_N^{it}=U_1(q−1)Δ_R^{it},  Δ_M^{it}=U_2(q−1)Δ_R^{it}.

Thus Δ_N^{it}Δ_M^{−it}=U_1(q−1)U_2(1−q) and its strong limit is S=U_1(−1)U_2(1). This product maps M onto N and fixes Ω, so J_NS=SJ_M by modular covariance. Combined with J_NSJ_N=S*, this implies J_NJ_M=S². On the other hand, the two HSM conjugation identities give

J_NJ_M=(J_NJ_R)(J_RJ_M)=U_1(−2)U_2(2).

Writing A=U_1(−1), B=U_2(1), we obtain ABAB=A²B²; multiplying on the left by A^{-1} and right by B^{-1} gives BA=AB. Common modular dilation now proves that U_1(−q) commutes with U_2(q) for every q>0. Taking adjoints and integer powers gives commutation of U_1(nq) with U_2(mq), for all integers n,m and every real q. For fixed b≠0, set q=b/m: U_1(rb) commutes with U_2(b) for every rational r. Strong continuity and density of the rationals give the assertion for arbitrary a,b; b=0 is trivial.

The product V is therefore a strongly continuous group and V(1)=S. Common Δ_R scaling applies to V. The displayed modular formulas differ from Δ_R only by U_j factors that commute with V, so the same scaling holds for Δ_N and Δ_M. The generator of V is the joint-spectral difference P_2−P_1 of the strongly commuting positive HSM generators. A difference of positive operators has no fixed sign; positivity is not part of this conclusion. ∎

The proof isolates exactly where the modular-intersection cross-relation is used. Two HSM positions sharing an anchor do not supply that identity merely by existing. In the reverse, opposite-time convention all parameters and modular-limit directions must be changed consistently.

## M2G.1 — Independently specified positive compression implies half-sidedness

**Assumptions.** Q: (M,Ω) standard; U(a)=exp(iaP) strongly continuous on the same H. P: U is a separately defined reversible physical transformation, Ω is its invariant ground reference, P≥0, and α_a(M)⊂M for a≥0 is independently established accessibility loss. Require α_{a_0}(M)⊊M for some a_0>0. G: none, in particular no light ray. U: a microscopic selection mechanism delivering all these properties remains open.

**Statement.** N=U(a_0)MU(−a_0) is a proper common-standard negative-time half-sided inclusion. Its canonical translation generator is a_0P. Hence a nontrivial affine symmetry is derived without interpreting the parameter as a null coordinate.

**Proof (application of Borchers).** The imported Borchers theorem gives Δ_M^{it}U(a)Δ_M^{-it}=U(e^{-2πt}a) and J_MU(a)J_M=U(−a). It requires exactly positivity, invariance, standardness and one-sided endomorphisms listed above; it is not proved from passivity alone. Since U(a_0)Ω=Ω, conjugating the Tomita core shows Ω is standard for N. For t≤0, b=e^{-2πt}a_0≥a_0, and α_b(M)=α_{a_0}(α_{b−a_0}(M))⊂α_{a_0}(M)=N. This proves half-sidedness.

Writing L_M=logΔ_M, covariance gives L_N=U(a_0)L_MU(−a_0). The strongly continuous affine representation supplies a common dense Gårding domain on which L_N−L_M=2πa_0P. Araki–Zsidó's essential self-adjointness of the difference on Dom L_N∩Dom L_M identifies its closure as 2πa_0P. This is an application of the theorem's domain conclusion, not a formal subtraction of arbitrary unbounded operators. ∎

**What is new here.** The operational reading and its explicit dependency audit; the mathematical implication is an established Borchers/Wiesbrock corollary, not a newly discovered emergence principle. Positive compression supplies one ordered transformation, not independent spatial directions or Lorentz cross-relations.

## M2G.2 — A controlled passage of half-sidedness to a limit

**Assumptions.** Q: on one fixed complex H, closed real subspaces K_n have real-orthogonal projections q_n→q strongly, with K=ran q; unitaries V_n(t)→V(t) strongly for each t≤0; V_n(t)K_n⊂K_n. D: in a modular application, independently prove K,L standard, K⊂L, V(t)=Δ_L^{it}, and that the comparison maps put all data on this H. G: none. U: these convergence hypotheses for the chosen physical scaling family.

**Statement.** V(t)K⊂K for every t≤0. Thus the stated additional modular identifications give a half-sided inclusion of standard subspaces. They do not establish cyclicity of relative commutants or convergence of algebra intersections.

**Proof.** Fix ξ∈K and t≤0. Set ξ_n=q_nξ→ξ. Unitarity and strong convergence give η_n=V_n(t)ξ_n→η=V(t)ξ. Since η_n∈K_n, q_nη_n=η_n. Strong convergence and ||q_n||≤1 yield qη=η, so η∈K. This works for every t separately. ∎

Uniform convergence on compact t-sets is a useful stronger check but is unnecessary for this implication. The theorem deliberately requires the limiting modular identification rather than inferring it from weak correlator convergence. It is a closed-relation stability lemma, not a construction of such a scaling limit.
