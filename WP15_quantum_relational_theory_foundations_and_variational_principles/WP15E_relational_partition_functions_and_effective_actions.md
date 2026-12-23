# WP15E — Relational partition functions, effective actions and replica stationarity

28 November 2026. **Result:** a common quantum measure fixes a compatible action/replica calculation, but action stationarity alone does not imply entropy stationarity. The missing condition is a projected configuration–replica mixed derivative. A family of moving replica saddles generally fails that condition. We prove the criterion, give a stable two-state Hilbert-trace counterexample, and independently evaluate replicas of D/F's dynamical shape–matter charge sector. None of these results assigns an area to a state-counting multiplicity.

Labels: **P** proved under stated assumptions; **N** executable check; **L** primary literature; **A** physical input; **O** unresolved. [Implementation](code/replica_variational_bridge.py), [validation](data/replica_validation.json), [source ledger](ledgers/action_realization_sources.md), [baseline](ledgers/action_realization_baseline.md).

## E1. What is being varied and integrated?

A relational measure needs more than a list of quantum states. It must specify the physical algebra/Hilbert space, admissible configurations, counting or integration measure, dynamics or statistical constraints, gauge reduction, and boundary preparation. None is selected by writing Z. For a finite physical space and a supplied self-adjoint H(q),

\[
K(q)=e^{-\beta H(q)},\quad Z_1(q)=\operatorname{Tr}_{\mathcal H_{\rm phys}}K(q),\quad
\rho(q)=K(q)/Z_1(q).
\tag{E.1}
\]

Here β has units inverse energy and entropy uses k_B=1. The quantity Γ=−ħlog Z has action units; the canonical free energy is F=−β^{-1}log Z=Γ/(ħβ). If q is only an external source, differentiating Γ computes a source response. It does not make q a physical variable. If q is a slow mechanical/collective coordinate, its independent potential, physical integration measure and allowed variations must be included. A source determinant alone does not enlarge a phase space. **P/A**

Distinct constructions must remain distinct:

| Construction | Definition and variational meaning |
|---|---|
| Background Euclidean functional | Γ_bg[q]=−ħlog∫dμ(χ;q)e^{-I(χ;q)/ħ}; q is held external unless separately dynamical. Its derivative includes measure and regulator response. |
| Constrained free energy | A physical trace or coarse-grained distribution conditioned on independently measured charges/configurations. A saddle depends on that conditioning and measure. |
| Wilsonian action | e^{-I_μ[q,χ_IR]/ħ}=∫dμ_UV e^{-I_micro/ħ}; retained fields still fluctuate and must still be integrated. This is not generally a Legendre transform. |
| Euclidean 1PI action | With W[J]=ħlog Z[J], φ=δW/δJ, Γ_1PI[φ]=J·φ−W[J]; δΓ_1PI/δφ=J on its regular domain. Its arguments are expectation values. |
| Lorentzian in–out action | Generates transition amplitudes with specified in/out conditions; it can be complex. A generic derivative is not a causal expectation-value equation. |
| Closed-time-path functional | The initial state and two time branches are specified; varying before identifying the branches supplies expectation-value equations under the corresponding hypotheses. It is not a Euclidean probability measure. |

