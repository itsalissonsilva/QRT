# WP17J — Spectral–modular gravitational integration

28 November 2026. **WP17 closes a finite connected boundary compatibility problem on a stated physical domain. It does not close the relativistic gravitational problem.** Physical volume, vacuum modular stress and Newton normalization remain absent in its common realization.

The integration formula below separates charge–area correspondence from the statistical-potential hypothesis. It retains the comparison, small-ball and normalization qualifications of [WP15G](../WP15_quantum_relational_theory_foundations_and_variational_principles/WP15G_spectral_modular_gravitational_equilibrium.md) and [WP16J](../WP16_quantum_geometric_entropy_and_spectral_area/WP16J_spectral_modular_gravitational_integration.md). No independent WP-M result is assumed completed or modified.

## 1. Common data and five distinct residuals

Fix one physical theory, independently reconstructed regional boundary, state/geometry comparison, reference and physical tangent space \(\mathcal T_B\). Every covector below acts on the same \(X\in\mathcal T_B\). Moving algebras, supports, measures and embeddings require their own comparison derivatives; a fixed-matrix first law does not account for them.

Let \(Q_G\) be an independently defined charge, \(\lambda\) its selected potential, \(A,V\) independently reconstructed area and enclosing volume, and \(\kappa\) an independently established charge–area factor. Set \(\eta=\lambda\kappa\) at this fixed reference. Do not recompute a fitted modular reference at each perturbed state.

Define
\[
\begin{aligned}
e_{\rm stat}&=dS_G+dS_M,\\
e_{\rm pot}&=dS_G-\lambda\,d\langle Q_G\rangle,\\
e_Q&=d\langle Q_G\rangle-\kappa\,dA,\\
e_{\rm mod}&=dS_M-d\langle K_B\rangle,\\
e_{\rm curv}&=dA-\frac2\ell dV+2\pi\,d\mathcal S_{\rm spec}[w_B].
\end{aligned}
\tag{J1}
\]
Here \(K_B\) is the fixed reference regional matter first-law observable/pairing, not the standard full left–right modular generator or its expectation in its own cyclic vector. In a type-III continuum, these expressions need an actual regulated, subtracted or relative-entropy formulation in one consistent convention.

The curvature quantity must be independently realized:
\[
w_B(r)=\frac{\ell^2-r^2}{2\ell},\qquad
dQ_{\rm curv}\longrightarrow\frac12R^{(3)}dV,\qquad
\mathcal S_{\rm spec}[w_B]=\frac1{2\pi}\int_Bw_B\,dQ_{\rm curv}.
\tag{J2}
\]
The signed curvature measure \(Q_{\rm curv}\) is distinct from the conserved physical charge \(Q_G\). A weighted spectral curvature valuation is not automatically a new tensor-semiring homomorphism.

At a flat time-symmetric reference, genuine shape-matched three-dimensional geometry with convergence of its first variations gives
\[
dA-\frac2\ell dV=-\frac12\int_Bw_B\,\delta R^{(3)}dV
=-2\pi\,d\mathcal S_{\rm spec}[w_B].
\tag{J3}
\]
At curved references, varying weight, measure, reference subtraction and the appropriate lapse add terms. A two-dimensional strip and its perimeter do not supply (J3).

## 2. Exact common-domain composition

**Theorem J.1 (charge-resolved integration).** On the independently fixed-volume part of \(\mathcal T_B\),
\[
\boxed{
d\langle K_B\rangle-2\pi\eta\,d\mathcal S_{\rm spec}[w_B]
=e_{\rm stat}-e_{\rm pot}-\lambda e_Q-e_{\rm mod}-\eta e_{\rm curv}.}
\tag{J4}
\]
If all five residuals vanish there, spectral–modular equilibrium follows.

**Proof.** First \(e_{\rm pot}+\lambda e_Q=dS_G-\eta dA\). Substitute this and \(e_{\rm mod}=dS_M-d\langle K_B\rangle\) into the right side. The result is \(d\langle K_B\rangle+2\eta dV/\ell-2\pi\eta\,d\mathcal S_{\rm spec}\). Set \(dV=0\). ∎

