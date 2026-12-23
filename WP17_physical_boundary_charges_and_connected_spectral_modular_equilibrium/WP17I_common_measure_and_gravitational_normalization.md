# WP17I — Common measure and gravitational normalization

28 November 2026. **The connected interface has one explicit physical trace, so its counting, Gibbs populations, modular first laws and replicas can be compared without changing measures. They are compatible but generally yield different area coefficients. In the primitive connected-word family, exact equality of the charge and count coefficients occurs at a divergent unbounded global partition function; a controlled approach to that point can match thermodynamic densities without producing a normal critical global state or gravitational equilibrium.**

The principal model is [v2](MODEL_SPEC_v2.md); [v1](MODEL_SPEC_v1.md) is the sole capacity comparison. No unrelated induced-gravity simulation is added. The corrected WP11 coefficient is retained only as a conditional normalization benchmark.

## I1. One physical trace and one replica prescription

Let W>0 be the unnormalized statistical operator on the actual finite physical Hilbert space. Define

\[
Z_n=\operatorname{Tr}W^n,\quad
\Gamma_n=-\hbar\log Z_n,\quad
\rho=W/Z_1.
\tag{I1}
\]

The continuation in n is the functional calculus of the same W, not a chosen interpolation through replica integers. Direct differentiation gives

\[
\boxed{S(\rho)=\frac{\partial_n\Gamma_n|_{1}-\Gamma_1}{\hbar},\qquad
\operatorname{Tr}\rho^n=Z_n/Z_1^n.}
\tag{I2}
\]

Fixed-support semidefinite W is handled on its support. Infinite-dimensional differentiation requires trace/entropy domination; an open neighborhood of trace-class powers is a convenient sufficient hypothesis, not a necessary condition for every one-sided entropy formula. A critical endpoint needs separate treatment below.

The current physical interface has orthogonal legal ordered words with no adjacent 1s, an empty word and a length cap L=5. Every word has one ordinary Hilbert-trace microstate per physical flavor configuration. Fixed pure calibration buses/ancillas are not independently populated statistical states. There is no permutation quotient, hidden edge multiplicity or gravitational gauge quotient. The embedding into qutrit slots fixes regional restrictions; it does not multiply the global count by the dimension of an unoccupied hardware register.

Let Ω_N be the exact number of legal words of length N. Then Ω_0=1, Ω_1=2 and Ω_N=Ω_{N−1}+Ω_{N−2}, so

\[
Z_{G,L}(\lambda)=\sum_{N=0}^L\Omega_Ne^{-\lambda N},\qquad
\Omega_N=F_{N+2}.
\tag{I3}
\]

For W_G=e^−λN_G and the actual v2 qubit matter trace,

\[
\boxed{Z_{n,L}^{(2)}=Z_{G,L}(n\lambda)(1+e^{-n\lambda})^L.}
\tag{I4}
\]

For v1's physical vacuum-plus-one-particle space instead,

\[
Z_{n,L}^{(1)}=Z_{G,L}(n\lambda)(1+Le^{-n\lambda}).
\tag{I5}
\]

The factor Ω_N appears **once**, not to the power n. It counts independent eigenvectors of W^n. In the normalized sector formula, p_N=Ω_Ne^−λN/Z_G and σ_G|_N=I_ΩN/Ω_N, so

\[
\operatorname{Tr}\sigma_G^n=\sum_Np_N^n\Omega_N^{1-n}
=Z_{G,L}(n\lambda)/Z_{G,L}(\lambda)^n.
\tag{I6}
\]

This is the exact same count and same replica theory. It already includes the physical flavor multiplicity; adding another logΩ_N as an edge entropy would count it twice.

## I2. Why count and modular area coefficients differ

Conditional uniform entropy at fixed N is logΩ_N. Its leading large-N density is

\[
\eta_{\rm count}=\frac{\log\nu}{a},
\qquad \nu=\frac{1+\sqrt5}{2},\quad a=\sqrt3\,\xi^2.
\tag{I7}
\]

