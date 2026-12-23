# WP16H — Common measure and gravitational normalization

28 November 2026. **A physical count fixes a replica entropy only after the state, trace and gluing prescription have been fixed. Even then, an area coefficient is not automatically a Newton coupling.** We establish the exact finite/counting identities in the two current realizations and preserve the corrected covariant benchmark. No new determinant on an unrelated geometry is offered as a replacement for the missing common physical derivation.

## H1. What must actually be common

The microscopic specification comprises a state space or observable algebra; its physical trace/measure and gauge treatment; dynamical weights; a normalized reference; physically identified regional restrictions; and the replicated contraction. The independently calibrated geometry must be observable in that same specification. A network drawing, resource multiplicativity or the existence of a modular operator does not supply these data.

In a fixed finite-dimensional space let K(q)>0 be the actual unnormalized statistical operator, with one ordinary Hilbert trace. Define

\[
Z_n(q)=\operatorname{Tr}K(q)^n,\quad
\Gamma(q,n)=-\hbar\log Z_n(q),\quad
\rho(q)=K(q)/Z_1(q).
\]

Here n is continued through the positive functional calculus of the same K, not an arbitrarily fitted function through integer values. Direct differentiation gives

\[
\boxed{S(\rho)=\frac{\partial_n\Gamma(q,n)|_1-\Gamma(q,1)}{\hbar}.} \tag{H.1}
\]

Indeed Trρ^n=Z_n/Z_1^n and −∂_nlogTrρ^n|₁=−Trρlogρ. Semidefinite K is allowed on a fixed support. Moving supports require a separate differentiability argument, supplied for D's smooth shell state. Infinite-dimensional versions require trace-class powers in a neighborhood of n=1 and entropy/derivative control; a formal Fock sum does not suffice.

For an actual finite-rank microcanonical projector P with rank Ω, K=P has Z_n=Ω for every n>0, hence S=logΩ. This establishes equality of counting and replica entropy for the **same maximally mixed physical shell**. A coarse resolved count W=Trψ(Â−A) instead has K=ψ(Â−A), so Z_n=Trψ(Â−A)^n and

\[
S=\log W-\operatorname{Tr}[\psi\log\psi]/W. \tag{H.2}
\]

Substituting Z_n=W for this weighted state is wrong. D3a proves the actual H.2 area law and derivative, including the correction term, in its disjoint-patch realization.

## H2. A stronger ambiguity than the normalized-state obstruction

**Proposition H.1, scalar weight versus physical multiplicity.** A scalar reweighting K↦e^{φ(q)}K changes Γ_n by −nħφ and leaves ρ and entropy unchanged. Tensoring with an actual inert m-dimensional Hilbert space and K↦K⊗I_m changes Γ_n by −ħlog m and changes entropy by +log m. These operations can give identical Z₁ but different replicas.

*Proof.* Their traces are respectively e^{nφ}Z_n and mZ_n. Insert into H.1. ∎

The smallest explicit comparison is K₁=mw on C and K₂=wI_m on C^m. Both have Z₁=mw, but Z_{1,n}=(mw)^n and Z_{2,n}=mw^n. Their normalized entropies are 0 and log m. Thus even the ordinary unnormalized partition function at a fixed point, or its q-dependent family when w=w(q), does not identify the replica theory without the physical trace/gluing. These are different full physical systems, not equivalent presentations of one system. Real spectator states have measurable distinguishability and thermodynamic consequences.

This also clarifies the older WP15 obstruction. Replacing a physical Hamiltonian H(q) by H(q)+f(q)I leaves its conditional Gibbs state unchanged but changes Γ₁ by ħβf(q), its mechanical force, and generally its joint q distribution. It is not a gauge transformation of complete dynamics. The present comparison adds the fact that a genuine multiplicity contributes once per replica cycle while an ordinary scalar weight contributes once per sheet. Neither can be inferred from a normalized conditional modular flow alone.

