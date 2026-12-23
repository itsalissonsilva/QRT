# Resource–modular proofs

28 November 2026. All results below are proved here. They are applications or refinements of familiar algebra, not certified historical firsts. Assumption classes: **Q** general quantum mathematics; **P** independent physical input; **D** previously derived relational structure; **G** geometric input; **U** unresolved physical hypothesis. A conditional theorem proves an implication, not the physical occurrence of its antecedent.

## C.1 — Common symmetries and the spectrum

**Assumptions.** Q: a unital commutative preordered semiring S with its spectrum X of normalized monotone homomorphisms. P: a specified physical relational object O, with a group Aut(O) of invertible transformations preserving its typed operations, accessibility and reference state. D/P: an equivariant realization of resources in O, and a homomorphism a from a subgroup L of Aut(O) into Aut_ord,semiring(S). G: none. U: whether a physical modular generator belongs to L.

The physically admissible modular group is the inverse image of L under the actual modular action on O, where that action is defined. Equivalently use triples (u,f,phi), where u is a unitary or antiunitary on the common Hilbert space, f is an automorphism of the operational presentation, phi an order-semiring automorphism, and all realization diagrams commute. Take the subgroup whose first component lies in the algebraically generated modular group. Its projection to u is a group; retaining triples avoids pretending that phi is unique. An automorphism of bare algebras is insufficient.

For each triple define (g.F)(T)=F(phi_g^{-1}(T)). This is an action on X by homeomorphisms in the pointwise topology. Indeed phi preserves 0,1,sum,product and both directions of the preorder; composition with its inverse preserves all defining equations of a spectral point. The inverse is composition with phi_g. Every evaluation after pullback is another evaluation, so both maps are continuous. The group law follows from phi_(gh)^{-1}=phi_h^{-1}phi_g^{-1}.

If phi_g(D_S(q))=D_(gS)(q), then g maps the generator fiber X_p onto X_(g.p), where (g.p)(S)=p(g^{-1}S). It preserves a selected fiber exactly when these generator values agree (for nonempty fibers). No individual point is selected by this statement.

If Strassen duality holds, this action preserves the asymptotic preorder as well. If phi acts trivially on every spectral point, T and phi(T) have identical evaluations and are mutually asymptotically convertible. Conversely such mutual conversion for every T makes the action on X trivial. This identifies the kernel visible to the full spectrum; it does not identify finite-copy equivalence or operational identity. All conclusions use the declared resource order. QED.

## C.2 — A product-tangent lemma with an elementary proof

Let A and B be finite complex Hilbert spaces, dim A,dim B >=2, and H=H* on A tensor B. The following are equivalent:

1. exp(itH) maps every product vector to a product vector for every real t.
2. H=H_A tensor 1 + 1 tensor H_B, for self-adjoint H_A,H_B.
3. For every unit a,b, ((1-|a><a|) tensor (1-|b><b|))H(a tensor b)=0.

**Assumptions:** Q finite-dimensional Hilbert tensor product and differentiable unitary dynamics; P a fixed physical factorization when applied to resources; D/G/U none for this lemma.

Proof. The tangent space to the cone of nonzero product tensors at a tensor b is (A tensor b)+(a tensor B). This follows directly by differentiating a(t) tensor b(t); conversely a local coordinate chart obtained by fixing one nonzero matrix entry gives all tangent vectors. Differentiating assertion 1 at zero proves 3.

Choose orthonormal bases e_i,f_j. Assertion 3 at e_i,f_j forces H_(kl,ij)=0 whenever k!=i and l!=j. For k!=i the block H_ki acting on B therefore is diagonal in the chosen basis. More strongly, use arbitrary b and a=e_i in 3: H_ki b is parallel to b for every b. A linear map with this property is scalar (apply it to f_j, f_l and f_j+f_l). Thus H_ki=a_ki 1_B. Interchanging the roles shows all off-diagonal B blocks are b_lj 1_A. Hermiticity makes these off-diagonal coefficient matrices Hermitian. Subtract the corresponding local Hermitian off-diagonal matrices from H. The remainder is diagonal, with real entries h_ij.