The connectedness/interlock enters ν through the actual transfer matrix. The measured area enters through a. Neither was chosen using λ. At the canonical number reference,

\[
K_G|_N=-\log p_N+\log\Omega_N
=\lambda N+\log Z_{G,L}.
\tag{I8}
\]

Consequently the **full** state entropy derivative at that reference, including sector populations and all supported coherent directions, is

\[
dS_G=\frac\lambda a\,d\langle\widehat A\rangle,
\qquad \eta_{\rm charge}=\eta_{\rm replica,\,first\ law}=\lambda/a.
\tag{I9}
\]

The replica equality in I9 concerns the same normalized state and its first-law gradient. It does not identify logΩ_N with the entropy of a fluctuating-N state. Its entropy value is S_G=λ⟨N⟩+logZ_G, including the number-distribution entropy. A maximally mixed fixed-N shell has entropy logΩ_N but no nonzero area variation within that fixed shell.

For the frozen λ=1, ξ=1, η_charge=1/√3≈0.577350269 while η_count=logν/√3≈0.277827777. These coefficients are predictions of different well-defined observables in the **same** theory. Their inequality is not a measure inconsistency. Tuning λ to force equality would change the physical reference; it is not allowed within the frozen experiment.

## I3. Normality and critical matching: exact theorem

Consider an unbounded direct-sum assembly with finite multiplicities Ω_N≥0 and λ_c=limsup_N N^−1logΩ_N. For W=e^−λN, the root test proves:

- Z(λ)<∞ for λ>λ_c;
- Z(λ)=∞ for λ<λ_c, provided infinitely many Ω_N are nonzero;
- λ=λ_c depends on subexponential factors and cannot be decided by λ_c alone.

If a primitive finite-state compatibility matrix and nonzero nonnegative boundary vectors give Ω_N=Cν^N(1+O(θ^N)), C>0 and θ<1, then λ_c=logν and the critical summand tends to C. Thus Z(λ_c)=∞. The current interlocked words have

\[
Z_G(\lambda)=\frac{1+z}{1-z-z^2},\qquad z=e^{-\lambda},\qquad
\lambda>\log\nu.
\tag{I10}
\]

**Proof.** Sum the recurrence in I3. The rational series has nonnegative coefficients and its first positive pole is z=ν^−1. Its geometric-series domain agrees with the root-test result. At λ=logν the positive terms do not tend to zero.

Therefore η_charge=η_count at finite λ requires λ=logν, which is not a normal global density on this unbounded word Hilbert space. At finite L it is a perfectly legal state: Z_G,L is finite and all finite first laws remain exact. There is no universal prohibition on finite-cutoff matching, and no claim that an infinite-volume local KMS state is impossible. Such a state concerns a separately constructed quasilocal algebra and thermodynamic limit, not automatically a trace-class distribution of the total length N.

The qualification about subexponential factors matters. If instead Ω_N~Cν^N N^−γ, then at λ_c the partition sum is finite for γ>1, the kth number moment is finite for γ>k+1, and for λ_c>0 the Gibbs entropy is finite when the first moment is finite. At λ_c=0 the state is uniform over physical microstates whenever its trace is finite, so that special entropy conclusion needs separate handling. Gauge reductions can change γ; no universal critical-divergence claim survives such a change. This conditional comparison is an analytic count control, not another physical realization of WP17.

At a normal critical point with no trace-class powers for n<1, the symmetric analytic-replica neighborhood used away from criticality is absent. If the entropy is finite, a one-sided n↓1 derivative can still yield it by monotone/dominated arguments on the actual eigenvalues. The hypothesis must be stated rather than analytically continuing a divergent sum.

## I4. A near-critical density limit is real but weaker

Under the primitive asymptotic above, put δ=λ−λ_c>0. Geometric summation gives

