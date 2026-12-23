# WP16G — Local and asymptotic equilibrium

28 November 2026. **A physical common set of conserved cell charges can induce local statistical stationarity for every union of those cells. It does not impose stationarity on arbitrary cuts carrying charge flux. Separately, subextensive mutual information does not control its first variation. Both limitations matter before a statistical balance can be exported to local gravitational regions.**

The report provides exact transfer theorems, a common-domain realization in E's spectral hub, and a positive-state asymptotic control. It does not attempt the independent WP-M localization programme.

## G1. Recovering the full local-transfer identity

Let a physical extension \(\mathcal E_R\) map a regional preparation domain to a common parent, preserve its regional restriction, and send the regional reference to the parent reference. With explicitly defined generalized entropies
\[
F_\Omega=S_\Omega+\langle L_\Omega\rangle,\qquad
F_R=S_R+\langle L_R\rangle,
\]
the exact identity \(S_\Omega=S_R+S_{\bar R}-I(R:\bar R)\) gives
\[
\boxed{dF_R=dF_\Omega-dS_{\bar R}+dI(R:\bar R)
+d\langle L_R\rangle-d\langle L_\Omega\rangle.}
\tag{G1}
\]
The differential is taken along the specified extension, including moving comparisons if present. Thus global stationarity transfers exactly when the remaining complement, correlation and boundary terms vanish on the physical domain.

For a fixed linear extension, define
\[
B_R=\mathcal E_R^*(K_\Omega+L_\Omega)-(K_R+L_R).
\]
On a fixed-support affine regional domain, transfer holds if \(B_R\) lies in the span of normalization and **independent physical charge gradients**. This is the operational version of the quotient criterion in F. It is not a new source of physical constraints.

WP15's exact single-excitation extension had
\[
\mathcal E_R(\rho_R)=\rho_{R,1}\otimes|0_{\bar R}\rangle\langle0_{\bar R}|
+p_{R,0}|0_R\rangle\langle0_R|\otimes I_c/c,
\]
so that
\[
S(\mathcal E_R(\rho_R))=S(\rho_R)+p_{R,0}\log c.
\tag{G2}
\]
Here \(c\) was a physical count of available exterior excitation positions. The extension controlled the defect at fixed regional charge. That charge budget was a supplied preparation/isolation condition; the full ring did not conserve every regional charge.

## G2. General boundary-sector reservoirs

A useful generalization is a physical direct-sum regional algebra with charge blocks \(\rho_{R,z}\), \(p_z=\operatorname{Tr}\rho_{R,z}\). Suppose a specified extension is
\[
\mathcal E_R(\rho_R)=\bigoplus_z \rho_{R,z}\otimes\tau_{\bar R,z},
\tag{G3}
\]
with fixed normalized complement states and orthogonal globally distinguishable blocks. It is CPTP on this physical algebra and preserves the regional restriction. Listing its eigenvalues gives
\[
S(\mathcal E_R(\rho_R))
=S(\rho_R)+\sum_zp_zS(\tau_{\bar R,z}).
\tag{G4}
\]
The entropy-transfer defect is the central operator
\[
B_R=\bigoplus_zS(\tau_{\bar R,z})I_{R,z},
\]
before any additional extension terms are included. Therefore it is controlled by independently fixed boundary charges exactly when its sector values are affine in those charges on the allowed domain.

This includes \(\tau_{\bar R,z}=I_{d_z}/d_z\), with defect \(\log d_z\), but no area interpretation follows. Fixing every sector probability always removes the defect mathematically; it is physically justified only if those weights really cannot change under the selected preparation and exchange rules. Charge matching alone need not prevent exchanging probability between matching sectors.

If \(\tau_{\bar R,z}\) depends on the preparation, differentiation also gives \(\sum_zp_z\,dS(\tau_{\bar R,z})\). If coherent inter-sector operations are allowed, the direct-sum extension (G3) may no longer describe the whole physical algebra. Its scope must be enlarged or the claim restricted.

## G3. Conservation laws supply flux equations, not all regional budgets

Let \(Q=\sum_iq_i\) and let the physical Hamiltonian be a sum of local terms \(H_Z\). Suppose each interaction term conserves the charge on its own support:
\([H_Z,\sum_{i\in Z}q_i]=0\). For a region \(R\),
\[
\frac{dQ_R}{dt}=i[H,Q_R]
=i\sum_{Z:\,Z\cap R\ne\emptyset,\ Z\cap\bar R\ne\emptyset}
[H_Z,Q_R].
\tag{G5}
\]
*Proof.* Terms wholly outside \(R\) commute by disjoint support. Terms wholly inside commute with the summed charge by the local conservation assumption. Only crossing terms remain.

