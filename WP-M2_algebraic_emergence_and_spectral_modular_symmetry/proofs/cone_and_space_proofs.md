# Proofs for WP-M2D and WP-M2E

28 November 2026. These proofs establish the numbered mathematical statements in D/E, with their listed assumptions. They do not establish the physical selection premises. Standard spectral calculus and finite-dimensional smooth calculus are used as Q inputs. The HSM existence/positivity theorem is imported with the source and sign audit in B. A theorem about a class of cones is not a theorem that a quantum system's translations have that cone.

## D.1 — Effective parameters and topology

If \(U_j(s)U_k(t)=U_k(t)U_j(s)\) for all j,k,s,t, define
\(U(v)=\prod_j U_j(v_j)\). Commutation gives \(U(v+w)=U(v)U(w)\). Strong continuity follows from telescoping the finite product on each vector and using unitarity. The preimage of the strongly closed set \(\{1\}\) is a closed additive subgroup K of \(\mathbb R^m\).

For completeness, the elementary closed-subgroup structure can be seen as follows. Let W be the maximal vector subspace contained in K; sums of such subspaces stay in K, so a maximal one exists in finite dimension. Orthogonal projection identifies the image of K in \(W^\perp\) with the closed subgroup \(K\cap W^\perp\). If it had nonzero vectors \(k_n\to0\), pass to convergent directions \(k_n/\|k_n\|\to v\). For each real a choose integers \(r_n\) with \(r_n\|k_n\|\to a\). Closedness gives \(av\in K\), contradicting maximality of W. The projected subgroup is therefore discrete.

Here is an induction proving that a discrete subgroup \(\Lambda\) is a lattice in its span. Choose a shortest nonzero vector v; compact balls contain only finitely many subgroup points, so it exists and \(\Lambda\cap\mathbb Rv=\mathbb Zv\). Orthogonally project to \(v^\perp\). If nonzero projected vectors tended to zero, subtract multiples of v from their lifts to put the coefficient along v in a fixed bounded interval. A subsequence of these reduced lifts would converge; taking differences contradicts discreteness. The projected subgroup is discrete. By induction choose its lattice basis and lift that basis to \(\Lambda\). Every element differs from an integer combination of those lifts by an element of \(\mathbb Zv\); the resulting vectors are linearly independent and generate \(\Lambda\). Thus \(K=W\oplus\Lambda\), with \(\Lambda\cong\mathbb Z^b\) discrete in a complement. The quotient is \(\mathbb R^{m-\dim W-b}\times\mathbb T^b\). It is a vector group iff b=0.

This is the topology of the parameter quotient, not automatically the topology inherited from operators. In the example \(U(t)=\operatorname{diag}(e^{it},e^{i\sqrt2t})\), the kernel is zero: t must be both \(2\pi k\) and \(2\pi l/\sqrt2\). The sequence \(U(2\pi k)\) has first entry one and second entry on the dense irrational-rotation orbit of the circle. To see density without assuming equidistribution, the pigeonhole principle yields arbitrarily small nonzero fractional parts of integer multiples of \(\sqrt2\); repeated multiples of such a step approximate any circle point, and these are still irrational-rotation orbit points. Choose a circle value outside that countable orbit. It is the limit of such a sequence but cannot belong to \(U(\mathbb R)\), since first entry one forces \(t\in2\pi\mathbb Z\). Therefore the image is not closed. Its generator \(\operatorname{diag}(1,\sqrt2)\) is positive; no HSM dilation is claimed. ∎

## D.2 — Positivity is spectral duality

The joint spectral theorem gives

\[
U(v)=\int_{V^*}e^{ip(v)}\,dE(p),
\qquad P(v)=\int_{V^*}p(v)\,dE(p).
\]

The second is the self-adjoint generator with its spectral-integrability domain; no formal sum on an uncontrolled common domain is used. If p(v) is nonnegative on \(S=\operatorname{supp}E\), spectral calculus makes P(v) positive. Conversely suppose \(p_0\in S\) with \(p_0(v)<0\). A bounded open neighborhood B of \(p_0\) has p(v) uniformly negative and \(E(B)\ne0\). A nonzero vector in its range belongs to the domain of P(v), because p(v) is bounded on B, and has negative expectation. This contradicts positivity. Hence
\(C_{\rm pos}=S^\vee=\overline{\operatorname{cone}S}^{\vee}\).