\[
Z(\lambda)=C/\delta+O(1),\quad
\langle N\rangle=\delta^{-1}+O(1),\quad
\operatorname{Var}N=\delta^{-2}+O(1),
\tag{I11}
\]

where analyticity of the exponentially decaying correction justifies differentiation. More precisely the singular part is C/(1−e^−δ); its first two derivatives produce the stated orders. Therefore

\[
\eta_{\rm charge}-\eta_{\rm count}=\delta/a\longrightarrow0,
\qquad
\frac{S_G}{a\langle N\rangle}\longrightarrow\frac{\lambda_c}{a}.
\tag{I12}
\]

Along this canonical reference family dS_G/d⟨Â⟩=λ/a wherever the derivative is defined, since dlogZ/dλ=−⟨N⟩ and dS/dλ=λ,d⟨N⟩/dλ. This is a constructive thermodynamic limit through normal states. It is not exact coefficient equality at any subcritical fugacity.

It also has limitations visible in the same calculation. The mean length and susceptibility diverge. The residual relative to the count coefficient is δN, unbounded on the unbounded Hilbert space for every δ>0. Its action on unrestricted trace-norm bounded geometry tangents is therefore not uniformly small; a physically specified moment-weighted norm or independent constraint can improve the estimate. For example, on joint tangents with fixed total number and a bounded matter number, |δ Tr N_G X|=|δ Tr N_M X|≤δ‖N_M‖‖X‖₁. Such a constrained statement must use the actual joint model and domain rather than the count limit alone. The finite-cutoff approximation needs an explicit joint scaling, such as δL→∞ to suppress the cutoff tail relative to the diverging length scale. Taking δL→0 is a different regime with strong cutoff dependence. Neither regime provides small spatial balls, a three-volume constraint or relativistic stress response.

The fixed-λ=1 principal experiment is not a near-critical experiment. I11–I12 are analytic consequences of its declared connected counting extension, not additional numerical evidence for its finite regional compensation.

## I5. Same Z1 is not the same replica measure

For any positive scalar weight w and integer d>1, compare W_1=dw on a one-dimensional space and W_2=wI_d on a d-dimensional physical space. Both have Z_1=dw. Yet

\[
Z_n^{(1)}=(dw)^n,\quad Z_n^{(2)}=dw^n,
\qquad S_1=0,\quad S_2=\log d.
\tag{I13}
\]

A scalar reweighting contributes once per sheet; a genuine degeneracy contributes once per closed trace cycle. The distinction is physical, not a choice of notation. Likewise W(q)↦e^{f(q)}W(q) leaves every conditional normalized state and its modular data unchanged while changing Γ_1 and the force on a dynamical q. It changes the full coupled theory unless the effect is accounted for elsewhere by an independently justified equivalence.

For the interface, Ω_N, the legal-word projection and the matter state capacity must appear identically in the state count, normalization, replicas and regional reductions. The v1/v2 difference cannot be absorbed in a scalar counterterm because the physical matter dimensions, regional states and replicas differ. A dimension e^{ηA} cannot be manufactured by taking a noninteger scalar density and calling it a Hilbert-space multiplicity.

## I6. Action saddles and entropy variations still differ

Let W(q) be a sufficiently C² family on one physical comparison space and let Γ(q,n) follow I1. On a fixed smooth constraint manifold with tangent T, assume d_TΓ(q,1)=0. Then

\[
d_TS=\hbar^{-1}d_T\partial_n\Gamma(q,n)|_1.
\tag{I14}
\]

A smooth constrained replica saddle family q_n gives, after differentiating its saddle equation,

\[
d_T\partial_n\Gamma|_1=-H_T\dot q_1,
\qquad d_TS=-H_T\dot q_1/\hbar,
\tag{I15}
\]

where H_T is the constrained Hessian. A moving saddle is insufficient unless its displacement is invisible to this Hessian. Moving constraints, support changes or regional embeddings require their own derivatives before this formula applies. This preserves the exact WP15E result; no new action-saddle simulation is needed.