Equation (G5) is an operator continuity equation with boundary flux. Total conservation does not imply that its right-hand side vanishes. Zero expectation current in one stationary reference is weaker still: it does not constrain every allowed variation of regional charge.

A physically isolated boundary, or a decomposition into cells for which every \(H_Z\) stays within a cell and preserves its cell charge, gives **operator** zero flux for unions of cells. This is a genuine independent mechanism. A connected transport model with nonzero crossing currents cannot simply be assigned zero flux on every arbitrary region. In particular, requiring operator zero flux for every singleton charge removes transport of that charge across all edges; it is a strong dynamical restriction, not a consequence of thermal equilibrium.

Variational stationarity additionally specifies which conserved quantities are held fixed between preparations. Conservation during a single trajectory does not by itself say that all possible preparations have the same conserved values. The standard statistical procedure fixes a common set of independently measured constants of motion and varies the remaining state. Choosing those constants once before choosing regions avoids designing a separate entropy-cancelling budget for each cut.

## G4. One common domain and a family of local regions in the spectral hub

In E's shared model,
\[
Q_i=n_{C_i}+n_{M_i},\qquad
H=H_0+\sum_iJ_i(\sigma^+_{C_i}\sigma^-_{M_i}+\mathrm{h.c.}).
\]
The Hamiltonian preserves every pair charge \(Q_i\) and the spectator charge. These observables and couplings are specified before any entropy is computed. The common statistical domain fixes their expectations, and may fix the mean interaction energy as well.

For **every union of complete pairs**, \(Q_R=\sum_{i\in R}Q_i\) has zero flux as an operator. Its reference is the corresponding restriction of the common product Gibbs preparation:
\[
\sigma_R=\bigotimes_{i\in R}
\frac{e^{-\beta\epsilon_i(n_{C_i}+n_{M_i})}}{Z_i}.
\]
Its marginal modular sum is
\[
K_{G_R}+K_{M_R}=
\beta\sum_{i\in R}\epsilon_i Q_i+c_RI.
\tag{G6}
\]
Therefore the **same** physical global domain gives
\[
dS_{G_R}+dS_{M_R}=0
\tag{G7}
\]
for every such region. Its separate derivatives can be nonzero when excitation moves between the controller and its matter partner. No new charge budget is introduced after a region is chosen.

The product reservoir extension \(\rho_R\mapsto\rho_R\otimes\sigma_{\bar R}\) preserves the common reference and all complement charges. Because no pair interaction crosses this partition, controlling the regional interaction expectation also controls the full mean-energy budget. It gives the product case of (G1). On the explicit diagonal paths in E14, interaction expectation is exactly zero, making the energy check immediate.

The new code checks one-, two- and three-pair regions; their charge-flux operator norms vanish. In contrast, the flux operator for a **single controller** is nonzero, and that controller entropy changes. The closed-pair partition is therefore a real restriction visible in the dynamics, not a universal localization theorem.

The reference is stationary under the exchange Hamiltonian, so its unitary orbit supplies no nonzero preparation tangent. The nontrivial paths are positive density preparations with the same independently measured constants of motion, as in ordinary constrained statistical mechanics. The code also evolves an off-equilibrium preparation to show that the specified exchange can physically transfer controller population. These two uses of dynamics are kept distinct.

This constitutes a finite family of compatible statistical regions. Independent pairs are dynamically special and may be disconnected in the interaction architecture. The result does not establish arbitrary overlapping balls, all timelike normals, a continuum vacuum or a boundary entropy. Restoring interactions between cells changes (G5) and requires their flux or conditional-reservoir terms to be analyzed.

## G5. Uniform first-variation control

Suppose a sequence of physically compared entropy functionals has
\[
F_N=F_N^{(0)}+R_N
\]
on a fixed family of variation spaces with declared norms. A sufficient condition for transferring normalized stationarity at scale \(a_N>0\) is
\[
\sup_{\|v\|_{\rm phys}\le1}|dR_N(v)|=o(a_N),
\tag{G8}
\]
with the same uniformity for all complement, correlation, boundary and comparison terms in (G1). The proof is the direct bound
\[
|dF_N(v)-dF_N^{(0)}(v)|/a_N
\le\|dR_N\|_*/a_N.
\]
Uniform \(R_N=o(a_N)\) as functions is insufficient.

For macroscopic exchange counts one may take \(a_N=N\). If \(S_{G,N}=Ns_G+r_G\), \(S_{M,N}=Ns_M+r_M\), and the relevant mutual-information derivative and \(dr_G,dr_M\) are \(o(N)\) uniformly, equality of leading thermodynamic potentials transfers to leading entropy compensation along bounded physical exchange variations. Without these derivative bounds, a concentration theorem for the macrostate distribution does not control all state or geometry responses.