Literal integer dimensions do not have arbitrary smooth derivatives. Finite dimension changes are compared discretely; a continuous response must come from actual sector populations, an independently defined density of states, or a justified limiting measure. A factor e^{ηA(q)} cannot be silently called a physical dimension and then differentiated.

## H3. Sector measures, edge factors and the full modular charge

For a physical direct sum with a declared extended factor,

\[
\rho=\bigoplus_z p_z\,\rho_z\otimes I_{d_z}/d_z,
\qquad
\operatorname{Tr}\rho^n=\sum_z p_z^n d_z^{1-n}\operatorname{Tr}\rho_z^n,
\]

\[
S=H(p)+\sum_zp_zS(\rho_z)+\sum_zp_z\log d_z,
\quad
K_z=-\log p_z-\log\rho_z+\log d_z. \tag{H.3}
\]

The term log d_z can represent actual conditional geometry degeneracy, a declared edge extension, or another physical factor. Its identity is part of the measure, not interchangeable terminology. If two factors are independent they multiply and their logs add; if they describe the same magnetic states, adding both double counts. The regional algebra entropy without the extended factor generally differs. A discusses the algebra/trace conventions, including centers.

For uniform counting over all physical microstates, p_z∝d_z when conditional sectors are maximally mixed. Then −log p_z+log d_z is constant. A leading conditional count law log d_z≈ηA_z can therefore coexist with **zero full modular coefficient of area**. Other sector weights alter the coefficient again. Count growth, entropy expectation and the operator-valued first-law charge are distinct targets. F's condition is equality modulo the independently supplied constraint annihilator, with controlled comparison-map and state derivatives. It cannot be inferred by dropping −log p_z.

If a classical geometric variable q is also integrated, the joint measure has the form ν(dq)TrK(q), after any physical gauge quotient. Conditional normalized states lose the scalar factor Z₁(q). The joint distribution determines the normalized product ν(dq)Z₁(q), not a unique factorization into geometric measure and conditional weight. An independently supplied microscopic trace and coupling prescription can resolve that ambiguity. A desired Einstein coefficient cannot be used to define the missing factor and then reported as an output.

## H4. Exactly what the present physical models establish

| Realization | Physical statistical measure | Independent geometric datum | Exact replica/count content | Remaining limitation |
|---|---|---|---|---|
| B and E–G controlled quantum geometry register with matter | Actual controller/matter Hilbert trace and specified constraints/state | Program-dependent calibrated triangle sides and area | Finite density-matrix replicas, actual regional reductions, modular/tangent tests | Count or regional entropy need not be proportional to area; no inferred gravitational normalization |
| D disjoint ordered-patch ensemble | Direct sum over accessible end marker and ordered type strings; tensor product of integer internal registers | Per-patch areas √3 and √8 reconstructed by B's protocol at common fixed calibration | Exact shell rank, actual smooth shell state H.2, and dS/d⟨Â⟩→η at fixed resolution | Disjoint intrinsic patches; one shell-center direction; no connected 3D boundary, common relativistic vacuum, or rich local gravity tangent domain |
| Conditional SU(2) Catalan control | Ordinary trace on Inv[(C²)^{⊗2n}] | Supplied spin area κ√3/2 per puncture | Exact maximally mixed entropy log Catalan(n) | Analytic control, not a third primary realization or an independent spectral-area reconstruction |
| Retained WP11 covariant scalar calibration | One specified covariant determinant, regulator, replica and counterterms | Supplied smooth metric and scalar operator | Matched induced action/contact entropy coefficient | Different established benchmark; not the statistical trace of either new realization |

The first two rows must not be combined by using the entropy compensation of one and the area-density result of the other. The second row is a constructive restricted statistical law, not a physical mechanism selecting η universally. The last row is retained to prevent a false sign no-go; it does not fill the missing common-model entries.

## H5. Action stationarity still needs the replica mixed derivative

