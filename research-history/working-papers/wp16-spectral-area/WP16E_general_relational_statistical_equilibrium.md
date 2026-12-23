# WP16E — General relational statistical equilibrium

28 November 2026. **The uniform-shell compensation criterion is constant products of actual sector dimensions, generalized to a constraint-span condition. Nonuniform sector weights and within-sector correlations add explicit modular defects. Common physical temperature gives a different finite-temperature mechanism, independent of equal dimensions. In the shared spectral hub it permits nonzero compensation and changing service area, but does not produce an entropy–area law.**

All finite statements below are proved directly. Numerical evidence is in [equilibrium_general_sectors.json](data/equilibrium_general_sectors.json), [equilibrium_thermal_spectral_hub.json](data/equilibrium_thermal_spectral_hub.json) and [equilibrium_validation.json](data/equilibrium_validation.json). The code is [general_sector_equilibrium.py](code/general_sector_equilibrium.py). Historical novelty is not claimed for the statistical identities.

## E1. Exact sector theorem and its embedding assumptions

Fix a physical tensor-factor embedding
\[
\mathcal H_Q=\bigoplus_{q\in\mathcal Z}
\mathcal H_{G,q}\otimes\mathcal H_{M,Q-q}
\ \subset\ \mathcal H_G\otimes\mathcal H_M,
\quad g_q=\dim\mathcal H_{G,q},\quad m_q=\dim\mathcal H_{M,Q-q}.
\tag{E1}
\]
Different \(q\) are orthogonal and distinguishable by the physical charge on **both** sides. Every listed block is nonempty. The label can be a vector of commuting charges. Set \(D=\sum_qg_qm_q\), \(P=P_Q\), and \(\sigma=P/D\). Entropies use the ordinary physical trace after the stated gauge reduction.

**Theorem E.1.** On the marginal supports,
\[
\sigma_G=\bigoplus_q\frac{m_q}{D}I_{g_q},\qquad
\sigma_M=\bigoplus_q\frac{g_q}{D}I_{m_q},
\]
and
\[
\boxed{B:=P(K_G\otimes I+I\otimes K_M)P
=\bigoplus_q\log\frac{D^2}{g_qm_q}\,I_{g_qm_q}.}
\tag{E2}
\]
*Proof.* The partial trace of the identity on a \(g_qm_q\)-dimensional tensor block is \(m_q I_{g_q}\), or \(g_q I_{m_q}\) on the other side. Orthogonal local charge sectors eliminate cross terms. Taking logarithms of these positive block densities gives (E2). No assumption about a continuum geometry enters.

The joint state is faithful on \(P\mathcal H\). Its supported traceless Hermitian variations include coherences between the \(q\)-branches. Equation (E2) is a scalar on each branch, so such off-diagonal tangents have zero first derivative automatically; they must not be discarded when claiming an all-tangent theorem. Physical operations may mix local charge branches while conserving total \(Q\).

Repeated physical multiplicities are counted in \(g_q,m_q\) exactly once. A repeated label that is not locally distinguished on both sides cannot simply be split into separate summands: its partial traces must be recomputed. A gauge singlet pairing of representation spaces is not automatically a physical product factor; one must use its actual embedding or the intended algebraic trace/edge extension. In general an isometry \(W:\mathcal H_{\rm phys}\to\mathcal H_G\otimes\mathcal H_M\) gives the correct compressed gradient \(W^\dagger(K_G+K_M)W\), but dimensions alone need not determine it.

Noncommuting total charges do not generically admit the simultaneous sharp decomposition (E1). Their **expectation** constraints are covered by E2 below. A nonuniform microscopic prior is a different reference; its modular operators must be calculated rather than inferred from \(D\).

## E2. Full tangent space and independent constraints

Let the physical affine budgets be \(\operatorname{Tr}\rho C_a=c_a\) on the chosen support, with no assumption that the \(C_a\) commute. Define
\[
\mathcal T=\{X=X^\dagger=PXP:\operatorname{Tr}X=0,\
\operatorname{Tr}XC_a=0\},\quad
\mathcal C=\operatorname{span}_{\mathbb R}\{P,PC_aP\}.
\]
Faithfulness makes every \(X\in\mathcal T\) locally integrable to the positive path \(\sigma+tX\).

