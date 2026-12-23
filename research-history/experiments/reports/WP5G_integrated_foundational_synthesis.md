# WP5G — Integrated foundational synthesis

27 November 2026. **Overall finding:** generalized einselection selects useful classical/quantum algebras from specified dynamics, but does not currently derive their physical accessibility or the modular relations needed for spacetime. Exact equilibrium projection has a precise common-standardness obstruction. A common finite model integrates several information-theoretic mechanisms; supplied-background Gaussian models establish microscopic action–replica consistency. No single model here combines both achievements into emergent gravity.

Labels follow WP5A. Read this report first for the executive conclusions and Q1–Q7; WP5A–F contain proofs, experiments and qualifications. [Reproduction instructions](../05-algebra-selection/README.md), [research log](../05-algebra-selection/RESEARCH_LOG.md), and [source ledger](../05-algebra-selection/LITERATURE_VERIFICATION.md) accompany the reports.

## G1. Executive summary: ten conclusions

1. **Strongest selection principle [I].** Select observable algebras that retain operationally recoverable quantum information over declared time and perturbation scales, while permitting internal dynamics. Assess central record accessibility separately. Exact pointwise fixedness is a useful limiting case, not the universal principle.

2. **Pointer algebras without a prescribed system–environment split [P,N].** Global channel or generator matrices can determine fixed/reversible algebras and their block decomposition. Collective noise gives $\mathbb C\oplus M_2$; a globally specified degenerate jump gives matrix blocks. Dynamics and degeneracy still encode structure. No level-4 operational emergence or general selection of the dynamics is established.

3. **Operational relationships [P,N].** Inclusion, commutation, central-record readout, error correction, conditional recovery and short-time signalling can be calculated independently of geometric fitting. Their permitted interfaces, preparations and controls remain inputs. None alone defines distance or a spacelike relation.

4. **Surviving quantum information [P,N].** A protected noncommutative matrix sector coexists with a recordable centre and dissipating degrees of freedom. The integrated model also has nontrivial logical evolution. Generic random mixing, competing noise and unrestricted perturbations can instead remove protection.

5. **Modular compatibility [P,T].** It does not emerge in the tested models. A proper subalgebra admitting a common-state-preserving conditional expectation cannot be cyclic in the ambient standard representation. This blocks the direct exact-equilibrium route even beyond finite dimension. Approximate or singular limits remain possible but unconstructed.

6. **Lorentzian spacetime [I].** No dynamically selected WP5 model reconstructs it. Known affine/Poincaré modular frameworks remain conditional benchmarks. Finite packet convergence in a supplied representation is domain-specific; global matrix residuals remain large. Four-dimensional Kähler–Wiesbrock source verification remains access-limited.

7. **Strongest gravity/replica result [P,N,L].** An independently computed Gaussian reduced-state spectrum agrees with its cyclic-gluing determinant to $1.4\times10^{-15}$. A common regulated scalar measure gives
$$
1/G_{\rm ind}=(1-6\xi)J_\epsilon/(12\pi),\qquad
S_{\rm cone}/A_\Sigma=(1-6\xi)J_\epsilon/(48\pi).
$$
For $\xi\ne0$, equality requires the contact/generalized entropy term. These are supplied-background benchmarks; the finite renormalized $G$ is not predicted.

8. **Spectral geometry [P,I].** A modular-moment generating function has a state-sensitive graded tensor composition law and direct-sum addition on unnormalized positive contractions. Its mixedness preorder differs from tensor restriction, and its coefficients fail individual monotonicity. No intrinsic-volume or heat-curvature dictionary follows. Existing tensor spectral geometry remains auxiliary.

9. **Strongest negatives and assumptions [P,I].** Faithfulness matters for fixed-point multiplication; slow modes need not close; redundancy cannot broadcast arbitrary quantum information; state-preserving projection obstructs proper common-standard inclusion; modular energy is not automatically physical energy; noise spectra can vary with fixed state/replicas; ordinary entropy fails the nonminimal action-coupling test. Dynamics, controls, scale, state preparation, continuum structure and gravitational calibration remain indispensable inputs to the current constructions.