An independently established operator residual bound from F7 is one way to obtain (G8). Another is a uniform bound on the response of each physical boundary term together with a bound on the number of affected terms. Both require control of how admissible operations scale; they cannot be inferred from a scalar area-law value.

## G6. An explicit positive-state counterexample to a value-only argument

Consider two classical bits with joint diagonal probabilities
\[
\rho(c)=\frac14\operatorname{diag}(1+c,1-c,1-c,1+c),\qquad |c|<1.
\]
Both marginals are exactly maximally mixed. Their mutual information is
\[
I(c)=\tfrac12[(1+c)\log(1+c)+(1-c)\log(1-c)],
\quad I'(c)=\operatorname{arctanh}c.
\]
Adjoin \(N\) independent uncorrelated bulk bits if a growing physical system is desired; all cross-cut mutual information still resides in these two boundary bits. Let the smooth physical preparation family be
\[
c_N(x)=0.3+0.1\sin(N^2x).
\]
Every state remains uniformly faithful on this two-bit factor because \(0.2\le c_N\le0.4\). Yet
\[
I_N=O(1)=o(N),\qquad
\left.\frac{dI_N}{dx}\right|_{x=0}
=0.1N^2\operatorname{arctanh}(0.3).
\tag{G9}
\]
Thus \(dI_N/N\) diverges. The numerical checks use \(N=10,30,100,300\) and independent finite differences. This is an algebraic counterexample concerning uniformity, not an additional candidate geometric realization.

Its preparation speed grows as \(N^2\). That is precisely why a **uniform physical control norm** is needed. The example does not claim divergence under uniformly bounded microscopic generators; it disproves the inference from subextensive information values alone. Uniformly bounded controls, locality, spectral bounds and renormalized response estimates can exclude such families, but must be supplied and checked.

Correlation effects on exchange are physical, not merely bookkeeping. For example, [Micadei et al.](https://arxiv.org/abs/1711.03323) measure how initial correlations change energy-transfer behavior. Their setting is cited for the role of correlations, not as a derivation of local gravitational equilibrium.

## G7. Thermodynamic scale versus gravitational small-region scale

For a large region of linear size \(L\) in \(d\) dimensions, a controlled \(O(L^{d-1})\) boundary derivative can be negligible relative to an \(O(L^d)\) bulk response. This is a macroscopic thermodynamic statement. The gravitational small-ball argument uses a different normalization.

In the flat 3+1 central-slice benchmark,
\[
w_\ell(r)=\frac{\ell^2-r^2}{2\ell},\qquad
\int_{B_\ell}w_\ell\,d^3x=\frac{4\pi\ell^4}{15}.
\]
To recover a local equation, a combined entropy-balance residual \(e(a,\ell;v)\) must obey
\[
\sup_{\|v\|_{\rm phys}\le1}
\frac{|e(a,\ell;v)|}{\ell^4}\longrightarrow0
\tag{G10}
\]
in a controlled joint regime \(a/\ell\to0\), with \(\ell\) small relative to macroscopic state and curvature scales. A surface estimate of order \(\ell^2\) is not negligible at this normalization. UV area terms must first be treated in the common geometric/counterterm prescription, leaving a controlled retained response.

The values of a mutual information, a relative entropy or a fitted lapse do not establish (G10). Neither does a proof at one fixed region or one radius. The comparison must handle the same physical perturbation across the required regions and normals; arbitrary separately chosen perturbations cannot be assembled into one spacetime response tensor.

## G8. Interface with the independent localization programme

WP16 requires from a future localization realization:

- Physically accessible localized algebras and their operational identification.
- A common parent/complement or appropriate duality structure, including gauge-center conventions.
- Compatible spectral spatial geometry with independent area and volume.
- A physical reference and relativistic modular response in the same units and clock convention.
- Comparison maps and actual integrable perturbations across regions and, for gravity, across the required normals.

WP16 can supply conditional mathematical requirements:

- A precisely chosen entropy prescription and an independently counted boundary measure.
- The general statistical constraint theorem of E.
- The exact/approximate spectral-area gradient certificate of F.
- The extension, complement, correlation and flux conditions in G1–G8.
- The normalized error requirement (G10).

It has not supplied all those physical ingredients in one model. The thermal spectral hub supplies real variable service area and physical statistical compensation, but its internal controller entropy fails F's area test and has no justified spatial boundary interpretation. The independent boundary-counting model in D addresses a different step and cannot be silently substituted for that controller entropy.

**Outcome.** Local statistical equilibrium can follow from one independently defined set of conserved cell charges for a restricted region family. Arbitrary cut stationarity and the continuum gravitational conclusion remain conditional on flux, comparison and uniform-response control. No WP-M localization theorem is claimed here.
