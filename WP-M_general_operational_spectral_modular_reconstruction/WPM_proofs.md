# WP-M — Complete proofs of the theorems stated in reports A–I

28 November 2026. This file contains every proof written in WP-M. Imported theorems are stated with their source and are **not** re-proved; their verification depth is in the [literature ledger](ledgers/literature_verification_ledger.md). Labels: **[P]** proved here (no historical-priority claim), **[L]** imported with inspected primary text, **[L*]** standard fact imported without fresh primary inspection (flagged), **[C]** conditional on stated hypotheses.

Conventions. Von Neumann algebras act on a separable Hilbert space \(\mathcal H\). For \(M\) with cyclic separating \(\Omega\): \(S_M=J_M\Delta_M^{1/2}\), \(\sigma^M_t=\operatorname{Ad}\Delta_M^{it}\). Half-sided modular inclusion (hsm) means \(\Delta_M^{it}N\Delta_M^{-it}\subset N\) for \(t\le0\) (Araki–Zsidó's convention, labelled “+hsm” by Guido–Longo–Wiesbrock, who use \(\sigma^M_{-t}\), \(t\ge0\)). A compact group \(G\) acts by a continuous unitary representation \(U\) with \(U(g)\Omega=\Omega\); \(\Gamma=U(\gamma)\) with \(\gamma\) a central involution (fermion parity; \(\Gamma=1\) for bosonic nets); \(Z=(1+i\Gamma)/(1+i)\); \(\mathcal H_0=\mathcal H^G\), \(P_0=\int_GU(g)\,dg\), \(E=\int_G\operatorname{Ad}U(g)\,dg\).

---

## Part B — operational influence and order

### Theorem B.1 (Heisenberg influence theorem for von Neumann algebras) [P]

Let \(T:\mathfrak B_j\to\mathfrak A\) be a normal unital completely positive map (Heisenberg picture of the process from all declared inputs to output \(j\)). Let \(\mathfrak A_i\subset\mathfrak A\) be the von Neumann algebra of the input site \(i\) and let the admissible interventions be \(\mathfrak G_i=\{\operatorname{Ad}u:u\in\mathcal U(\mathfrak A_i)\}\). The following are equivalent:

1. (no influence) \(\rho(\alpha(T(b)))=\rho(T(b))\) for all normal states \(\rho\) of \(\mathfrak A\), \(\alpha\in\mathfrak G_i\), \(b\in\mathfrak B_j\);
2. \(T(\mathfrak B_j)\subset\mathfrak A_i'\cap\mathfrak A\);
3. for any faithful divergence \(D\) on normal states (one with \(D(\sigma\Vert\tau)=0\iff\sigma=\tau\)) and any separating family \(\mathcal R\) of normal states, \(\sup_{\alpha,\rho\in\mathcal R}D(\rho\circ\alpha\circ T\Vert\rho\circ T)=0\).

If, in addition, a normal conditional expectation \(\mathcal E_i:\mathfrak A\to\mathfrak A_i'\cap\mathfrak A\) exists, each condition is equivalent to \(T=\mathcal E_i\circ T\) (the erasure form).

*Proof.* (1)⇔\(\alpha\circ T=T\) because normal states separate \(\mathfrak A\). \(\operatorname{Ad}u(T(b))=T(b)\) for all unitaries \(u\in\mathfrak A_i\) means \(T(b)\) commutes with \(\mathcal U(\mathfrak A_i)\), whose linear span is \(\mathfrak A_i\); this is (2). (3)⇔(1) by faithfulness of \(D\) and because \(\mathcal R\) separates. If \(\mathcal E_i\) exists, it is the identity on its range, so (2) gives \(\mathcal E_iT=T\); conversely \(\mathcal E_iT\) has range in \(\mathfrak A_i'\cap\mathfrak A\). ∎

*Remarks.* (a) For \(\mathfrak A=B(\mathcal H_i)\otimes B(\mathcal H_{\bar i})\), \(\mathfrak A_i=B(\mathcal H_i)\otimes1\), \(\mathcal E_i=\operatorname{tr}_i/d_i\otimes\mathrm{id}\) is the input-erasure map and B.1 reduces to WP8/WP14A's Choi equivalence \(\mathcal I_\alpha(i\to j)=0\iff\Phi_j=\Phi_j\circ\mathcal D_i\) (the sandwiched Rényi divergences for \(\alpha\in[1/2,\infty]\) and Umegaki relative entropy are faithful; Rényi order 0 is not). (b) For type III regional algebras a normal conditional expectation onto \(\mathfrak A_i'\cap\mathfrak A\) generally does not exist (e.g. from \(B(\mathcal H)\) onto a non-atomic algebra — a standard result attributed to Tomiyama, **[L*]**, not freshly inspected). The commutant criterion (2) is therefore the correct general definition; the Choi/erasure form is a type I special case.

### Proposition B.2 (restricted intervention classes) [P]

Let \(\mathfrak G\) be any set of normal unital CP maps on \(\mathfrak A\) and \(\operatorname{Fix}\mathfrak G=\{x:\alpha(x)=x\ \forall\alpha\in\mathfrak G\}\). Then “no influence relative to \(\mathfrak G\)” is \(T(\mathfrak B_j)\subset\operatorname{Fix}\mathfrak G\). If \(\mathfrak G'\subset\mathfrak G\) then \(\operatorname{Fix}\mathfrak G\subset\operatorname{Fix}\mathfrak G'\): smaller intervention classes detect less influence. For gauge-restricted unitary interventions \(\mathfrak G_i^G=\operatorname{Ad}\mathcal U(\mathfrak A_i^G)\), \(\operatorname{Fix}\mathfrak G_i^G=(\mathfrak A_i^G)'\cap\mathfrak A\supsetneq\mathfrak A_i'\cap\mathfrak A\) in general.

*Example (proved by direct computation).* One fermionic mode, \(\mathfrak A_i=\mathrm{CAR}(i)\cong M_2\), \(G=U(1)\). Then \(\mathfrak A_i^G=\operatorname{span}\{1,n_i\}\) and \(n_i\in(\mathfrak A_i^G)'\setminus\mathfrak A_i'\). A process whose pulled-back output effect is \(n_i\) cannot be influenced by charge-preserving interventions at \(i\) alone but is influenced by \(\operatorname{Ad}(c_i+c_i^\dagger)\). Charge-preserving operations involving another site can again change \(n_i\). The influence relation therefore depends on the declared intervention class; it must be part of the data. ∎

When \(\mathfrak G\) is generated by a double-commutator semigroup \(\mathcal L(x)=-\sum_k[J_k,[J_k,x]]\) with self-adjoint \(J_k\), \(\operatorname{Fix}\) equals \(\{J_k\}'\) (WP11's protected-algebra result); B.2 then identifies its influence relation.

### Theorem B.3 (operational order from relayed reachability) [P]

Data: a set \(\mathsf E\) of events (typed intervention/readout occurrences), a supplied grading \(t:\mathsf E\to\mathbb R\), a set of *witnessed links* \(p\to q\) (nonzero influence in the sense of B.1/B.2, with \(t(q)>t(p)\)), and a *relay condition* (R): whenever \(p\to x\) and \(x\to q\) are witnessed links, there is an admissible intervention at \(x\) (for instance logical routing or measure-and-reprepare) such that the composite process exhibits influence from \(p\) to \(q\) with the same backgrounds. Define \(p\preceq q\) iff \(p=q\) or there is a finite chain of witnessed links from \(p\) to \(q\).

Then: (i) \(\preceq\) is a partial order; (ii) under (R), \(p\prec q\) iff there exists an admissible relay schedule realizing nonzero end-to-end influence from \(p\) to \(q\); (iii) without (R), (ii) can fail.

*Proof.* (i) Reflexivity and transitivity follow from the empty chain and concatenation; antisymmetry because every link strictly increases \(t\). (ii) “If”: an end-to-end influence realized through relays at \(x_1,\dots,x_k\) can be cut into links, each of which is witnessed by the same interventions. “Only if”: induction on chain length using (R) at each intermediate event. (iii) WP14A's CNOT–CNOT cancellation: \(A_0\to B_1\) and \(B_1\to B_2\) are witnessed, yet the net map is the identity on \(A\), so \(A_0\) does not influence \(B_2\) unless an intermediate reset is admitted. ∎

### Proposition B.4 (robust effective order) [P]

Put \(\iota_T(i\to j)=\sup_{\alpha\in\mathfrak G_i,\rho}\Vert\rho\circ\alpha\circ T-\rho\circ T\Vert\) (norm on the output state space). If \(\Vert T-T'\Vert_{cb}\le\varepsilon\), then \(|\iota_T(i\to j)-\iota_{T'}(i\to j)|\le2\varepsilon\). Hence links with \(\iota>2\varepsilon\) for a definite-order process persist for every process within \(\varepsilon\), and the order generated by such strong links is shared.

*Proof.* \(\Vert\rho\circ\alpha\circ T-\rho\circ\alpha\circ T'\Vert\le\varepsilon\) and similarly without \(\alpha\); apply the triangle inequality and take suprema. ∎

This gives a precise sense of “effective definite order in a regime”: processes \(\varepsilon\)-close to a graded circuit. It says nothing about processes far from any definite order (e.g. indefinite-order process matrices); there B.3 has no grading to start from.

### Proposition B.5 (coarse-graining) [P]

Let \(\pi:\mathsf E\to\mathsf E'\) be surjective and define \(X\preceq'Y\) iff there are \(x\in X,y\in Y\) and a chain of coarse cells \(X=X_0,\dots,X_m=Y\) with witnessed links between consecutive cells. (a) This can create *spurious paths*: with \(p\to x_1\), \(x_2\to q\), no link from \(x_1\) to \(x_2\), and \(\pi(x_1)=\pi(x_2)\), one gets \(\pi(p)\preceq'\pi(q)\) without any influence from \(p\) to \(q\). (b) If each cell is *internally relayed* (for \(x,y\in X\) with \(t(x)\le t(y)\), \(x\preceq y\) inside \(X\)) and cells are separated in grade along every link, then \(X\preceq'Y\) iff some \(x\in X\) satisfies \(x\preceq y\) for some \(y\in Y\), and \(\preceq'\) is a partial order.

*Proof.* (a) is the displayed configuration. (b) A coarse chain lifts to a fine chain by inserting the internal relays inside each cell; antisymmetry follows from grade separation. ∎

### Theorem B.6 (locally finite orders are never manifoldlike in their own Alexandrov topology) [P]

Let \((\mathsf E,\preceq)\) be a poset with Alexandrov (interval) topology \(\mathcal T_A\), generated by the sets \(\{x:p\prec x\}\) and \(\{x:x\prec q\}\). Suppose \((\mathsf E,\preceq)\) is locally finite (every open interval \(I^\circ(p,q)=\{x:p\prec x\prec q\}\) is finite) and some point lies in an open interval. Then \((\mathsf E,\mathcal T_A)\) is not a topological manifold of positive dimension.

*Proof.* A manifold is Hausdorff, hence \(T_1\). Let \(x\in I^\circ(p,q)\), a finite open set. In a \(T_1\) space finite sets are closed, so \(I^\circ(p,q)\setminus\{x\}\) is closed and \(\{x\}=I^\circ(p,q)\setminus(I^\circ(p,q)\setminus\{x\})\) is open. A point of a manifold of positive dimension is never open. ∎

*Consequence.* Manifoldlikeness can only be a property of a sequence, limit or embedding (sprinkling) of orders, never of a locally finite operational order itself. The causal-set “Hauptvermutung” is a conjecture of exactly this kind (not used here).

### Proposition B.7 (order fixes at most a conformal class) [P with L]

If \(\tilde g=\Omega^2g\) with \(\Omega>0\) smooth, then \(I^\pm\) and \(J^\pm\) coincide for \(g\) and \(\tilde g\). Conversely, for distinguishing spacetimes a chronological (Malament) or causal (Levichev) bijection is a smooth conformal isometry; for strongly causal spacetimes the Alexandrov topology is the manifold topology. [L: Minguzzi, Living Rev. Relativ. 22 (2019) 3, Theorems 4.60–4.65, 4.75.]

*Proof of the first sentence.* Causal character of a vector is invariant under multiplication of \(g\) by a positive function. ∎

---

## Part C — regional algebras

### Proposition C.1 (output windows) [P]

Let \(W:\mathcal H_{\rm in}\to\bigotimes_k\mathcal H_{k}\) be unitary (fully retained). For an output window \(I\), \(\mathcal W_I=W^\dagger(B(\mathcal H_I)\otimes1)W\). Then \(\mathcal W_I\) is a type I factor, \(I\subset I'\Rightarrow\mathcal W_I\subset\mathcal W_{I'}\), and disjoint windows give commuting algebras. For windows at different times of a composite unitary history (each pulled back to the common input), \([\mathcal W_{I,t},\mathcal W_{J,s}]=0\) (\(t\le s\)) iff there is no influence from \((I,t)\) to \((J,s)\) relative to all unitary interventions in \(\mathcal W_{I,t}\).

*Proof.* \(\operatorname{Ad}W^\dagger\) is a *-isomorphism; the first statements follow. The last is Theorem B.1 with \(\mathfrak A_i=\mathcal W_{I,t}\) and \(T\) the pullback of \(B(\mathcal H_J)\) at time \(s\). ∎

So, for retained unitary processes, **operational locality is equivalent to absence of operational influence**; it is not an extra postulate.

### Proposition C.2 (channels give operator systems) [P]

For a channel with Heisenberg map \(\Phi^*:B(\mathcal H_I)\to\mathfrak A\), \(\Phi^*(B(\mathcal H_I))\) is an operator system. It is a *-algebra on which \(\Phi^*\) is a homomorphism iff \(B(\mathcal H_I)\) lies in Choi's multiplicative domain of \(\Phi^*\). *Counterexample:* the qubit trine measure-and-prepare channel \(\Phi^*(b)=\sum_{k=1}^3\operatorname{tr}(\sigma_kb)E_k\), \(E_k=\tfrac23|\psi_k\rangle\langle\psi_k|\), \(|\psi_k\rangle\) trine states in the \(XZ\)-plane, has image \(\operatorname{span}\{1,X,Z\}\), which is not closed under multiplication (\(XZ=-iY\)).

*Proof.* The multiplicative-domain statement is Choi's theorem. The trine effects are \(\tfrac13(1+n_k\cdot\sigma)\) with coplanar \(n_k\) spanning the \(XZ\)-plane. ∎

### Proposition C.3 (operational time slice) [P]

Call an antichain \(\Sigma\subset I(p,q)\) *operationally Cauchy* if \(\mathcal W_x\subset\bigvee_{y\in\Sigma}\mathcal W_y\) for every \(x\in I(p,q)\). Then \(\mathcal A_{\rm op}(I(p,q))=\mathcal A_{\rm op}(\Sigma)\). Being a maximal antichain is neither necessary nor sufficient: in WP14's shift process the earlier rank levels are maximal antichains but carry fewer characteristic modes than the central section.

*Proof.* \(\mathcal A_{\rm op}(R):=\bigvee_{x\in R}\mathcal W_x\); the inclusion is immediate. The WP14 statement is WP14C §C1. ∎

### Theorem C.4 (order-faithfulness criterion) [P]

Let \(\mathcal K\) be a family of regions with a symmetric irreflexive “spacelike” relation \(\perp\), and \(R\mapsto\mathcal A(R)\) isotone and local (\(R_1\perp R_2\Rightarrow[\mathcal A(R_1),\mathcal A(R_2)]=0\)). Assume (Fac) \(\mathcal A(R)\) is a factor for every \(R\in\mathcal K\); (Nt) \(\mathcal A(K)\ne\mathbb C1\) for every nonempty \(K\in\mathcal K\); (Sep) whenever \(R_1\not\subset R_2\) there is a nonempty \(K\in\mathcal K\), \(K\subset R_1\), with \(\mathcal A(K)\subset\mathcal A(R_2)'\). Then \(\mathcal A(R_1)\subset\mathcal A(R_2)\Rightarrow R_1\subset R_2\); in particular \(R\mapsto\mathcal A(R)\) is injective on \(\mathcal K\).

*Proof.* If \(R_1\not\subset R_2\), take \(K\) from (Sep): \(\mathcal A(K)\subset\mathcal A(R_1)\subset\mathcal A(R_2)\) and \(\mathcal A(K)\subset\mathcal A(R_2)'\), so \(\mathcal A(K)\) lies in the centre of \(\mathcal A(R_2)\), which is trivial; this contradicts (Nt). ∎

*Scope.* For chiral nets with factorial local algebras, (Sep) holds for intervals (an open interval not contained in another contains a subinterval disjoint from it); so \(I\mapsto\mathcal A(I)\) is order-reflecting. With a time-slice property, \(\mathcal A(R)=\mathcal A(D(R))\), so (Sep) fails for non-causally-complete \(R\): injectivity can hold at best on causally complete regions.

### Proposition C.5 (commutation does not imply spacelike separation) [P]

In a 1+1 net \(\mathcal A=\mathcal A_u\otimes\mathcal A_v\) of chiral nets, two diamonds \(O_k=I_k\times J_k\) have commuting algebras iff \(I_1\cap I_2=\emptyset\) and \(J_1\cap J_2=\emptyset\), assuming that local chiral algebras are non-abelian factors. In particular small diamonds around timelike-separated points commute (Huygens).

*Proof.* \(a\otimes1\) and \(a'\otimes1\) commute iff \([a,a']=0\); disjoint chiral intervals commute by locality; overlapping ones share a non-abelian subalgebra \(\mathcal A(K)\), \(K\subset I_1\cap I_2\). Timelike-separated small diamonds have disjoint projections in both null coordinates. ∎

---

## Part D — modular reconstruction

### Theorem D.1 (half-sided modular inclusions) [L]

Let \(N\subset M\) with \(\Omega\) cyclic and separating for both, and \(\Delta_M^{it}N\Delta_M^{-it}\subset N\) for \(t\le0\). Then there is a unique strongly continuous unitary group \(U(a)=e^{iaP}\), \(P\ge0\), \(U(a)\Omega=\Omega\), with \(\Delta_M^{it}U(a)\Delta_M^{-it}=U(e^{-2\pi t}a)\), \(J_MU(a)J_M=U(-a)\), \(U(a)MU(-a)\subset M\) (\(a\ge0\)) and \(N=U(1)MU(-1)\); moreover \(\Delta_M^{-it}\Delta_N^{it}=U(e^{2\pi t}-1)\), \((2\pi)^{-1}(\log\Delta_N-\log\Delta_M)\) on the intersection of domains is essentially self-adjoint with closure \(P\), and \(J_NJ_M=U(2)\). If the inclusion is standard (\(\Omega\) cyclic for \(N'\cap M\)), \(N,M\) are direct integrals of type III\(_1\) factors (or trivial). [L: Wiesbrock CMP 157 (1993) and erratum; complete proof Araki–Zsidó RMP 17 (2005) Thm 2.1, inspected in WP13; GLW Cor. 1.8 for the type statement.] Consequently \(\Delta_M^{it}P\Delta_M^{-it}=e^{-2\pi t}P\).

### Proposition D.2 (operational reading of the hsm condition) [P with L]

Let \(M=\mathcal A_{\rm op}(H)\) for an operational half-region \(H\) and \(T(a)\) a unitary implementation of an operational translation with \(T(a)\Omega=\Omega\), \(T(a)MT(-a)\subset M\) for \(a\ge0\). Then: **\(T\) has positive generator ⇒ \((T(1)MT(-1)\subset M,\Omega)\) is hsm** (Borchers [L: Borchers, Ann. IHP 63 (1995) Thm 4.1, inspected in WP13; also used in BGL93 Lemma 2.1]); conversely hsm ⇒ some positive-energy \(U\) with \(U(1)MU(-1)=N\) (D.1). If both \(T\) (positive) and \(U\) exist, then \(T=U\).

*Proof of the last sentence.* \(\Delta_N^{it}=T(1)\Delta_M^{it}T(-1)\), so \(\Delta_M^{-it}\Delta_N^{it}=\Delta_M^{-it}T(1)\Delta_M^{it}T(-1)=T(e^{2\pi t})T(-1)=T(e^{2\pi t}-1)\), using Borchers' relation. D.1 gives the same product equal to \(U(e^{2\pi t}-1)\). Hence \(T(s)=U(s)\) for all \(s>-1\), and the group law extends this to all \(s\). ∎

Without positivity the implementation is not unique: \(T'(a)=T(a)V(a)\) with \(V\) a one-parameter group of internal symmetries preserving every \(\mathcal A_{\rm op}(R)\) also implements the translations; its generator need not be positive.

### Theorem D.3 (structure of the modular symmetry group) [P]

Let \(\{M_r\}_{r\in\mathcal R}\) have common cyclic separating \(\Omega\) and \(G_{\rm mod}=\langle J_r,\Delta_r^{it}\rangle\). Then:

1. every \(g\in G_{\rm mod}\) fixes \(\Omega\), and \(\operatorname{Ad}g\) maps von Neumann algebras to von Neumann algebras preserving \(\subset\), \(\cap\), \(\vee\) and \('\);
2. if the family \(\widehat{\mathcal R}\) (closure of \(\{M_r\}\) under these operations) is \(G_{\rm mod}\)-invariant (geometric modular action in the abstract sense), \(G_{\rm mod}\) acts on \(\widehat{\mathcal R}\) by ortho-lattice automorphisms; incidence preservation is automatic, invariance is the substantive condition;
3. the kernel \(K=\{g:\operatorname{Ad}g(M_r)=M_r\ \forall r\}\) is normal, and every \(k\in K\) satisfies \(kJ_rk^{-1}=J_r\) and \(k\Delta_r^{it}k^{-1}=\Delta_r^{\pm it}\) (sign + for unitary, − for antiunitary \(k\)); the unitary part of \(K\) is central in \(G_{\rm mod}\);
4. continuity, transitivity and a homogeneous-space structure are not implied. Example: on \(\mathcal H=\bigotimes_k(\mathbb C^{d_k}\otimes\mathbb C^{d_k})\) (infinite tensor product along \(\Omega=\otimes_k\Omega_k\), \(\Omega_k=\sum_j\sqrt{p_{kj}}\,e_j\otimes e_j\), all \(p_{kj}>0\)), let \(M_r=\bigotimes_{k\in r}(M_{d_k}\otimes1)\otimes\bigotimes_{k\notin r}(1\otimes M_{d_k})\) for every subset \(r\subset\mathbb N\). All \(M_r\) are standard for \(\Omega\). Every \(J_r\) equals the same \(J=\otimes_kJ_k\) (\(J_k\) = flip composed with complex conjugation), and \(\Delta_r^{it}\) preserves every \(M_{r'}\). Hence \(G_{\rm mod}/K\cong\mathbb Z_2\) acts on the index set only by complementation \(r\mapsto\mathbb N\setminus r\). There is no continuous transformation of “sites”, no transitivity, and no homogeneous space of dimension \(\ge1\).

*Proof.* (1) \(g\) is a product of unitaries and antiunitaries fixing \(\Omega\). (2) follows from (1). (3) If unitary \(k\) fixes \(\Omega\) and \(kM_rk^{-1}=M_r\), then \(kS_rk^{-1}=S_r\) and uniqueness of the polar decomposition gives \(kJ_rk^{-1}=J_r\), \(k\Delta_rk^{-1}=\Delta_r\); for antiunitary \(k\), \(k\Delta_r^{it}k^{-1}=\Delta_r^{-it}\). Hence unitary \(k\in K\) commutes with every generator. (4) Each factor algebra \(M_{d}\otimes1\) or \(1\otimes M_d\) is standard for \(\Omega_k\), with common conjugation \(J_k\) (\(J_{M'}=J_M\)) and modular group \(\rho_k^{it}\otimes\rho_k^{-it}\) or its inverse. Modular objects of tensor products factorize. \(\operatorname{Ad}J\) maps \(M_r\) to \(M_r'=M_{\mathbb N\setminus r}\), and product modular groups preserve each \(M_{r'}\). ∎

Points cannot be recovered as intersections of local algebras: in AQFT \(\bigcap_{O\ni x}\mathcal A(O)=\mathbb C1\) for every point (all points give the same algebra) **[L*]**. Summers–White instead obtain points of absolute geometry from involutions in the modular group; they impose the group axioms A.1–A.6 on \(J\) as a hypothesis (inspected, see D-ledger).

### Theorem D.4 (finite-dimensional no-go) [P]

If \(\dim\mathcal H<\infty\) and \(N\subset M\) have a common cyclic separating vector, then \(N=M\).

*Proof.* \(x\mapsto x\Omega\) is injective on \(M\) (separating), so \(\dim M\le\dim\mathcal H\); \(N\Omega=\mathcal H\) (cyclic) gives \(\dim N\ge\dim\mathcal H\). Hence \(\dim N\ge\dim M\ge\dim N\). ∎

### Theorem D.5 (state-preserving expectations obstruct proper common-standard inclusions) [P]

If \(\Omega\) is cyclic for \(N\subset M\), separating for \(M\), and \(\mathcal E:M\to N\) is a conditional expectation with \(\omega\circ\mathcal E=\omega\) (\(\omega=\langle\Omega,\cdot\,\Omega\rangle\)), then \(N=M\).

*Proof.* For \(x\in M,n\in N\): \(\langle n\Omega,(x-\mathcal E(x))\Omega\rangle=\omega(n^*x)-\omega(n^*\mathcal E(x))=\omega(n^*x)-\omega(\mathcal E(n^*x))=0\). Hence \((x-\mathcal E(x))\Omega\perp\overline{N\Omega}=\mathcal H\), so \(x=\mathcal E(x)\) by separation. ∎

By Takesaki's theorem **[L*]** (existence of an \(\omega\)-preserving normal expectation iff \(N\) is \(\sigma^\omega\)-invariant), D.5 says: a modular-invariant proper subalgebra cannot share the cyclic vector. This is the WP4/WP6 obstruction in its general form.

### Theorem D.6 (no bounded dilation generator) [P]

If \(P\) is bounded and \(\Delta^{it}P\Delta^{-it}=e^{-2\pi t}P\) for all \(t\), then \(P=0\).

*Proof.* \(\Vert P\Vert=e^{-2\pi t}\Vert P\Vert\) for all \(t\). ∎

### Theorem D.7 (a proper hsm inclusion with non-standard relative commutant) [P]

Let \((N_0\subset M_0,\Omega_0)\) be a standard hsm inclusion on \(\mathcal H_0\) (e.g. \(\mathcal A((1,\infty))\subset\mathcal A((0,\infty))\) for the U(1)-current net). Let \(R\) be a factor on \(\mathcal K\), \(\dim\mathcal K>1\), with cyclic separating \(\xi\). Put \(N=N_0\bar\otimes R\), \(M=M_0\bar\otimes R\), \(\Omega=\Omega_0\otimes\xi\). Then \((N\subset M,\Omega)\) is a proper common-standard hsm inclusion, and
\[
N'\cap M=(N_0'\cap M_0)\otimes\mathbb C1,\qquad
\overline{(N'\cap M)\Omega}=\overline{(N_0'\cap M_0)\Omega_0}\otimes\mathbb C\xi\ne\mathcal H_0\otimes\mathcal K .
\]

*Proof.* Cyclicity and separation hold for tensor products. \(\Delta_M=\Delta_{M_0}\otimes\Delta_R\), so \(\Delta_M^{it}N\Delta_M^{-it}=(\Delta_{M_0}^{it}N_0\Delta_{M_0}^{-it})\bar\otimes\sigma^R_t(R)\subset N\) for \(t\le0\), and \(N\ne M\). Tomita's commutation theorem gives \(N'=N_0'\bar\otimes R'\). For any von Neumann algebras \(A,B\) on \(\mathcal K\), \((B(\mathcal H_0)\bar\otimes A)\cap(B(\mathcal H_0)\bar\otimes B)=B(\mathcal H_0)\bar\otimes(A\cap B)\) (take commutants: \((\mathbb C\otimes A')\vee(\mathbb C\otimes B')=\mathbb C\otimes(A'\vee B')\), then apply the commutation theorem again). Since \(N'\cap M\subset(B(\mathcal H_0)\bar\otimes R')\cap(B(\mathcal H_0)\bar\otimes R)=B(\mathcal H_0)\otimes(R\cap R')=B(\mathcal H_0)\otimes\mathbb C1\), each \(X\in N'\cap M\) is \(Y\otimes1\). Slicing with a normal state of \(R\) or \(R'\) gives \(Y\in M_0\) and \(Y\in N_0'\). The converse inclusion is clear. ∎

*Interpretation.* A global factor \(R\) present in every operational region (a non-localizable “spectator”) preserves every hsm and modular-scaling property but destroys bounded localization. GLW's standardness condition is exactly what excludes it. Lechner–Scotford's deformed inclusions show that even \(N'\cap M=\mathbb C\) occurs (inspected in WP13).

### D5 — gauge reduction and localization

Throughout D.8–D.14 the \(G\)-invariant algebras \(\mathcal M\) are von Neumann algebras with \(U(g)\mathcal MU(g)^*=\mathcal M\).

**Lemma D.8 (vacuum-sector restriction).** [P]

(a) If \(\Omega\) is cyclic for \(\mathcal M\), then \(\overline{\mathcal M^G\Omega}=\mathcal H_0\).
(b) If \(\Omega\) is separating for \(\mathcal M\), then \(\pi:\mathcal M^G\to B(\mathcal H_0)\), \(X\mapsto X|_{\mathcal H_0}\), is an injective normal *-homomorphism, hence an isomorphism onto a von Neumann algebra.
(c) If \(\Omega\) is cyclic and separating for \(\mathcal M\), then \(\Omega\) is cyclic and separating for \(\mathcal M^G|_{\mathcal H_0}\), \(J=J_{\mathcal M}|_{\mathcal H_0}\), \(\Delta=\Delta_{\mathcal M}|_{\mathcal H_0}\), and
\[
\bigl(\mathcal M^G|_{\mathcal H_0}\bigr)'=(\mathcal M')^G|_{\mathcal H_0}\qquad(\text{commutant in }B(\mathcal H_0)).
\]
On \(\mathcal H\) itself, \((\mathcal M^G)'\supsetneq(\mathcal M')^G\) in general (it contains \(U(G)\)).

*Proof.* (a) \(E(x)\Omega=\int U(g)xU(g)^*\Omega\,dg=P_0x\Omega\); apply \(P_0\) to the dense set \(\mathcal M\Omega\). (b) \(X\in\mathcal M^G\) commutes with \(U(G)\), hence with \(P_0\), so \(\pi\) is a normal *-homomorphism; if \(X|_{\mathcal H_0}=0\) then \(X\Omega=0\), so \(X=0\). (c) \(U(g)\) fixes \(\Omega\) and normalizes \(\mathcal M\), so \(U(g)S_{\mathcal M}U(g)^*=S_{\mathcal M}\); hence \(U(g)\) and \(P_0\) commute with \(J_{\mathcal M}\) and \(\Delta_{\mathcal M}\). For \(x\in\mathcal M\), \(S_{\mathcal M}P_0x\Omega=S_{\mathcal M}E(x)\Omega=E(x^*)\Omega=P_0S_{\mathcal M}x\Omega\). Since \(\mathcal M\Omega\) is a core, the Tomita operator of \(\mathcal M^G|_{\mathcal H_0}\) is \(S_{\mathcal M}|_{\mathcal H_0}\), and polar decomposition restricts. Tomita's theorem on \(\mathcal H_0\) gives \((\mathcal M^G|)'=J\mathcal M^G|J=(J_{\mathcal M}\mathcal M^GJ_{\mathcal M})|=((J_{\mathcal M}\mathcal MJ_{\mathcal M})^G)|=(\mathcal M')^G|\), using that \(J_{\mathcal M}\) commutes with \(U(G)\). The last claim: \(U(G)\subset(\mathcal M^G)'\), but \(U(g)\notin\mathcal M'\) when \(G\) acts nontrivially on \(\mathcal M\). ∎

**Proposition D.9 (intersections and restriction).** [P] \((\mathcal M_1\cap\mathcal M_2)^G=\mathcal M_1^G\cap\mathcal M_2^G\) always. If \(\Omega\) is separating for \(\mathcal M_1\vee\mathcal M_2\), then \((\mathcal M_1\cap\mathcal M_2)^G|_{\mathcal H_0}=\mathcal M_1^G|_{\mathcal H_0}\cap\mathcal M_2^G|_{\mathcal H_0}\). Without that separation the right side can be larger. On the chiral line, \(\mathcal M_1=\mathcal F((0,\infty))\), \(\mathcal M_2=\mathcal F((-\infty,1))\) have join \(\mathcal F(\mathbb R)\); for a non-strongly-additive neutral net the right side is the dual-net algebra \(\widehat{\mathcal A}((0,1))\supsetneq\mathcal A((0,1))\).

*Proof.* The first identity is trivial. If \(X_k\in\mathcal M_k^G\) have equal restrictions, then \(X_1\Omega=X_2\Omega\) with \(X_1-X_2\in\mathcal M_1\vee\mathcal M_2\), so \(X_1=X_2\). The chiral statement is D.10 below combined with GLW Lemma 1.3. ∎

**Theorem D.10 (twisted field duality ⇒ ordinary neutral duality).** [P; classical content DHR/DR, L* for the original] Let \(R\mapsto\mathcal F(R)\) be a \(G\)-covariant (graded-)local net with \(\Omega\) cyclic and separating for \(\mathcal F(R)\), let \(\gamma\in G\) be central, and suppose twisted duality \(\mathcal F(R)'=Z\mathcal F(R')Z^*\) holds, where \(\mathcal F(R')\) is the algebra assigned to the causal complement. Put \(\mathcal A(X):=\mathcal F(X)^G|_{\mathcal H_0}\). Then
\[
\mathcal A(R)'=\mathcal A(R')\qquad(\text{ordinary commutant on }\mathcal H_0).
\]

*Proof.* \(Z\) commutes with \(U(G)\) because \(\gamma\) is central; elements of \(\mathcal F(R')^G\) are even, so \(\operatorname{Ad}Z\) fixes them. Hence \((\mathcal F(R)')^G=(Z\mathcal F(R')Z^*)^G=\mathcal F(R')^G\). Lemma D.8(c) gives \(\mathcal A(R)'=(\mathcal F(R)')^G|=\mathcal F(R')^G|\). ∎

The subtlety is that \(\mathcal F(R')^G\) may be strictly larger than the algebra generated by neutral operators localized in the components of \(R'\). This is the content of D.11.

**Theorem D.11 (operational versus ordinary-commutant modular localization).** [P] Let \(D=W_1\cap W_2'\), with causal complement \(D'=W_1'\cup W_2\) (in 1+1: the left and right spacelike wedges of the diamond). Assume twisted duality for \(W_1',W_2,D\) with \(\mathcal F(D')=\mathcal F(W_1')\vee\mathcal F(W_2)\), and Reeh–Schlieder for \(W_1',W_2,D\). Define the operational neutral algebra \(\mathcal A_{\rm op}(D)=\mathcal F(D)^G|_{\mathcal H_0}\) and the ordinary modular relative commutant of separately neutral wedge algebras
\[
\mathcal A^{\rm ord}_{\rm mod}(D)=\mathcal A(W_1)\cap\mathcal A(W_2)'\quad\text{on }\mathcal H_0 .
\]
Then \(\mathcal A_{\rm op}(D)\subset\mathcal A^{\rm ord}_{\rm mod}(D)\), with equality iff
\[
\textbf{(N-gen)}\qquad \mathcal F(W_1')^G\vee\mathcal F(W_2)^G=\bigl(\mathcal F(W_1')\vee\mathcal F(W_2)\bigr)^G .
\]

*Proof.* Put \(\mathcal M=\mathcal F(W_1')\vee\mathcal F(W_2)\). It is \(G\)-invariant, has \(\Omega\) cyclic (it contains \(\mathcal F(W_2)\)), and \(\Omega\) is separating because \(Z^*\mathcal F(D)Z\subset\mathcal M'\) (twisted locality) and \(\mathcal F(D)\Omega\) is dense. By D.10, \(\mathcal A(W_2)'=\mathcal A(W_2')\) and \(\mathcal A(W_1)=\mathcal A(W_1')'\), so \(\mathcal A^{\rm ord}_{\rm mod}(D)=(\mathcal A(W_1')\vee\mathcal A(W_2))'\). Twisted duality for \(D\) gives \(\mathcal M'=Z^*\mathcal F(D)Z\), so by D.8(c) and evenness \(\mathcal A_{\rm op}(D)=((\mathcal M')^G)|=((\mathcal M^G)|)'\). Since \(\mathcal F(W_1')^G\vee\mathcal F(W_2)^G\subset\mathcal M^G\), the inclusion follows. By D.8(b), \(\pi\) is injective and normal on \(\mathcal M^G\), so \(\pi(\mathcal F(W_1')^G\vee\mathcal F(W_2)^G)=\mathcal A(W_1')\vee\mathcal A(W_2)\). Equality of the commutants on \(\mathcal H_0\) is therefore equivalent (bicommutant theorem and injectivity of \(\pi\)) to (N-gen). ∎

**Theorem D.11′ (transporter criterion, abelian \(G\)).** [P] Write \(W_l=W_1'\), \(W_r=W_2\). Suppose every spectral subspace \(\mathcal F(W_l)^{(\chi)},\mathcal F(W_r)^{(\chi)}\) (\(\chi\in\widehat G\) occurring) contains an isometry. Then (N-gen) holds iff for each occurring \(\chi\) there are isometries \(V_l\in\mathcal F(W_l)^{(\chi)}\), \(V_r\in\mathcal F(W_r)^{(\chi)}\) with
\[
V_lV_r^*\in\mathcal F(W_l)^G\vee\mathcal F(W_r)^G .
\]

*Proof.* (⇒) \(V_lV_r^*\) is \(G\)-invariant and lies in \(\mathcal M\). (⇐) Finite-charge elements are \(\sigma\)-weakly dense in each wedge algebra (Fourier/Fejér means of the compact abelian action). Graded locality makes every word in \(\mathcal F(W_l)\cup\mathcal F(W_r)\) a signed product \(xy\), so the span of \(\{xy\}\) with finite-charge \(x\in\mathcal F(W_l),y\in\mathcal F(W_r)\) is \(\sigma\)-weakly dense in \(\mathcal M\); the normal expectation \(E\) maps it onto a dense subset of \(\mathcal M^G\). Now \(E(xy)=\sum_\chi x^{(\chi)}y^{(\bar\chi)}\) and
\[
x^{(\chi)}y^{(\bar\chi)}=\bigl(x^{(\chi)}V_l^*\bigr)\,\bigl(V_lV_r^*\bigr)\,\bigl(V_ry^{(\bar\chi)}\bigr),
\]
using \(V_l^*V_l=1=V_r^*V_r\). The outer factors are neutral elements of \(\mathcal F(W_l)\) and \(\mathcal F(W_r)\); the middle factor is in \(\mathcal G:=\mathcal F(W_l)^G\vee\mathcal F(W_r)^G\) by hypothesis. Hence a dense subset of \(\mathcal M^G\) lies in \(\mathcal G\). ∎

Isometries exist, for instance, when the wedge fixed-point algebras are type III factors and each spectral subspace contains a nonzero partial isometry \(w\). Then \(w^*w\in\mathcal F(W)^G\) is equivalent to \(1\) through a neutral partial isometry \(v\), and \(wv\) is an isometry of the same charge.

**Corollary D.12 (massive 1+1: strict inclusion).** [P; agrees with Müger RMP 10 (1998) §1, §6, inspected] If the split property holds for \(W_l,W_r\), so that \(\mathcal M\cong\mathcal F(W_l)\hat\otimes\mathcal F(W_r)\) spatially, and both wedge algebras contain nonzero elements of some charge \(\chi\ne1\) and \(\bar\chi\), then (N-gen) fails and \(\mathcal A_{\rm op}(D)\subsetneq\mathcal A^{\rm ord}_{\rm mod}(D)\).

*Proof.* \(\alpha_g\hat\otimes\mathrm{id}\) is a well-defined automorphism of the tensor product (\(\alpha_g\) is even). It fixes \(\mathcal G\) but multiplies \(xy\) (\(x\in\mathcal F(W_l)^{(\chi)},y\in\mathcal F(W_r)^{(\bar\chi)}\), \(x\otimes y\ne0\)) by \(\chi(g)\), so \(xy\in\mathcal M^G\setminus\mathcal G\). Then D.11 gives strictness. ∎

Müger's description agrees: the dual net \(R(W_{LO})\cap R(W_{RO})\) is obtained by adjoining wedge-localized disorder operators, which commute with both separately neutral wedge algebras but not with transporters.

**Corollary D.13 (conformal 1+1: equality).** [P/C] Let \(\mathcal F=\mathcal F_u\hat\otimes\mathcal F_v\) be a graded tensor product of Möbius-covariant Fermi nets, \(G\) abelian compact acting diagonally, twisted duality for wedges and diamonds, and isometries as in D.11′. Assume (T\(\infty\)): for one chirality (say \(v\)) and each occurring charge \(\chi\) there are isometries \(V_>\in\mathcal F_v(J_>)^{(\chi)}\), \(V_<\in\mathcal F_v(J_<)^{(\chi)}\) with \(V_>V_<^*\in\mathcal F_v(J_>)^G\vee\mathcal F_v(J_<)^G\), where \(J_>,J_<\) are the two half-lines complementary to the diamond's \(v\)-interval (adjacent at \(\infty\) on the circle). Then (N-gen) holds, hence \(\mathcal A_{\rm op}(D)=\mathcal A(W_1)\cap\mathcal A(W_2)'\) on \(\mathcal H_0\).

*Proof.* \(W_l=W_1'\) has \(v\)-range \(J_>\) and \(W_r=W_2\) has \(v\)-range \(J_<\), so \(V_>\in\mathcal F(W_l)\), \(V_<\in\mathcal F(W_r)\), and \(\mathcal F_v(J_\gtrless)^G\subset\mathcal F(W_{l/r})^G\). Apply D.11′. ∎

**Lemma D.13a (strong additivity of the U(1)-current net).** [P sketch, standard; L* for the one-particle facts] The U(1)-current net is the second quantization \(I\mapsto R(K(I))\) of the standard subspaces \(K(I)=\overline{C_c^\infty(I,\mathbb R)}\) in the one-particle norm \(\Vert f\Vert^2=c\int_0^\infty p|\hat f(p)|^2dp\) (homogeneous \(H^{1/2}\)). Araki's lattice isomorphism (inspected through Guido's lecture notes, Thm 2.7) gives \(R(K_1)\vee R(K_2)=R(\overline{K_1+K_2})\). Strong additivity therefore reduces to density of \(C_c^\infty(I\setminus\{x\})\) in \(K(I)\). This holds because a point has zero \(H^{1/2}\)-capacity in one dimension. Logarithmic cutoffs \(\chi_\epsilon\) (equal to 1 near \(x\)) have \(\Vert\chi_\epsilon\Vert_{\dot H^{1/2}}\to0\), and multiplication by a fixed \(f\in C_c^\infty\) is bounded on \(\dot H^{1/2}\) up to lower-order terms, so \(f(1-\chi_\epsilon)\to f\).

**Corollary D.14 (WP14's limiting net: ordinary-commutant observable localization).** [P/C] In WP14's limiting 1+1 net (two chiralities × two complex flavors, diagonal U(1), Hardy/Fock vacuum):
\[
\mathcal A_{\rm op}(D)=\mathcal A(W_1)\cap\mathcal A(W_2)'\quad\text{and}\quad\mathcal A(W)'=\mathcal A(W')\qquad\text{on }\mathcal H_0 ,
\]
where \(\mathcal A(W)=\mathcal F(W)^{U(1)}|_{\mathcal H_0}\) are the separately neutral wedge algebras.

*Proof.* (i) Twisted duality for wedges and diamonds: \(\mathcal F(X)=M(q(X))\) is the CAR algebra of the one-particle subspace \(q(X)=L^2(I)\oplus L^2(J)\) (all flavors). Since \(q(X)^\perp=q(X')\), Baumgärtel–Jurke–Lledó's twisted duality (any Fock representation, closed \(\Gamma\)-invariant subspaces; inspected) applies. (ii) Isometries: flavor-2 \(v\)-fields on a half-line give partial isometries \(\psi(f)\), \(\Vert f\Vert=1\), of charge 1. Their initial projections lie in the flavor-2 U(1)-fixed half-line algebra, a type III factor (a local algebra of the current net, **[L*]**), so charge-\(q\) isometries exist. The same holds for every flavor and chirality. (iii) (T\(\infty\)): the flavor-2 fixed-point net restricted to its charge-zero subspace is the U(1)-current net. The charge-zero sector is the current's vacuum module (boson–fermion correspondence **[L*]**), and a Möbius subnet with cyclic vacuum on the same space coincides with the net by D.5 and Takesaki's theorem **[L*]**. Lemma D.13a gives strong additivity at \(\infty\) on \(\mathcal H^{(0)}_{v,2}\). By D.8(b) the restriction is an isomorphism of the flavor-2 fixed-point algebras on the whole flavor-2 Fock space, so strong additivity holds there as well. Hence \(V_>V_<^*\in\mathcal F_{v,2}(J')^{U(1)}=\mathcal F_{v,2}(J_>)^{U(1)}\vee\mathcal F_{v,2}(J_<)^{U(1)}\), and these algebras lie in \(\mathcal F_v(J_\gtrless)^G\) because the diagonal U(1) acts on flavor-2 fields as the flavor-2 U(1). Apply D.13. The wedge identity is D.10. ∎

*Status.* D.14 removes WP14's stated qualification (“the ordinary-commutant formula for the whole globally neutral two-chirality net is not asserted”), conditional only on the flagged standard facts **[L*]**. Its mechanism is specific to the conformal limit: the complement components of a 1+1 diamond touch at the conformal point at infinity in each chirality. D.12 shows that a split (massive) theory with the same gauge structure fails.

### D6 — modular scaling

**Imported (WP15B Theorem B.1, WP14C Prop. C.2).** If \(0\le C_a\le1\) converge strongly to \(C\) with \(\ker C=\ker(1-C)=0\), then \(F_s(C_a)\to F_s(C)\) strongly, uniformly for \(s\) in compact sets, where \(F_s(z)=\exp[-is\log((1-z)/z)]\). Arbitrary bounded endpoint assignments are allowed in the cutoffs, and no uniform gap is needed.

**Proposition D.15 (endpoint atoms cannot be omitted).** [P] On \(\mathfrak h=\mathbb C\), \(C_a=1/a\to C=0\) strongly, but \(F_s(C_a)=e^{-is\log(a-1)}\) has no limit as \(a\to\infty\) for \(s\ne0\). The same holds for \(C_a=1-1/a\).

**Proposition D.16 (stability of Borchers data under limits).** [P] Let \((N_a\subset M_a,\Omega_a)\) be hsm with translation groups \(U_a\). Suppose \(\Delta_{M_a}^{it}\to\Delta_M^{it}\) and \(\Delta_{N_a}^{it}\to\Delta_N^{it}\) strongly, uniformly on compacts. Then \(U_a(s)\to V(s)\) strongly for every \(s\), and \(V\) is a strongly continuous unitary group with positive generator. If the limit pair is common-standard and hsm, \(V\) is its D.1 translation group.

*Proof.* \(U_a(e^{2\pi t}-1)=\Delta_{M_a}^{-it}\Delta_{N_a}^{it}\), and products of strongly convergent unitaries converge strongly; this defines \(V\) on \((-1,\infty)\), and the group law extends it to all \(s\). Positive-definite functions \(s\mapsto\langle\psi,U_a(s)\psi\rangle\) have spectral measures on \([0,\infty)\); their limits are positive definite with spectral measure on the closed set \([0,\infty)\) (Bochner, weak convergence). Strong continuity of \(V\) on \((-1,\infty)\) follows from uniformity on compacts. The last sentence is D.1's uniqueness via \(\Delta_M^{-it}\Delta_N^{it}=V(e^{2\pi t}-1)\). ∎

D.16 does **not** make finite regulators hsm (D.4) and does not control conjugations or relative commutants (WP15B §B6; D.7).

---

## Part E — operational–modular equivalence

### Theorem E.1 (weak reconstruction is cheap) [P]

If \(\mathcal A_{\rm op}\) is isotone and operationally local, and \(D=H_1\cap H_2^\perp\) for operational half-regions \(H_2\subset H_1\), then \(\mathcal A_{\rm op}(D)\subset\mathcal A_{\rm op}(H_1)\cap\mathcal A_{\rm op}(H_2)'=:\mathcal A_{\rm mod}(D)\).

*Proof.* Isotony gives \(\mathcal A_{\rm op}(D)\subset\mathcal A_{\rm op}(H_1)\); locality gives commutation with \(\mathcal A_{\rm op}(H_2)\). ∎

### Theorem E.2 (chiral operational–modular equivalence) [P assembling L]

Hypotheses on an operational null ray:
- (E1) the operational order on the ray is order-isomorphic to \((\mathbb R,\le)\); \(I\mapsto\mathcal A_{\rm op}(I)\) is defined for open intervals and half-lines, isotone and local (disjoint ⇒ commuting);
- (E2) homogeneity: unitaries \(T(a)\), \(T(a)\Omega=\Omega\), \(T(a)\mathcal A_{\rm op}(I)T(a)^*=\mathcal A_{\rm op}(I+a)\);
- (E3) spectrum condition: the generator of \(T\) is positive;
- (E4) Reeh–Schlieder: \(\Omega\) is cyclic for every \(\mathcal A_{\rm op}(I)\), \(I\) bounded;
- (E5) interval completeness: \(\mathcal A_{\rm op}((a,b))=\mathcal A_{\rm op}((a,\infty))\cap\mathcal A_{\rm op}((b,\infty))'\) for all \(a<b\).

Let \(M=\mathcal A_{\rm op}((0,\infty))\) and \(N=\mathcal A_{\rm op}((1,\infty))\). Then:
1. \((N\subset M,\Omega)\) is a standard hsm inclusion, and its D.1 translations equal \(T\);
2. the net \(\mathcal A_{\rm mod}\) reconstructed from \((N\subset M,\Omega)\) alone (GLW Cor. 1.7/1.9) equals \(\mathcal A_{\rm op}\) on every interval and half-line;
3. \(\mathcal A_{\rm op}\) extends uniquely to a strongly additive Möbius-covariant net on \(S^1\) whose positive-energy \(\widetilde{PSL}(2,\mathbb R)\) representation is generated by modular groups (Möbius covariance is reconstructed, not assumed);
4. for every interval, \(\Delta^{it}_{\mathcal A_{\rm op}(I)}=U(\delta_I(-2\pi t))\) (geometric modular action). On \(I=(a,b)\) the modular vector field in the ray coordinate is \(2\pi(x-a)(b-x)/(b-a)\,\partial_x\).

Without (E5): \(\mathcal A_{\rm op}(I)\subset\mathcal A_{\rm mod}(I)=\widehat{\mathcal A}_{\rm op}(I)\) (dual net), with equality for all \(I\) iff \(\mathcal A_{\rm op}\) is half-line dual and strongly additive.

*Proof.* (1) Isotony and (E2) give \(T(a)MT(-a)\subset M\) for \(a\ge0\). With (E3), Borchers' theorem gives \(\Delta_M^{it}T(a)\Delta_M^{-it}=T(e^{-2\pi t}a)\), so \(\Delta_M^{it}N\Delta_M^{-it}=T(e^{-2\pi t})MT(-e^{-2\pi t})\subset N\) for \(t\le0\). (E4) and locality give \(\Omega\) cyclic for \(\mathcal A_{\rm op}((0,1))\subset N'\cap M\), so the inclusion is standard. \(T=U\) by D.2. (2) GLW Cor. 1.9 [L, inspected] identifies standard hsm inclusions, Borchers triples \((M,T,\Omega)\) with \(\Omega\) cyclic for \(T(1)MT(-1)'\cap M\), and strongly additive local conformal nets with \(\mathcal A((0,\infty))=M\), \(\mathcal A((1,\infty))=N\). In that net \(\mathcal A_{\rm mod}((a,b))=T(a)MT(-a)\cap T(b)M'T(-b)\) (GLW Lemma 1.3(iii) and covariance). By (E2) and (E5), \(\mathcal A_{\rm op}((a,b))=T(a)MT(-a)\cap(T(b)MT(-b))'\), which is the same algebra. Half-lines agree by (E2). (3) is GLW Thm 1.2/Cor 1.7. (4) is the Möbius-net BW property (BGL93 Thm 2.3 [L, inspected]; also GLW's modular prescription). The vector field is the generator of the interval-preserving dilations. Without (E5): locality and isotony give the inclusion (E.1), and GLW Lemma 1.3 / KLM [L] identify equality with strong additivity and half-line duality. ∎

*Necessity of hypotheses.* (E3): without positivity, a translation implementation \(T'=TV\) fails Borchers' relation (D.2 remark), and hsm can fail. (E4): the spectator construction D.7 keeps hsm but loses cyclicity of the relative commutant. (E5): non-strongly-additive Möbius nets exist (GLW §1 refs, e.g. derivative-current constructions), and for them \(\mathcal A_{\rm op}\subsetneq\mathcal A_{\rm mod}\). (E1): Theorem B.6 forbids a locally finite ray.

### Theorem E.3 (1+1 wedge/diamond version) [P assembling L]

Let the operational order be a 1+1 continuum with two null directions. Let \(T(x)\), \(x\in\mathbb R^2\), be operational translations with joint spectrum in the closed forward cone, and \(\Omega\) Reeh–Schlieder for diamonds. Let \(M=\mathcal A_{\rm op}(W_R)\) for the operational right wedge \(W_R\) (defined order-theoretically as the causal complement of a left half-line's causal completion). Then \((M,T,\Omega)\) is a two-dimensional Borchers triple. The modular group \(\Delta_M^{it}\) implements the boost \(\Lambda(-2\pi t)\) on translations [Borchers 1992 as used in BGL93 Lemma 2.1, L], so a positive-energy representation of \(\mathcal P_+^\uparrow(1+1)\) is reconstructed from \((M,T,\Omega)\). Define
\[
\mathcal A_{\rm mod}(D)=T(x)MT(-x)\cap\bigl(T(y)MT(-y)\bigr)'\qquad(D=(W_R+x)\cap(W_L+y)).
\]
Then \(\mathcal A_{\rm op}(D)\subset\mathcal A_{\rm mod}(D)\) always. Equality holds iff \(\mathcal A_{\rm op}\) has wedge duality and the diamond intersection property. In that case \(\mathcal A_{\rm op}\) is Poincaré covariant, with boosts acting geometrically on wedges and diamonds. Bounded-diamond modular flow is geometric if, in addition, \(\mathcal A_{\rm op}=\mathcal A_u\otimes\mathcal A_v\) is chiral-conformal, by E.2 in each null coordinate and BGL93 Thm 2.3. It is non-local for the free massive field (Saffary/Trebels, inspected), so it is not geometric in general.

*Proof.* Wedge isotony and covariance give \(T(x)MT(-x)\subset M\) for \(x\in\overline{W_R}\). Borchers' 2D theorem gives the boost relations. Wedge duality turns \((T(y)MT(-y))'\) into \(\mathcal A_{\rm op}(W_L+y)\), and the intersection property identifies \(\mathcal A_{\rm op}(W_R+x)\cap\mathcal A_{\rm op}(W_L+y)\) with \(\mathcal A_{\rm op}(D)\). Covariance of diamonds follows by intersecting covariant wedges. ∎

### Theorem E.4 (conditional 3+1 theorem and the exact missing implication) [C]

Assume:
- (O4-1) a continuum operational phase with an operational wedge family \(\mathcal W_{\rm op}\) order-isomorphic to the Minkowski wedges with their complements;
- (O4-2) positive-energy operational translations (joint spectrum in \(\overline V_+\));
- (O4-3) Reeh–Schlieder;
- (O4-4) modular covariance: \(\Delta_W^{it}\mathcal A_{\rm op}(O)\Delta_W^{-it}=\mathcal A_{\rm op}(\Lambda_W(-2\pi t)O)\);
- (O4-5) wedge duality and \(\mathcal A_{\rm op}(D)=\bigcap_{W\supset D}\mathcal A_{\rm op}(W)\) for double cones;
- (O4-6) \(\Omega\) cyclic for \(\mathcal A_{\rm op}(D)\).

Then \(\mathcal A_{\rm op}(D)=\mathcal A_{\rm mod}(D):=\bigcap_{W\supset D}\mathcal A_{\rm op}(W)\) is nontrivial. The proper orthochronous Poincaré group is reconstructed from wedge modular groups and translations, the operational net is Poincaré covariant, and operational intervals are double cones. Double-cone modular flow is geometric if the net is conformally covariant (BGL93 Thm 2.3), where it is generated by \(\zeta_D\) (CHM Eq. 2.20, inspected in WP13).

**Missing implications (sharp).** (i) (O4-1)+(O4-2)+(O4-3) ⇏ (O4-4). BGL93 §3 gives a Poincaré-covariant net (projection of a \((d{+}1)\)-dimensional BW net) carrying a second covariant representation that violates BW. Morinelli gives massive modular-covariant nets violating BW (both inspected). (O4-4) is proved under Mund's massive particle hypotheses or conformal covariance, and is encoded algebraically by the Kähler–Wiesbrock modular-position axioms or the Summers–White group axioms. (ii) (O4-4) ⇏ (O4-6). Hsm and modular covariance do not imply nontrivial bounded intersections (D.7; Lechner–Scotford). (iii) (O4-1) is not derivable from locally finite orders (B.6).

*Proof.* Under (O4-4) the wedge modular unitaries implement boosts on the net. Together with translations they generate a Poincaré action, and Borchers' relations give the correct commutation with translations [L]. (O4-5)–(O4-6) give the equality and nontriviality. The conformal statement is BGL93. ∎

---

## Part F — spectral–modular compatibility

### Lemma F.1 (Euclidean-invariant length metrics) [P]

Let \(d\) be a metric on \(\mathbb R^n\) inducing the usual topology and invariant under translations (and, for \(n\ge2\), rotations; for \(n=1\), reflection). Then \(d(x,y)=f(|x-y|)\) with \(f\) subadditive. If \(d\) is a length metric, then \(d(x,y)=\kappa|x-y|\) with \(\kappa=\lim_{\delta\downarrow0}f(\delta)/\delta\in(0,\infty)\).

*Proof.* Invariance gives \(d(x,y)=f(|x-y|)\); collinear triangle inequalities give subadditivity, and \(f\) is continuous with \(f(0)=0\), \(f>0\) elsewhere. For subadditive \(f\), \(\lim_{\delta\downarrow0}f(\delta)/\delta=\sup_\delta f(\delta)/\delta=:\kappa\in(0,\infty]\) (Hille–Phillips **[L*]**). The \(d\)-length of a curve \(\gamma\) is \(\sup\sum f(|\Delta_k|)\ge(\kappa-\epsilon)\sum|\Delta_k|\) for fine partitions, so \(L_d(\gamma)\ge\kappa L_{\rm eucl}(\gamma)\ge\kappa|x-y|\). The straight segment has \(L_d=\kappa|x-y|\). If \(d\) is a length metric, \(d(x,y)=\kappa|x-y|<\infty\). ∎

The snowflake \(f(t)=\sqrt t\) is invariant and isometrically Hilbert-embeddable, but not a length metric (the code check C6 shows refined segment lengths \(\sqrt N\to\infty\)). Embeddability alone is therefore insufficient.

### Theorem F.2 (symmetry-covariant spectral–modular compatibility, flat phase) [P/C]

Assume:
- (F-a) modular reconstruction (E.2–E.4) has produced a flat Lorentzian structure with Poincaré group \(\mathcal P\) and a distinguished spatial section \(\Sigma\cong\mathbb R^n\) whose stabilizer contains the Euclidean group \(E(n)\). The flat metric is determined up to one constant: \(g_{\rm mod}\);
- (F-b) a resource structure \((\mathcal S,\oplus,\otimes,\preceq)\) with party labels in \(\Sigma\) (points or small regions), shared-label generators \(D_S(q)\), and for each \(g\in E(n)\) a preorder-preserving semiring automorphism \(\phi_g\) with \(\phi_g(D_S(q))=D_{gS}(q)\);
- (F-c) covariant selection: the physically selected spectral point satisfies \(F_\nu\circ\phi_g=F_\nu\);
- (F-d) the pairwise spectral distance \(d(x,y)=c\,p(\{x,y\})\) is a length metric inducing the manifold topology of \(\Sigma\).

Then \(h_{\rm spec}=\lambda^2g_{\rm mod}|_\Sigma\) with a single constant \(\lambda>0\). If moreover the whole Euclidean flat embeds isometrically in the compatible spectral space (the EG forced-width hypothesis), the multipartite prices are \(p(S)=V_1(\operatorname{conv}S)/V_1(\operatorname{conv}V)\) [EG, as recorded in WP-S2C].

*Proof.* \(F_\nu(D_{gS}(2))=F_\nu(\phi_gD_S(2))=F_\nu(D_S(2))\), so \(p(gS)=p(S)\) and \(d\) is \(E(n)\)-invariant. Apply Lemma F.1. ∎

*What makes (F-b)–(F-c) physical.* In a net with \(U(g)\mathcal A(O)U(g)^*=\mathcal A(gO)\) and \(U(g)\Omega=\Omega\), resources prepared from \(\Omega\) by operations localized in the parties' regions are mapped bijectively by \(\operatorname{Ad}U(g)\). If party factors are fixed covariantly (e.g. Doplicher–Longo canonical split type I factors, **[L*]**), this induces \(\phi_g\), and costs computed from \(g\)-invariant data are invariant. Non-covariant tariffs violate (F-c) and select different geometries for the same process (control 20).

### Proposition F.3 (what sections determine) [P]

Let \([g]\) be a conformal Lorentzian class on \(U\) and \(\{(\Sigma_\alpha,h_\alpha)\}\) spacelike sections with Riemannian metrics. There is \(g\in[g]\) with \(g|_{\Sigma_\alpha}=h_\alpha\) for all \(\alpha\) iff (a) \(h_\alpha\in[g]|_{\Sigma_\alpha}\) and (b) the conformal factors \(\Omega_\alpha^2=h_\alpha/\hat g|_{\Sigma_\alpha}\) agree on overlaps. Then \(g\) is unique on \(\bigcup_\alpha\Sigma_\alpha\) and arbitrary elsewhere; with one section, \(\Omega\) and \(\partial_n\Omega\) off \(\Sigma\) are free.

*Proof.* Write \(g=\Omega^2\hat g\); the conditions are exactly that a single function restricts to \(\Omega_\alpha\). ∎

---

## Part G — causal diamonds

### Theorem G.1 (identification and central slice) [P with L]

If the operational order is order-isomorphic to the causal order \(J\) of a distinguishing spacetime, then \(D_{\rm op}(p,q)=J^+(p)\cap J^-(q)\), and the identification is unique up to conformal isometry (Levichev/Malament). In Minkowski space with \(q-p\) timelike, \(\Sigma_D:=\{x\in D:\tau(p,x)=\tau(x,q)\}\) is the central ball of the rest frame of \(q-p\). This condition is invariant under constant rescaling of the metric but not under non-constant conformal factors. Arbitrary maximal antichains of \(D\) (achronal Cauchy surfaces of \(D\)) are not distinguished.

*Proof.* With \(p=(-\ell,0)\), \(q=(\ell,0)\): \(\tau(p,x)^2-\tau(x,q)^2=(t+\ell)^2-(\ell-t)^2=4\ell t\) (code check C4). ∎

### Theorem G.2 (diamond generator in the conformal phase) [P with L]

Under E.2 in both null coordinates (1+1), or conformal covariance in \(n{+}1\) dimensions (BGL93), the modular group of \(\mathcal A(D)\) is the conformal flow \(\Delta_D^{it}=U(\Lambda_D(-2\pi t))\) generated by
\[
\zeta_D=\frac{\ell^2-t^2-r^2}{2\ell}\,\partial_t-\frac{t\,x^i}{\ell}\,\partial_i,\qquad w_D=\zeta_D^t|_{t=0}=\frac{\ell^2-r^2}{2\ell}.
\]
*Proof (1+1).* With \(u=t-x\), \(v=t+x\) and chiral interval generators \((\ell^2-u^2)/(2\ell)\,\partial_u\), \((\ell^2-v^2)/(2\ell)\,\partial_v\), substitute \(\partial_u=\tfrac12(\partial_t-\partial_x)\), \(\partial_v=\tfrac12(\partial_t+\partial_x)\) (C4). In \(n{+}1\) dimensions this is the Hislop–Longo/CHM conformal flow [L]. ∎

### Theorem G.3 (curvature-adjoint compatibility) [P/C]

If F.2 and G.2 hold with \(n\ge2\), then in spectral units (\(\ell_s=\lambda\ell\)) the modular lapse satisfies \(DR^*_{h_{\rm spec}}w=\frac{n-1}{\ell_s}h_{\rm spec}\), \(w|_{\partial B}=0\), \(\partial_nw=-1\). Conversely (WP14D/WP15G G1) these equations force a ball and this lapse for bounded connected smooth flat domains. In \(n=1\), \(DR^*\equiv0\) and the statement is empty. In curved references the ball conclusion fails (exact curved cylinder, WP14D D4).

*Proof.* Flat \(h\): \(\operatorname{Ric}=0\), \(\operatorname{Hess}w=-h/\ell_s\), \(\Delta w=-n/\ell_s\) (C5). ∎

---

## Part H — realizations

### Proposition H.1 (relayed operational order of chiral-product nets is the Minkowski causal order) [P]

Let \(\mathcal A=\mathcal A_u\otimes\mathcal A_v\) with non-abelian factorial chiral local algebras. Take events to be small diamonds, the time grading to be supplied by the translation parameter, and direct influence \(O_1\to O_2\) (\(O_2\) later) to be \(\mathcal A(O_2)\not\subset\mathcal A(O_1)'\). Then direct influence holds iff \(O_1,O_2\) share a \(u\)-band or a \(v\)-band (C.5), so direct timelike influence is absent (Huygens). The relayed closure (B.3) is the causal order \(\{\Delta u\ge0,\Delta v\ge0\}\) (code check C7 on a null grid).

*Proof.* C.5 gives the direct relation; a causal pair is joined by one \(u\)-step followed by one \(v\)-step, and each step stays in the causal future. ∎

This is the model-independent origin of WP14's checkerboard rule \(\Delta t\ge|\Delta x|\): only light-ray links exist directly, and timelike reachability needs relays. Parity is a lattice artifact.

### Theorem H.2 (a bosonic realization different from WP14) [P/L]

The U(1)-current net \(\mathcal A_j\) (second quantization of the irreducible standard pair) and \(\mathcal A_j\otimes\mathcal A_j\) in 1+1 satisfy (E1)–(E5). Equivalently: positive energy, Reeh–Schlieder and Möbius covariance hold (standard **[L*]**), and strong additivity holds by D.13a, hence also half-line duality (GLW Lemma 1.3). Its operational order (H.1) is the 1+1 causal order. Its locality is ordinary (no grading), its relevant algebras are bosonic, and the gauge reduction of D5 is not needed. Hence E.2, E.3 and G.2 apply. It contains no Bell-source tariff, so F.2's hypotheses (F-b)–(F-d) are not verified for it.