10. **Integrated model and WP6 [I,C].** The most successful integrated model is collective SU(2) noise with a protected multiplicity qubit, a central spin-sector record, internal exchange dynamics and a faithful Gibbs state. Its failure at modular standardness is explicit. WP6 should first test whether a physically motivated approximate/nonequilibrium selection can evade the equilibrium-projection obstruction in a controlled continuum limit. Larger geometry-fitting simulations are not justified before that test.

## G2. One common microscopic model, fully specified

**[A]** Take $\mathcal A=M_8$ and three Hermitian matrices representing collective spin:
$$
J_a=\tfrac12(\sigma_a^{(1)}+\sigma_a^{(2)}+\sigma_a^{(3)}),\qquad
\mathcal L_{\rm diss}^\dagger(x)=-\tfrac12\sum_a[J_a,[J_a,x]].
$$
These may be supplied to the reconstruction as global matrices. Their spin representation is still encoded input; writing them without site labels does not erase their origin.

Let $J^2=\sum_aJ_a^2$, and define
$$
P_c=(J^2-\tfrac34I)/3,\qquad P_q=I-P_c.
$$
They project onto spin-$\tfrac32$ and spin-$\tfrac12$ sectors of ranks four each. The dynamically selected noise kernel is
$$
\mathcal B=\mathbb C I_4\oplus(M_2\otimes I_2).
$$
Its reconstruction from the generator gives dimension five, centre dimension two, and product/adjoint closure below $5\times10^{-15}$.

With $S_{12},S_{23}$ the exchange operators, put
$$
Z_L=P_qS_{12}P_q,\qquad
X_L=(P_qS_{23}P_q+\tfrac12Z_L)/\sqrt{3/4}.
$$
On the quantum sector $X_L^2=Z_L^2=P_q$, $\{X_L,Z_L\}=0$. These operators commute with collective noise. The algebra is selected from noise before adding
$$
H=0.3P_c+0.4Z_L,\qquad
\mathcal L^\dagger=i[H,\cdot]+\mathcal L_{\rm diss}^\dagger.
$$
This Hamiltonian is a permitted internal interaction, not a term optimized for geometry.

Choose $\beta=1.2$ and
$$
\rho_\beta=e^{-\beta H}/Z(\beta),\qquad
Z(\beta)=4e^{-0.3\beta}+4\cosh(0.4\beta).
$$
**[P]** The state is faithful and stationary because it commutes with $H$ and all noise jumps. Noise acts trivially on $\mathcal B$, while the Hamiltonian acts as an automorphism there. Its pointwise fixed algebra is only $\mathbb C\oplus\mathbb C\oplus\mathbb C$, dimension three. This explicitly separates preserved quantum information from frozen observables.

**[N]** The Hilbert–Schmidt norm of $\mathcal L^\dagger(X_L)$ is $1.6$; stationarity error is $8.6\times10^{-17}$. All density eigenvalues are positive, with minimum $0.0852269312$. No eigenvalue clipping or fictitious common modular operator is needed.

### Records and protected information coexist

The admissible central instrument measures $P_c,P_q$ and writes its result into multiple classical output records. Its nonselective action fixes every element of $\mathcal B$, with numerical basis disturbance below $3\times10^{-15}$. It reveals the spin-sector label and does not reveal the logical qubit's arbitrary state.

Within $P_q$, the noise acts on the gauge/spin factor and leaves the logical factor intact. The algebraic decoder discards that gauge factor and, for re-encoding, supplies a fixed gauge state. This recovers logical observables exactly. Operations implementing this decoder and logical controls must be admitted independently; the Lindblad generator alone does not authorize them.