An intersection of closed linear half-spaces is a closed convex cone. Both v and -v lie in it exactly when every p in S annihilates v. Thus its lineality is \((\operatorname{span}S)^\perp\).

Write K for the closed momentum cone. If K contains a line \(\mathbb Rp\), its dual lies in the proper hyperplane p=0, so does not generate V. Conversely, for each nonzero p in a pointed K, -p is outside K. Separation provides a dual functional \(f_p\in K^\vee\) with \(f_p(p)>0\). On the compact set \(K\cap S^{d-1}\), finitely many neighborhoods on which these functionals are strictly positive cover the set. The sum f is strictly positive everywhere there. A sufficiently small perturbation of f remains nonnegative on K, so f is in the interior of \(K^\vee\). A cone with nonempty interior generates its ambient vector space. The case K={0} is immediate. This proves the final equivalence.

If V_g is unitary and \(V_gU(v)V_g^{-1}=U(Lv)\), uniqueness of Stone generators gives \(P(Lv)=V_gP(v)V_g^{-1}\). If A is antiunitary, conjugating \(e^{itP(v)}\) changes i to -i, so \(P(Lv)=-AP(v)A^{-1}\). These formulas give the two cone transformation laws. ∎

**Reachability qualification.** If A is additive and stable under nonnegative scalar multiplication, then \(\lambda a+(1-\lambda)b\in A\) for \(0\le\lambda\le1\), and its closure is a convex cone. Closed additive semigroups need not have scalar stability: \(\{0\}\cup[1,\infty)\) does not contain half of 1. No spectral statement proves that A is this cone or that its closure equals \(C_{\rm pos}\).

## D.3 — Tensor-product modular orthant

Choose nontrivial common-standard HSM pairs with factor ambient algebras, available for example from the standard chiral construction imported in B. Set \(\mathcal H=\bigotimes_{j=1}^d\mathcal H_j\), \(\Omega=\bigotimes_j\Omega_j\), and use the anchors in D.3. Finite tensor products of cyclic separating vectors are cyclic and separating. The Tomita operators on algebraic tensor cores factor; their closures give

\[
\Delta_{A_0}=\bigotimes_j\Delta_{M_j},\qquad
\Delta_{A_j}=\Delta_{N_j}\otimes\bigotimes_{k\ne j}\Delta_{M_k}.
\]

The modular group of \(A_0\) compresses \(A_j\) on the prescribed half-side because it compresses \(N_j\) in that factor and leaves every other \(M_k\) invariant. The uniquely reconstructed translations are \(U_j(a)\) on the j-th factor, identity elsewhere; equivalently this follows by tensoring the exact HSM group relation, avoiding subtraction of unbounded logs without a domain theorem. These groups strongly commute.

Each positive HSM generator P_j is nonzero. Its dilation relation makes its spectrum invariant under multiplication by every positive scalar. A nonzero positive self-adjoint operator has a positive spectral point; scaling that point and using closedness yields \(\operatorname{spec}P_j=[0,\infty)\). The product joint spectral measure has support the product of the supports: any product of open sets intersecting the individual supports has a nonzero tensor product of spectral projections. Thus S=\([0,\infty)^d\), and D.2 gives \(C_{\rm pos}=\mathbb R_+^d\).

For d>=3, the segment between distinct coordinate rays e_1,e_2 is in the boundary of the orthant. In a Lorentz cone of dimension at least three, two nonproportional future boundary vectors (t,x),(s,y) have \(\|x\|=t\), \(\|y\|=s\) and strict triangle inequality \(\|x+y\|<t+s\), so their sum lies in the interior. A linear cone isomorphism preserves boundary, collinearity and segments. None exists.

Finally, for factor \(M_k\),

\[
A_j'\cap A_0=(N_j'\cap M_j)\otimes\bigotimes_{k\ne j}\mathbb C1.
\]