Without fixed volume, the right side of (J4) equals its left side plus \(2\eta dV/\ell\). Multiple charges replace the potential–charge product by its vector pairing, provided the area projection and remaining work terms are independently controlled.

In a declared dual norm on the same physical fixed-volume tangent space,
\[
\|d\langle K_B\rangle-2\pi\eta d\mathcal S_{\rm spec}\|_*
\le\|e_{\rm stat}\|_*+\|e_{\rm pot}\|_*+
|\lambda|\|e_Q\|_*+\|e_{\rm mod}\|_*+|\eta|\|e_{\rm curv}\|_*.
\tag{J5}
\]
This controls covectors, not ratios along one path or entropy values. Limits of varying \(\lambda,\kappa\) require uniform control; a small residual multiplied by a diverging coefficient need not vanish.

The substantive work lies in simultaneous physical hypotheses. Conservation alone controls neither area nor reference populations. A count exponent does not select the potential. Global stationarity does not remove regional transfer terms. An ordinary action saddle does not imply replica entropy stationarity.

## 3. Conditional relativistic consequence, with proof

Assume a common \(3+1\) Lorentzian continuum with the same physical metric, radius, clock and stress normalization. Suppose the actual reference modular response is
\[
d\langle K_B\rangle=\frac{2\pi}{\hbar}\int_Bw_B\,\delta T_{uu}\,dV
+e_{\rm stress},
\tag{J6}
\]
and \(\eta=1/(4\hbar G_{\rm eff})\) is justified by an independent common gravitational measure/response. This is not a definition of Newton's constant from an arbitrary interface slope.

**Theorem J.2 (conditional linearized gravitational implication).** Assume (J2)–(J6) in one theory on integrable nontrivial fixed-volume variations, around a flat reference with \(K_{ij}^{(0)}=0\) and fixed stress subtraction \(T_{ab}^{(0)}=0\). Suppose all residuals in (J4), including stress and geometric-limit errors, sum to \(o(\ell^4)\) for the tested normalized variations and normals. Then
\[
\int_Bw_B[\delta G_{uu}-8\pi G_{\rm eff}\delta T_{uu}]\,dV=o(\ell^4).
\tag{J7}
\]
If shrinking balls cover every point and an open set of timelike normals for the **same** admissible tensor variation \((\delta g,\delta T)\), and the response is continuous, this determines its local linearized tensor equation.

**Proof.** Curvature normalization gives
\(2\pi\eta\,d\mathcal S_{\rm spec}=(\eta/2)\int w_B\delta R^{(3)}dV\).
The Gauss identity
\(R^{(3)}+K^2-K_{ij}K^{ij}=2G_{uu}\)
linearized at the time-symmetric reference yields \(\delta R^{(3)}=2\delta G_{uu}\). Zero background curvature and subtracted stress remove background times normal-variation terms. Insert (J6) into (J4) and use the given \(\eta\) to obtain (J7).

The positive weight has mass \(4\pi\ell^4/15\). Dividing by this mass gives a normalized approximate identity; continuity implies convergence to the central response, and the normalized error vanishes. The symmetric response tensor thus has zero \(uu\) contraction on an open set of timelike unit vectors. Homogeneity gives an open cone; a quadratic polynomial vanishing there is zero in all components. ∎

The retained qualifications are consequential:

- An error small relative to area, or \(o(\ell^2)\), does not suffice after division by \(\ell^4\).
- Regulator length divided by \(\ell\) must tend to zero while \(\ell\) remains small against curvature and excitation scales.
- Convergence of curvature measures or entropy values does not imply convergence of their first variations.
- Different perturbations selected for different normals cannot determine one tensor equation.
- Nonzero reference stress requires \(2T_{ab}^{(0)}u^a\delta u^b\), or a consistently linearized matched background.
- A single fixed radius has Fourier blind modes; WP15G gives the explicit kernel and verified example.
- This is first order. A nonlinear theory requires compatible hypotheses across backgrounds and variations.
- Cosmological-constant freedom must arise from the reference or trace-free formulation and conservation identities; it cannot be added after every full flat-reference contraction is already zero.