On a fixed physical constrained tangent domain T, suppose d_TΓ₁=0. Differentiating H.1 gives

\[
d_TS=\hbar^{-1}d_T\partial_n\Gamma|_1. \tag{H.4}
\]

If a smooth constrained saddle family q_n exists with Hessian H_T at n=1, differentiation of its saddle equation gives d_T∂_nΓ=−H_T\dot q₁. Hence d_TS=−H_T\dot q₁/ħ. A moving replica saddle need not extremize entropy. Moving constraints, changing regional embeddings and eliminated variables add the corresponding derivatives; these are handled before applying a fixed-domain formula.

The complete proof and physical trace counterexample are retained in [WP15E](../WP15_quantum_relational_theory_foundations_and_variational_principles/WP15E_relational_partition_functions_and_effective_actions.md). We do not rerun that model. An exponential boundary count does not remove the mixed derivative or supply physical joint equilibrium. Conversely, a valid coupled stationary sum can have nonzero geometry and matter responses; stationarity of the total does not mean each term is stationary.

## H6. Corrected common gravitational coefficient

Preserve the authoritative [WP11 sign audit](../WP11_constrained_quantum_relational_gravity/WP11_SIGN_AUDIT.md), with ħ restored in the effective action. For one real positive-norm scalar with supplied Euclidean operator D_g=−∇²+m²+ξR, a common covariant proper-time cutoff ε of units length² yields

\[
J_\epsilon(m)=\int_\epsilon^\infty s^{-2}e^{-m^2s}ds,\qquad
G_{\rm ind}^{-1}=\frac{\hbar(1-6\xi)}{12\pi}J_\epsilon(m),\qquad
\eta_{\rm ind}=\frac{(1-6\xi)J_\epsilon(m)}{48\pi}
=\frac1{4\hbar G_{\rm ind}}. \tag{H.5}
\]

The ordinary minimal matter term is J/(48π); the nonminimal contact term is −ξJ/(8π). At ξ=1/6 their generalized sum vanishes although ordinary matter entropy remains positive. A positive physical norm does not impose the old positive spectral-energy prescription. That prescription and the proper-time determinant are different regulated functionals of the same operator. The sign correction is not optional.

