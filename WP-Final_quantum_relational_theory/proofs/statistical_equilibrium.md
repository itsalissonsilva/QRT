# Statistical equilibrium: canonical Theorems VII and VIII

Classification: **D** proved mathematical result; **L** imported literature; **P** independently supplied physical premise; **C** physical conditional implication; **R** specified realization; **N** computation; **O** obstruction; **H** unresolved hypothesis. A classification at the start of a proposition governs its proof. All logarithms below are natural. The physical trace is \(\tau_{\rm phys}\); ordinary matrix trace is used only after the physical support and multiplicities have been specified.

## 1. Entropy, support and the complete tangent test

**P — statistical datum.** A physical state space, observable algebra, trace, regional comparison maps, reference and independently measured budgets must be specified. A bare normalized conditional state does not supply an unnormalized statistical weight. If \(W(q)\) is replaced by \(e^{f(q)}W(q)\), its normalized density is unchanged while \(\log Z(q)\) changes by \(f(q)\). Forces derived from \(Z\) therefore require additional physical information.

**D — fixed-support first law.** Let \(P\mathcal H\) be finite dimensional and \(\sigma>0\) on this support. For a supported Hermitian \(X\) with \(\operatorname{Tr}X=0\),
\[
dS_\sigma(X)=\operatorname{Tr}(-\log\sigma)X.
\]
One proof diagonalizes \(\sigma\) in the trace derivative of \(f(\sigma)\), with \(f(t)=-t\log t\); the derivative is \(-\operatorname{Tr}(\log\sigma+I)X\). Every such \(X\) is an actual two-sided tangent: \(|t|\|X\|_{\rm op}<\lambda_{\min}(\sigma)\) ensures \(\sigma+tX>0\).

**D — canonical VII, full criterion.** Let \(\Phi_G,\Phi_M\) be the specified linear trace-preserving reductions, with reference outputs faithful on their accessible supports. Put
\[
B=\Phi_G^*(K_G)+\Phi_M^*(K_M),\quad
\mathcal C=\operatorname{span}_{\mathbb R}\{P,PC_aP\},\quad
\mathcal T=\mathcal C^\perp
\]
in the real Hilbert space of supported Hermitian matrices. Then
\[
d(S_G+S_M)|_{\mathcal T}=0\quad\Longleftrightarrow\quad PBP\in\mathcal C.
\]
Proof: the derivative is \(\operatorname{Tr}BX\), and \((\mathcal C^\perp)^\perp=\mathcal C\). Dependent budgets are allowed; their span, not their count, fixes the dimension. The budgets need not commute. For a genuinely restricted preparation manifold, replace this full affine test by its actual tangent annihilator; do not infer necessity from a larger unphysical domain.

**D — residual witness.** The Hilbert–Schmidt residual \(R=\Pi_{\mathcal C^\perp}PBP\), if nonzero, gives the admissible normalized tangent \(X=R/\|R\|_{\rm HS}\), with derivative \(\|R\|_{\rm HS}\). Its positive interval follows from faithfulness. A small mutual-information expectation is not a bound on this residual. A general physical dual norm must be declared separately; numerical Hilbert–Schmidt norms are dimension-dependent.

**D — constrained stability.** The joint entropy Hessian on affine tangents is
\[
d^2S_\sigma(X,X)=-\int_0^\infty
\operatorname{Tr}[X(\sigma+tI)^{-1}X(\sigma+tI)^{-1}]\,dt<0
\]
for \(X\ne0\). Thus a joint stationary faithful state is a strict local maximum on the affine domain. This BKM quadratic form concerns joint entropy. A theorem about a sum of reduced entropies still requires its own pulled-back gradient and Hessian.

## 2. Exact physical charge sectors

**P — embedding premise.** Suppose
\[
\mathcal H_Q=\bigoplus_q\mathcal H_{G,q}\otimes\mathcal H_{M,Q-q}
\subset\mathcal H_G\otimes\mathcal H_M
\]
with nonzero dimensions \(g_q,m_q\), and distinct \(q\) distinguishable on both sides. An entangled gauge singlet embedding is not automatically such a product block. Repeated labels, physical multiplicities and extension factors must each be counted once.

**D — canonical VII, uniform-sector formula.** Set \(D=\sum_qg_qm_q\), \(\sigma=P_Q/D\). Literal partial traces give
\[
\sigma_G=\bigoplus_q(m_q/D)I_{g_q},\quad
\sigma_M=\bigoplus_q(g_q/D)I_{m_q},\qquad
B|_q=\log\frac{D^2}{g_qm_q}\,I_q.
\]
Consequently normalization-only marginal-sum stationarity holds iff \(g_qm_q\) is constant. With general physical budgets the necessary and sufficient condition is the span criterion above. For scalar branch budgets this becomes \(\log(g_qm_q)=c+\sum_a\mu_ac_a(q)\). Coherences between branches are included; the displayed block-scalar \(B\) pairs to zero with them.

