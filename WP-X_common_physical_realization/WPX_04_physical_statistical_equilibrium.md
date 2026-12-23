# WP-X 04 — The actual interacting reference fails the statistical compatibility tests

## 1. Result and its operational scope

**[D/O]** Frozen WP-X v1 does not derive its entropy–area law or geometry–matter entropy compensation on the independently declared full nearby preparation domain. The failures use the actual interacting Gibbs reference and the same global and overlapping regional restrictions. They are proved analytically and exhibited by positive density-state paths. No coefficient, regional constraint, reference state or Hamiltonian is altered to obtain the result.

The decisive entropy–area witness preserves energy, recorded area, recorded volume and recorded curvature while changing geometric control entropy. It therefore excludes **every** constant coefficient \(\eta\) for that entropy on the full domain. Independent area and curvature response directions also exist at fixed energy and mean recorded volume, so the result is not caused by a frozen geometric state space.

**[P/C]** The full preparation capability is supplied by frozen section 8. Positivity proves density-state integrability, not synthesis by native pulses. The native measured/clamped service has not been proved to prepare every nearby coherent joint state. Consequently these statistical no-go statements apply to the declared full preparation capability; they do not claim a no-go theorem on every smaller reachable orbit. The modular/control audit records this distinction. The earlier spectral-service obstruction does not depend on this rich-domain assumption.

**[P/R]** The tested geometry entropy is the entropy of the actual accessible controller factor, globally or regionally. It is not identified with a universal gravitational boundary entropy. The geometry observables are branch-record wire-Gram observables. Their use does not erase the earlier all-subset service/Euclidean valuation mismatch. The conclusions are bounded diagnostics of this one architecture, not a second attempted realization.

## 2. One actual quantum system and one actual reference

The physical support is \(\mathbb C^{32}\otimes\mathbb C^{16}\): five controller qubits and one particle in eight dual-rail ports. The ordinary sector trace counts every physical basis state once. The interacting Hamiltonian is
\[
H=H_G\otimes I+\sum_v(g_0I+\alpha Z_v)\otimes T_v,\qquad
H_G=\sum_v\epsilon_vZ_v+\frac7{100}\sum_vX_v,
\]
with the parameters and incidence fixed in v1. The only reference is
\[
\sigma=\frac{e^{-(4/5)H}}{\operatorname{Tr}e^{-(4/5)H}}.
\]
Its geometry and matter states are literal marginals of \(\sigma\).

**[N/R]** The reference is faithful, with smallest eigenvalue \(6.1837171945\times10^{-5}\). Its entropies in nats are
\[
S_G=3.41973182010,\quad S_M=2.23989343093,\quad
S_{GM}=5.65731947472,
\]
and its mutual information is \(0.002305776309\). The reference is not replaced by a bare product Gibbs state or a covariance computed at a fixed classical controller record.

**[D]** With \(B=K_G\otimes I+I\otimes K_M\),
\[
B=K_\sigma+L_\sigma,\qquad
L_\sigma=\log\sigma-\log\sigma_G\otimes I-I\otimes\log\sigma_M.
\]
Thus, on energy-preserving tangents,
\[
d(S_G+S_M)=\operatorname{Tr}(X L_\sigma).
\]
The joint maximum-entropy principle controls the joint modular covector \(K_\sigma\), while the marginal sum retains the correlation term. Its expectation is mutual information. The local compensation test cannot discard it.

