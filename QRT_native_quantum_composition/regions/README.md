# Transmission costs of sewing actual quantum regions

At finite operational resolution the correlation part of the completion joining deficit has a precise quantum transmission cost on the actual correlated patches. There is an estimate for its derivative along all sufficiently regular preparation directions, with no explicit factor for the number of patches. These results concern statistical composition. Equating the cost to an independently measured transverse area would require additional physics.

## Correlated patches

Let \(P_i=M_i E_i\) be \(m\) disjoint regulated patches, \(M=\prod_i M_i,\ P=\prod_i P_i\). Write \(H_i^*(s)\) for the maximum entropy of an accessible completion of the specified local matter data and \(H^*(s)\) for the joint maximum. Use compatible original budgets so any marginal of a qualifying joint state is locally feasible. Evaluate the following at a joint maximizer \(\rho(s)\), and put \(\Gamma_i=H_i^*-S(\rho_{P_i})\geq0\). With \(C=H^*-S(M)\),

\[
\sum_i C_i-C
=\sum_i\Gamma_i+J_m,\qquad
J_m=\sum_i[S(P_i)-S(M_i)]-S(P)+S(M).
\]

Thus \(J_m\) is the loss of total correlation under the local discards \(P_i\longrightarrow M_i\). Fix any order of the patches. Expanding \(S(E_{1:m}|M)\) by the chain rule gives the exact identity

\[
J_m=\sum_{i=1}^m I(E_i:M_{\ne i} E_{<i}\mid M_i).
\]