**D/O — nonuniform and correlated sectors.** For
\(\sigma=\bigoplus_qp_q\tau_q\), write
\(\alpha_q=\operatorname{Tr}_M\tau_q,\ \beta_q=\operatorname{Tr}_G\tau_q\). Then
\[
(B-K_\sigma)|_q=-\log p_q\,I+
\log\tau_q-\log\alpha_q\otimes I-I\otimes\log\beta_q.
\]
Its expectation is \(H(p)+\sum_qp_qI(G:M)_{\tau_q}\). For conditional product states the latter operator reduces to \(-\log p_q I\). Thus even joint maximum entropy does not remove the central population defect. For arbitrary supported states the general correlation identity is
\[
B=K_\sigma+\mathcal L_\sigma,\quad
\mathcal L_\sigma=\log\sigma-P(\log\sigma_G\otimes I+I\otimes\log\sigma_M)P.
\]
Its mean is ordinary bipartite mutual information, not tripartite conditional mutual information. At a joint constrained equilibrium, marginal compensation is equivalent to \(\mathcal L_\sigma\in\mathcal C\).

## 3. Independently selected common potentials

**D/C — canonical VII, sufficient mechanism.** On a specified physical tensor product let
\[
\sigma_G=Z_G^{-1}e^{-\sum_a\lambda_aQ_{G,a}},\qquad
\sigma_M=Z_M^{-1}e^{-\sum_a\lambda_aQ_{M,a}}.
\]
The physical preparation selects the common potentials independently of area. Taking logarithms yields
\[
K_G+K_M=\sum_a\lambda_a(Q_{G,a}+Q_{M,a})+\log(Z_GZ_M)I.
\]
All fixed-total-charge tangents therefore satisfy
\[
dS_G+dS_M=0,\qquad dS_G=\sum_a\lambda_a\,d\langle Q_{G,a}\rangle.
\]
The charges within one factor need not commute. That statement concerns expectation constraints; it does not invent simultaneous sharp sectors for incompatible observables.

**D/P — selection and dynamics.** For equal physical charge expectations,
\(S(\sigma)-S(\rho)=D(\rho\Vert\sigma)\ge0\) at the product reference. This proves maximum entropy once the constraints and prior trace are supplied. Stationarity under a dynamics requires \([H,\sigma]=0\), while equilibration requires additional dynamical hypotheses. A bare-charge Gibbs reference commuting with an interacting \(H\) need not be \(e^{-\beta H}/Z\).

**O — interacting Gibbs control.** For \(\tau=e^{-\beta H}/Z\), \(K_\tau=\beta H+\log Z\) proves joint stationarity at fixed energy. The marginal sum also contains \(\mathcal L_\tau\), which need not lie in the budget span. The actual WP17 Hamiltonian has a nonzero marginal-sum quotient residual \(5.28985\) at its true Gibbs state. This is a retained historical computation with an explicit positive residual tangent; the Final selection does not rerun that full diagonalization. It disproves a general implication, not all possible interacting equilibria.

## 4. Entropy prescriptions and moving comparisons

**D/P — actual extension.** For a justified extension
\(\rho_R^{\rm ext}=\bigoplus_zp_z\rho_z\otimes\tau_z\),
\[
S_R^{\rm ext}=H(p)+\sum_zp_zS(\rho_z)+\sum_zp_zS(\tau_z).
\]
The first two terms are the ordinary block-algebra entropy with its selected trace. The last term is an actual added factor, often \(\log d_z\) for a maximally mixed representation space. Omitting \(H(p)\) defines conditional entropy instead. Neither convention is automatically renormalized generalized gravitational entropy.

**O — population cancellation.** Conditional uniformity gives
\(K_G|_z=\log d_z-\log p_z\). Uniform microscopic weights \(p_z=d_z/\sum_wd_w\) make \(K_G\) scalar, even if \(\log d_z=\eta A_z+c\) exactly. Nonuniform conditional states add \(-\log(d_z\rho_z)\). Thus counts alone neither choose a state nor prove an operator area law.

**D — comparison derivative.** If \(\rho_R(s)=\Phi_s(\rho(s))\) with a fixed output trace and fixed accessible support near zero, its first variation is
\[
dS_R=\operatorname{Tr}K_R[\Phi_0(\dot\rho)+\dot\Phi_0(\sigma)].
\]
Changes of the physical trace, extension density, support or multiplicities require their own terms or one-sided/domain analysis. Recomputing a fitted reference at each state is not the fixed-reference first law. These requirements also apply to nonlinear reconstructed geometric observables.

## 5. Canonical VIII: charge-selected area

