# Statistical diagnostics of frozen WP-X v1: exact proofs

All physical inputs in this note are those of [frozen v1](../FROZEN_MODEL_v1.md), SHA256 68885d10ef1c4ef031b836a8db4a1898e3e41906b8f163c38660d1c97d3a73d5. No model, reference, constraint or algebra is chosen after a residual. The area, volume and curvature symbols below mean recorded wire-Gram observables. Their statistical use does not repair the preceding all-subset spectral identification failure.

## 1. Physical state and common tangent

**[P/R]** The physical preparation sector is \(\mathcal H_G\otimes\mathcal H_M=\mathbb C^{32}\otimes\mathbb C^{16}\), at fixed total matter number one. The trace counts every controller state and every one-particle port/rail mode once. Its actual reference is
\[
\sigma=Z^{-1}e^{-\beta H},\quad\beta=4/5,\quad
H=H_G\otimes I+J,\quad
J=\sum_v(g_0I+\alpha Z_v)\otimes T_v,
\]
where \(g_0=\pi/4,\alpha=1/20\), \(T_v\) is the real symmetric same-rail incidence hopping matrix, and
\(H_G=\sum_v\epsilon_vZ_v+t\sum_vX_v\), \(t=7/100>0\).
All allowed hopping coefficients are positive.

**[D]** Let
\[
\mathcal C=\operatorname{span}_{\mathbb R}\{I,H,\widehat V\},
\qquad \mathcal T=\mathcal C^\perp
\]
in the real Hermitian Hilbert–Schmidt space. The fixed-volume diagnostic is meaningful as a recorded-observable constraint whether or not a stronger continuum geometry is established. It is not called a proven physical continuum volume law. The original energy-only preparation domain is larger.

For any Hermitian \(X\in\mathcal T\), the affine family \(\rho_s=\sigma+sX\) preserves normalization, mean energy and mean recorded volume exactly. Since \(\sigma\) is faithful,
\[
|s|\|X\|_{\rm op}<\lambda_{\min}(\sigma)
\]
suffices for positivity. Thus the entire linear tangent integrates locally. Neighbouring preparations need not be stationary states of \(H\). Requiring \([\rho_s,H]=0\) would impose an additional condition absent from frozen v1.

**[P/C] Preparation provenance.** This proves integrability in the physical density-state space. Reachability by a specified native pulse/reset sequence does not follow from positivity. The full nearby preparation capability is an explicit independently supplied input of frozen section 8; no full controllability or synthesis theorem is claimed here. The exact failures below apply on that declared capability. If only a narrower autonomous or controlled orbit is physically available, its tangent must be derived and the conclusions restricted accordingly. In particular, access to an observable algebra alone is not a proof of arbitrary state preparation. No hidden global preparation operation is inferred from the numerical paths.

**[D]** For a fixed physical CPTP restriction \(\Phi\) and faithful \(\sigma_R=\Phi(\sigma)\),
\[
dS_R(X)=\operatorname{Tr}\{X\Phi^*(-\log\sigma_R)\}.
\]
The normalization term has vanished because \(\operatorname{Tr}\Phi(X)=0\).
Consequently a covector annihilates every admissible tangent iff it belongs to \(\mathcal C\). This is the finite-dimensional annihilator theorem of WP-Final, here applied to the frozen model.

## 2. The interacting correlation defect

Write
\[
K_G=-\log\sigma_G,\quad K_M=-\log\sigma_M,\quad
B_G=K_G\otimes I,\quad B_M=I\otimes K_M,
\]
\[
B=B_G+B_M,\quad K_\sigma=\beta H+\log Z\,I,\quad
L_\sigma=B-K_\sigma.
\]
**[D]** Then
\[
d(S_G+S_M)(X)=\beta\,dE(X)+\operatorname{Tr}(XL_\sigma),
\qquad
\operatorname{Tr}(\sigma L_\sigma)=I(G:M)_\sigma.
\]
The Gibbs variational property cancels the joint entropy derivative at fixed energy. It does not cancel the correlation differential in the marginal sum. This identity uses the actual interacting marginal states. A product ensemble or a conditional free-fermion covariance is not substituted.

## 3. Geometry coherences are strictly nonzero

**[D/O] Lemma.** For every controller \(i\), \(\operatorname{Tr}(\sigma_GX_i)<0\). Therefore neither \(\sigma_G\) nor \(K_G\) is diagonal in the controller-record \(Z\) basis.

