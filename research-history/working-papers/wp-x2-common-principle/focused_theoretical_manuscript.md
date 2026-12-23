# Conditional Entropy and Area Response in Interacting Quantum Factors

*A focused theoretical manuscript from WPX2 — 28 November 2026*

## Abstract

Conditional entropy corrects the correlation term that prevents a sum of subsystem entropies from being stationary at an interacting Gibbs reference. This does not ensure a geometric area law. We characterize that law for a faithful finite bipartite Gibbs state with purely geometric area and volume observables and all variations preserving normalization, mean energy and mean volume. If the Hamiltonian has a nonzero canonical interaction component, the conditional-entropy area law holds on the full tangent if and only if the matter marginal is maximally mixed and the proposed area contribution is affine in volume. A nonzero entropy coefficient is therefore incompatible with nontrivial fixed-volume area response in this class. An exact projection formula gives a quantitative residual bound and explicit positive-state witnesses. The conclusion depends on the factorization, support, trace, comparison maps and preparation domain; it is not extended to gauge-constrained or type-III regional theories. We explain what a physical boundary prescription must establish to evade the result.

## 1. Compensation and the separate area question

For a finite bipartite state,
\[
S(G|M)=S_{GM}-S_M=S_G-I(G:M).
\]
At \(\sigma=Z^{-1}e^{-\beta H}\), the faithful entropy first law gives \(dS_{GM}=\beta dE\). Hence at fixed energy
\[
dS(G|M)+dS_M=0,
\qquad dS_G+dS_M=dI(G:M).
\tag{1}
\]
The first relation removes the marginal correlation defect exactly. It does not imply that the conditional contribution tracks an independently measured boundary area.

Conditional entropy has a separate operational meaning as the asymptotic net entanglement cost of state merging under its iid, communication and side-information assumptions. Negative values indicate entanglement gain in that task. This does not identify the task's registers with a gravitational boundary or its cost with area. [Horodecki, Oppenheim and Winter](https://arxiv.org/abs/quant-ph/0512247).

We ask a narrower mathematical question: when can \(dS(G|M)=\eta\,dA\) hold on the complete physical tangent of an interacting factor? The proposed \(A\) is specified independently of entropy.

## 2. Fixed physical data

Let \(\mathcal H=\mathcal H_G\otimes\mathcal H_M\) have finite dimensions \(d_G,d_M\), ordinary matrix trace, full support and a faithful Gibbs state at finite real \(\beta\). Let
\[
A=A_G\otimes I_M,\qquad V=V_G\otimes I_M,
\]
with fixed Hermitian \(A_G,V_G\). The tangent is the full real Hermitian space
\[
\mathcal T=\mathcal C^\perp,\qquad
\mathcal C=\operatorname{span}_{\mathbb R}\{I,H,V\},
\tag{2}
\]
under \(\langle X,Y\rangle=\operatorname{Tr}(XY)\). Algebra identifications, observables and trace do not vary. Equation (2) is a preparation-domain assumption, not a controllability theorem.

Use the orthogonal decomposition into scalar, pure geometry, pure matter and doubly traceless interaction operators. The canonical interaction is
\[
H_{\rm int}=H-\frac{\operatorname{Tr}_M H}{d_M}\otimes I_M
-I_G\otimes\frac{\operatorname{Tr}_G H}{d_G}
+\frac{\operatorname{Tr}H}{d_Gd_M}I.
\tag{3}
\]
Assume \(H_{\rm int}\ne0\). This condition is independent of a convenient Hamiltonian decomposition: labeling a local term an interaction does not satisfy it.

Write \(K_M=-\log\sigma_M\) and \(K_\sigma=\beta H+\log Z\,I\). All entropies use natural logarithms.

## 3. Exact area-law characterization

**Theorem 1.** Under section 2, for any real constant \(\eta\),
\[
dS(G|M)_\sigma(X)=\eta\operatorname{Tr}(AX)
\quad\hbox{for every }X\in\mathcal T
\tag{4}
\]
if and only if
\[
\sigma_M=I_M/d_M,
\qquad
\eta A_G\in\operatorname{span}_{\mathbb R}\{I_G,V_G\}.
\tag{5}
\]

**Proof.** Differentiating the two faithful entropies gives
\[
dS(G|M)_\sigma(X)
=\operatorname{Tr}X(K_\sigma-I_G\otimes K_M).
\]
Since \(K_\sigma\in\mathcal C\), the finite-dimensional annihilator criterion makes (4) equivalent to
\[
I_G\otimes K_M+\eta A=aI+bH+cV.
\tag{6}
\]
Projection onto the doubly traceless interaction space gives \(bH_{\rm int}=0\), hence \(b=0\). Projection onto the pure-matter traceless space then forces \(K_M\) to be scalar; normalization makes \(\sigma_M\) maximally mixed. The remaining geometry component is precisely the second condition in (5). Conversely, (5) places the left side of (6) in \(\operatorname{span}\{I,V\}\), proving (4). \(\square\)

**Corollary 1.** For \(\eta\ne0\), the area law forces \(A_G=aI_G+cV_G\). Consequently every normalized fixed-volume variation has \(dA=0\). Thus the law cannot coexist with a nontrivial fixed-volume area direction under these hypotheses.

The theorem includes exceptional interacting states with maximally mixed matter marginals. Those states do not restore a nonzero-coefficient, nontrivial area response. For \(\eta=0\), only the maximally mixed matter condition remains. At \(\beta=0\), the reference is maximally mixed, but a nonzero \(\eta\) still requires the trivial area response. No division by temperature is used.

## 4. A quantitative residual and constructive witnesses

