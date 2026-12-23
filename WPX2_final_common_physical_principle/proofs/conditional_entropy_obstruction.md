# Conditional entropy and purely geometric area: a full-factor obstruction

Classification: **D** proved mathematics; **P** supplied physical premise; **C** conditional physical application; **O** obstruction; **L** imported literature. This theorem is an analytical feasibility result (YT2). It is not a common physical realization and requires no numerical model.

## 1. Exact hypotheses and canonical interaction component

Let \(\mathcal H=\mathcal H_G\otimes\mathcal H_M\), with finite dimensions \(d_G,d_M\), the ordinary physical matrix trace and full support. Let
\[
\sigma=\frac{e^{-\beta H}}{\operatorname{Tr}e^{-\beta H}}>0,\qquad
\beta\in\mathbb R\text{ finite}.
\]
Take fixed Hermitian \(A=A_G\otimes I_M\) and \(V=V_G\otimes I_M\). Neither is defined through entropy. The physical preparation premise is the full affine tangent
\[
\mathcal T=\mathcal C^\perp,\qquad
\mathcal C=\operatorname{span}_{\mathbb R}\{I,H,V\},
\tag{1}
\]
in the real Hilbert space of Hermitian matrices with \(\langle X,Y\rangle=\operatorname{Tr}(XY)\). Dependent constraints are allowed; their span is what matters. The state/algebra comparison and trace are fixed.

The word *interaction* has an invariant algebraic meaning here. Decompose
\[
\operatorname{Herm}(\mathcal H)
=\mathbb RI\oplus
(\operatorname{Herm}_0G\otimes I_M)\oplus
(I_G\otimes\operatorname{Herm}_0M)\oplus
(\operatorname{Herm}_0G\otimes\operatorname{Herm}_0M),
\tag{2}
\]
an orthogonal real direct sum. The canonical interaction projection is
\[
H_{\rm int}
=H-\frac{\operatorname{Tr}_M H}{d_M}\otimes I_M
-I_G\otimes\frac{\operatorname{Tr}_G H}{d_G}
+\frac{\operatorname{Tr}H}{d_Gd_M}I.
\tag{3}
\]
It has both partial traces zero. Assume \(H_{\rm int}\ne0\). A term called an interaction in a Hamiltonian presentation is insufficient if its projection (3) vanishes.

Define \(\sigma_M=\operatorname{Tr}_G\sigma\), \(K_M=-\log\sigma_M\) and \(K_\sigma=-\log\sigma=\beta H+\log Z\,I\). Logs are natural.

## 2. Conditional first law and automatic compensation

**D.** For a normalized fixed-trace tangent \(X\),
\[
dS(G|M)_\sigma(X)
=\operatorname{Tr}X\left(K_\sigma-I_G\otimes K_M\right).
\tag{4}
\]
Indeed \(S(G|M)=S(\rho)-S(\rho_M)\), and differentiating each faithful entropy gives (4). No product-state premise is used.

Consequently
\[
dS(G|M)+dS_M=dS_{GM}
=\beta\,d\langle H\rangle=0
\quad\text{on }\mathcal T.
\tag{5}
\]
This compensation is an entropy identity plus the joint Gibbs first law. It does not imply an area response.

The marginal-sum version retains the exact correlation term:
\[
S_G+S_M=S_{GM}+I(G:M),\qquad
d(S_G+S_M)|_{\mathcal T}=dI(G:M)|_{\mathcal T}.
\tag{6}
\]
Replacing \(S_G\) by \(S_G-I(G:M)\) removes that term by definition. Its operational or gravitational significance remains a separate physical question.

## 3. Necessary and sufficient area criterion

**D/O — Theorem.** Under section 1, for any fixed real \(\eta\),
\[
dS(G|M)_\sigma(X)=\eta\,\operatorname{Tr}(AX)
\quad\forall X\in\mathcal T
\tag{7}
\]
holds **if and only if**
\[
\boxed{\quad
K_M\text{ is scalar},\qquad
\eta A_G\in\operatorname{span}_{\mathbb R}\{I_G,V_G\}.
\quad}
\tag{8}
\]
Equivalently the first condition is \(\sigma_M=I_M/d_M\).

**Proof.** By the finite-dimensional annihilator theorem, (7) is equivalent to
\[
K_\sigma-I_G\otimes K_M-\eta A\in\mathcal C.
\]
Since \(K_\sigma\in\mathcal C\), this is equivalent to
\[
I_G\otimes K_M+\eta A=aI+bH+cV
\tag{9}
\]
for real \(a,b,c\). Project (9) onto the last summand of (2). Its left side and \(I,V\) have zero component there, hence
\(0=bH_{\rm int}\). The nonzero interaction forces \(b=0\).