The small-ball vacuum-entropy strategy follows the established conditional framework of [Jacobson](https://arxiv.org/abs/1505.04753), with distinct conformal and nonconformal hypotheses. [Casini–Huerta–Myers](https://arxiv.org/abs/1102.0440) supply the spherical modular/thermal construction in a given CFT. Neither reconstructs that structure from the finite interface. Their abstracts/scopes were freshly checked in this pass; detailed imported proofs remain identified in the earlier primary-source audit, not represented as newly re-proved here.

## 4. Exact scope of the connected exports

| Input | Frozen v2 status |
|---|---|
| Physical boundary and entropy | Material interface and actual declared algebra/extension |
| Charge and exchange | Independent internal U(1), conserved total charge, nonzero regional flux |
| Charge–area relation | Exact for recorded area in the rigid identical-tile phase |
| Statistical-potential first law | Exact at independently prepared \(e^{-Q}/Z\) |
| Local compensation | Exact on common seam/charge domain; fails on broader charge-only domain |
| Genuine geometry | Local spectral atlas with full edge overlaps; global network-price point excluded |
| Enclosing volume/fixed-volume family | Absent |
| Three-dimensional spectral curvature response | Absent in this realization |
| Relativistic local vacuum/modular stress | Absent; independent WP-M input |
| Universal gravitational normalization | Absent; \(\lambda/a\) is an interface statistical coefficient |
| Uniform continuum \(o(\ell^4)\) control | Absent |

The model supplies finite statistical/charge ingredients and their regional compatibility. It cannot be inserted into J.2 merely because those finite ingredients are exact; the continuum, volume and normalization hypotheses are still missing. H's physical preparation budgets are not fixed-three-volume conditions and are not invariant under every trajectory. A future continuum theory must justify its local domain or retain the corresponding transfer/work terms.

## 5. Common measure and gravitational normalization

I compares counting, partitions, replicas and regional traces using one physical measure. This is a positive consistency result. It gives \(\eta_{\rm charge}=1/\sqrt3\) and \(\eta_{\rm count}=\log\varphi/\sqrt3\), which differ. Exact critical matching in the uncapped primitive-word trace is nonnormal; a nearcritical density limit is a large-size limit without the local gravitational bounds of J.2.

The authoritative [WP11 sign audit](../WP11_constrained_quantum_relational_gravity/WP11_SIGN_AUDIT.md) remains unchanged. For its supplied covariant scalar, common proper-time regulator and replica/contact prescription,
\[
G_{\rm ind}^{-1}=\frac{\hbar(1-6\xi_R)}{12\pi}J_\epsilon,\qquad
\eta_{\rm ind}=\frac{(1-6\xi_R)J_\epsilon}{48\pi}
=\frac{G_{\rm ind}^{-1}}{4\hbar}.
\]
This is a supplied-covariance action/entropy benchmark, not the strip's gravitational dynamics. Ordinary matter entropy and the nonminimal contact term remain distinct; the generalized leading coefficient may vanish without ordinary entropy vanishing.

A future common theory must compare \(G_{\rm action},G_{\rm entropy},G_{\rm equilibrium},G_{\rm response}\) with matched units, regulators and counterterms. Integrated ultraviolet modes already represented in geometric/contact terms cannot be counted again as independent boundary entropy. A source effective action does not create a dynamical metric phase space.

## 6. Minimal and strong QRT

Minimal QRT can postulate generalized-entropy equilibrium and use J.2 when localization, geometry and normalization are independently supplied. Strong QRT asks that equilibrium follow from physical relational microstates, dynamics and preparation.

WP17 reaches **conditional B3** in one connected material phase: actual charge, area, entropy and regional matter compensation share a nontrivial domain. It does not reach B4. Its strongest realization is qualified C4, without C5/C6.

The next mathematical problem is a broader local exchange domain controlling completion and flux while admitting real shape and volume variation. The separate WP-M problem is to obtain compatible physical regions, vacuum and relativistic modular stress in the same underlying theory. Their conjunction must be proved. The [WP-M interface](WP_M_INTERFACE.md), [theorem graph](ledgers/theorem_dependency_graph.md) and [common audit](ledgers/common_model_audit.md) give the contracts. Nonequilibrium gravitational dynamics is deferred.