Apply 3 to (e_i+e_k)/sqrt(2) tensor (f_j+f_l)/sqrt(2), and pair with (e_i-e_k)/sqrt(2) tensor (f_j-f_l)/sqrt(2). One obtains h_ij-h_il-h_kj+h_kl=0. Hence h_ij=h_i1+h_1j-h_11, a sum of a row and a column. These diagonal terms are local too. This proves 2. The commuting summands in 2 exponentiate to exp(itH_A) tensor exp(itH_B), proving 1 and 3. QED.

## C.3 — Fixed-party resource preservation forces a product reference

Let rho>0, Tr rho=1 on A tensor B. Its physical modular automorphisms of B(A tensor B) are sigma_t(X)=rho^(it) X rho^(-it). Suppose physical lifts rho^(it), up to phase, act on pure preparations and induce unital automorphisms of the ordinary fixed-party tensor resource semiring, consistently with its constructors and representatives, for every t. Then

    rho = rho_A tensor rho_B.

Conversely a product rho has local physical modular lifts and these are resource equivalences. In particular their induced action on ordinary resource classes and on the spectrum is trivial.

**Assumptions:** Q finite dimensions, faithful density, modular formula, full tensor-restriction semiring; P fixed accessible parties, pure preparation realization, physical lift acts by rho^(it), free local restrictions; D a genuine unital resource action; G none; U none for the implication, but satisfying its D premise is a test on a realization. This is not a claim about a type III local net or a moving regional party system.

Proof. Every nonzero product vector is mutually restrictable with the unit. A unital order automorphism preserves that two-way equivalence. In a bipartite format the tensors mutually restrictable with the unit are exactly the nonzero rank-one matrices: a product has rank one, local restrictions cannot increase rank, and every rank-one tensor is mutually restrictable with the scalar unit. This argument works whether one quotients by local isomorphism or by mutual restriction. Thus rho^(it) preserves all product vectors. C.2 applied to H=log rho yields log rho=H_A tensor1+1 tensor H_B. Exponentiation and trace normalization yield the claimed product state. Conversely rho^(it)=rho_A^(it) tensor rho_B^(it); local invertible maps and their inverses are free. Consistent extensions to direct sums and tensor powers give the identity action on mutual-restriction classes. A fixed finite format alone is not a semiring: closure under these constructors and a compatible action on their extensions are part of the premise. QED.

**Representation qualification.** The common standard realization of B(A tensor B) is on Hilbert–Schmidt operators with Omega=rho^(1/2). There Delta^(it)X=rho^(it)Xrho^(-it), and Delta fixes Omega. A vector in the physical preparation space A tensor B is not this Hilbert–Schmidt vector. The theorem compares the modular automorphism to its specified physical inner implementer. It never identifies Delta on the GNS space with rho^(it) on the preparation space. Changing this lift or transporting the parties changes the question.

**Spectral sufficiency.** The implication already follows if every product input retains value 1 under the genuine flattening-rank spectral point. Exact action on the full semiring is a stronger sufficient premise; it is not asserted necessary for all other notions of resource compatibility.

## C.4 — A correlated reference with an exact spectral witness

Take two qubits, Z=diag(1,-1), beta!=0, and rho=exp(beta Z tensor Z)/(4 cosh beta). Both marginals are 1/2, while <Z tensor Z>=tanh beta!=0, so rho is faithful and correlated. On |++>, its modular physical lift, ignoring phase, gives coefficient matrix

    (1/2) [[exp(i theta), exp(-i theta)],
           [exp(-i theta), exp(i theta)]], theta=beta t.

The determinant is (i/2) sin(2 theta). For theta not in (pi/2)Z, flattening rank rises from 1 to 2. Since matrix rank is additive on simultaneous block sums, multiplicative on products and monotone under local maps, it is a genuine spectral point. This excludes a resource-semiring action at those t without reference to any geometry. At theta in (pi/2)Z the lift is proportional to 1 or Z tensor Z, so it is local. The common compatible times are exactly this discrete subgroup in this example.