The central probabilities are $p_c=0.3843723864$, $p_q=0.6156276136$, giving record entropy $0.6661641076$. The restricted state on the abstract algebra $\mathbb C\oplus M_2$, using its canonical trace, has eigenweights
$$
(0.3843723864,\ 0.1704538624,\ 0.4451737513)
$$
and entropy $1.0293724973$. The ambient $M_8$ entropy is $1.9889463137$. **[P,N]** Their difference is the gauge multiplicity contribution
$$
S_{\rm ambient}-S_{\rm accessible}
=p_c\log4+p_q\log2.
$$
A subsystem entropy therefore requires an explicit algebra and trace prescription; merely counting microscopic dimensions is not an operational entropy.

### Common action, modular response, replicas and fluctuations

The finite Euclidean transfer measure is $Z(\beta)=\operatorname{Tr}e^{-\beta H}$, with action $W=-\log Z$. It determines the normalized density and
$$
\operatorname{Tr}\rho_\beta^n=Z(n\beta)/Z(\beta)^n.
$$
Direct matrix powers and transfer partition functions agree to $4.5\times10^{-16}$ for $n=1,2,3,4$. The intrinsic modular Hamiltonian is $\beta H+\log Z$ in the ambient algebra, with its state restriction defining the modular automorphisms of $\mathcal B$.

For observables $O=(P_q,X_L,Z_L)$, the same source functional
$$
w(j)=\log\operatorname{Tr}e^{-\beta H+\sum_a j_aO_a}
$$
has Kubo Hessian
$$
C=\begin{pmatrix}
0.236630255&0&-0.105594739\\
0&0.572333102&0\\
-0.105594739&0&0.540156596
\end{pmatrix}.
$$
Its inverse is positive and gives the quadratic Hessian of the Legendre response functional. The independent source-difference check has error $1.84\times10^{-8}$. Noncommuting state perturbations satisfy the relative-entropy identity and approach the BKM coefficient $0.4368085634$ as documented in WP5E.

This is a common microscopic model for selection, state, central records, recoverability, internal dynamics, modular data, quantum partition functions and thermodynamic fluctuations. The response matrix is not a derived spacetime kinetic operator.

### Exactly where integration stops

In the ambient faithful GNS space, $\overline{\mathcal B\Omega}$ has dimension 5 while the full space has dimension 64. The proper selected algebra is not cyclic. Its state-preserving expectation is therefore incompatible with the required common-standard inclusion, precisely as WP5C proves.

There is no selected net of spatial regions, unbounded physical translation group, local causal horizon, metric, stress tensor on spacetime or curvature action. The model realizes no dynamical geometry. The Gaussian field benchmark in WP5D–E supplies the latter quantities on an external background and must not be appended to this model as if they had been derived from it.

## G3. Milestone assessment

| Milestone | Outcome | Evidence and remaining condition |
|---|---|---|
| M1 Noncommutative subsystem selection | Conditional success | Global generator selects matrix blocks; dynamics/degeneracy supplied |
| M2 Operational relational reconstruction | Partial success | Records, recovery and influence computed for declared controls; no metric |
| M3 Modular compatibility | Not achieved; exact route obstructed | State-preserving expectation/common-cyclicity theorem; no approximate continuum construction |
| M4 Common Lorentzian geometry | Not achieved in selected model | Known representations remain benchmarks |
| M5 Quantum-induced curvature | Achieved only on supplied background | Scalar determinant and independent sphere heat calibration |
| M6 Microscopic replica consistency | Achieved for common quantum benchmarks | Finite density/gluing equality and regulated generalized coupling equality |
| M7 Integrated foundational model | Partial | One finite model combines information mechanisms and response; geometry/gravity missing |

“Not achieved” is a scientific result of this investigation, not a hidden substitution of an unrelated benchmark for the missing milestone.

## G4. Compatibility tensions

**[P,I]** Central decoherence can coexist with protected logical coherence, but monitoring a complete noncommuting logical observable set generically destroys that protection. Exact error correction makes complementary outputs insensitive to logical information; it can therefore make public classical readout of that information impossible. These are operational tradeoffs, not contradictions.

Preserving an algebra allows propagation/internal dynamics; fixing all its elements pointwise does not. Generic primitive thermalization has only a scalar fixed algebra, whereas noiseless sectors require symmetries or restricted noise. They can coexist in different blocks or timescales, but arbitrary perturbations remove the distinction.