**Theorem E.2.**
\[
d(S_G+S_M)|_{\mathcal T}=0
\quad\Longleftrightarrow\quad B\in\mathcal C.
\tag{E3}
\]
In particular, with normalization as the only affine budget, this holds if and only if all \(g_qm_q\) are equal.

*Proof.* The entropy first law gives \(d(S_G+S_M)(X)=\operatorname{Tr}BX\). In the real Hilbert space of supported Hermitian operators, \(\mathcal T=\mathcal C^\perp\); its annihilator is \(\mathcal C\). Apply (E2). Noncommutation changes neither the linear algebra nor positivity of sufficiently small state variations.

If the \(C_a\) are sectorwise scalar, \(C_a|_q=c_a(q)I_q\), the criterion is exactly
\[
\log g_q+\log m_q=c+\sum_a\lambda_a c_a(q)
\tag{E4}
\]
for some real coefficients, with signs absorbed into the \(\lambda_a\). For general operators it is (E3), not a classical relation between eigenvalue labels. Adding an off-diagonal constraint can affect the tangent space, but it does not by itself turn a nonaffine diagonal sequence into an affine one.

The script forms literal embeddings and partial traces for:

| Physical dimensions \((g_q;m_q)\) | Products | Conclusion |
|---|---|---|
| \((1,2,3);(6,3,2)\) | \((6,6,6)\) | Full stationarity with unequal local dimensions |
| \((1,2,4);(2,2,2)\) | \((2,4,8)\) | Stationarity at fixed mean branch charge \(q=0,1,2\) |
| \((1,2,3);(2,3,4)\) | \((2,6,12)\) | Nonzero residual even with that charge fixed |
| \((4,12);(2,1)\) | \((8,12)\) | WP15's unequal-count obstruction retained |

The second test also includes an independently specified off-diagonal charge not commuting with \(q\); the operator criterion still works. These are small algebraic verification fixtures, not additional physical geometric models.

## E3. Nonuniform product blocks and interacting blocks

Assume first
\[
\sigma=\bigoplus_qp_q\,\alpha_q\otimes\beta_q,\qquad
p_q>0,\quad\alpha_q>0,\quad\beta_q>0,
\]
with normalized conditional densities and the embedding hypotheses of E1. Then
\[
B|_q=-2\log p_q\,I-\log\alpha_q\otimes I-I\otimes\log\beta_q,
\]
\[
\boxed{B-K_\sigma=\bigoplus_q(-\log p_q)I_q.}
\tag{E5}
\]
The first identity follows by tracing each conditional product; the second subtracts the logarithm of \(p_q\alpha_q\otimes\beta_q\). Thus even if joint maximum entropy makes \(K_\sigma\) a physical constraint combination, sector probabilities can prevent marginal-sum stationarity. At fixed every \(p_q\), that central defect vanishes on the domain; fixing those weights is additional physical information.

For a correlated conditional density,
\[
\sigma=\bigoplus_qp_q\tau_q,\qquad
\alpha_q=\operatorname{Tr}_M\tau_q,\quad
\beta_q=\operatorname{Tr}_G\tau_q,
\]
one instead obtains
\[
B-K_\sigma=\bigoplus_q[-\log p_q\,I+\ell_q],\qquad
\ell_q=\log\tau_q-\log\alpha_q\otimes I-I\otimes\log\beta_q.
\tag{E6}
\]
Its conditional expectation is
\[
\operatorname{Tr}\tau_q\ell_q=I(G:M)_{\tau_q},\qquad
I(G:M)_\sigma=H(p)+\sum_qp_qI(G:M)_{\tau_q}.
\tag{E7}
\]
This is **ordinary bipartite mutual information within a sector**, not tripartite conditional mutual information. The classical conditioning by \(q\) should not obscure that distinction.