**D/C — exact operator criterion.** Suppose an independently defined area observable \(\widehat A\), physical charge \(Q_G\), and potential \(\lambda\) satisfy \(dS_G=\lambda\,d\langle Q_G\rangle\) on the stated tangent. Then
\[
d\langle Q_G\rangle=\kappa\,dA\ \text{on }\mathcal T
\quad\Longleftrightarrow\quad
P(Q_G-\kappa\widehat A)P\in\mathcal C.
\]
Hence \(dS_G=\eta dA\), with \(\eta=\lambda\kappa\). For nonlinear area replace \(\widehat A\) by the actual differential representative at the reference; for moving comparisons use covectors including the preceding derivative. This is a conditional physical bridge, not a definition of charge from a desired area.

**D — approximate criterion.** In one declared dual norm, let the charge–area defect have size \(\epsilon_Q\), the potential defect size \(\epsilon_{\rm pot}\), and compensation defect size \(\epsilon_{\rm eq}\). Then
\[
\|dS_M+\eta dA\|_*
\le\epsilon_{\rm eq}+\epsilon_{\rm pot}+|\lambda|\epsilon_Q.
\]
The spaces, comparisons, units and reference must agree. A diverging potential can invalidate an otherwise vanishing charge residual.

**O — exact variable-service obstruction.** In WP16 the genuine spectral hub has success probabilities \(1-p_i/2\), costs \(r_i=(1-p_i/2)^{-1}\), and area \(A=\sqrt{s r_1r_2r_3}\), \(s=\sum r_i\). At the independent product thermal reference, \(\beta\epsilon=(.48,.88,1.36)\). On fixed-\(s\) directions \(v=e_1-e_3,e_2-e_3\), matched matter changes preserve the three physical pair charges, spectator charge and mean Hamiltonian. The analytic slopes are
\[
dS_G(v)=2\sum_i\beta\epsilon_i v_i/r_i^2,\qquad
dA(v)=\frac A2\sum_i v_i/r_i.
\]
Rational Taylor/square-root bounds give \(dS_G/dA\in(14.74,14.76)\) and \((17.18,17.20)\), respectively. Their disjointness excludes every scalar coefficient on the common domain. Fixed \(s\) is a declared service budget, not a bulk volume. The controller entropy is genuine subsystem entropy; its spatial-boundary interpretation was not supplied.

## 6. Local transfer

**D — complement/correlation identity.** Use one physical spatial comparison \(\Omega=R\cup\bar R\) and literal tensor-extension entropies. Let
\(F_r=S(\rho_{G,r})+S(\rho_{M,r})\),
\(\mathcal L_r=\log\sigma_r-\log\sigma_{G,r}\otimes I-I\otimes\log\sigma_{M,r}\).
At the reference \(dF_r=dS(\rho_r)+d\langle\mathcal L_r\rangle\). The joint region/exterior mutual information identity therefore gives
\[
dF_R=dF_\Omega-dS_{\bar R}+dI(R:\bar R)
+d\langle\mathcal L_R\rangle-d\langle\mathcal L_\Omega\rangle.
\]
Here \(S_{\bar R}\) is the joint geometry–matter exterior entropy. This is a different split from the geometry–matter mutual information. Nonfactor algebras require their actual entropy/trace comparison, not an unproved use of this tensor identity.

**D — physical reservoir condition.** A CPTP extension \(\mathcal E_R\) with \(\mathcal E_R\sigma_R=\sigma\) has first-law defect
\(\mathcal E_R^*K_\sigma-K_{\sigma_R}\). Global stationarity transfers only when this defect annihilates the physical local domain and the extension respects the independent parent budgets. For actual compatible blocks,
\(\mathcal E_R(\rho_R)=\bigoplus_b\rho_{R,b}\otimes\tau_{\bar R,b}\)
gives defect \(\bigoplus_bS(\tau_{\bar R,b})I_b\). This is a real reservoir term. A local charge flux \(i[H,Q_R]\ne0\) cannot be removed by its zero reference expectation.

## 7. Counts and actual smooth-shell entropy

**P/L/D — count input and rate.** Physical orthogonal ordered paths have increments \(a_e>0\), integer multiplicities and independently justified compatibility. Put \(M_{ij}(s)=\sum_{e:i\to j}d_e e^{-sa_e}\). For a finite irreducible graph with \(\rho(M(0))>1\), positive increments make the Perron root strictly decreasing, so a unique \(\eta>0\) satisfies \(\rho(M(\eta))=1\). Independent ordered patches are the one-state case \(\sum_\alpha d_\alpha e^{-\eta a_\alpha}=1\). Equal increments and primitive transition matrix \(T\) instead give \(g_n=c\nu^n(1+O(\theta^n))\), \(\eta=\log\nu/a\). This proves a discrete shell slope.