Its product vector cannot be cyclic on the full tensor product when another factor Hilbert space is nontrivial. The all-factor inclusion has relative commutant \(\bigotimes_j(N_j'\cap M_j)\); if each such algebra has cyclic \(\Omega_j\), the product vector is cyclic. This proves the standardness qualification. ∎

## D.4 — Rank two and strict convexity

Assume a finite-dimensional Euclidean Jordan algebra J with unit e, its spectral theorem, rank two and canonical trace (\(\operatorname{tr}e=2\), primitive idempotents have trace one). Every u with zero trace has a spectral decomposition
\(u=\lambda c_1-\lambda c_2\), \(c_1+c_2=e\), \(c_1c_2=0\). Therefore \(u^2=\lambda^2e\). Define
\(h(u,v)=\frac12\operatorname{tr}(u\circ v)\). Positivity of the Euclidean trace form makes h an inner product on \(E=\ker\operatorname{tr}\), and \(u^2=h(u,u)e\). Polarization yields \(u\circ v=h(u,v)e\). Bilinearity and the unit property give the spin-factor multiplication in D.4.

The spectral eigenvalues of te+u are \(t\pm\sqrt{h(u,u)}\). Squares have nonnegative eigenvalues; conversely the spectral decomposition supplies a square root whenever both eigenvalues are nonnegative. Hence the square cone is exactly \(t\ge\sqrt{h(u,u)}\).

For rank r>=3, choose a frame \(c_1,\ldots,c_r\). Every convex combination of c_1,c_2 has a zero coefficient along c_3, and lies on the supporting hyperplane \(\operatorname{tr}(c_3\circ x)=0\). This functional is nonnegative on the square cone, so the segment is a boundary segment between noncollinear rays. Rank one has x=\(\lambda e\) for every x by the spectral theorem, hence is one-dimensional. The further statement that every finite-dimensional homogeneous self-dual cone has such a Jordan model is the imported Koecher–Vinberg correspondence, **not proved by this calculation**. ∎

## D.5 — Isotropic base selects a quadratic cone

Put \(E=\ker\tau\), \(B=\{x\in E:e+x\in C\}\). Because \(e\in\operatorname{int}C\), B contains a neighborhood of zero. It is closed and convex. It is bounded: otherwise pick \(x_n\in B\) with \(\|x_n\|\to\infty\); normalized subsequences give a nonzero vector \(x\in E\cap C\). But \(\tau\in\operatorname{int}C^\vee\) is strictly positive on \(C\setminus\{0\}\), contradiction. The latter strict positivity follows by perturbing \(\tau\) in any direction that would detect a putative nonzero annihilated vector.

For every h-unit vector u define \(r(u)=\max\{r\ge0:ru\in B\}\). Compactness and the interior point show \(0<r(u)<\infty\). Every element of the common symmetry group carries B to itself and the h-unit sphere to itself; hence r is constant on its orbits. Sphere transitivity gives r(u)=c for every u. Convexity and 0∈B give B equal to the closed h-ball of radius c.

Every nonzero v∈C has t=\(\tau(v)>0\) and unique expression v=t(e+x/t), so \(v\in C\) iff \(h(x,x)\le c^2t^2\). Conversely every such v is a positive multiple of a point of the base. The only element of C with t=0 is zero. This proves the stated cone formula and the Lorentz signature of \(g=-c^2\tau^2+h\). No transformation changing e or \(\tau\) has been constructed. ∎

## D.6 — Cone automorphisms and the physical subgroup

After linear rescaling use \(q(t,x)=-t^2+|x|^2\), with \(n=\dim E\ge2\). If L preserves the closed future cone, it maps its boundary to itself. Write

\[
q(L(t,x))=a t^2+2t\,b\cdot x+x^{\mathsf T}Cx.
\]

For every unit u, substituting (1,u) gives \(a+2b\cdot u+u^{\mathsf T}Cu=0\). Subtract the equation at -u: b=0. The remaining equation says \(u^{\mathsf T}Cu=-a\) on the sphere, which by polarization forces \(C=-aI\). Thus \(q\circ L=\sigma q\), \(\sigma=-a\). An interior future vector maps to an interior future vector, so \(\sigma>0\). Taking determinants yields \(|\det L|=\sigma^{(n+1)/2}\). Preserved volume normalization forces \(\sigma=1\).

Let H be a subgroup of the proper orthochronous Lorentz group that contains the full rotation stabilizer K of a fixed future unit vector e and is transitive on the future unit hyperboloid. For any Lorentz transformation L, choose h∈H with he=Le. Then \(h^{-1}L\) fixes e and belongs to K⊂H, so L∈H. This proves the sufficient full-group criterion. Cone preservation without transitivity admits K alone, providing the stated limitation. ∎

## Additional explicit cone controls

**Matrix cones.** In \(V=\operatorname{Sym}_r(\mathbb R)\), the PSD cone is self-dual: nonnegative trace pairing follows from \(\operatorname{tr}(X^{1/2}YX^{1/2})\ge0\); if Y has a negative quadratic direction v, the rank-one PSD matrix vv^T detects it. Congruence by invertible matrices preserves positivity and sends I to any positive definite matrix, so acts transitively on the interior. For r>=3, \(\operatorname{diag}(1,0,0,\ldots)\) and \(\operatorname{diag}(0,1,0,\ldots)\) have their joining segment in the boundary. Thus self-duality and homogeneity do not force a Lorentz cone.

**An explicit homogeneous cone not self-dual in its specified pairing.** Take the sparse symmetric matrices

\[
X=\begin{pmatrix}a&0&x\\0&b&y\\x&y&c\end{pmatrix}\succeq0.
\]

The lower triangular matrices with positive diagonal and zeros at entries (1,2),(1,3),(2,1),(2,3) act by congruence and preserve that sparsity. Every positive definite X has Cholesky factors
\(l_1=\sqrt a,l_2=\sqrt b,l_{31}=x/\sqrt a,l_{32}=y/\sqrt b,l_3=\sqrt{c-x^2/a-y^2/b}\), proving interior homogeneity. Under the trace inner product, the dual consists of those sparse coordinate data admitting a PSD completion at the missing (1,2) entry. This follows because the dual of the intersection of the full PSD cone with the sparse subspace is the closure of its orthogonal projection; directly, for c>0 a completion exists iff \(ac\ge x^2,bc\ge y^2\), by choosing the missing entry xy/c and checking the Schur complement. The data a=b=c=1, x=y=0.9 have such a completion but fail \(c\ge x^2/a+y^2/b\), so the cone is not self-dual in that pairing. No stronger assertion about every possible alternative pairing is needed here.

**Nonquadratic norm cones.** For a norm N on \(\mathbb R^n\), \(C_N=\{(t,x):t\ge N(x)\}\) is closed, pointed, generating and convex. For \(N=\|\cdot\|_4\), n>=2, the section t=1 is not an ellipsoid: if its symmetry under all coordinate sign changes and permutations came from a positive quadratic form, that form would be scalar Euclidean, while N(e_1+e_2)=\(2^{1/4}\ne\sqrt2\). Every bounded affine section of a Lorentz cone is an ellipsoid, as follows by completing the square in the restricted Lorentz quadratic form. Hence this cone is not linearly isomorphic to a Lorentz cone. It is a strict-convexity control outside the homogeneous self-dual/Jordan class, so strict convexity **alone** is insufficient.

## E.1 — Quotients and transported cones

Assume H is a closed embedded Lie subgroup of the second-countable Lie group G. Choose a vector-space complement \(\mathfrak m\) to \(\mathfrak h\) in \(\mathfrak g\). The map \((X,Y)\mapsto\exp(X)\exp(Y)\) has invertible derivative at (0,0). The inverse function theorem supplies a local transverse slice \(S=\exp(U)\), U open in \(\mathfrak m\), meeting each nearby right H-coset once. Shrinking U ensures uniqueness globally on the saturation SH: if two small slice points differ by h∈H, that h lies in the identity neighborhood where the product coordinates are unique. Translates of S give quotient charts. Changes of charts are smooth by the same product-coordinate construction. Closedness of H gives a Hausdorff quotient; openness of the quotient map transfers second countability. The dimension is \(\dim\mathfrak m\).

The tangent space at eH is \(\mathfrak g/\mathfrak h\). If C there is invariant under the derivative of each h∈H, define the cone at gH by \(dL_g(C)\). Replacing g by gh gives the same cone, precisely because of H-invariance. Translations of charts show the resulting field is G-invariant. This construction provides no map from independent operational configurations to cosets; that remains a separate premise. ∎

## E.2 — Two faithful homogeneous spaces of one group

Write \(SE(3)=\mathbb R^3\rtimes SO(3)\), with multiplication \((v,R)(w,S)=(v+Rw,RS)\). Its standard action on x is v+Rx. Stabilizing x=0 gives H_1=SO(3), so \(G/H_1\cong\mathbb R^3\). Its action on pairs \((x,u)\in\mathbb R^3\times S^2\) is \((v+Rx,Ru)\). It is transitive, and the stabilizer of (0,e_3) is H_2=SO(2). Hence \(G/H_2\cong\mathbb R^3\times S^2\). These are dimensions three and five. Both actions are faithful since acting trivially on every x forces v=0,R=I. Both stabilizers are closed embedded subgroups. Therefore neither faithfulness, transitivity nor smoothness selects the first quotient. ∎

## E.3 — Torsor, order and independently measured reachability

Fix any event p_0. Freeness and transitivity make \(v\mapsto p_0+v\) a bijection V→\(\mathscr E\); the orbit-topology hypothesis makes it a homeomorphism. Transfer smooth charts along that map. Choosing p_1=p_0+a changes coordinates by v↦v-a, so the smooth affine structure is independent of the origin choice.

For a cone C, reflexivity follows from 0∈C and transitivity from C+C⊂C. If both p≼q and q≼p then q-p∈C∩(-C)={0}, giving antisymmetry. Translation covariance of the independently defined operational reachability relation transports its future at p_0 to every future at p. If the first future is exactly p_0+C, the operational and cone orders agree. This last equality is a tested or assumed physical premise; the proof does not derive it from spectral positivity. ∎

## E.4 — Covariance and anchor identity

Take a represented group U(g) and a strict pair \(\mathcal B_0\subsetneq\mathcal A_0\). Their orbit families \(\mathcal B_g=U(g)\mathcal B_0U(g)^{-1}\), \(\mathcal A_g=U(g)\mathcal A_0U(g)^{-1}\) obey the same covariance equation. At the identity they remain different. Thus the covariance equation does not imply equality. Any locality, isotony, region equivalence or physical access of these orbit families is extra; none was used or asserted. ∎

## E.5 — Extensions, cocycles and implementer uniqueness

Let \(1\to N\to\widehat G\xrightarrow{\rho}G\to1\) be an exact sequence and s a set-theoretic section with s(e)=e. Since \(\rho(s(g)s(h)s(gh)^{-1})=e\), its defect c(g,h) lies in N. Associativity, expanded in the two ways of multiplying three lifts, gives

\[
c(g,h)c(gh,k)
=\operatorname{Ad}_{s(g)}(c(h,k))\,c(g,hk).
\]

When N is central the conjugation disappears, giving the ordinary cocycle identity. The defect is identically one iff s is a homomorphism. Replacing lifts by \(b(g)s(g)\), b(g)∈N, changes the defect by the corresponding (possibly nonabelian) coboundary. Nothing in an action of G on regions guarantees a choice eliminating that defect, nor guarantees continuity of a chosen section. Thus a reconstructed quotient action alone cannot be promoted to a represented group.

For the spin control, the path of rotations through angle \(0\le\theta\le2\pi\) lifts in the spin-1/2 representation to \(\exp(-i\theta\sigma_z/2)\), ending at -I. An actual representation of SO(3) descended from that lift would have to send both endpoints, the same element of SO(3), to the same operator. It cannot. The algebra action by conjugation is nevertheless insensitive to the central minus sign.

Finally suppose U,V fix \(\Omega\) and implement the same automorphism on an algebra M with cyclic \(\Omega\). Then \(W=V^{-1}U\) fixes \(\Omega\) and commutes with M; hence \(W(a\Omega)=a\Omega\) for a∈M. Density of MΩ forces W=1. The same reasoning compares antiunitaries of the same parity, since their quotient is unitary. This supplies a sufficient uniqueness criterion once the action on all of M is fixed, not when only an incidence quotient is fixed. ∎
