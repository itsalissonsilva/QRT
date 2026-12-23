# Exterior completion and the orientation of a sewn quantum interface

There are two different operations at a boundary. Reversing a frame transformation takes a group representation to its dual. Changing which boundary observables the observer retains changes a conditional entropy. Both operations give signs. Only the second sign supplies an entropy balance.

## 1. What the relative transformation fixes

Take a finite regulator and let \(\Omega\) be a pure joint state with Schmidt weights \(\lambda_i>0\) on its paired supports. With \(K_B=-\log\rho_B\) and \(K_E=-\log\rho_E\), the Schmidt decomposition gives
\[
 (K_B\otimes 1-1\otimes K_E)|\Omega\rangle=0 .
\]
Consequently the two **positive-bank** modular expectations have equal first derivatives on any smooth normalized pure-state preparation through \(\Omega\), with the operators held fixed. The oriented contribution of the exterior to this particular generator is \(-K_E\). Ordinary exterior entropy has derivative \(+d\langle K_E\rangle\). The equality above holds for every admissible set of Schmidt weights and leaves them undetermined.

A relative transformation can instead be defined with physical clocks or interface frames. Suppose sewing is invariant under \(U_B(t)\otimes U_E(t)^*\). The exterior carries the conjugate representation. For \(U_B=e^{-itQ}\) and identical irreducible carriers in dual bases the two outward self-adjoint generators are \(Q\) and \(-Q^\mathsf{T}\). Their sum annihilates the canonical sewn vector. If clocks measure a relative Lorentz rapidity, their normalization has to come from the clock experiment. Periodicity of a compact internal frame supplies a different normalization. The earlier wire calculation demonstrated a signed physical boost compensation at a fixed seam through actual clock ramps. WP17 also distinguished the left–right modular generator from the positive-bank modular Hamiltonians and traced the ambiguity from central sector weights. [WP17 modular gluing](../WP17_physical_boundary_charges_and_connected_spectral_modular_equilibrium/WP17C_modular_generators_and_boundary_gluing.md) · [Physical two-bank boost](../QRT_transformation_charge/boundary/README.md)

## 2. Exact completion formula at a representation seam

Consider a physically specified compact group and finite-dimensional unitary representations on the two banks. This derivation applies **if** physical sewing restricts the result to diagonal invariants. A freely moving reference frame with a conserved *nonzero* total charge, or a normal transformation with physical action on the sewn system, requires its own compatibility space. We do not impose invariance on the existing BCC dynamics.