In the current model the exact common-potential first law follows directly from the fixed statistical operator and independent charge constraints. It does not follow from varying a curvature action, and no curvature action has been extracted from this trace.

## I7. Corrected gravitational normalization retained conditionally

For the supplied covariant scalar operator of the authoritative [WP11 sign audit](../WP11_constrained_quantum_relational_gravity/WP11_SIGN_AUDIT.md), with Euclidean D_g=−∇²+m²+ξ_R R and proper-time cutoff ε of units length², define

\[
J_\epsilon(m)=\int_\epsilon^\infty s^{-2}e^{-m^2s}\,ds.
\]

Using one regulator, action and replica/contact prescription gives

\[
G_{\rm ind}^{-1}=\frac{\hbar(1-6\xi_R)}{12\pi}J_\epsilon(m),
\qquad
\eta_{\rm ind}=\frac{(1-6\xi_R)J_\epsilon(m)}{48\pi}
=\frac1{4\hbar G_{\rm ind}}.
\tag{I16}
\]

Here ξ_R is the curvature coupling, distinct from the interface length calibration ξ. The minimal ordinary matter contribution is J/(48π); the nonminimal contact piece is −ξ_R J/(8π). The generalized sum can vanish at ξ_R=1/6 without making ordinary matter entropy vanish. The old sign conclusion based on a different positive spectral-energy functional is not reinstated.

For completeness, the conditional geometric identity behind this matching is immediate. If the **same** microscopic measure yields Γ_1⊃c_R∫√gR and a regulated conical family obeys

\[
\int R_n-n\int R_1=4\pi(1-n)A+O((n-1)^2),
\]

then I2 gives the associated entropy −4πc_RA/ħ. If c_R=−1/(16πG), this is A/(4ħG). Matching local counterterms, smoothing, boundary terms and the dynamical interpretation are necessary hypotheses. The historical common-action/entropy precedent is [Larsen–Wilczek, §3](https://arxiv.org/pdf/hep-th/9506066); its supplied-field setting is not this finite interface trace.

No four-dimensional principal symbol, covariant volume measure, propagating metric response or independent gravitational action has been reconstructed for the strip. Its H0/H_ex/H_hop are actual finite material-interface operators; replacing them by D_g would change the theory. Repeating the covariant determinant with a different label cannot close this gap.

## I8. Four gravitational couplings and the present audit

| Quantity | Independent meaning | Current connected interface status |
|---|---|---|
| G_action | Coefficient of a physically derived curvature action with fixed ħ and geometric units | Absent; I16 is a separate supplied-metric benchmark |
| G_entropy | 1/(4ħη) for the particular generalized gravitational entropy with a universal area term | λ/a and logν/a are measured/statistical interface densities; naming their inverse G would only define a number |
| G_equilibrium | Coupling inferred after a demonstrated same-model local entropy balance, fixed volume and relativistic modular stress normalization | Conditional; the strip lacks enclosing three-volume and relativistic vacuum modular stress |
| G_response | Independently measured gravitational response of dynamical geometry to sources | Absent; material transport and internal number exchange are not that measurement |

The service length calibration, tile area, physical clock, ħ normalization, statistical potential and legal-state measure are separate physical inputs. The principal model makes several of them explicit and checks their compatibility, which is progress beyond combining unrelated counting and compensation models. It does not derive their gravitational relation.

A future common relativistic model must also avoid double counting: if degrees of freedom have already induced a geometric counterterm, their same ultraviolet entropy cannot be added again as an independent boundary multiplicity. Independently retained matter, genuine independent edge states, contact contributions and renormalized geometric terms must be tracked in one scale-dependent bookkeeping scheme.

**Outcome.** The connected model supports an exact common-trace comparison and a physical charge-selected interface first law. Its count exponent is independent, regional completion terms remain visible, and the near-critical limit has explicit normality and response limitations. None of these statements assigns a Newton coupling or proves gravitational entropy equilibrium.