**L — exact renewal hypothesis.** For a continuous translated renewal limit exclude all \(h>0\) and state phases \(\gamma_i\) with
\(a_e\in\gamma_j-\gamma_i+h\mathbb Z\) on every allowed edge \(i\to j\). Irrational individual increments alone are insufficient. With \(l^\top r=1\), define the stochastic harmonic transform \(P_{ij}=M_{ij}(\eta)r_j/r_i\), stationary weights \(\pi_i=l_ir_i\), and positive finite mean increment \(\mu\). The finite-state nonarithmetic Markov renewal theorem gives translated tilted count measure
\[
e^{-\eta(x+y)}\Omega(x+dy)\ \Longrightarrow\
C\,dy,\qquad C=(u^\top r)(l^\top v)/\mu>0 .
\]
This imported step is Alsmeyer's Theorems 1.1/1.3, with the stated recurrence, drift and arithmetic assumptions.

**D/C — actual smooth-shell \(C^1\) law.** Let nonzero \(\psi\ge0\) and \(\psi\log\psi\), both extended by zero at zeros, lie in \(C_c^1(\mathbb R)\). Define
\[
W(x)=\operatorname{Tr}\psi(\widehat A-x),\quad
\rho_x=\psi(\widehat A-x)/W(x),\quad
S(\rho_x)=\log W-\operatorname{Tr}(\psi\log\psi)(\widehat A-x)/W .
\]
For \(T_h(x)=\operatorname{Tr}h(\widehat A-x)\), renewal gives
\(e^{-\eta x}T_h\to C\int h(y)e^{\eta y}dy=:C_h\).
Since \(T_h'=-T_{h'}\), integration by parts gives
\(e^{-\eta x}T_h'\to\eta C_h\).
Applying these two limits to \(\psi,\psi\log\psi,y\psi\), with \(C_\psi>0\), proves
\[
S=\eta x+c+o(1),\quad S'\to\eta,\quad
\bar A=x+c_A+o(1),\quad\bar A'\to1.
\]
Thus \(dS/d\bar A\to\eta\) on this actual shell-center family. Regularity controls states entering or leaving the finite support.

**O — limits of the law.** This is not an unrestricted modular-operator identity. \(K_x=\log W-\log\psi(\widehat A-x)\) is generally nonlinear in area. Arithmetic spectra can retain a periodic Shannon contribution: for ideal \(g_n=c\nu^n\), \(S=\eta\bar A+\log c+H(p_n(x))\). Values \(o(A)\) do not imply small derivatives; for instance a bounded oscillatory remainder has nonvanishing derivative. Uniform multiparameter conclusions require uniform response estimates. Primitive count matching \(\lambda=\log\nu\) yields a divergent uncapped positive trace, but counts \(\nu^n n^{-\gamma}\) can converge at criticality for \(\gamma>1\); finite mean needs \(\gamma>2\).

## 8. Replicas and action stationarity

**D/O — same \(Z_1\), different entropy.** A scalar weight \(dw\) on a one-dimensional space and the operator \(wI_d\) have the same ordinary partition function \(dw\), but \(Z_n=(dw)^n\) versus \(dw^n\). Their normalized entropies are zero and \(\log d\). A shared \(Z_1\) therefore does not identify a physical replica trace.

**D/O — mixed derivative criterion.** For a specified physical replica family \(\Gamma_n(q)=-\hbar\log Z_n(q)\),
\[
S_{\rm rep}=\hbar^{-1}(\partial_n\Gamma_n|_1-\Gamma_1).
\]
On the physical tangent, an ordinary action saddle \(d\Gamma_1=0\) gives entropy stationarity iff \(\partial_n d\Gamma_n|_1=0\) there. Interchange requires the relevant mixed regularity. The retained WP15 counterexample uses \(\beta=\hbar=1\),
\[
H(q)=q^2I+(m+q)\sigma_z,\quad m=\tfrac12\log3-\tfrac14,
\quad\Gamma_n(q)=nq^2-\log[2\cosh(n(m+q))].
\]
At \(q_*=1/4\), \(\Gamma_1'=0\), \(\Gamma_1''=5/4>0\), while \(S'(q_*)=-3\log3/8\ne0\). Indeed \(\Gamma_1''=2-\operatorname{sech}^2(m+q)\ge1\), so the ordinary saddle is the unique stable global minimum. The normalized probabilities there are \(1/4,3/4\); differentiating their entropy gives the stated nonzero slope. This exact physical trace is a logical counterexample, not a proposed gravitational model.

**C/H — closure.** Combining VII and VIII supplies statistical area–matter equilibrium only on their common physical domain. Weighted curvature, a fixed enclosing volume, actual relativistic modular stress and a shared gravitational normalization remain separate premises of canonical X/XI. Their simultaneous microscopic realization is unresolved; the finite successes do not supply it by composition across models.