Write \(z\) for inequivalent irreducible representations, \(d_z=\dim V_z\), \(B_z\) for the interior multiplicity space, and \(E_z\) for the accessible exterior multiplicity paired to it, of dimension \(m_z\). In the matching sectors the banks carry \(B_z\otimes V_z\) and \(V_z^*\otimes E_z\). Schur's lemma gives exactly one invariant contraction in \(V_z\otimes V_z^*\). Its normalized vector is
\[
 |\Phi_z\rangle=d_z^{-1/2}\sum_{a=1}^{d_z}|a\rangle|\bar a\rangle .
\]
The admissible sewn Hilbert space is the image of \(\bigoplus_z B_z\otimes E_z\) under insertion of \(\Phi_z\) in each summand. This representation of physical gluing is standard in extended Hilbert space treatments of gauge interfaces. Applying conditional entropy maximization to the same seam determines the sign below. [Donnelly and Freidel](https://arxiv.org/abs/1601.04744) · [Donnelly’s decomposition of regional entropy](https://arxiv.org/abs/1109.0036)

Let \(B\) retain its **full physical** bank. Its reachable marginals have the form \(r_B=\bigoplus_z p_z\,r_z\otimes I_{V_z}/d_z\), where \(r_z\) is any density on \(B_z\). The complementary records of \(z\) are orthogonal. In this subsection admissibility is precisely the sewn subspace, and all its states are available to the entropy optimization. An independent vacuum or energy filter may be stronger. Define
\[
 C_B(r_B)=\max_{\omega:\,\omega_B=r_B}S(\omega)-S(r_B).
\]
Dephasing different \(z\) in the sewn state preserves the prescribed marginal and can only increase the joint entropy. In each sector subadditivity gives \(S(\omega_z)\le S(r_z)+\log m_z\), attained by \(r_z\otimes I_{E_z}/m_z\) in the multiplicity spaces. The inserted singlet is pure. Subtracting the physical interior entropy then gives
\[
 \begin{aligned}
 S^*_{\rm joint}&=H(p)+\sum_z p_z[S(r_z)+\log m_z],\\
 S(B)&=H(p)+\sum_z p_z[S(r_z)+\log d_z],\\
 \boxed{C_B=\sum_zp_z\log(m_z/d_z).}
 \end{aligned}
\]

Let \(X\) retain the readable label and the interior multiplicity algebra and discard the irrep carrier. Here \(S(X)=H(p)+\sum p_z S(r_z)\) with the declared matrix trace on each multiplicity. All admissible extensions of \(r_X\) have the same full \(r_B\). Thus
\[
 C_X=\sum_zp_z\log m_z,\qquad
 \boxed{C_B-C_X=-\sum_zp_z\log d_z.}
\]
This explicitly constructs a geometric-register term with the sign required by exterior conditional entropy. The endpoint carrier has ordinary entropy \(+\log d_z\) at fixed sector. Its partner on the other bank is already committed to a pure singlet, so the same contribution enters full-bank completion with a minus. Exterior multiplicity supplies a separate, positive \(\log m_z\). Swapping the inside and outside retains the same singlet subtraction and interchanges their accessible multiplicities. It does not turn \(\log d_z\) into the expectation of an odd generator. Indeed \(d_z=d_{\bar z}\) although the outward generators are contragredient.

The tracial whole-shell reference gives \(r_B^0|_z=m_z I/(\mathcal D d_z)\), \(\mathcal D=\sum_z(\dim B_z)m_z\), hence \(K_B|_z=\log\mathcal D-\log m_z+\log d_z\). Its gradient recovers \(dC_B=-d\langle K_B\rangle\) at once. The vacuum of a Hamiltonian is generally a different preparation. For an invariant finite \(U(1)\) or cyclic frame all irreps have \(d_z=1\). A coherent superposition of charge sectors can have ordinary endpoint Shannon entropy \(H(p)\), but this cancels between joint optimum and full-bank entropy in the stated optimization. The restricted BCC area response of an energy-selected vacuum cannot be obtained simply by reading its Abelian charge dimensions.

A two-sector arithmetic check illustrates the orientation. Take one interior multiplicity in each of two irreps of dimensions \(1,2\), and exterior multiplicities \(2,3\) respectively. Write \(p\) for the first-sector probability. At the shell reference \(p=2/5\), the full-bank spectrum is \((2/5,3/10,3/10)\) and the multiplicity readout has spectrum \((2/5,3/5)\). A transfer \(dp\) gives \(dC_B=\log(4/3)\,dp\) and \(dC_X=\log(2/3)\,dp\). Subtracting gives the derivative of the independently known carrier entropy, \(d(C_X-C_B)=-\log2\,dp\). Both readouts refer to exactly the same entropy-maximizing joint extension.

The sign lemma also applies to a compatibility isometry that inserts a *specified pure* boundary pair \(\phi_z\) with nonuniform Schmidt weights in each otherwise independent sector. Replace \(\log d_z\) throughout the entropy differences by its one-bank entropy \(s_z\). Such a pair has to be selected by the physical preparation or an independently verified constraint. Treating the actual unknown vacuum vector as the only legal pairing would build its entanglement into the reported answer. This extension does not require a compact group, but its entropy then has no representation-theoretic formula.

## 3. Consistency under subdivisions

When two unresolved carriers \(V_a,V_b\) are observed jointly, their physical rotation acts on \(V_a\otimes V_b=\bigoplus_c\mathbb C^{N_{ab}^c}\otimes V_c\). The dimension identity \(d_a d_b=\sum_c N_{ab}^c d_c\) follows from the decomposition. Independent sewn singlets give the normalized trace in the product carrier. In the refined basis the sector probabilities are \(w_c=N_{ab}^c d_c/(d_a d_b)\). The seam entropy can be evaluated on either description:
\[
 \log(d_a d_b)=H(w)+\sum_c w_c\big[\log N_{ab}^c+\log d_c\big],
\]
with zero-weight sectors omitted. The fusion record and its multiplicity must be retained for this equality. For two spin-\(1/2\) carriers \(w_0=1/4,w_1=3/4\); \(H(w)+(3/4)\log 3=\log4\). It follows that a sum of seam entropies on a patch can be invariant under changes of recoupling basis. Nothing in this identity assigns a proper area to a carrier, determines the number of physically accessible exterior copies, or selects independent singlets on all the intersecting cuts of a Lorentzian vacuum.

## 4. Which exterior is conjugate to matter?

There is a general identity independent of the irrep construction. Let \(B=MR\) where \(M\) contains matter and \(R\) is the retained frame algebra. Work with compatible finite matrix algebras and a fixed physical completion rule \(\mathcal P\), including exactly the same conserved quantities, energy budget and preparation restrictions for both readouts. Write \(U_B(r_B)=\max_{\omega\in\mathcal P:\omega_B=r_B}S(\omega)\) and \(U_M(r_M)=\max_{\omega\in\mathcal P:\omega_M=r_M}S(\omega)\). For the \(r_M\) obtained by restriction of \(r_B\), their feasible sets are nested. Subtracting their optimized conditional entropies gives, exactly,
\[
 C_M-C_B = S(R|M)+\underbrace{U_M-U_B}_{\Delta_{\rm opt}\ge0}.
\]
This accounts both for moving \(R\) from the observer's interior into the completion and for any extra statistical freedom released by observing less. At a reference simultaneously optimal for the two constrained extensions, \(\Delta_{\rm opt}=0\). Along two-sided differentiable admissible variations through that reference \(d\Delta_{\rm opt}=0\) when this gap is differentiable. A one-sided variation at a boundary can retain first-order slack. It is possible to establish the absence of first-order slack directly from a two-sided entropy bound even when an optimizer is nonunique.

Consequently, if \(dC_B=\eta\,dA|_V\) on an established orbit, and the matter readout also has the completion first law \(dC_M=-d\langle K_M\rangle\) under the same physical budget, then
\[
 d\langle K_M\rangle=-\eta\,dA|_V-dS(R|M)
                     =-\eta\,dA|_V-dS(R)+dI(M:R)
\]
at a common regular optimum. The desired transfer of the full-bank coefficient to matter therefore requires \(dS(R|M)=0\) on that orbit. An equivalent exact first-order statement includes \(d\Delta_{\rm opt}\) when the optimum gap is active. The successful weak squeeze has \(dS(R|M)\simeq-\eta\,dA|_V\) at leading order, consistently giving a stationary leading matter marginal. This identifies the cancellation without assuming stationarity of the full regional modular generator. [Earlier constrained completion theorem](../QRT_completion_foundation/operator/README.md) · [Actual BCC charge separation](../QRT_shared_frame_charges/modular/README.md)

For a faithful state on a full finite tensor factor the exact linear test on an admissible tangent \(v\) is \(\operatorname{Tr}v[K_B-K_M\otimes I_R]=0\). If it holds for every traceless Hermitian \(v\), the bracket is scalar. Exponentiation and normalization then force \(\rho_{MR}=\rho_M\otimes I_R/\dim R\). A constrained physical orbit can satisfy the test even when its vacuum is correlated. Equality of the two modular automorphisms on *all matter observables* has a different criterion: \(K_B-K_M\otimes I_R\) must commute with those observables, so it equals \(I_M\otimes G_R\). This implies a product density with any faithful rotor state. It leaves full-bank entropy sensitive to independent changes of that rotor state.

## 5. A physical criterion for a boundary charge to select the matter cost

The group action gives a test stronger than reading off an invariant subspace. In the tracial matched-shell example, the probability of each individual multiplicity-basis state in sector \(z\) in the readout \(X\) is \(m_z/\mathcal D\). Suppose regional interferometry *independently* identifies a calibrated generator \(J\), with one eigenvalue \(j_z\) in each such sector. For a physically available transition between two sectors the population test for a modular generator \(\alpha J+\mathrm{constant}\) is
\[
 \frac{m_{z'}}{m_z}=\exp[-\alpha(j_{z'}-j_z)] .
\]
On a connected graph of such transitions this is necessary and sufficient in the stated central-per-sector example, by multiplication of ratios. Disconnected components retain independent additive constants; if only charge-preserving operators are available then sector populations cannot be read from their modular automorphisms. The value \(\alpha=2\pi/\hbar\) is meaningful for \(J\) measured per physical rapidity. The outward symmetry and its invariants fix neither this population law nor its coefficient. Statistical population ratios can be measured even if coherent inter-sector transitions are inaccessible, but they alone cannot identify how a boost acts on off-diagonal observables.

More general multiplicity spaces allow the frame label to be unread by matter. For instance let the interior multiplicities be isometrically embedded by \(L_z:B_z\to\mathcal H_M\), with the sector label retained by a separate register. Tracing that register in the tracial sewn ensemble gives
\[
 \rho_M^0=\frac{1}{\mathcal D}\sum_z m_z L_zL_z^\dagger .
\]
The projectors can overlap and need not commute. The physical matter logarithm can then act nontrivially. The factors \(d_z\) cancel exactly in \(\rho_M^0\). Changing the irrep carriers while maintaining these embeddings and multiplicities preserves this matter generator and can change the singlet contribution to full-bank completion. This is a structural separation within a class of admissibility rules, not a change proposed to the BCC Hamiltonian.

Thus oriented physical frame charges and compatibility yield an exact sign and a subdivision rule for a statistical boundary contribution. The remaining physical question is whether regional composition selects, in a common Lorentzian preparation, a completion with the appropriate **matter readout**, a nontrivial physical modular charge, and the required slope relative to independently priced proper area. A calculation of charge matching alone cannot decide that question.