If the interacting state has coherences between the local-charge branches, (E5)–(E7) need not apply. On the physical support, with each marginal term compressed to that support, the always valid faithful-state identity is
\[
\mathcal L_\sigma=\log\sigma-P(\log\sigma_G\otimes I+I\otimes\log\sigma_M)P,
\qquad B=K_\sigma+\mathcal L_\sigma,
\quad\langle\mathcal L_\sigma\rangle_\sigma=I(G:M)_\sigma.
\tag{E8}
\]
At a joint stationary reference, marginal-sum stationarity is equivalent to \(\mathcal L_\sigma\in\mathcal C\). A small expectation \(I\) is not an operator norm estimate on \(\mathcal L\), nor a bound on its pairing with all allowed variations.

For a true interacting Gibbs state of \(H=H_G+H_M+H_{\rm int}\), the reduced modular generator generally contains a Hamiltonian of mean force. With \(Z_M=\operatorname{Tr}e^{-\beta H_M}\),
\[
H_G^*=-\beta^{-1}\log\frac{\operatorname{Tr}_M e^{-\beta H}}{Z_M},
\qquad K_G=\beta H_G^*+\log(Z/Z_M).
\]
It is not generally \(\beta H_G+\mathrm{constant}\). The operator and coupling dependence are explicit in [Campisi–Talkner–Hänggi, equations (11)–(13)](https://arxiv.org/pdf/0902.3879). This is a scope correction, not a universal assertion that interactions always destroy equilibrium: symmetry can make the defect a constrained charge.

A uniformly mixed degenerate ground space is faithful on its ground support, so the operator criterion still applies there. The dimension-only formula additionally needs the actual tensor-block embedding (E1); a generic entangled ground subspace does not have it. A unique ground state freezes exact ground-energy preparations. Neither case selects a relativistic vacuum or its local modular Hamiltonian. Relative entropy or a relative modular operator can compare independently specified references, but positivity of that comparison supplies no missing stationarity constraint by itself.

## E4. A finite-temperature theorem independent of balanced counts

**Theorem E.3 (common generalized potentials).** On a specified physical tensor product, let
\[
\sigma_G=Z_G^{-1}e^{-\sum_a\lambda_aQ_{G,a}},\qquad
\sigma_M=Z_M^{-1}e^{-\sum_a\lambda_aQ_{M,a}},
\quad \sigma=\sigma_G\otimes\sigma_M.
\]
Then
\[
K_G+K_M=\sum_a\lambda_a(Q_{G,a}+Q_{M,a})+\log(Z_GZ_M)I.
\tag{E9}
\]
Every supported fixed-total-charge tangent therefore satisfies
\[
dS_G+dS_M=0,\qquad
dS_G=\sum_a\lambda_a\,d\langle Q_{G,a}\rangle.
\tag{E10}
\]
The response can be nonzero in each subsystem, and their dimensions may differ arbitrarily.

*Proof.* Take the two logarithms and add. This proves (E9) without commutativity among charges on the same side. The first law and the physical total-charge budgets give (E10). For any state with the same total charge expectations,
\[
S(\sigma)-S(\rho)=D(\rho\Vert\sigma)\ge0.
\]
At the product reference, the mutual-information gradient is zero because (E8) vanishes as an operator. This is the independently identified reason the joint and marginal-sum derivatives agree.

For energy exchange, the shared multiplier is physical \(\beta\), and \(dS_G=\beta\,dE_G=-\beta\,dE_M\). A chosen Hamiltonian and thermal preparation select \(\beta\); self-KMS modular dynamics would not. Different temperatures instead produce \((\beta_G-\beta_M)dE_G\), unless energy exchange is forbidden. Detailed balance for a supplied bath can justify a stationary ensemble, but it does not identify its entropy with an area.

This is standard thermodynamics expressed on the complete physical tangent space. Its value here is that it can act on the actual spectral-hub controllers, whose state changes their independently measured communication service. It is not another \(\beta=0\) equal-count shell.

## E5. Shared physical spectral hub at nonzero temperature

Use B/C's three controller qubits \(C_i\), the fixed controlled erasure isometries and the same single-link service convention. The excited occupation \(p_i=\langle n_{C_i}\rangle\) gives
\[
\eta_i=1-p_i/2,\quad r_i=(1-p_i/2)^{-1},\quad s=\sum_i r_i,
\qquad A_{\rm spec}=\sqrt{s\,r_1r_2r_3}.
\tag{E11}
\]
Here \(\eta_i\) is a channel success probability, not an entropy coefficient. The genuine spectral completion and side-length interpretation are proved in B/C. The statistical work does not replace them by an arbitrary graph metric.

Each individual link attempt consumes an independent fresh copy of the **global** controller preparation, accesses \(C_i\) and discards the unused controllers. Thus marginal \(p_i\) determine these services even for a correlated controller preparation. Controller preparation, storage and work costs remain outside this declared attempted-qubit budget. A combined thermodynamic/communication resource theory would have to include them.

Assign physical gaps
\[
\epsilon=(0.6,1.1,1.7),\qquad \beta=0.8.
\]
Three matter partners \(M_i\) have the same respective gaps. A fourth matter spectator has gap \(0.9\). The controller dimension is 8 and matter dimension 16. Set
\[
Q_i=n_{C_i}+n_{M_i},\quad Q_4=n_{\rm spectator},\qquad
H_0=\sum_{i=1}^3\epsilon_iQ_i+0.9Q_4,
\quad \sigma=Z^{-1}e^{-\beta H_0}.
\tag{E12}
\]
The thermal occupations are \(p_i^*=(1+e^{\beta\epsilon_i})^{-1}\). This is an ordinary physical Hilbert trace and a nonzero-temperature canonical preparation. No area appears in its weights.

An independently specified resonant exchange is
\[
H_{\rm ex}=\sum_iJ_i(\sigma^+_{C_i}\sigma^-_{M_i}+\mathrm{h.c.}),
\quad J=(0.21,0.29,0.37),\qquad H=H_0+H_{\rm ex}.
\tag{E13}
\]
Every \(Q_i\) and \(H_0\) commute with \(H\). The reference commutes with \(H_{\rm ex}\), hence is stationary after coupling is switched on. It is Gibbs for **\(H_0\)**, and a stationary generalized equilibrium for **\(H\)**; it is not the canonical Gibbs state of \(H\). Actual dynamics of other preparations transfers controller population to matter and changes the measured spectral area.

The common variation domain fixes the four \(Q_i\) expectations, the mean \(H\), and, for the area comparison only, the independently measurable \(s\). This last budget is half the triangle perimeter. **It is not three-dimensional volume.** There is no reconstructed 3D volume in this interface test, so it cannot satisfy the gravitational fixed-volume gate.

Two exact physical paths are
\[
r(t)=r^*+t\,v,\quad v=(1,0,-1)\ \text{or}\ (0,1,-1),\qquad
p_{C_i}(t)=2[1-1/r_i(t)],\quad
p_{M_i}(t)=2p_i^*-p_{C_i}(t).
\tag{E14}
\]
The spectator stays fixed. The density is the product of these seven diagonal qubit states. For \(|t|\le0.02\) every population is strictly between zero and one. Each \(Q_i\), \(s\), and mean \(H\) is preserved **exactly**. The exchange has zero expectation in every diagonal preparation, independently of its entropy.

At the reference the first-law slopes are

| Path direction in \(r\) | \(dS_G/dt\) | \(dS_M/dt\) | \(dA_{\rm spec}/dt\) |
|---|---:|---:|---:|
| \((1,0,-1)\) | −1.56472600 | +1.56472600 | −0.10608204 |
| \((0,1,-1)\) | −0.91100544 | +0.91100544 | −0.05300024 |

The full projected \(K_G+K_M\) residual is \(1.98\times10^{-12}\). These paths have genuine geometry-service and entropy responses; F tests the area gradient on the complete constraint tangent space and finds failure of every scalar entropy/area coefficient. \(S_G\) here is a physical **internal controller entropy**. Its identification with a spatial boundary entropy has not been justified.

The paths are ensemble preparation variations, not unitary motion from the equilibrium reference, which is stationary. The code separately evolves a nonequilibrium preparation under (E13), verifying nonconstant service area and conserved bare energy. Its perimeter need not stay fixed during that trajectory: the geometric budget is a comparison constraint on (E14), not a conserved charge of every dynamical motion.

## E6. True interacting reference and the symmetry qualification

For the same controller/matter architecture, take
\[
H_{\rm int,true}=H_0+H_{\rm ex}+0.35n_{C_1},\qquad
\tau=Z^{-1}e^{-0.8H_{\rm int,true}}.
\tag{E15}
\]
The detuning is specified as a physical local energy, not fitted to an entropy. The pair charges remain conserved, and \(\tau\) is the actual faithful Gibbs state of this interacting generator.

Projecting \(K_{\tau_G}+K_{\tau_M}\) off normalization, those four charges and \(H_{\rm int,true}\) leaves Hilbert–Schmidt norm **1.05726661**. Normalize that residual to obtain an explicit tangent \(X\). It preserves all these affine budgets, and \(\tau+tX>0\) for
\[
|t|<\frac{\lambda_{\min}(\tau)}{2\|X\|_\infty}.
\]
The joint entropy derivative is zero, whereas the marginal-sum derivative equals the positive residual norm; an independent finite difference confirms it. Equation (E8) identifies the entire difference as the mutual-information derivative.

For exactly symmetric resonant pairs, symmetry can instead make the two reduced modular coefficients equal, so their sum is a function of the constrained \(Q_i\) even with interaction. The detuned control removes that special protection. The conclusion is therefore **generic insufficiency of global interacting Gibbs equilibrium**, not that every interaction destroys compensation.

## E7. Dominant macrostates are a different statement

Let independently counted multiplicities obey, for \(x=X_G/N\),
\[
\log\Omega_{G,N}(Nx)=Ns_G(x)+r_{G,N}(x),\quad
\log\Omega_{M,N}(N(X-x))=Ns_M(X-x)+r_{M,N}(X-x).
\]
Assume a compact feasible domain, subexponentially many admissible macrostate bins with a mesh approaching the maximizer \(x_*\), uniform \(r_{G,N}+r_{M,N}=o(N)\), and a continuous function with a unique interior maximum \(x_*\),
\(f(x)=s_G(x)+s_M(X-x)\). Counting gives
\[
p_N(x)\propto\exp[Nf(x)+o(N)].
\]
For any closed set separated from \(x_*\), continuity and the strict maximum give \(f\le f(x_*)-\delta\). Comparing its total weight with a bin near \(x_*\), including the subexponential bin count, bounds its probability by \(\exp[-N\delta+o(N)]\). At a differentiable interior maximum,
\[
s_G'(x_*)=s_M'(X-x_*).
\tag{E16}
\]
This is equality of generalized thermodynamic potentials. A nonunique maximum, boundary maximum or nonconcave entropy requires the corresponding phase/constraint analysis; canonical and microcanonical ensembles are not automatically equivalent. [Ellis–Haven–Turkington](https://arxiv.org/pdf/math/0012081) provides explicit ensemble-equivalence hypotheses.

Equation (E16) describes the count-dominant macrostate. It does not state that the mixed ensemble's two marginal entropies are stationary on every state tangent. In the uniform sector model, branch probabilities are \(p_q=g_qm_q/D\); the full marginal-sum condition is still (E3), even when \(p_q\) is sharply concentrated. WP15's constant-products case is flat statistical weight across its retained branches, not the generic condition of a sharp macroscopic maximum.

To transfer **first variations** of the count entropy uniformly one additionally needs
\[
\sup_{\|v\|\le1}|dr_{G,N}(v)+dr_{M,N}(v)|=o(N)
\tag{E17}
\]
on the declared physical control norm, and the corresponding correlation/measure bounds. Uniform entropy rates alone do not imply this. G gives a positive-state mutual-information counterexample and the stronger small-region normalization needed for gravity.

**Result.** The sector theorem, nonuniform/interacting defect, common-potential theorem and finite-temperature shared-hub realization extend WP15 substantially. No balanced-count postulate is made universal. No controller entropy is promoted to gravitational boundary entropy, and no spectral-area law is obtained from the compensation theorem alone.