**Assumptions:** Q two-qubit matrices; P fixed parties and arbitrary local linear restriction; D C.3's spectral test; G/U none. The finite system has one standard global algebra. It does not realize a proper common-standard inclusion. QED.

## C.5 — Approximate preservation and the correct diagnostic

Define epsilon(H)=sup_(unit a,b) ||(1-aa*) tensor(1-bb*) H(a tensor b)||. This is a continuous seminorm on the real vector space of self-adjoint H. C.2 identifies its kernel as the local-sum subspace L. It therefore induces a norm on the finite-dimensional quotient. Compactness of its unit sphere gives a dimension-dependent constant c with dist(H,L)<=c epsilon(H), for any fixed matrix norm. This is a rigorous finite-dimensional stability statement, without a dimension-uniform bound. First-order transverse amplitude of exp(itH)(a tensor b) is |t| times the displayed leakage, up to O(t^2||H||^2). Exact tensor rank can jump for arbitrarily small t, as C.4 shows, so numerical closeness cannot be translated into approximate ordinary rank preservation. Probability/error-sensitive orders must be specified for that purpose. QED.

## C.6 — Covariant transport alone can be tautological

Let a group K act by unitary transformations on a Hilbert space with an initial physical tensor-factor presentation P. For each g introduce the presentation P_g=gP, the transported preparation objects g psi, and declare a process g L g^(-1) free precisely when L is free in P. Transport all constructors similarly. Identify presentations using the actual stabilizer of the entire initial presentation, or keep the action groupoid with objects g. The map from P_g to P_(hg) sends g psi to hg psi. It preserves every transported constructor and conversion by construction. Thus every K admits a covariant family of resource descriptions of this kind.

**Assumptions:** Q invertible Hilbert-space action; P initial resource theory; U transported accessibility/free processes are declared, not independently observed; G none. The proof is substitution into the transport definitions, including the group law. It establishes an underdetermination result: such a covariant family cannot by itself select K as relativistic. To escape it, physical accessibility, allowed preparations and cross-region comparison maps must be fixed independently of g. Covariance of independently measured data can then be a real restriction. QED.

## C.7 — An invisible sector is not removed by complete resource data

Suppose a relational system has a declared resource realization q into S, and a subgroup K of its physically admissible modular transformations satisfies q(g.r)=q(r) on every resource preparation r, preserves every free process, and fixes constructors. Then K survives every constraint expressible through any collection, including all, of the spectral evaluations of q(r). Each equality follows from q(g.r)=q(r); no spectral statistic can distinguish them.

This is realizable by placing the entire declared resource service in an independent factor while a standard modular algebra acts on a spectator factor; operations, reference state and resources are chosen as products. For example on HS(A) tensor HS(B), use the standard pair B(A)_left tensor B(B)_left with faithful product density; modular physical unitaries are local, preserve all ordinary bipartite tensor classes and can form nontrivial compact or densely winding one-parameter internal actions. There is no translation space or causal localization. Q: tensor product standard forms; P independent services, free local transformations, product reference; G none. The claim concerns the complete declared resource sector, not all conceivable physical experiments. QED.

## C.8 — Antiunitaries

Fix the complex scalar convention. Entrywise conjugation sends a tensor T and local witness maps A_i to conjugates; it commutes with block sums and grouped products and reverses no restriction inequality. It is therefore an involutive automorphism of the ordinary complex tensor semiring (not a complex-linear map of tensors). Its pullback on the spectrum is allowed by C.1; no claim that every point is individually real-invariant is needed. An antiunitary U C has a resource action only if its unitary part and the physical accessibility/free-operation class also pass the required test. A quantum channel is complex linear, so an antiunitary symmetry must not be advertised as a freely executable deterministic channel. QED.