Now project onto the pure-matter traceless summand. It gives
\(K_M-\operatorname{Tr}(K_M)I_M/d_M=0\).
Projecting onto the pure-geometry summand gives
\(\eta A_G=cV_G+a'I_G\).
These are exactly (8).

Conversely, (8) makes \(I_G\otimes K_M+\eta A\) a member of \(\operatorname{span}\{I,V\}\subset\mathcal C\); reversing the steps proves (7). Normalization of \(\sigma_M=e^{-K_M}\) identifies its scalar value with \(I_M/d_M\). \(\square\)

**D/O — Nontrivial-response corollary.** If \(\eta\ne0\), (7) forces \(A_G=a'I_G+c'V_G\). Therefore every normalized fixed-volume tangent has \(dA=0\), even before imposing the energy constraint. No nonzero-\(\eta\) conditional-entropy area law on the full domain can support a nontrivial fixed-volume area direction.

Conversely, under the nonzero interaction hypothesis,
\[
A\notin\mathcal C
\quad\Longleftrightarrow\quad
A_G\notin\operatorname{span}\{I_G,V_G\}.
\tag{10}
\]
The forward implication is immediate; the reverse follows by projecting a purported \(A=aI+bH+cV\) onto interactions. Thus a genuine unconstrained area covector is precisely what the nonzero-\(\eta\) law excludes.

This is not a theorem that every interacting marginal is nonmaximally mixed. It classifies the exceptional maximally mixed case as well, and shows why that exception gives only a trivial nonzero-\(\eta\) area response.

## 4. Quantitative obstruction and an explicit positive tangent

**D — Proposition.** Put \(\mathcal D_0=\operatorname{span}\{I,V\}\), and define
\[
h=\Pi_{\mathcal D_0^\perp}H=h_{\rm loc}+H_{\rm int},
\qquad
b=\Pi_{\mathcal D_0^\perp}(I_G\otimes K_M+\eta A),
\tag{11}
\]
where \(h_{\rm loc}\) lies in the first three summands of (2). Then \(b\) is local and orthogonal to \(H_{\rm int}\). Because \(H_{\rm int}\ne0\), \(h\ne0\), and
\[
r_\eta=\Pi_{\mathcal T}(I_G\otimes K_M+\eta A)
=b-\frac{\langle b,h_{\rm loc}\rangle}
{\|h_{\rm loc}\|_2^2+\|H_{\rm int}\|_2^2}\,h.
\tag{12}
\]
The full conditional-area covector residual is \(-r_\eta\). Its exact squared norm and a lower bound are
\[
\boxed{\quad
\|r_\eta\|_2^2
=\|b\|_2^2-
\frac{\langle b,h_{\rm loc}\rangle^2}
{\|h_{\rm loc}\|_2^2+\|H_{\rm int}\|_2^2}
\ge
\frac{\|H_{\rm int}\|_2^2}
{\|h_{\rm loc}\|_2^2+\|H_{\rm int}\|_2^2}\,\|b\|_2^2 .
\quad}
\tag{13}
\]
More explicitly, with
\[
K_M^0=K_M-\frac{\operatorname{Tr}K_M}{d_M}I_M,\qquad
A_G^\perp=\Pi_{\operatorname{span}\{I_G,V_G\}^{\perp}}A_G,
\]
one has
\[
\|b\|_2^2=d_G\|K_M^0\|_2^2+\eta^2d_M\|A_G^\perp\|_2^2.
\tag{14}
\]

**Proof.** Orthogonality gives
\(\mathcal C=\mathcal D_0\oplus\operatorname{span}\{h\}\),
and \(\langle b,h\rangle=\langle b,h_{\rm loc}\rangle\).
Subtracting the projection onto \(h\) proves (12), and the Pythagorean identity gives the equality in (13). Cauchy–Schwarz on \(b,h_{\rm loc}\) gives its inequality. The pure-matter and pure-geometry terms of \(b=I_G\otimes K_M^0+\eta A_G^\perp\otimes I_M\) are orthogonal, proving (14). \(\square\)

If \(r_\eta\ne0\), choose
\[
X_\eta=-r_\eta/\|r_\eta\|_2.
\tag{15}
\]
Then \(X_\eta\in\mathcal T\), \(\|X_\eta\|_2=1\), and
\[
[dS(G|M)-\eta\,dA](X_\eta)=\|r_\eta\|_2>0.
\]
For \(|s|<\lambda_{\min}(\sigma)\), the affine states \(\sigma+sX_\eta\) are positive because \(\|X_\eta\|_{\rm op}\le1\); all affine budgets are exactly fixed. This proves density-state integrability. Native preparation access is an independent premise, not a consequence of positivity.

There is no uniform positive lower bound as \(H_{\rm int}\to0\), as \(\eta\to0\) with \(K_M^0=0\), or under arbitrary dimension/regulator changes. A continuum claim requires a physically chosen dual norm and scale-dependent response bounds; (13) alone is not an \(o(\ell^4)\) theorem.

## 5. Degenerate cases and exact limits of the conclusion

**D — \(\eta=0\).** Equation (7) holds iff \(\sigma_M\) is maximally mixed. No restriction on \(A_G\) then remains. This is vanishing conditional entropy derivative, not a nonzero entropy–area law.

**D — \(\beta=0\).** The reference is maximally mixed on the whole factor. The conditional first derivative is zero on every normalized tangent. With a nonzero interaction in the independently fixed energy budget, the theorem still says that \(\eta\ne0\) requires area affine in volume. No division by \(\beta\) occurs in the proof. Finite negative \(\beta\) also leaves the algebraic theorem intact. A zero-temperature limit can lose faithfulness and is outside the theorem.

**D — no genuine interaction.** If \(H_{\rm int}=0\), the coefficient of \(H\) in (9) need not vanish. The general annihilator criterion remains correct but condition (8) need not be necessary.

One exact six-dimensional counterexample demonstrates this exception, without proposing a principal physical model. Let
\[
H_G=\operatorname{diag}(0,1,3),\quad
H_M=\operatorname{diag}(0,2),\quad
V_G=\operatorname{diag}(1,1,2),\quad
A_G=H_G+I_G.
\]
Take \(H=H_G\otimes I+I\otimes H_M\), \(\beta>0\), and its product Gibbs state. Then the conditional gradient is \(K_G\otimes I\), so
\[
dS(G|M)=\beta\,dA
\]
on every normalized tangent. In the ordered basis
\((0,0),(0,1),(1,0),(1,1),(2,0),(2,1)\), the diagonal tangent
\[
X=\operatorname{diag}(-1/2,-1/2,1,0,0,0)
\]
has \(dE=dV=\operatorname{Tr}X=0\), but \(dA=1\). Faithfulness gives a positive two-sided interval. The volume observable is nonconstant and area is not affine in volume. This qualifies the interaction hypothesis; it supplies no independently selected geometric physics.

**C — more independent constraints.** With genuine physical budgets \(Q_a\), the exact test becomes
\(I\otimes K_M+\eta A\in\operatorname{span}\{I,H,V,Q_a\}\).
The interaction projection only gives
\(bH_{\rm int}+\sum_ac_a(Q_a)_{\rm int}=0\).
If the added interaction components can cancel \(H_{\rm int}\), the central step changes. Pure local additional budgets can also match otherwise forbidden local components. Every added budget needs independent physical provenance; defining one from the failed entropy gradient is circular.

**C — smaller physical preparation manifold.** Replace \(\mathcal C\) by the actual tangent annihilator. The full-domain necessity cannot be inferred on an unknown smaller manifold. Unitary motion of a passive Gibbs state and unconstrained state preparation are different domains; choosing an isospectral orbit is not a generic thermodynamic variation.

**C — nonfactor/gauge support.** A physical constrained subspace, direct-sum algebra or nonfactorizing geometry/matter split need not admit (2), or its compression can mix these components. The correct support, trace, algebra and maps must be derived first. Merely naming a system gauge invariant does not evade the theorem if the relevant physical support still has its full-factor hypotheses.

**C — moving maps, trace or observables.** Their derivatives contribute to entropy, area, energy and volume. Fixed-support (7) does not omit them by fiat; it applies only when they are absent. See the physical variation-domain certificate.

**C — nonlocal geometric observables.** If area or volume themselves have an interaction component, projecting (9) no longer forces \(b=0\). Such relational observables need independent measurement/reconstruction, not an entropy-designed definition.

**C — type III.** Ordinary density matrices, global product traces and Hilbert–Schmidt projections used here are not automatically available. A regulated or relative-entropy prescription must supply its own well-defined variation. The finite theorem is neither a theorem of impossibility nor a theorem of success for such algebras.

## 6. What this establishes for the new investigation

**D/O.** Automatic conditional compensation does not solve the independent area identification. Within the stated interacting full-factor class, a nonzero coefficient and nontrivial fixed-volume area response are incompatible. The quantitative bound locates the obstruction in independent matter modular structure and the area component not fixed by volume, filtered by the genuine interaction.

**C/H.** A physical boundary mechanism must therefore change at least one stated hypothesis for an independently motivated reason and then pass its actual entropy-covector test. A gauge label, edge register, state-merging analogy or continuum limit does not itself prove such a mechanism.

This is a new package-level characterization and feasibility theorem, not a historical-priority claim. It contributes YT2 without establishing Y0–Y6.