The Legendre distinction is standard in [Jackiw, *Functional evaluation of the effective potential*](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.9.1686); expectation-value evolution is the subject of [Schwinger's action-principle construction](https://doi.org/10.1063/1.1703727). No equivalence between these constructions is presumed here. In particular the elementary theorem below applies to the actual replica generating functional, not automatically to a 1PI functional carrying the same letter Γ.

Gauge-equivalent presentations are counted once through a physical trace or a justified quotient with its measure. If a compact symmetry is imposed by a physical projector P, Tr_phys means a trace on ran P; it is not a trace over all redundant vectors multiplied by a fitted degeneracy. For fluctuating graphs, a sum over labeled graphs and a sum over isomorphism classes are different statistical systems unless the quotient weights are justified. A coherent history sum is an amplitude: its squared norm has interference terms. Replacing it by a sum of independent history probabilities is a decoherence/preparation assumption, not normalization. **P**

## E2. Exact common-measure replicas and their normalization

Let K_R(q)>0 be a C² family on one fixed finite-dimensional regional Hilbert space. An independently specified comparison map may produce it from a common parent: K_R(q)=T_{R,q}(K(q)), with T trace preserving and positive. For a tensor factor, T is the partial trace. Moving regional embeddings require precisely such a physical comparison prescription; its derivative contributes to dK_R. Gauge centers require a specified trace/extension. Rank changes and changing Hilbert dimensions are outside this regular finite theorem.

A constant proper support may be used as the fixed Hilbert space. This is the convention for E6's charge-restricted states and reductions; ambient zero eigenvalues are not differentiated through a change of rank.

Set

\[
\mathcal Z_{R,n}(q)=\operatorname{Tr}K_R(q)^n,\qquad
\Gamma_R(q,n)=-\hbar\log\mathcal Z_{R,n}(q),\qquad
Z_{R,n}=\frac{\mathcal Z_{R,n}}{(\mathcal Z_{R,1})^n}.
\tag{E.2}
\]

**Proposition E.1.** For positive real n near one,

\[
Z_{R,n}=\operatorname{Tr}\rho_R^n,\quad
S_R=\frac1\hbar(\partial_n\Gamma_R-\Gamma_R)_{n=1}
=-\partial_n\log Z_{R,n}|_1.
\tag{E.3}
\]

Equivalently S=(n∂_n−1)Γ/ħ at one. The normalized action \(\widehat\Gamma_R=\Gamma_R-n\Gamma_R(q,1)\) has \(\widehat\Gamma_R(q,1)=0\) identically, so its stationarity at n=1 is vacuous. Both normalized and unnormalized forms yield the same entropy; they do not yield the same configuration variational principle.

*Proof.* Diagonalize the positive K_R. Its positive eigenvalues k_i give \(\mathcal Z_n=\sum_i k_i^n\), and differentiating produces \(\sum_i k_i\log k_i\). Subtracting log Z_1 gives −Σ_i(k_i/Z_1)log(k_i/Z_1). For integer n the independent gluing identity is \(\operatorname{Tr}(K_R^{\otimes n}V_{\rm cycle})=\operatorname{Tr}K_R^n\), obtained by contracting the indices around the cycle. The permutation is indispensable. ∎

The spectral power defines a genuine continuation in finite dimension. Integer values of an unspecified formal path integral alone do not license an arbitrary analytic interpolation; positivity, a state construction, or controlled continuation assumptions are needed. A proper-time regulated determinant is not automatically a finite density matrix. [Lewkowycz–Maldacena, §1, Eq. (1.3)](https://arxiv.org/pdf/1304.4926) uses the same normalized replica combination, then adds gravitational saddle and boundary-continuation assumptions. Those assumptions are not consequences of (E.3). **P/L**

For an interacting bipartite Gibbs state, \(K_R=\operatorname{Tr}_{\bar R}e^{-\beta H}\). Generally \(\mathcal Z_{R,n}\ne\operatorname{Tr}e^{-n\beta H}\): the latter computes the full-system thermal moment. E6 explicitly distinguishes these calculations.

If the physical extension is

\[
\rho_{\rm ext}=\bigoplus_z p_z\rho_z\otimes I_{d_z}/d_z,
\quad
\operatorname{Tr}\rho_{\rm ext}^n
=\sum_zp_z^n d_z^{1-n}\operatorname{Tr}\rho_z^n,
\tag{E.4}
\]

then its entropy is H(p)+Σ_zp_zS(ρ_z)+Σ_zp_zlog d_z. This follows from the physical eigenvalues, with integer multiplicities independently specified. An algebraic entropy omitting the last term is a different trace/extension convention. Neither convention proves log d_z proportional to spectral area.

## E3. The projected mixed-derivative theorem

Let N be a regular C² constraint manifold defined by independently fixed equations C_a(q)=c_a, including volume if available. Work on physical coordinates after removing gauge redundancy, or keep gauge kernels explicitly. Assume Γ_R(q,n) is C² on N×(1−ε,1+ε), and that differentiation and the regulated trace/integral commute. Write f_n=Γ_R(·,n)|N. Every tangent below is a genuine tangent in T_qN, with a fixed comparison of regional algebras and fixed replica boundary data.

**Theorem E.2.** At q_* satisfying d_Nf_1=0,

\[
\boxed{d_NS_R(q_*)=\hbar^{-1}d_N\partial_nf_n(q_*)|_1.}
\tag{E.5}
\]

Consequently entropy stationarity is equivalent to vanishing of this projected mixed derivative. In ambient coordinates the general formula is

\[
\hbar\,dS_R=d_q\partial_n\Gamma_R|_1-d_q\Gamma_R|_1.
\tag{E.6}
\]

At a constrained action saddle, entropy stationarity is therefore equivalent to \(d_q\partial_n\Gamma_R|_1\in\operatorname{span}\{dC_a\}\), not to action stationarity alone.

*Proof.* Apply d_N to E.3. C² regularity permits commuting d_N and ∂_n. The d_Nf_1 term vanishes by the stated action equation. The annihilator of T_qN is the span of the regular constraint differentials. ∎

This is an exact diagnostic, not a new physical law: declaring the mixed derivative to vanish merely restates the missing condition unless dynamics or constraints establish it independently. Requiring \(d_N\Gamma_R(q_*,n)=O((n-1)^2)\) at the **same** q_* is sufficient; it is first-order replica robustness of the saddle, and needs a physical explanation. Stationarity along pure gauge/relabeling directions proves only invariance, not a compensating physical response.

### Replica saddles move

**Corollary E.3.** Suppose q_n∈N is a C¹ family with d_NΓ_R(q_n,n)=0 and q_1=q_*. Let H_N be the Hessian of f_1 at q_* as a map T_qN→T_q*N. Then

\[
H_N\dot q_1+d_N\partial_n\Gamma_R|_1=0,
\qquad
\boxed{d_NS_R=-H_N\dot q_1/\hbar.}
\tag{E.7}
\]

*Proof.* Differentiate the saddle equation in any local chart of the fixed manifold N. At the critical point its Hessian is coordinate independent. Substitute E.5. ∎

If H_N is invertible, entropy stationarity is equivalent to \(\dot q_1=0\). If it is singular, only \(\dot q_1\in\ker H_N\) is required; an implicit-function argument then needs additional hypotheses. The ambient constrained Hessian is the tangent restriction of the Lagrangian Hessian, including constraint curvature, not just the unconstrained matrix Γ_qq. Existence of a smooth saddle family by itself supplies neither condition.

### Eliminated variables, moving constraints and boundary work

For internal variables x and external physical boundary data y, suppose Γ_x(x_n(y),y,n)=0 with invertible H=Γ_xx. The on-shell functional G(y,n)=Γ(x_n(y),y,n) obeys the envelope relation G_y=Γ_y, but its mixed derivative is

\[
\boxed{\hbar\,\partial_yS_{\rm on}
=\Gamma_{yn}-\Gamma_y-\Gamma_{yx}H^{-1}\Gamma_{xn}\quad(n=1).}
\tag{E.8}
\]

Indeed x_n=−H^{-1}Γ_xn, so differentiating G_y supplies the displayed Schur-complement term. Dropping it confuses a fixed-background variation with a varied replica saddle. Eliminating every q and then observing that no q variation remains is vacuous stationarity, not an entropy law.

If the constraints themselves depend on n, choose a chart q=Q(x,n). With \(\Gamma_q+\lambda_aC_{a,q}=0\) and \(C(Q,n)=c\),

\[
\partial_n\Gamma(Q,n)=\Gamma_n+\lambda_aC_{a,n}.
\tag{E.9}
\]

Thus the entropy computed after this moving parametrization contains explicit constraint work. Varying temperatures, sources, cut locations, boundary chemical potentials or regulators can similarly add terms. A gravitational variational problem also includes the correct boundary/corner terms. The fixed-domain theorem cannot silently discard them.

## E4. A minimal genuine-trace counterexample

Take one two-level system coupled to a classical slow mechanical coordinate q. The independent mechanical potential is q²; the level splitting is m+q. At β=ħ=1,

\[
H(q)=q^2I+(m+q)\sigma_z,\quad
m=\tfrac12\log3-\tfrac14,\qquad
\Gamma(q,n)=nq^2-\log[2\cosh(n(m+q))].
\tag{E.10}
\]

This is the exact trace \(\mathcal Z_n=\operatorname{Tr}_{\mathbb C^2}e^{-nH(q)}\), not a chosen polynomial in n. The scalar potential makes the total mechanical free energy coercive. At q_*=1/4, x_*=m+q_*=log3/2 and tanh x_*=1/2:

\[
\Gamma_q(q_*,1)=0,\quad \Gamma_{qq}(q_*,1)=5/4>0,
\qquad
\boxed{S'(q_*)=-\frac{3\log3}{8}=-0.411979608250541\ldots.}
\tag{E.11}
\]

In fact Γ_qq(q,1)=2−sech²(m+q)≥1, so this is the unique stable global minimum. The normalized eigenvalues at q_* are 1/4 and 3/4. Their entropy is log(2cosh x)−x tanh x, giving E.11 directly. Dimension one has constant zero entropy, so two is the smallest Hilbert dimension for this phenomenon.

Replica saddles solve \(2q_n=\tanh[n(m+q_n)]\). For n near one, 2−nsech² remains positive, and

\[
\dot q_1=\frac{3\log3}{10}=0.329583686600433\ldots,
\qquad -\Gamma_{qq}\dot q_1=S'(q_*).
\tag{E.12}
\]

The actual saddle family therefore demonstrates, rather than repairs, the gap. With an extra physical scalar potential yq, E.8 gives \(\partial_yS_{\rm on}|_0=3\log3/10\); the fixed-q terms cancel and the saddle-response term supplies the entire answer. **P/N**

This is a logical counterexample to a proposed variational implication. q is a mechanical coordinate, not a claimed spectral metric. It does not refute Jacobson's gravitational postulate or D's coupled state-counting equilibrium. A noncommuting three-level check in [replica_noncommuting.json](data/replica_noncommuting.json) verifies the same mixed-derivative formula. For general finite Gibbs families,

\[
d\Gamma_1=\hbar\beta\langle dH\rangle,\qquad
dS=-\beta^2\operatorname{Cov}_{\rho}(H,dH),
\quad
\Gamma_{qq}/\hbar=\beta\langle H_{qq}\rangle-\beta^2\operatorname{Cov}_{\rm KM}(H_q,H_q).
\tag{E.13}
\]

The first two use cyclicity and [H,ρ]=0; the last follows from the Duhamel derivative, with the positive Kubo–Mori susceptibility. A positive statistical susceptibility is not itself a positive action Hessian; the independent mechanical term matters.

## E5. Normalized conditional states do not fix the mechanical force

For any smooth real f(q), replace H(q) by H(q)+f(q)I. The conditional state ρ(q), its intrinsic modular automorphisms and all conditional observables are unchanged. However

\[
\mathcal Z_n\mapsto e^{-n\beta f(q)}\mathcal Z_n,
\quad\Gamma(q,n)\mapsto\Gamma(q,n)+n\hbar\beta f(q),
\quad d\Gamma_1\mapsto d\Gamma_1+\hbar\beta\,df.
\tag{E.14}
\]

The replica combination annihilates this n-linear term, so S is unchanged. This is also a direct check of the subtraction in E.6: both terms change and cancel. A normalized state determines the conditional statistics but loses this scalar action information.

When q is genuinely dynamical, f is a different physical potential: it changes q forces, work and generally the joint equilibrium distribution. It is **not** a gauge equivalence of the complete QRT dynamics. Consequently neither conditional modular information nor conditional resource statistics alone select the geometric force or vacuum-energy response. E.14 locates missing physical information without denying its observability. The code tests f(q)=0.37q and obtains force shift 0.37 with identical conditional states. **P/N**

## E6. Replicas of the actual D/F dynamical shape–matter sector

Use D/F's fixed-occupancy submodel: six alternating geometry/matter qubits on a ring, geometry sites 0,2,4, matter sites 1,3,5, total Q=Σn_i=1. Each geometry qubit is the four-spin singlet shape degree of freedom, n_i=Q_{12,i}+3/4. The independently specified exchange Hamiltonian restricts to

\[
H_Q=\omega I+J A_{C_6},\quad \omega=1,\ J=0.37,
\qquad E_k=\omega+2J\cos(2\pi k/6).
\tag{E.15}
\]

Actual exchange dynamics changes local shape expectations; J is a physical coupling, not itself a quantum shape coordinate. The common charge-sector measure gives \(\mathcal Z_Q(\beta)=\sum_ke^{-\beta E_k}\) and full thermal moments \(\mathcal Z_Q(n\beta)/\mathcal Z_Q(\beta)^n\). An explicit isometry into the 64-dimensional six-qubit space supplies the independent regional partial traces. Finite β regional entropies are computed from these reductions, not from incorrectly substituting nβ into the global partition function.

On the diagonal, fixed-charge, fixed-mean-energy path

\[
\rho_p=\frac p3\sum_{i\in G}|i\rangle\langle i|
+\frac{1-p}3\sum_{i\in M}|i\rangle\langle i|,
\quad \langle H_Q\rangle=\omega,
\tag{E.16}
\]

the three replica traces are exactly

\[
Z_{{\rm joint},n}=3^{1-n}[p^n+(1-p)^n],
\quad Z_{G,n}=(1-p)^n+3^{1-n}p^n,
\quad Z_{M,n}=p^n+3^{1-n}(1-p)^n.
\tag{E.17}
\]

Differentiating gives \(S_{\rm joint}=h(p)+\log3\), \(S_G=h(p)+p\log3\), \(S_M=h(p)+(1-p)\log3\), and I(G:M)=h(p). At p=1/2 the state is the independently counted maximum I_6/6. Its joint derivative and mutual-information derivative vanish, while

\[
\boxed{dS_G=(\log3)dp\ne0,\quad dS_M=-(\log3)dp\ne0.}
\tag{E.18}
\]

This is nontrivial statistical compensation in the same physical trace used for the dynamics. The fuller D model allows one vacancy among four geometry cells, so its independently defined V is nonconstant on the ambient space. Uniform mixing of the four vacancy positions adds log4 to S_G and S_joint, leaving these derivatives unchanged; that enlargement is tested in D's implementation, not independently reimplemented here. No log3 or log4 is interpreted as spectral area. The example establishes a partial dynamical relational realization, not local gravitational equilibrium for a rich family of regions. **P/N**

## E7. Common geometric coefficient: what the induced benchmark proves

The authoritative [WP11 sign audit](../WP11_constrained_quantum_relational_gravity/WP11_SIGN_AUDIT.md), WP5E and WP12I establish a supplied-covariant-scalar benchmark. They supersede the older universal positive-norm sign objection. For D_g=−∇²+m²+ξR, one common proper-time cutoff ε of dimension length² and fixed measure give

\[
J_\epsilon(m)=\int_\epsilon^\infty s^{-2}e^{-m^2s}ds,\qquad
G_{\rm ind}^{-1}=\frac{\hbar(1-6\xi)}{12\pi}J_\epsilon(m),
\quad \eta_{\rm ind}=\frac{1-6\xi}{48\pi}J_\epsilon(m)
=\frac1{4\hbar G_{\rm ind}}.
\tag{E.19}
\]

The minimally coupled ordinary entropy density is J/(48π). The nonminimal contact contribution is −ξJ/(8π), necessary for E.19. At ξ=1/6 the induced two-derivative generalized coefficient vanishes while ordinary flat-space matter entropy remains positive. The first-order cone calculation is not an exact finite-n nonminimal singular-cone theory. [Larsen–Wilczek, §3](https://arxiv.org/pdf/hep-th/9506066) supplies the common action/entropy precedent; its supplied geometrical setting remains part of the premise.

**Proposition E.4, conditional common-coefficient statement.** Suppose an independently reconstructed dynamical geometry has a local Euclidean effective action with term \(c_R\int\sqrt g R\), and the same regulator, measure, counterterms, boundary prescription and replica continuation give \(\int R_n-n\int R_1=4\pi(1-n)A_\Sigma+O((n-1)^2)\). Then its entropy contribution is \(-4\pi c_RA_\Sigma/\hbar\). For c_R=−1/(16πG), this is A/(4ħG).

*Proof.* Substitute the defect term into E.3; n-linear bulk terms cancel. ∎

This does not prove the existence of the geometric phase, the coefficient c_R, or the dynamical metric domain. Nonminimal contacts, gauge edge sectors and higher-curvature/extrinsic contributions require their own common prescription. A bare curvature counterterm shifts action and conical entropy together. The renormalized finite G still needs a renormalization condition; an induced shift is not a measured universal coupling.

The Strassen–Regge identity identifies \(\sum_{e\rm int}l_e\epsilon_e=2\pi\mathcal S_{\rm spec}^{\rm int}\) and its controlled limit \(\frac12\int R^{(3)}dV\). If a derived action already contains this intrinsic functional with a physically computed coefficient, the identity rewrites that contribution spectrally. It does not derive its coefficient, its temporal kinetic partners, its measure, or the gravitational symplectic structure. WP11's four-dimensional Ward/kinetic tests remain calibrations of a supplied operator, not a construction from the D/F spin trace.

For a Wilsonian split, use one expression

\[
S_{\rm gen}=A/[4\hbar G(\mu)]+S_{\rm higher}(\mu)
+S_{\rm retained}(\mu)+S_{\rm boundary}(\mu).
\tag{E.20}
\]

Modes integrated into G(μ) must not also contribute their full UV entropy a second time. A regulated shell may transfer contributions between these terms; matching requires its replica and action definitions agree. Neither a new determinant on an unrelated geometry nor an entropy coefficient from the QCA can replace that common-measure requirement.

## E8. When can action equilibrium imply local entropy equilibrium?

There are several valid sufficient routes, each with additional physical premises.

1. **Replica robustness on physical local tangents:** a single q_* solves the regional replica action equation to first order in n−1 on independently allowed local variations, with fixed constraints and boundary data. E.5 then implies regional entropy stationarity. This is a testable missing property, not yet a mechanism deriving it.
2. **Independent thermodynamic charge balance:** for an actual canonical system S=β(E−F), at fixed β one has dS=β(dE−dF). Thus action/free-energy stationarity plus independently fixed mean energy gives entropy stationarity on that common tangent domain. To use this regionally requires an actual regional thermal/modular energy and a physical local extension theorem; fixed total energy alone does not fix each regional charge or its mutual-information response.
3. **A derived gravitational variational identity:** once a genuine gravitational action, solution/constraint sector, boundary charges and entropy prescription have been established, its first laws can relate entropy and charge variations. Holding the relevant charges fixed then gives a conditional entropy statement. Importing Einstein dynamics to obtain the identity cannot subsequently be counted as a microscopic derivation of the same dynamics from entropy.

A local action's global Euler–Lagrange equations transfer to compactly supported regional variations when extensions and boundary terms are controlled. That fact concerns dΓ_1. It still does not remove the mixed derivative in E.5. Likewise a Gibbs or microcanonical entropy maximum for the entire relational system need not extremize every regional entropy; D/F formulate the required additional transfer conditions.

**Decision:** a common action/entropy origin and the exact obstruction are established. The D/F model provides genuine dynamical statistical compensation, independently confirmed by replicas. No common higher-dimensional realization yet supplies independently reconstructed spectral area, universal η, physical local constraints and the mixed-derivative condition needed for Jacobson equilibrium. This leaves the minimal QRT postulate meaningful and the stronger variational derivation open.

## E9. Reproduction and numerical scope

```powershell
python WP15_quantum_relational_theory_foundations_and_variational_principles/code/replica_variational_bridge.py
```

The executable writes only `data/replica_*.json` in WP15. It checks 169 identities: independent cyclic contractions, normalized and unnormalized moments, a stable nonstationary-entropy saddle, actual replica saddle roots and their Hessian response, a noncommuting susceptibility, the scalar-potential ambiguity, the eliminated-variable correction, and common D/F charge-sector thermal/regional replicas. A separate small Fock trace control checks the normalization issue discussed in H. Finite differences validate analytic formulas; they are not substituted for their proofs. No previous executable or saved result is overwritten.