**Proof.** Hold all other parameters fixed and write \(H(s)=H_{\neg i}+sX_i\otimes I\). Conjugation by \(Z_i\otimes I\) fixes \(H_{\neg i}\) and reverses \(s\), so \(f(s)=\log\operatorname{Tr}e^{-\beta H(s)}\) is even. Its second derivative is
\[
f''(s)=\beta^2\int_0^1
\operatorname{Tr}\!\left[
 \sigma_s^{\,u}\widetilde X_i
 \sigma_s^{\,1-u}\widetilde X_i\right]du>0,
\]
where \(\widetilde X_i=X_i\otimes I-\langle X_i\otimes I\rangle_{\sigma_s}I\).
Faithfulness and the fact that \(X_i\otimes I\) is not scalar make this BKM quadratic form strictly positive. Thus \(f'(s)>0\) for \(s>0\), and
\(f'(s)=-\beta\langle X_i\otimes I\rangle_{\sigma_s}\).
At the frozen positive drive the expectation is negative. A record-diagonal state would have zero expectation of \(X_i\). A diagonal \(K_G\) would exponentiate to a diagonal \(\sigma_G\), completing the proof. \(\square\)

This proof concerns the actual finite interacting state; no numerical residual or weak-coupling approximation is used.

## 4. An explicit entropy–area obstruction for every coefficient

**[D/O] Theorem.** On the frozen common domain there is an integrable tangent with
\[
dA=dV=dQ_{\rm wire}=dE=0,\qquad dS_G>0.
\]
Accordingly no real coefficient \(\eta\), including a coefficient supplied independently, can make \(dS_G=\eta\,dA\) hold on the full domain for the declared geometric control entropy.

**Proof.** Let
\[
D=K_G-\operatorname{diag}_ZK_G,\qquad
Y=D\otimes I_{16},
\]
\[
X=Y-\frac{\operatorname{Tr}(HY)}{\operatorname{Tr}(J^2)}J.
\]
The preceding lemma gives \(D\ne0\); the physical hopping gives \(J\ne0\).
Every diagonal controller observable tensored with matter identity is orthogonal to both \(Y\) and \(J\): \(D\) has zero diagonal and every \(T_v\) has zero matter trace. Hence \(X\) fixes \(I,\widehat V,\widehat A,\widehat Q_{\rm wire}\).
Also
\[
\operatorname{Tr}(HJ)=\operatorname{Tr}(J^2)
\]
because the \(H_G\otimes I\) contribution has zero pairing with \(J\). Thus \(\operatorname{Tr}(HX)=0\). Finally,
\[
\operatorname{Tr}(B_GJ)=0,\qquad
dS_G(X)=\operatorname{Tr}(B_GY)
      =16\operatorname{Tr}(D^2)>0.
\]
Faithfulness integrates this exact tangent as in section 1. Normalizing \(X\) changes neither its constraints nor the contradiction. \(\square\)

This is stronger than failing to find a fitted \(\eta\). The witness is independent of \(\eta\). It applies to the declared controller-factor entropy and recorded area; it does not claim that every possible gravitational boundary algebra fails.

**[D] Equivalent operator test.** If \(B_G-\eta\widehat A\) belonged to \(\mathcal C\), its matter off-diagonal matrix elements would force the coefficient of \(H\) to be zero. It would then imply that \(K_G\) is record diagonal, contrary to section 3. The explicit witness above also quantifies the obstruction.

## 5. Strict nonzero matter coherences

**[D] Lemma.** The matter marginal has a strictly nonzero vertex–hub off-diagonal entry on every allowed same-rail link.

**Proof.** Conjugate by the diagonal unitary
\[
U=\left(\prod_{v=0}^4 Z_v\right)\otimes S,
\quad
S|x,a\rangle=
\begin{cases}
 |x,a\rangle,&x\text{ a vertex},\\
-|x,a\rangle,&x\text{ a hub}.
\end{cases}
\]
Every controller flip and every vertex–hub hopping entry of \(UHU^*\) is strictly negative. In each fixed-rail block, the graph is connected: controller flips connect all controller records and the incidence graph connects all eight matter ports.

Choose \(c\) so that \(M=cI-UHU^*\) has nonnegative entries. It is irreducible in each rail block. For any two indices in that block, some power of \(M\) has a positive connecting matrix element, so the series for \(e^{\beta M}\) makes every matrix element strictly positive. Thus the heat kernel of \(UHU^*\) is strictly positive within each rail block. Undoing \(U\) gives a negative \(\sigma_{(z,v,a),(z,h,a)}\) for every record \(z\) and incident vertex/hub pair. Summing over \(z\) preserves the strict sign and yields the stated matter marginal entry. \(\square\)

In particular \(\sigma_M\) is not diagonal and therefore \(K_M\) is not diagonal.

## 6. Global marginal compensation fails exactly

**[D/O] Theorem.** \(B_G+B_M\notin\mathcal C\). Thus a common fixed-energy, fixed-recorded-volume preparation has nonzero first derivative of \(S_G+S_M\).

**Proof.** Suppose \(B_G+B_M=aI+bH+c\widehat V\). For an allowed hopping pair \(v,h\), compare the same-record matrix entry
\[
(K_M)_{(v,a),(h,a)}=b(g_0+\alpha z_v)
\]
at two records differing in \(z_v\). Since \(\alpha\ne0\), this forces \(b=0\). The assumed identity then makes every matter off-diagonal entry of \(K_M\) zero, because \(I,\widehat V\) and \(B_G\) have none. This contradicts section 5. The annihilator theorem and faithfulness give an integrable violating tangent. \(\square\)

The proof does not assume a sign or magnitude for a numerical marginal-entropy residual.

## 7. The two actual regional restrictions

**[P/R]** For region \(R\), retain its four controller qubits and its five physical matter ports. The matter algebra is \(\mathbb C\oplus M_{10}\). Its physical reduced state is
\[
\sigma_{M,R}
=p_{\rm out}|0\rangle\langle0|
 \oplus(\sigma_M)_{\rm inside,inside},
\quad
p_{\rm out}=\sum_{m\ {\rm outside}}(\sigma_M)_{mm}.
\]
It is normalized. The local vacuum is an exterior-particle event; its population and modular term are retained. It is not replaced by a normalized one-particle compression. Controller restriction is ordinary partial trace of \(\sigma_G\).

**[D]** For these fixed physical restrictions define
\[
B_R=\Phi_{G,R}^*(-\log\sigma_{G,R})
    +\Phi_{M,R}^*(-\log\sigma_{M,R}).
\]
The controller pullback acts as identity on matter. The matter pullback places the local \(10\times10\) block on inside modes and the vacuum scalar on each outside mode, with no cross inside/outside matrix elements. These are the actual dual maps.

**[D/O] Theorem.** Neither \(B_{R0}\) nor \(B_{R1}\) belongs to the same \(\mathcal C\). Both regional sums fail stationarity on the unchanged common domain.

**Proof.** Suppose \(B_R=aI+bH+c\widehat V\). Each region omits a hub connected to an included vertex. At such a cross-region hopping matrix element the left side is zero and \(H\) is nonzero, forcing \(b=0\). The equality would then force the local matter modular matrix to be diagonal. But the region includes its own hub and its incident vertices. Section 5 gives a nonzero inside same-rail hopping entry in the actual local matter state. A diagonal local modular matrix would exponentiate to a diagonal local state, a contradiction. \(\square\)

This establishes failure without adding region-specific seam populations, regional energies or entropy budgets. Such additions would change the frozen preparation domain.

## 8. Numerical witnesses and their proper scope

**[N/R]** The implementation constructs the full three-dimensional budget span and its orthogonal complement without enumerating a \(512^2\)-by-\(512^2\) matrix. Its real Hermitian tangent dimension is \(512^2-3=262141\). It computes:

- The explicit \(\eta\)-independent witness of section 4.
- A normalized projected area covector and an independent projected curvature covector.
- Normalized projected global, R0 and R1 marginal-sum covectors.

Every witness has Hilbert–Schmidt norm one. Taking
\[
|s|\le\lambda_{\min}(\sigma)/4
\]
gives the analytic lower bound \(\rho_s\ge3\lambda_{\min}(\sigma)I/4\), since the operator norm is at most the Hilbert–Schmidt norm. The code also checks the actual smallest eigenvalues at both endpoints and checks entropy derivatives by centered finite differences.

The projected area/curvature Gram matrix has two positive eigenvalues, about 9.623813 and 1299.503651. This is evidence of two independent recorded-expectation responses at fixed mean volume and energy. It is not a theorem that a coherent state has a single sharp continuum metric or that the observed curvature is the same as a physical all-subset service valuation.

**[N/O]** For completeness the least-squares minimum of
\(\|\Pi_{\mathcal T}(B_G-\eta\widehat A)\|_2\) over all real \(\eta\) is reported as a lower-bound diagnostic. Its minimizer is not a physical coupling and is never used to alter the model. The exact section 4 witness already rules out every coefficient.

## 9. Consequence for the common physical chain

**[O]** This architecture has actual shared modes, a genuine joint trace, an independently specified interacting reference and nontrivial controller dynamics. These facts do not yield its entropy–area law or marginal compensation on the frozen physical preparation domain. The failure is explicit and integrable.

**[C]** If the earlier spectral/operational geometry gates already fail, these calculations remain bounded diagnostics of the same failed architecture. They cannot promote it to a gravitational realization. Even a hypothetical success for these controller entropies would require a separate proof that they are the relevant physical gravitational boundary entropies and that the matter modular response is the desired local vacuum stress law.