The reduced equilibrium state can always be expressed through its actual reduced state modular Hamiltonian; it need not be a Gibbs state for the bare local Hamiltonian. This is consistent with the Hamiltonian-of-mean-force treatment of interacting systems, but the finite identities used here are proved directly. [Campisi, Talkner and Hänggi](https://arxiv.org/abs/0902.3879).

## 3. The physical domain was fixed before residuals

**[P]** The primary domain fixes normalization and mean physical energy. The further recorded-volume diagnostic fixes \(\langle\widehat V_{\rm wire}\rangle\), as specified before testing. The common tangent for every result in this report is
\[
\mathcal T=\operatorname{span}_{\mathbb R}\{I,H,\widehat V_{\rm wire}\}^{\perp}.
\]
The total matter number is already the fixed scalar one. Individual controller populations, regional energies, local particle populations and seam variables are not added to the constraints.

**[D/N]** The budget rank is three; the real Hermitian tangent dimension is 262141. All global and regional covectors are pulled back to this same parent space. On fixed support and fixed maps,
\[
dS_R(X)=\operatorname{Tr}[X\,\Phi_R^*(-\log\sigma_R)].
\]
A claimed stationary first law on the full domain holds iff its covector belongs to the three-dimensional budget span. This exact annihilator criterion is stronger than checking selected paths.

**[D]** Every normalized witness \(\|X\|_2=1\) integrates as \(\sigma+sX\) for \(|s|\le\lambda_{\min}(\sigma)/4\), with the analytic bound
\[
\sigma+sX\ge\frac34\lambda_{\min}(\sigma)I.
\]
The code checks the actual endpoint eigenvalues and centered entropy derivatives as well. This establishes positive constrained states, with the preparation-capability qualification of section 1.

## 4. Exact failure of every controller-entropy/area coefficient

The controller transverse drive is essential physical dynamics, not an assembly relabelling.

**[D]** Hold one transverse coefficient \(t_i\) variable. Conjugation by \(Z_i\) reverses it while fixing every other term of \(H\). Hence the log partition function is even in \(t_i\). Its second derivative is a strictly positive faithful BKM variance because \(X_i\) is non-scalar. Therefore at positive \(t_i\),
\[
\langle X_i\rangle_\sigma<0.
\]
The actual geometry marginal and its modular Hamiltonian have nonzero record-basis coherences.

Set
\[
D=\operatorname{offdiag}_ZK_G,\quad Y=D\otimes I_{16},\quad
J=H-H_G\otimes I,
\]
\[
X_{\rm raw}=Y-\frac{\operatorname{Tr}(HY)}{\operatorname{Tr}(J^2)}J.
\]
**[D/O]** The off-diagonal structure gives
\[
\operatorname{Tr}X_{\rm raw}
=\operatorname{Tr}(HX_{\rm raw})
=\operatorname{Tr}(\widehat V X_{\rm raw})
=\operatorname{Tr}(\widehat A X_{\rm raw})
=\operatorname{Tr}(\widehat Q_{\rm wire}X_{\rm raw})=0,
\]
but
\[
dS_G(X_{\rm raw})=16\,\operatorname{Tr}D^2>0.
\]
The energy correction uses the existing hopping operator, not a new budget or Hamiltonian term. This proves failure of \(dS_G=\eta\,dA\) for every real \(\eta\).

**[N]** For its Hilbert–Schmidt normalized version,
\[
dS_G=2.81405994724,\quad dS_M=-2.77847771458,
\]
so \(d(S_G+S_M)=0.035582232663\). The unchanged area means no numerical choice of \(\eta\) affects the first contradiction.

A mathematical least-squares search over all \(\eta\) also gives a strictly positive quotient residual \(2.93758911073\). It is recorded only as an all-coefficient negative diagnostic; no minimizing coefficient is interpreted as Newton's constant or a physical entropy coefficient.

## 5. Exact failure of global marginal compensation

**[D]** A diagonal sign transformation reverses the controller flips and all vertex–hub hoppings. The transformed Hamiltonian has negative off-diagonal entries and a connected graph in each rail sector. Its finite-temperature heat kernel is strictly positive within each sector. Undoing the sign transformation proves strictly nonzero vertex–hub coherence in the actual matter marginal. Thus \(K_M\) is not diagonal.

**[D/O]** Suppose the global marginal sum were stationary, so
\(K_G\otimes I+I\otimes K_M=aI+bH+c\widehat V\).
A hopping matrix element on the left is independent of the controller record; on the right it is \(b(g_0+\alpha z_v)\). Comparing two records forces \(b=0\). The remaining equality would force \(K_M\) diagonal, contradicting the preceding result. Compensation therefore fails on the full declared domain.

**[N]** The projected covector norm is \(1.55599966544\). Its normalized projection gives an explicit positive path with
\[
d(S_G+S_M)=1.55599966544,\quad
dA=-1.48162195212,\quad dQ_{\rm wire}=1.28362883187,
\]
while energy and recorded volume are fixed. The theorem does not rely on these floating-point values.

## 6. Both actual overlapping regions fail on the same domain

**[P/R]** R0 and R1 retain their four controller qubits and five matter ports. A particle outside the region becomes a local vacuum event. Therefore the actual regional matter algebra and state are
\[
\mathcal A_{M,R}=\mathbb C\oplus M_{10},\qquad
\sigma_{M,R}=p_{\rm out}\oplus(\sigma_M)_{\rm inside,inside}.
\]
The physical trace includes both blocks. No local-particle postselection removes \(p_{\rm out}\). Its values are approximately 0.39123446 and 0.39157944.

The joint local algebra is \(M_{16}\otimes(\mathbb C\oplus M_{10})\); the companion modular audit verifies its actual reductions. For the marginal entropy sum, the geometry map is controller partial trace and the matter map is the displayed vacuum/particle restriction. Their adjoints pull the actual modular covectors back into the common parent.

**[D/O]** If \(B_R=aI+bH+c\widehat V\), a crossing hop to an omitted hub has zero regional pullback entry but nonzero physical hopping, forcing \(b=0\). The region's included vertex–hub coherences then contradict a diagonal regional matter modular Hamiltonian. Both regional sums therefore fail stationarity on the unchanged common tangent.

**[N]** Their quotient norms are 26.92507219583 and 26.94685463104. The numerical witnesses are evaluated against all three global/R0/R1 sum covectors, not only the region used to construct a witness. The differing responses expose genuine regional information; they are not canceled by imposing separate regional budgets.

The sharp global one-particle constraint is also responsible for nontrivial local-vacuum populations. Replacing this reference by a product local occupation state would change the physical ensemble. It is not an allowed repair.

## 7. Fixed number does permit independent recorded macroscopic response

**[N/R]** The projected area and curvature differential Gram matrix has eigenvalues
\[
9.62381317,\qquad1299.50365054.
\]
It has rank two at fixed energy and mean recorded volume. A normalized area direction gives
\[
(dA,dQ_{\rm wire})=(28.64203039,-21.76044398).
\]
An independent normalized direction fixes recorded area but gives \(dQ_{\rm wire}=3.90443810\).

The number of ports, controllers and cells is unchanged. These are not rigid-assembly growth directions. They are derivatives of record-observable expectations in positive joint states. They do **not** establish a single sharp smooth metric, a differentiable three-dimensional continuum geometry or an equality between the actual full-label service and Regge valuation. Their scope is kept distinct from the spectral audit.

## 8. What the flat-ball benchmark establishes

**[D/N]** The separately supplied analytic ball has
\[
h_{\boldsymbol\epsilon}=e^{2(\epsilon_1f_1+\epsilon_2f_2+c)}\delta,
\quad
f_1=(r^2-3\ell^2/5)/L^2,\quad
f_2=(r^4-3\ell^4/7)/L^4,
\]
where \(c\) fixes its Riemannian volume exactly. The two first-order scalar-curvature profiles are \(-24/L^2\) and \(-80r^2/L^4\). Both obey
\[
\delta A-\frac2\ell\delta V
=-2\pi\,\delta\mathcal S_{\rm spec}[w_B].
\]
Thirty-three checks reproduce the exact moments, normalization, two directions, a mixed direction and second-order centered-difference convergence. A pure boundary-displacement control has zero area response at fixed volume, as required.

This benchmark checks the geometric signs and factors; it contains no microscopic reference, quantum entropy, service protocol or compensation mechanism. It is not evidence that frozen v1 realizes the benchmark deformation.

## 9. Scientific conclusion and reproducibility

**[O]** Physical shared links, noncommuting geometry dynamics and a true interacting statistical state coexist here. They do not independently produce the required boundary entropy–area response or local marginal compensation. The exact coherence-based obstructions identify why the number/common-potential success of WP17 does not automatically generalize to this fixed-number dynamical architecture.

**[H]** A different physically justified boundary algebra or additional microscopic deformation principle might change the question, but introducing one now would change the frozen model. This package preserves the failure and makes no such repair. It does not infer a universal failure of strong QRT from a single architecture.

The proof is in [statistical_diagnostics.md](proofs/statistical_diagnostics.md); the common-domain audit is in [full_variation_certificate.md](full_variation_certificate.md). The new statistical program passes **95 distinct named checks**, and the analytic program **33**. All use new WP-X outputs; no prior research artifact was modified or executed in place.