The retained benchmark independently checks temporal/spatial response and the linearized Ward structure of a supplied covariant operator. It does not derive an independent dynamical metric, gravitational constraints or a microscopic finite density matrix for the proper-time cutoff. The cone/contact calculation is first order in n−1 under a common smoothing prescription, not an exact nonminimal singular-cone theory for all n. Its historical common-action/entropy precedent is [Larsen–Wilczek, §3](https://arxiv.org/pdf/hep-th/9506066).

**Theorem H.2, conditional geometric normalization.** Suppose a single independently defined physical measure and replica prescription produces (i) a local Euclidean action term c_R∫√gR; (ii) a replica curvature defect ∫R_n−n∫R₁=4π(1−n)A+O((n−1)²); and (iii) matching regulator, local counterterms and boundary/contact treatment. Then the contribution of this term to entropy is −4πc_RA/ħ. If c_R=−1/(16πG_eff), this equals A/(4ħG_eff).

*Proof.* Substitute the curvature defect in Γ_n−nΓ₁ and apply H.1. ∎

This theorem neither derives c_R nor establishes that the counted D boundary entropy is precisely this conical contribution. Higher-curvature and extrinsic terms require their own entropy functional, and a full gravitational theory includes any bare plus induced/renormalized coupling. A counted ordinary entropy alone must not absorb a contact term by changing its interpretation.

## H7. Which Newton constant is independently known?

| Quantity | Operational/variational definition | What is available here | Relation requiring further premises |
|---|---|---|---|
| G_action | Coefficient of a physically derived dynamical curvature action with fixed ħ normalization | Supplied-metric induced shift H.5; no such action from the new count models | Equality to measured gravitational response requires legitimate metric dynamics, counterterms and calibration |
| G_entropy | 1/(4ħη) when the *specified generalized entropy* has universal physical area coefficient η | D has a model-dependent shell density; H.5 has a conditional generalized coefficient | The count density is not automatically the conical or generalized density |
| G_equilibrium | Coupling obtained by converting a demonstrated common local entropy balance and modular stress normalization into the Einstein coefficient | Conditional WP15G/WP16J implication retained | Requires a rich same-model tangent family, fixed volume, all-normal comparison and controlled errors |
| G_response | Independent long-distance response/force coupling of the actual dynamical geometry to sources | Not measured in either new realization | Equality to the other three requires the complete common dynamics, not a fitted rescaling |

Thus assigning G_count=1/(4ħη_count) is a dimensional definition. It becomes a prediction only when G_response or G_action is independently obtained in the same model and shown equal without another adjustable normalization. Service unit ξ, geometric length/area calibration, physical clock, microscopic ħ and trace multiplicities are separate data. B's service fixes meaningful relative lengths and areas; it does not set their gravitational Planck scale.

The spin-network precedents reinforce this separation. ABCK's area spectrum and isolated-horizon sector already carry gravitational input. Ghosh–Perez uses horizon energy and number thermodynamics. Bianchi's boost/detector route uses a near-horizon spacetime interpretation. Their conclusions cannot be moved to a resource triangle by retaining only the final number 1/4. Their precise scope is documented in D7 and the source ledger.

## H8. Renormalization and avoiding duplicate entropy

For a common Wilsonian construction, write one regulated bookkeeping identity

\[
S_{\rm gen}(\mu)=\frac{A}{4\hbar G(\mu)}+S_{\rm higher}(\mu)
+S_{\rm retained}(\mu)+S_{\rm independent\ boundary}(\mu). \tag{H.6}
\]

Modes whose replica contribution has already been integrated into G(μ) or higher couplings must not have their full ultraviolet entropy added again as retained matter. An interface/edge term appears only if the selected algebra/extension requires it and it has not already entered the effective action. A regulator shell can shift contributions among terms; scale independence of the total is a result of matched renormalization, not a reason to declare every bare count universal.

| Microscopic ingredient | Where it enters | Invalid duplicate |
|---|---|---|
| Physical internal degeneracy d_z already in the Hilbert trace | Z_n and H.3 | Multiplying Z_n by d_z again under the name edge entropy |
| Gauge-invariant singlet projection | Reduced physical state space and its trace | Treating all unconstrained magnetic states as additional singlets |
| Explicit extended edge register | Its chosen regional trace and state | Adding another log dimension for the same register |
| Integrated-out UV modes | Their action/conical contribution to running couplings | Adding their original UV entropy to retained matter |
| Conditional scalar factor in K(q) | n-linear action normalization | Replacing it with an actual multiplicity without a new physical state space |

Changing the number of independent species, the area spectrum, chemical potential or count statistics generally changes η_count. Bare density may be cutoff dependent. Universal renormalized gravitational normalization would need a physical matching mechanism and a renormalization condition. It is not established by a root equation, an operational conversion bound or a fitted straight line.

## H9. Results and reproducibility

The counting executable checks the scalar/multiplicity counterexample with m=3,w=0.7: both Z₁=2.1, while Z₂ is 4.41 versus 1.47 and entropy is 0 versus log3. It also checks actual spectator entropy and exact sector-population cancellation. These small controls are not extra primary realizations. The same script calculates D's genuine weighted-shell von Neumann entropy rather than mistaking log W for it. Details and 25 passing assertion executions are in `data/counting_*.json`.

The strongest present normalization result is conditional H.2 plus the existing audited scalar example. The new physical traces make the counting/replica link exact and expose two independent missing pieces: full modular population terms and the common gravitational action/response calibration. Neither is fixed by selecting η to reproduce Newton's constant. Gate 8 remains open for the new QRT realizations.