Let \(\mathcal D_0=\operatorname{span}\{I,V\}\), and define
\[
h=\Pi_{\mathcal D_0^\perp}H=h_{\rm loc}+H_{\rm int},
\qquad
b=\Pi_{\mathcal D_0^\perp}(I_G\otimes K_M+\eta A).
\]
Here \(b\) is local and orthogonal to \(H_{\rm int}\). The projection of the negative conditional-area residual is
\[
r_\eta=b-\frac{\langle b,h_{\rm loc}\rangle}{\|h_{\rm loc}\|_2^2+\|H_{\rm int}\|_2^2}\,h.
\tag{7}
\]

**Theorem 2.** Its norm satisfies
\[
\|r_\eta\|_2^2
=\|b\|_2^2-\frac{\langle b,h_{\rm loc}\rangle^2}{\|h_{\rm loc}\|_2^2+\|H_{\rm int}\|_2^2}
\ge
\frac{\|H_{\rm int}\|_2^2}{\|h_{\rm loc}\|_2^2+\|H_{\rm int}\|_2^2}\,
\left(d_G\|K_M^0\|_2^2+\eta^2d_M\|A_G^\perp\|_2^2\right),
\tag{8}
\]
where \(K_M^0\) is the traceless part of \(K_M\) and \(A_G^\perp\) is the component of \(A_G\) orthogonal to \(I_G,V_G\).

**Proof.** Orthogonality gives \(\mathcal C=\mathcal D_0\oplus\operatorname{span}\{h\}\). Subtracting the projection onto \(h\) yields (7), and Pythagoras gives the equality in (8). Cauchy–Schwarz bounds its numerator by \(\|b\|_2^2\|h_{\rm loc}\|_2^2\). Finally
\[
b=I_G\otimes K_M^0+\eta A_G^\perp\otimes I_M
\]
is an orthogonal sum, yielding the displayed factors of \(d_G,d_M\). \(\square\)

When \(r_\eta\ne0\), choose \(X=-r_\eta/\|r_\eta\|_2\). It lies in \(\mathcal T\), has unit Hilbert–Schmidt norm, and produces conditional-area residual \(\|r_\eta\|_2\). Moreover \(\sigma+sX>0\) for \(|s|<\lambda_{\min}(\sigma)\), because \(\|X\|_{\rm op}\le1\). These are integrated admissible density states with exactly preserved affine budgets. Their synthesis by a specified apparatus is a further question.

The bound is not uniform as the interaction vanishes, under arbitrary dimension changes, or in an uncontrolled continuum limit. Its norm convention cannot be converted into a gravitational \(o(\ell^4)\) estimate without physical scaling data.

## 5. Why the hypotheses matter

The nonzero interaction assumption is essential. Consider the analytical qualification
\[
H_G=\operatorname{diag}(0,1,3),\quad H_M=\operatorname{diag}(0,2),
\quad V_G=\operatorname{diag}(1,1,2),\quad A_G=H_G+I_G,
\]
and \(H=H_G\otimes I+I\otimes H_M\). At its product Gibbs reference, \(dS(G|M)=\beta dA\) for every normalized tangent. In product-basis order, the diagonal vector
\[
X=\operatorname{diag}(-1/2,-1/2,1,0,0,0)
\]
has zero trace, energy and volume response but \(dA=1\). Faithfulness integrates this vector to positive states. This is a counterexample to dropping the interaction hypothesis, not an independently motivated geometric theory.

Additional physical charges, a smaller dynamically derived tangent, relational area operators with interaction components, moving regional comparisons, nonfactorizing support or a different statistical trace can invalidate specific steps of the proof. None guarantees a positive area law. The actual annihilator and entropy gradient must be recomputed. A constraint chosen to cancel a failed gradient is not an independent physical explanation.

For type-III local algebras, the ordinary factor entropy and Hilbert–Schmidt decomposition used here are not automatically defined. Split or relative-entropy methods require a consistent regional prescription and controlled comparisons. The theorem cannot be extrapolated to those systems merely by taking a formal infinite dimension.

## 6. Consequence for a boundary equilibrium principle

Physical gluing can determine centers, superselection sectors and accessible extensions. Their entropy can contain population, conditional-sector and physical extension terms. These terms must follow from an independently selected algebra and trace. A representation dimension, a state-merging cost or a central information operator is not automatically geometric area.

The result isolates the logical issue: joint Gibbs stationarity provides compensation, while a geometric first law requires a separate compatibility between the entropy covector, measured area and the physical tangent. In the interacting factor class considered here, the latter compatibility allows only a trivial fixed-volume area response. A successful boundary theory must therefore change at least one stated hypothesis for a physical reason and establish the new compatibility directly.

This manuscript reports a characterization proved within WPX2, with no historical-priority claim. It does not establish a common relativistic resource geometry, gravitational boundary entropy or Einstein dynamics. It supplies a sharp analytical feasibility test that prevents automatic conditional compensation from being mistaken for gravitational equilibrium.

## References and proof provenance

1. M. Horodecki, J. Oppenheim and A. Winter, [Quantum state merging and negative information](https://arxiv.org/abs/quant-ph/0512247), for the operational conditional-entropy task and its hypotheses.
2. H. Casini, M. Huerta and J. A. Rosabal, [Remarks on entanglement entropy for gauge fields](https://arxiv.org/abs/1312.1183), for dependence on the regional algebra and its center.
3. The complete WPX2 [proof supplement](proofs/conditional_entropy_obstruction.md) records all degenerate cases and support/domain qualifications; the [physical entropy ledger](physical_entropy_prescription_ledger.md) records the separately assessed boundary interpretations.