Each term has a physical experiment. The sender transfers \(E_i\) to a receiver holding \(M_i\). All \(M_{\ne i}E_{<i}\) are held as an inaccessible reference. The sender has the other purifying systems. In the iid limit, with vanishing global error, shared ebits available and an ideal quantum communication link as the only communication resource, the optimal transmitted qubit rate is \(q_i=I(E_i:M_{\ne i}E_{<i}\mid M_i)/(2\ln2)\). This is quantum state redistribution. A free unmetered classical link together with unlimited ebits would change the accounting. The input to each challenge is the joint state on the physical patches, including its correlations. Independent copies allow estimates of the optimal asymptotic rates. Different challenges can require different allocations of the purifying systems, so the formula specifies a sum of separately implementable optimal rates and does not assert a cheapest multiparty one-pass network protocol. [Devetak and Yard](https://arxiv.org/abs/quant-ph/0612050)

In particular

\[
J_m=2\ln2\sum_i q_i .
\]

This fixes the sign, units, and an independent statistical diagnostic for the **correlation** loss in the optimal joining identity. The identity does not charge for preparing the maximizer or for maintaining its original energy constraints. An operation set that denies access to the stated sender side information can increase its costs. The separate optimizer losses \(\Gamma_i\) must be checked even if all rates vanish. At compatible joint and local optima each nonnegative slack is stationary along any two-sided differentiable accessible path through zero. Nonsmooth budgets need a direct \(o(|s|)\) estimate. Joint and marginal optimization need not share the same low-energy entropy bound.

The reduced case of a three-part overlap \(AB,BC\) gives the corresponding transmission cost \(2\ln2\,q=I(A:C|B)\). It measures the failure of inclusion–exclusion for the entropy of the *actual extension*. If the allowed completions have fixed \(AB,BC\) records, maximizing their joint entropy minimizes this cost because \(S(AB)+S(BC)-S(B)\) is fixed. Equality for one overlapping triple need not give simultaneous compatibility of all optimal extensions. Noncommuting embedded modular observables pose no difficulty for the entropy identity. In sectors with a shared center the region algebras must first be specified. A common classical label conditioned on in all three algebras gives a sector-average CMI. If only some receivers possess that label, its information terms enter as ordinary records. A continuum null plane instead requires a native algebraic result on the chosen cuts or a controlled regulator. Null-plane modular Markov results establish statistical sewing for particular vacuum algebras. [Casini, Testé and Torroba](https://arxiv.org/abs/1703.10656)

## A first-order estimate that survives many subdivisions

Suppose \(\rho>0\) on the regulated patch space, \(X=X^\dagger\) is a traceless tangent, and \(-b\rho\le X\le b\rho\). Define \(g_\rho(X)=\operatorname{tr}X D\log_\rho[X]\). Let \(\delta=J_m(\rho)\). For \(0<u\le 1/(2b)\),

\[
|DJ_m(\rho)[X]|\le\delta/u+u\,g_\rho(X).
\]

To prove it, use the affine comparison states \(\rho_v=\rho+vX\). The inequality \(J_m\ge0\) holds on the whole state space, so the comparison states need not be optimal preparations. Region subscripts on \(g\) mean evaluation on the appropriate marginal and marginal tangent. Direct differentiation yields

\[
\frac{d^2}{dv^2}J_m(\rho_v)=g_P-g_M-\sum_i(g_{P_i}-g_{M_i})\le g_P.
\]

Monotonicity of the BKM metric under partial trace follows by taking two derivatives of relative-entropy data processing at equal states. The integral representation

\[
g_A(X)=\int_0^1\left\langle X,\big[(1-t)L_A+tR_A\big]^{-1}X\right\rangle_{\rm HS}\,dt
\]

uses left and right multiplication by \(A\). It gives \(g_{\rho_v}(X)\le2g_\rho(X)\) for \(|v|\le u\). Taylor's upper bound in both directions and \(J_m(\rho_{\pm u})\ge0\) yield the result. Taking \(u=\sqrt{\delta/g_\rho(X)}\) gives \(2\sqrt{\delta g_\rho(X)}\) if the allowed interval includes that step. At exact saturation \(\delta=0\), passage to \(u\downarrow0\) gives a zero derivative for every such tangent.

This estimate uses the **total** correlation loss of the joined region. There is no additional factor of \(m\) at fixed total loss and susceptibility. For a sequence of physical refinements, sufficient control is \(\delta_\Lambda g_{\rho_\Lambda}(X_\Lambda)\to0\) together with admissible optimizing steps, or directly a sequence of admissible \(u_\Lambda\) for which both terms vanish. Local smoothness and a small individual seam cost give no such total bound by themselves. The susceptibility can diverge at a UV limit. Original energy budgets must also control the sum of the optimality slacks. The same proof for \(I(A:C|B)\) uses \(g_{ABC}+g_B-g_{AB}-g_{BC}\le g_{ABC}\).

The order-bounded estimate can be vacuous at a pure reference. For a regular pure path \(\psi_s\) on \(P\), \(S(P)=0\) throughout. Assume all reduced entropies admit first variations on their reference supports, with newly opened eigenvalues contributing \(o(|s|)\). Define \(D=\sum_i[-\log\rho_{P_i}+\log\rho_{M_i}]-\log\rho_M\) embedded in \(P\). Then

\[
J'_m=2\operatorname{Re}\langle\dot\psi_\perp|(D-\langle D\rangle)|\psi\rangle,
\qquad
|J'_m|\le2\|\dot\psi_\perp\|\sqrt{\operatorname{Var}_{\psi}(D)} .
\]

Logarithms on null subspaces can be set to zero under the stated regularity. This is a different, reference-measurable estimate. Small CMI alone gives no uniform claim over arbitrary tangent norms or singular support changes. For a moving cut the state and the comparison vacuum must be pulled back by the same receiver and affine clock. The vacuum-motion term cancels in a matched state-minus-vacuum linear response. Absolute changes of the regional algebras require the accompanying instrument derivative.

## Operations on a correlated seam

Use actual adjacent matter bits with probabilities \(p_{00}=0.43,\ p_{01}=0.07,\ p_{10}=0.12,\ p_{11}=0.38\). Conditional on each local matter bit \(i\), a local controlled preparation emits a faithful qubit \(\tau_i\). The two Bloch vectors at each station are nonparallel. Each preparation is implementable by a local isometry of its matter flag into the tensor product with a purification of \(\tau_i\), followed by restriction to the declared receiver. The state on all four registers is correlated. At the unperturbed seam \(I(P_1:P_2)=I(M_1:M_2)=0.2101171071\) nats.

Allow arbitrary joint classical source distributions and hold the two conditional preparation channels fixed as the physical accessibility class. For a specified joint matter record the full output is unique, and each specified local matter record fixes its local output. Then all optimizer slacks and \(J_m\) vanish exactly for this entire correlated family. This is a realization of statistical sewing from native conditional emission. The geometry of this register array has no demonstrated optical area response.

To probe an additional source, apply the contact \(U_\theta=\exp[-i\theta |1\rangle\langle1|_{M_2}\otimes Z_{E_1}]\) across the seam. At \(\theta=0\) the joint tangent has Frobenius norm \(0.163286\), but the matter tangent is zero. The original local recovery channels applied to the unchanged matter record miss the perturbation. Nevertheless the first variation of \(J_2\) is exactly zero. The controlled gate shows directly why preservation of the statistical joining slope requires less than recovering the full first-order state. The family with variable contact is an enlarged experiment. The calculated costs refer to its physical output; optimizing across distinct contacts would require new accessibility constraints.

At \(\theta=0.55\) the lost correlation is \(0.0168371\) nats and its contact derivative is \(0.0545799\). The bound above is \(0.149760\). The two state-redistribution rates sum to \(0.0121454\) qubits per copy in either order. A separate faithful six-qubit example with three pairs verifies the order-independent sum and the many-patch Hessian against a centered difference. The numbers evaluate the rate theorems from density matrices, with no experimental implementation of an asymptotic code. [Solver](seam.py) · [All numerical records](seam.json)

## Refining a transmission

For a fixed correlated source and a single receiver, transfer a message split into \(C_1,C_2\), preserving its purification with reference \(R\). The chain rule

\[
I(C_1C_2:R|B)=I(C_1:R|B)+I(C_2:R|BC_1)
\]

gives the exact sequential replacement of the optimal redistribution rate. The first transfer leaves \(C_2\) with the sender and preserves it. The second uses the first transmitted message as side information. The corresponding state-merging identity with free classical communication is \(S(C_1 C_2|B)=S(C_1|B)+S(C_2|BC_1)\) for the *net Bell-pair cost*. These statements attach native information rates to different resource accounts. In particular, a conditional merging rate may be negative. None imposes a sign on a ratio to physical proper area. [Quantum state merging](https://arxiv.org/abs/quant-ph/0512247)

Purely descriptive subdivisions of a fixed physical channel impose a further restriction on any proposed refinement dynamics. For any \(C^1\) family of semigroups \(\Phi_\ell^\lambda\), \((\Phi_{\ell/m}^\lambda)^m=\Phi_\ell^\lambda\) for each \(\lambda\), so differentiation gives precisely the same endpoint tangent at every subdivision depth. The insertion propagates through each of the \(m\) slots by the product rule. The derivation applies in the presence of a passive entangled reference by tensoring each operation with its identity.

For an explicit primitive, physically implementable qubit channel, take isotropic depolarization of rate \(\gamma>0\) and coherent precession at frequency \(\nu\) about \(z\). On Bloch vectors the transfer is \(e^{-\gamma\ell}R_z(\nu\ell)\). It can be realized with local precession and Poisson replacement by an unpolarized spin, tracing out its bath. A transverse input of magnitude \(p\) gives two mutually orthogonal and equally sized output derivatives \(p\ell e^{-\gamma\ell}\) with respect to \(\gamma\) and \(\nu\). At \(p=0.7,\ell=1.2,\gamma=0.44,\nu=0.73\) both singular values remain \(0.495418\) from one interval to 512 subdivisions. The finest endpoint differs by \(1.2\times10^{-14}\) in Bloch norm. Evolving for \(m\ell\) instead sends both slopes to zero. Measuring the intermediate reservoir records or wiring in additional relays produces a different experiment. These exact identities show why closed composition of channel presentations alone cannot force a rank-one response on a screen, even for a primitive transmission. They leave all source or orientation labels available to the endpoint observers.

Statistical emission and quantum redistribution supply physical regional composition rules with observable error terms. Their resource units are qubits or ebits. Whether the original spectral resource operations convert those rules into proper area with the same intensive positive coefficient for all directions, frequencies and observers is a separate question. No gravitational action, threshold tariff, or angular averaging entered the regional calculation.