Exact equilibrium coarse-graining conflicts with the common-standard proper inclusions used in modular reconstruction. A viable continuum route must explain which exact property is lost and why approximate accessibility survives. Giving every sector the same fitted velocity would not resolve this algebraic issue.

Finally, varying dissipative rates changes heat spectra while leaving the common model's equilibrium state and replicas fixed. Information preservation therefore does not select a unique physical fluctuation operator or universal metric. The action–entropy benchmark demonstrates how a shared measure can constrain this freedom once a physical operator exists.

## G5. Revised proposed axioms, with dependence made explicit

This is a research package, **not a proved logically minimal axiom system**.

### R1 — Operational quantum consistency

**Motivation:** reproducible probabilities. **Formulation:** an observable algebra with positive normalized states and explicitly allowed CP instruments, including their composition and identities. **Consequences:** representations, state update and distinguishability. **Dependence:** no dynamics or locality follows. WP4 finite counterexamples exclude positivity alone as a spacetime principle. No geometry is implicit, but input/output typing and composition already assume operational structure. An alternative generalized probabilistic starting point could replace it; WP5 does not derive quantum mechanics.

### R2 — Specified dynamics and calibrated intervention class

**Motivation:** stability and access are relative to physically available operations. **Formulation:** a Hamiltonian/channel/semigroup family, preparation and readout channels, plus the parameter and units used to compare times. **Consequences:** fixed, reversible and recoverable algebras can be computed. **Dependence:** requires R1; random dynamics shows nontrivial selection does not follow automatically. A chosen local factorization or adjacency in these maps is encoded geometry, and a forward semigroup assumes orientation. Deriving this family from a more primitive principle remains open.

### R3 — Robust information-bearing sectors

**Motivation:** persistent records and quantum information. **Formulation:** nontrivial observable algebras with controlled product/adjoint closure, feasible recovery and internal dynamics over declared time/perturbation ranges. **Consequences:** conditional block subsystem structure and interpretable classical centres. **Dependence:** derived in some R2 models; not universal and not logically independent as an axiom there. Slow-mode and primitive-noise counterexamples constrain it. Tolerances and resource costs are operational scales, not spatial distances. Exact preservation can be relaxed to controlled approximate recovery.

### R4 — Independent preparation, records and influence tests

**Motivation:** distinguish accessible subsystems from mathematical invariants. **Formulation:** jointly realizable instruments with distinguishability/error bounds, admissible product preparations where claimed, and intervention-dependent signalling tests. **Consequences:** operational relational data $\mathscr I$, including access structures compatible with no-broadcasting. **Dependence:** complements R3; it is not implied by fixedness or mutual-information saturation. Interface decomposition may encode locality and must be audited. Some relations can be derived from a sufficiently detailed R2, but no preferred spatial interpretation follows automatically.

### R5 — A continuum locality and modular-compatibility hypothesis

**Motivation:** the selected route to relativistic spacetime. **Formulation:** a controlled limit with common standard states, nontrivial algebra incidences, appropriate unbounded modular generators and the additional cross-relations of the chosen reconstruction theorem. **Consequences:** conditional symmetry/net reconstruction. **Dependence:** currently additional to R1–R4; the expectation obstruction prevents claiming it from exact equilibrium projection. It implicitly carries geometric incidence and orientation even without coordinates. It should eventually be derived from microscopic dynamics or replaced by another spacetime mechanism, not inserted into the selection score.

### R6 — Common microscopic measure and effective-action/entropy dictionary

**Motivation:** independently test gravitational consistency. **Formulation:** one state/preparation measure and regulator determining fluctuation operators, effective action, replicas, matter response and counterterms. **Consequences:** benchmark action–generalized-entropy matching. **Dependence:** does not derive R5 or physical metric dynamics; nonminimal/gauge examples constrain the entropy definition. External metrics, universal coupling and Euclidean continuation are assumptions wherever used. A relational continuum construction would need to derive them; finite $G_{\rm ren}$ still needs physical calibration or a complete ultraviolet theory.

## G6. Can $\mathfrak Q$ be reduced to $\mathfrak Q_0$?

Given sufficiently detailed $(\mathcal A,\omega,\mathcal T,\circ)$, the fixed/reversible algebra, candidate correctable algebras and their mathematical relations are derived objects. In this limited sense part of $\mathscr R,\mathscr I$ is redundant notation. **[P,I]**

But “physically accessible” additionally depends on which preparations, readouts, recovery costs, observation scales and independent interfaces are represented by $\mathcal T$. If all are inserted into $\mathcal T$, the reduction can relocate rather than eliminate the structure. With only a noise generator, the selected algebra is not enough to infer those controls. No rule selecting $\mathcal T$ from positivity, passivity or information consistency alone has been found.

Thus generalized einselection is best classified as **an emergent/effective property of specified dynamics and a useful selection mechanism**, presently insufficient as the fundamental principle explaining spacetime. The guiding hypothesis survives only in this qualified form.

## G7. Precise answers to Q1–Q7

**Q1. Can noncommutative einselection select accessible algebras?** It can select stable/recoverable algebraic candidates, including protected matrix factors, without a spatial split. Physical accessibility requires independently allowed controls and preparation. Generic dynamics can yield only scalars.

**Q2. Can Darwinism and recovery explain subsystem relationships without spatial locality?** They give meaningful classical access and quantum recovery relations through specified channels and algebras. They are complementary and compatible with no-broadcasting. They do not derive the first interface family or a spatial metric.

**Q3. Do selected relations naturally give modular spacetime configurations?** Not in these models. Exact common-state-preserving projection onto a proper subalgebra obstructs common cyclicity. Approximate or singular continuum mechanisms remain open; known modular reconstruction theorems are conditional benchmarks.

**Q4. Can the same dynamics generate operators whose fluctuations induce curvature?** The common finite model produces a dissipative Dirichlet operator and a thermodynamic response Hessian. No geometric kinetic operator follows. The induced curvature calculation succeeds only after supplying a field operator on a metric.

**Q5. Can actions and replica entropy share a measure and renormalized coupling?** Yes in the calibrated Gaussian field benchmark, with matched regulation and generalized entropy including required contact/edge terms. The finite Gaussian model also verifies true density-matrix replicas by gluing. Neither determines a universal finite $G$ or proves the same correspondence for emergent geometry.

**Q6. What role remains for the tensor spectrum?** An auxiliary algebraic/resource invariant. A richer state-sensitive graded construction is possible with a changed preorder, but no necessity or geometric dictionary has been established.

**Q7. Can one mechanism explain objective records and spacetime locality?** The common model explains how stable central records coexist with protected quantum information under specified dynamics. It does not derive spacetime locality. The modular obstruction is the strongest current reason not to identify those achievements.

## G8. Focused recommendation for WP6

1. **Make the expectation obstruction the first acceptance test.** Seek an approximate or nonequilibrium selection mechanism with an independently defined operational purpose. Prove which expectation/faithfulness/normality property changes in the proposed continuum limit. Require common standardness, nontriviality, modular one-sidedness and domain-controlled covariance before larger symmetry claims.
2. **Use one relativistic field model as a calibration, then test selection independently.** The known wedge structure may validate tools, but must not appear in the selection objective used to claim emergence. Failure to recover it from the independently specified operational data is informative.
3. **Extend common-measure response only after the algebraic test.** Compare state-dependent relative entropy, matter stress response and effective action with one regulator. Distinguish ordinary entropy from generalized entropy, and fix renormalization conditions before comparing finite couplings.
4. **Keep the integrated finite model as a falsification control.** Any proposed selection principle must explain why it does not incorrectly assign spacetime to this coherent but non-geometric example, or to generic random channels.
5. **Keep graded spectral work secondary.** Demand an explicit operational-to-geometric dictionary before interpreting its degree-two coefficients as curvature.

WP5 completes the requested investigations and reports with proofs, counterexamples and reproducible controls. It does not convert its unresolved modular and continuum milestones into claims of an emergent gravitational theory.

