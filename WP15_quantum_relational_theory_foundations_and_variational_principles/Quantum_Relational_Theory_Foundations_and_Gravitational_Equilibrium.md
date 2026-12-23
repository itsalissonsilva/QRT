# Quantum Relational Theory: Spectral Geometry, Modular Relativity and Conditional Gravitational Equilibrium

**Comprehensive theoretical manuscript draft — 28 November 2026**

## Abstract

We formulate Quantum Relational Theory as a proposed substrate-independent architecture in which quantum processes, states, accessible observable algebras, resource transformations and statistical measures have distinct roles. Genuine asymptotic resource spectra can constrain intrinsic geometry; actual state–algebra modular structures can support relativistic localization; a physical coupled entropy principle can then imply a gravitational response. These three steps require separate hypotheses.

We prove a general compact-time strong convergence theorem for bounded modular phases of strongly convergent positive contractions when the limiting contraction has no endpoint atoms, allowing cutoff endpoint spectra without a uniform spectral gap. Physical CAR, regular CCR and conditional relative-modular applications are distinguished from that analytic result. We identify two limitations of conditional information principles: a moving self-reference leaves a zero-relative-entropy valley, and normalized conditional states can omit scalar counting weights that determine geometry forces.

A finite quantum shape–matter system provides an independent positive statistical result. Actual shape operators, a nonconstant ambient volume, physical exchange dynamics and an ordinary charge-sector Hilbert trace yield a nontrivial entropy maximum. Equal independently counted excitation branches make the geometry–matter marginal modular sum scalar on the physical shell. Consequently nonzero first-order geometry and matter entropy variations compensate at fixed volume and charges; unequal counts fail the same test. A physical charge-sector extension proves a restricted local-transfer statement.

Finally, a common trace replica construction yields an exact mixed-derivative criterion relating action and entropy stationarity. A stable two-level action saddle with nonzero entropy gradient disproves the unrestricted implication. Combining independently realized spectral curvature, correctly normalized modular stress response and an explicit generalized-entropy equilibrium premise gives a conditional linearized Einstein theorem. No current common model supplies all its physical premises. Minimal QRT retains that equilibrium premise as a postulate; strong QRT seeks its derivation from an independent relational dynamics and measure.

## Introduction: the physical question

The motivating proposal is that geometry should describe quantum relationships rather than be inserted as an unexplained background. This does not mean that every relationship is entanglement or that a graph of pairwise entropies determines spacetime. A resource conversion, an intervention-induced signal, a regional algebra inclusion, a statistical constraint and a state correlation have different operational meanings. A theory that equates them by terminology can appear unified while leaving its central physical identifications unproved.

The programme investigated here has three mathematical pillars. The first is the asymptotic spectrum of a genuine resource semiring: it constrains which conversion prices can coexist under composition, and in suitable compatible realizations it supports intrinsic geometry. The second is modular theory: a standard state–algebra pair has canonical modular data, and additional inclusion, spectrum and localization hypotheses can reconstruct relativistic structure. The third is gravitational entanglement equilibrium: a coupled entropy variation, when combined with an independently realized area–curvature identity and a matter modular first law, implies a gravitational equation.

The difficulty lies in the arrows between these pillars. A resource spectrum need not retain normalized state amplitudes, symplectic data or mechanical forces. An arbitrary modular flow need not be geometric. A global entropy maximum need not make each region stationary. A common action and replica entropy need not share stationary configurations. The present work makes these distinctions precise and asks what independent physical information can close them.

Two versions of the programme must therefore be kept separate. **Minimal QRT** is a coherent conditional framework with an explicit gravitational equilibrium postulate. **Strong QRT** asserts that an independently specified relational dynamics, constraint system and measure generate the required phase and derive that postulate on a nontrivial physical domain. The first admits rigorous conditional theorems. The second requires a common physical realization; joining successful calculations from unrelated models does not establish it.

The main new physical test uses quantum tetrahedral shape variables with matter exchange, rather than another larger fixed-geometry fermion calculation. Its state counting and constraints are fixed before its entropies are evaluated. The resulting cancellation is a real statistical mechanism with a full tangent-space certificate, but its geometric subsystem entropy has not been identified with spectral area. A separate exact trace calculation exposes the additional condition needed by the effective-action route. Together these results advance the variational question without claiming a completed gravitational derivation.

## Claims, evidence and organization

This draft integrates the complete reviewed chapter texts, including their proofs, primary citations, counterexamples and reproducible evidence. The lettered equation and theorem identifiers are retained so that the mathematical statements can be checked against their individual reports and datasets. Chapters 4–5 are placed before the replica analysis to make the physical model and its variation domain explicit first.

The main results are:

1. A conditional common-description theorem for operational quantum states/algebras and a genuine tensor-resource sector, together with a control-algebra reconstruction of subsystem structure.
2. An abstract modular-phase scaling theorem, physical applications with explicit regularity, and counterexamples separating phase convergence from generator, conjugation and intersection convergence.
3. Exact information-projection and normalization diagnostics that distinguish conditional matter equilibrium from a force on physical geometry.
4. An independently counted dynamical quantum-shape ensemble with nonzero compensating entropy responses and a count-derived local charge certificate.
5. An exact constrained replica mixed-derivative theorem and a stable common-trace action/entropy counterexample.
6. A substrate-independent conditional spectral–modular gravitational implication with explicit reference subtraction, physical comparison and small-region error requirements.

“Proved here” means that a proof appears in this investigation. It does not certify historical novelty. Known mathematical ingredients and imported primary theorems are identified in the chapters and [source audit](ledgers/literature_verification.md). The historical development of the local research programme is recorded [separately](ledgers/historical_development.md).

The strongest unqualified foundational gravitational level is **F3, conditional gravitational theory**, with substantial but limited F4 statistical progress. The new **R3 realization concerns quantum intrinsic shapes**, whereas the earlier qualified R2 modular-localization realization is a different system. F5 and R4, derived gravitational equilibrium and its common physical realization, remain open.

The [diagnostic figure](figures/WP15_variational_diagnostics.png) displays finite-model results only. It does not compare the spin entropy with a spectral-area curve or present a numerical gravity solution.

---


## 1. Quantum relational foundations and representations

28 November 2026. Status: proposed operational framework, elementary representation theorems, and explicit limits. “Proved” means proved below; historical priority is not asserted.

### A1. The object and the scope of the proposal

Quantum Relational Theory (QRT) is used here as a provisional name for a research programme: intrinsic resource geometry, relativistic modular structure and gravitational equilibrium should be compatible descriptions of the same physical quantum relations. None of these descriptions alone is declared the fundamental ontology. A lattice, tensor network, spin network or causal history can implement some of the data without defining the general theory.

The compact notation
\[
\mathfrak Q=(\mathcal A,\omega,\mathcal T,\circ;\mathscr R,\mathscr I)
\]
means an observable algebra, positive normalized reference state, typed processes with associative sequential composition, accessible interfaces and admissible interventions. It is a useful representation when a common ambient algebra exists. It does **not** assert that accessibility, regional inclusion or a tensor factorization follows from an unlabelled state and a global evolution.

A more explicit working object is
\[
\mathfrak O=(\mathcal C,\mathscr R,\mathcal A_{(-)},\iota,
\omega_{(-)},\mathscr I;\mathcal S,\preceq,\nu).
\tag{A.1}
\]
Here \(\mathcal C\) records process types, composition and any physically available parallel composition; \(\mathscr R\) indexes accessible systems/regions; \(\iota\) records declared injective observable embeddings and their commuting diagrams; compatible states give probabilities; and \(\mathscr I\) records instruments, preparations, retention, readout, outcome records and costs. The optional \((\mathcal S,\preceq)\) is an explicitly constructed resource semiring and preorder. The optional \(\nu\) is an independently specified statistical trace, measure or counting rule, needed for statistical mechanics and partition functions. It is not implicit in a normalized state.

Normality, standardness, positive energy, a continuum, locality and geometric modular order are further hypotheses at the stages requiring them. Ordinary channels pull observables back to operator systems; they need not give injective algebra embeddings. A claim about an algebra net must establish the stronger property.

This is a sufficient language, not a proof of a uniquely minimal axiom system. A general algebra diagram need not have a faithful common ambient realization with the desired state. Such realization is an assumption or a separate theorem. Pairwise compatible marginal states do not settle the issue: pure Bell marginals on \(AB\) and \(BC\) have the same maximally mixed \(B\) marginal but no joint \(ABC\) state. A pure \(AB\) marginal forces every extension to factor as \(\rho_{AB}\otimes\rho_C\), contradicting the proposed \(BC\) entanglement.

### A2. Six different meanings of relation

| Relation | Defining data | What it does not imply |
|---|---|---|
| State correlation or entanglement | A state and specified algebras/factors | Controllable influence, distance or dynamics |
| Resource conversion | Allowed protocols, success/error convention, resource composition | Equal normalized states, equal entropy or equal physical cost |
| Causal influence | Intervention changes a later accessible probability | Entanglement in the reference state or transitivity of net influence |
| Inclusion/localization | Specified faithful embeddings and representation | A state-preserving expectation, a metric or rich bounded intersections |
| Statistical equilibrium | Independent dynamics/charges, ensemble or work criterion | Regional entropy equilibrium or geometry stationarity |
| Dynamical/constraint relation | Physical generators, allowed state space and integrable variations | A gravitational constraint algebra or an area law |

Product states can transmit signals under a later channel. Bell correlations cannot signal without an intervention channel. Unrestricted local filtering converts different Schmidt weights while changing entropy. An invertible operation followed by its inverse can erase net influence, so composing influence witnesses requires compatible routing/backgrounds. A state is KMS for its own modular flow without that statement selecting a physical equilibrium. These distinctions survive every choice of microscopic substrate.

Calling all six “entanglement” loses experimentally distinguishable information. Replacing them by graph edges additionally loses higher-order correlations, coherent phases, direction, inclusion maps, charges, protocol success probabilities and the distinction between external labels and dynamical variables.

### A3. Theorem: subsystem structure from specified controls

**Theorem A1 (finite control-algebra reconstruction).** Let \(\mathcal H\) be finite dimensional. Suppose unital subalgebras \(\mathcal B_i\subset B(\mathcal H)\) are full matrix factors, commute pairwise, and jointly generate \(B(\mathcal H)\). Then there are Hilbert spaces \(\mathcal H_i\) and a unitary
\[
U:\mathcal H\longrightarrow\bigotimes_i\mathcal H_i
\]
such that \(U\mathcal B_iU^\dagger=B(\mathcal H_i)\otimes I_{\ne i}\). Their dimensions are fixed by \(\mathcal B_i\simeq M_{d_i}\), and the identification is unique up to factorwise unitary choices and relabelling of indistinguishable factors.

**Proof.** Multiplication defines a unital *-homomorphism
\(\Phi:\bigotimes_iM_{d_i}\to B(\mathcal H)\). Commutation makes it multiplicative. Its kernel is an ideal of a full matrix algebra, hence zero because the homomorphism is unital. Joint generation makes it surjective. Thus \(\dim\mathcal H=\prod_i d_i\), and a *-isomorphism between full complex matrix algebras is unitarily implemented. Each original factor is the image of its corresponding tensor factor. Changing a matrix-unit frame is inner on each factor, yielding the stated freedom. \(\square\)

The mathematical hypotheses reconstruct a tensor product. The physical interpretation still requires that the claimed controls and independent preparations are available with the declared costs. Centers, gauge constraints and non-type-I continuum algebras require different decompositions; pairwise commutation alone is insufficient.

This supplies a positive correction to overly broad earlier statements that interfaces can never be derived. They can be reconstructed from independently supplied control algebras. Their derivation from only \((\omega,U_{\rm global})\) has not been established. The operational perspective and algebraic reconstruction have explicit prior art in [Zanardi, Lidar and Lloyd](https://arxiv.org/abs/quant-ph/0308043); A1 is a finite elementary formulation, not a new historical claim.

### A4. Theorem: one finite quantum model supports both descriptions

**Theorem A2 (compatible resource and state/algebra descriptions).** Fix labelled finite multipartite complex Hilbert spaces, pure vector resources, tensor-product composition, a coherent local-direct-sum constructor, and stochastic local linear filters with nonzero recorded success. Retain the actual normalized state, algebra embeddings, intervention maps and outcome probabilities. Then:

1. forgetting those probabilistic and state details yields the ordinary tensor restriction semiring;
2. retaining them yields a valid quantum state/process/algebra realization;
3. both descriptions refer to the same preparations, but the first is in general many-to-one and does not reconstruct the second.

**Proof.** A tensor \(T\ne0\) defines \(|\psi_T\rangle=T/\|T\|\) and its Born state on the labelled full observable algebra. If \(S=(A_1\otimes\cdots\otimes A_k)T\ne0\), choose positive \(c_i\) such that \(K_i=c_iA_i\) satisfies \(K_i^\dagger K_i\le I\). Complete each \(K_i\) to an instrument with failure Kraus operator \((I-K_i^\dagger K_i)^{1/2}\), enlarging the output if necessary. The joint success branch has strictly positive probability
\[
p=\frac{\|(\otimes_iK_i)T\|^2}{\|T\|^2}
\]
and normalized output ray \(S\). Keeping the flags is part of the physical protocol. Conversely such a single product success branch is a local linear restriction.

The tensor product of vector resources represents independent copies. The resource \(T\oplus S\), embedded into \(\bigotimes_i(\mathcal H_i^T\oplus\mathcal H_i^S)\), is a coherent superposition of the two all-party sectors. Its physical normalization and relative amplitude are retained before the forgetful step. Adjoin the algebraic zero as a formal null or zero-success resource; it has no normalized physical state. The algebraic operations distribute and local restrictions are compatible with them. Taking local isomorphism classes, with that formal zero included, gives the usual commutative preordered tensor semiring. No claim that preparing a direct sum is free is needed.

Finally, \(\sqrt p\,|00\rangle+\sqrt{1-p}\,|11\rangle\) for \(0<p<1\) are all mutually locally invertibly restrictable, whereas their entropies are \(H(p)\), their states differ, and operational success probabilities differ. Thus the forgetful description cannot reconstruct the retained one. \(\square\)

The coherent direct sum in this theorem is **not** a dephased classical mixture. A classical mixture has lost its cross-sector coherence. An arbitrary CP process category or an arbitrary physical cost need not define this semiring: additivity, multiplicativity, monotonicity and the relevant Strassen axioms must be verified separately. Likewise, a cost for preparing a resource is not automatically the value of a spectral point. Report B retains the full extension criterion.

Theorem A2 establishes consistency of two descriptions on one specified class of models. It does not prove that every QRT realization admits a tensor-resource presentation, nor that every abstract spectral point has a measurable operational interpretation.

### A5. Representation equivalence and what networks preserve

**Theorem A3 (sufficient operational equivalence).** Suppose two diagrams are related by natural *-isomorphisms that intertwine all declared states, embeddings, instrument branches, sequential/parallel composition and costs. They predict the same outcome probabilities and costs for every finite allowed protocol.

**Proof.** For a one-step branch this is the state-preservation and intertwining identity. Pulling a final effect successively through a composed protocol preserves the identity at each step. Tensor composition uses the declared compatible product representation, and branch summation uses linearity. Induction on the protocol length gives equal final probabilities and accumulated costs. \(\square\)

Common unitary conjugation of state, algebras and processes is a special case. It is a change of representation, not backreaction. Equivalence of unnormalized partition functions additionally requires intertwining the physical counting measure \(\nu\); A3's probability-and-cost conclusion alone does not establish that. The converse requires a sufficiently complete/tomographic protocol class; operational equality on a restricted set of tests alone need not imply algebraic isomorphism.

| Presentation | Preserves when explicitly encoded | Information absent from the bare presentation |
|---|---|---|
| Entanglement graph | Chosen pair/cut summaries | Multipartite resource order, phase, processes and controls |
| Tensor network | A specified contraction/vector and bond spaces | Its physical preparation, cost, time, accessible regional algebra and measure |
| Spin network | Representation labels, invariant tensors and chosen incidence | Selected graph/sector, face shape matching, matter equilibrium and spacetime constraints |
| Causal/process network | Typed incidence, allowed sequential/parallel operations | A unique metric, a state, common modular standardness or a thermodynamic measure |
| Algebraic net | Inclusions, localization labels and states when supplied | Derivation of those labels and of their physical accessibility |

A graph may be an excellent economical representation. Treating its auxiliary bonds or chosen triangulation as fundamental requires a further physical argument.

### A6. The three pillars and their logical separation

**Strassen pillar.** A genuine spectrum supplies globally compatible conversion monotones; its extension constraints can rule out an arbitrary graph metric and can identify a fiber sufficient for selected geometric observables. This contributes something unavailable from a single entropy or adjacency matrix. It loses state/probability/symplectic data under ordinary restriction and is not logically necessary for every possible derivation of gravity.

**Tomita–Takesaki pillar.** A faithful standard state/algebra pair supplies a modular automorphism group. Positive translations and relativistic localization require extra inclusion, spectrum, duality and compatibility hypotheses. Report B separates abstract scaling from physical modular identification and from localization.

**Jacobson pillar.** A physical entropy–geometry equilibrium principle, a universal area density, a common matter modular stress tensor and sufficiently rich regions imply a gravitational response under Report G's hypotheses. Neither a resource spectrum nor a modular identity supplies that equilibrium principle by itself.

No universal arrow between pillars is justified just by their coexistence in notation. Reports C–F investigate the missing physical arrows: state selection, independently counted geometry, local transfer, mixed replica derivatives and genuine constraints.

### A7. Minimal QRT and strong QRT

**Minimal QRT** is a conditional architecture: (A.1), selected operational resource geometry, a compatible modular continuum and an **explicit gravitational entanglement-equilibrium postulate** on an independently defined coupled variation domain. It makes the assumptions visible and yields the conditional theorem in G.

**Strong QRT** adds a research claim: an independently defined microscopic dynamics/constraint system and measure select the relevant phase and imply that equilibrium postulate, including the spectral-area entropy density, rather than choosing allowed tangents by the desired cancellation. It must predict nonzero coupled responses and survive changes of regulator, region and normal with one calibration. This remains a conjectural programme.

Both versions must say what counts as a physical comparison across geometries. A collection of unrelated Gibbs states indexed by external \(q\) is not yet quantum geometry. An arbitrary change of algebra labels is not a physical variation.

### A8. Relation to earlier terminology

QRT here is not a new name for [Rovelli's relational quantum mechanics](https://arxiv.org/abs/quant-ph/9609002), which concerns relational state descriptions and an interpretation/reconstruction of quantum mechanics. Nor is it [Weaver's quantum relations](https://arxiv.org/abs/1005.0354), a precise operator-bimodule notion. The [Connes–Rovelli thermal-time hypothesis](https://arxiv.org/abs/gr-qc/9406019) is an important precedent for relating modular flow to physical time; its physical identification is additional to the formal self-KMS property and does not alone select the state.

A targeted exact-name search found no primary source establishing this specific three-pillar programme under the exact title “Quantum Relational Theory.” This is not exhaustive nomenclature clearance, proof that the name is unused, or a priority claim. The framework should retain this qualification.

The [axiom ledger](ledgers/foundational_axioms.md) identifies assumptions individually; the [historical ledger](ledgers/historical_development.md) records corrections to earlier claims instead of editing the predecessors.

---

## 2. Genuine spectral geometry and universal modular scaling

28 November 2026. **Result:** WP14's analytic mechanism extends to arbitrary strongly convergent positive contractions on a fixed comparison Hilbert space, including cutoff endpoint spectra with arbitrary uniformly bounded endpoint assignments. Physical modular convergence additionally requires an actual state–algebra identification. This is proved for gauge-invariant CAR systems, with a regular bounded-occupation CCR extension and a conditional non-Gaussian standard-form criterion. Explicit counterexamples separate modular unitaries, unbounded generators, conjugations, states and algebra intersections.

The spectral sector retains genuine extension constraints and physically declared calibration. Neither the modular theorem nor a measured propagation cone selects a Strassen fiber automatically. The resulting localization-compatibility theorem is conditional on the same representation, support generators, duality and intervention maps. It has no preferred microscopic substrate.

P = proof below; L = imported theorem; N = reproducible finite illustration; A = physical input; O = open physical bridge. Established mathematical ingredients are credited; no historical priority is claimed. [Sources](ledgers/modular_equilibrium_sources.md), [baseline](ledgers/modular_equilibrium_baseline.md), [controls](code/universal_modular_equilibrium.py).

### B1. Genuine spectral geometry and its physical scope

Fix an actual Strassen-preordered resource semiring \((\mathcal S,\oplus,\otimes,\preceq)\), with full-party composition, inherited transformations and standard natural-number normalization. Its spectrum consists of normalized monotone semiring homomorphisms into \(\mathbb R_{\ge0}\). Ordinary successful-branch tensor restriction is one such resource convention; a probability-, communication- or energy-sensitive experiment generally defines a different preorder.

Let \(D_S(q)\) be the shared-label generators and \(A_V\) their actual generated image in the fixed-party tensor semiring. A prescribed normalized price assignment p has a genuine extension precisely when

\[
\Delta_p\ne\varnothing\quad\Longleftrightarrow\quad
P(D(2))\preceq Q(D(2))\ \Longrightarrow\
P(2^p)\le Q(2^p)
\quad\text{for every }P,Q\in\mathbb N[x_S].
\tag{B.1}
\]

Necessity follows from monotonicity. Conversely, two-way resource equalities make evaluation well defined on the **actual** image A_V; polynomial operations make it a semiring homomorphism, and (B.1) makes it monotone. The order-embedding spectral extension theorem then supplies a full point. Comparing q^n to consecutive powers of two supplies \(F(D_S(q))=q^{p(S)}\) for every integer q. The imported extension step is [Wigderson–Zuiddam, Theorem 4.16](https://www.math.ias.edu/~avi/PUBLICATIONS/Wigderson_Zuiddam_Final_2025.pdf), as verified in WP-S2C. This is an infinite characterization, not a finite feasibility algorithm. **P/L, retained**

For complex tensors, positive weights on pairwise noncrossing cuts have a genuine completion by the **upper** quantum functional of [Vrana–Zuiddam, Theorem 1.9](https://arxiv.org/html/2611.34664v1). On shared-label hypergraph products the lower entropy and upper rank bounds coincide, fixing the generator prices. A geometric mean of flattening ranks is not thereby additive on arbitrary sums. Euclidean compatible prices have a separate existence theorem; arbitrary crossing wall measures need not. The crossing-square assignment has squared diagonals totaling 2 and squared sides totaling 1, violating the necessary spectral four-point condition. Even a positive graph-cut tariff can therefore have an empty spectral fiber. WP-S2C and WP14B preserve the proofs and exact hypotheses. **L/P, retained**

Full-fiber uniqueness is unnecessary for an observable built from fixed generator evaluations. All completions agree on their generated subsemiring; a fixed function of calibrated values therefore agrees throughout the fiber. With an independently realized nondegenerate Euclidean simplex, these values determine edge Gram matrices, angles, areas and volumes. Gluing requires matching the full induced face metric, not only its area. Overlaps require both compatible generator data and physical algebra/scale transport. Zero-width regions need separate treatment.

The normalized prices lose overall scale. For a positive-width subregion U, the correct normalized restriction has

\[
e_U=\log_2F_V(D_U(2)),\quad F_U(T)=F_V(\iota T)^{1/e_U},\quad
\lambda_U\log_2F_U(T)=\lambda_V\log_2F_V(\iota T).
\tag{B.2}
\]

Padding is not a homomorphism for the two different full-party coherent block sums. The exponent and local scale cannot be discarded. The cocycle of positive scale ratios must be compatible on overlaps; it is not fixed by an uncalibrated spectrum.

WP14B supplies a positive **declared-service** realization: counted logical channel crossings on a homogeneous path select laminar prices, and independently measured first arrivals agree after one calibration. It explicitly includes encoded non-Gaussian Bell preparation, product resource ancillas, coherent block-sum composition and nonzero recorded successful branches. Its correlated modular reference is not free consumable entanglement. Changing tariffs at unchanged propagation changes the selected fiber; including retry probability or communication deadlines changes the cost problem. Thus accessibility, symmetry and measured resource costs can select an operationally meaningful compatible fiber after the service and units are specified. No model-independent theorem selects that resource convention or a universal physical length from arbitrary \(\mathfrak Q\). **A/P/O**

For an independently realized shape-matched pure three-dimensional piecewise-flat complex with the required manifold links and boundary subtraction,

\[
2\pi\mathcal S_{\rm spec}^{\rm int}=\sum_{e\,\rm int}l_e\epsilon_e,
\qquad \mathcal S_{\rm spec}^{\rm int}\to\frac1{4\pi}\int R^{(3)}dV.
\tag{B.3}
\]

The second statement requires metric calibration, nondegenerate controlled refinement and the proper curvature-measure limit. The quantity can be a collective geometric observable if q and its prices are physically measurable. Turning it into a statistical cost requires a specified measure/ensemble; turning it into an action requires dynamics, units and a physical variation domain. None follows from the resemblance of (B.3) to a curvature action. Relative entropy and passivity do not supply these identifications; see C and E.

### B2. Universal bounded modular-phase theorem

**Theorem B.1.** Let \(0\le C_n\le1\) be positive contractions on a common Hilbert space \(\mathfrak h\), with \(C_n\to C\) strongly and
\(\ker C=\ker(1-C)=0\).
For \(0<x<1\) define

\[
f_s(x)=\exp\!\left[-is\log\frac{1-x}{x}\right].
\]

At the two endpoints assign arbitrary scalar values \(b_{n,0}(s),b_{n,1}(s)\), subject only to
\(\sup_n\sup_{|s|\le T}|b_{n,j}(s)|<\infty\)
for every finite T. Let \(f_{n,s}\) equal f_s in the interior with those endpoint values. Then for every \(\xi\in\mathfrak h\),

\[
\sup_{|s|\le T}\|(f_{n,s}(C_n)-f_s(C))\xi\|\longrightarrow0.
\tag{B.4}
\]

The endpoint values for C are irrelevant because its endpoint spectral projections vanish. No uniform cutoff spectral gap, norm convergence of C_n, continuity of b in s, or lattice structure is required. A uniform bound on b is essential to the stated proof.

**Proof.** Choose a continuous cutoff \(\chi_\delta\) vanishing near 0,1 and equal to one on \([2\delta,1-2\delta]\). On its support, \(g_s=\chi_\delta f_s\) is jointly continuous in \((s,x)\). The compact family \(\{g_s:|s|\le T\}\subset C([0,1])\) has a finite uniform ε-net. Strong polynomial/continuous functional calculus for C_n and this finite net imply
\(\sup_s\|(g_s(C_n)-g_s(C))\xi\|\to0\).
Writing \(f_{n,s}=g_s+(1-\chi_\delta)f_{n,s}\), the remainder is bounded uniformly by

\[
M_T\|(1-\chi_\delta)(C_n)\xi\|
+\|(1-\chi_\delta)(C)\xi\|,
\quad M_T=\max(1,\sup_{n,j,s}|b_{n,j}(s)|).
\]

The first tail converges to the corresponding C tail for fixed δ. The limiting tails tend to zero as δ→0 by the spectral theorem and absence of endpoint atoms. First take n→∞, then δ→0. ∎ **P**

For unitary endpoint phases \(b_{n,j}(s)=e^{-is\lambda_{n,j}}\), with arbitrary finite real \(\lambda_{n,j}\), define the self-adjoint logit k_n by this value on its endpoint eigenspaces and by the logarithm on the interior. Equation (B.4) is compact-time strong unitary convergence and hence strong-resolvent convergence \(k_n\to k\). Arbitrary bounded endpoint functions need not form a unitary group; in that case no generator conclusion is asserted. These endpoint assignments are comparison devices. A physical endpoint occupation represents a nonfaithful CAR state and does not automatically have a faithful-state Tomita group on the full matrix algebra.

**Three sharp limitations.** If \(C_n=(1+e^n)^{-1}I\to0\), its phase at s=π alternates ±1, so the endpoint condition on C cannot be dropped. If \(C=I/2\) on \(\ell^2\) and C_n differs only on the nth basis vector, its phase can have operator-norm distance 2 from the identity while converging strongly. Taking the exceptional logit to be n² and \(\xi_n=\sqrt6/(\pi n)\) gives \(\|k_n\xi\|=\sqrt6 n/\pi\to\infty\), even though every bounded-time modular phase converges strongly. Strong-resolvent convergence does not mean convergence on every vector in the limiting generator domain. **P/N**

### B3. Physical CAR identification and convergence

Theorem B.1 is functional analysis until C_n is identified with the **actual** covariance of a declared state and algebra. Let \(c(f)\) be antilinear CAR annihilators, \(C_{ij}=\omega(c_j^\dagger c_i)\), and use the gauge-invariant quasifree state with covariance C. If C and 1−C are injective, its standard quasifree representation has modular automorphism

\[
\sigma_s(c(f))=c(e^{-is k}f),\qquad k=\log[(1-C)/C].
\tag{B.5}
\]

The sign convention is \(\sigma_s=\rho^{is}(\cdot)\rho^{-is}\) at finite dimension. On spectral-cutoff analytic generators, \(e^k C=1-C\) gives the Tomita KMS relation with lower strip boundary
\(F(t-i)=\omega(\sigma_t(B)A)\) for \(F(t)=\omega(A\sigma_t(B))\). Wick's rule extends it to the CAR polynomial algebra, and modular uniqueness identifies the actual state flow. This is the quasifree KMS theorem of [Araki, §6](https://content.ems.press/assets/public/full-texts/serials/prims/6/3/2511/online/10.2977-prims-1195193913.pdf), with conventions explicitly translated. Covariance convergence alone would not justify the word “modular” for nonquasifree states.

On common doubled fermion Fock space use

\[
\pi_C(c(f))=a((1-C)^{1/2}f\oplus0)
+a^\dagger(0\oplus\overline{C^{1/2}f}).
\tag{B.6}
\]

Strong convergence of C_n gives strong convergence of its square roots. Since CAR field norms equal test-vector norms, fixed represented fields and finite products converge in operator norm. Combining B.1 with B.6 gives compact-time norm convergence of the modular action on each **fixed** field/polynomial. It is not a uniform operator-norm estimate over all normalized test functions or all algebra elements.

Different physical one-particle spaces can be compared with explicitly supplied isometries V_n whose range projections Q_n→1 strongly. Embed the actual covariances and add, for example, occupation 1/2 on the orthogonal complement. Those modes serve only the common comparison. For a regional physical algebra use its own GNS cyclic subspace. If its limiting local polynomial vectors are dense in the physical limit GNS space and their actual modular actions satisfy the above convergence, the moving-polynomial argument proves strong convergence of regional modular implementers, extended by identity off their finite cyclic subspaces. One must verify this density/local standardness and actual embedding provenance separately. No proper finite common-standard inclusion is inferred.

This separates three useful statements: bounded-contraction convergence; actual quasifree modular identification; and local-net/GNS convergence. WP14 verified all three for one component-resolved shift reference. The QCA is an example, not an axiom of QRT.

### B4. Bosonic Gaussian extension and its additional regularity

Use Weyl operators \(W(f)=e^{i(a(f)+a^\dagger(f))/\sqrt2}\), with vacuum characteristic function \(e^{-\|f\|^2/4}\). A gauge-invariant bosonic quasifree state has occupation N≥0 and

\[
\omega_N(W(f))=e^{-[\|f\|^2+2\|N^{1/2}f\|^2]/4},
\quad f\in\mathrm{Dom}(N^{1/2}).
\tag{B.7}
\]

Its Araki–Woods realization uses the real-linear map
\(j_N f=((1+N)^{1/2}f,\overline{N^{1/2}f})\)
into doubled boson Fock space. Set
\(D=N(1+N)^{-1}\), so \(N=D(1-D)^{-1}\).
If \(\ker D=\ker(1-D)=0\), the standard modular group acts by
\(W_N(f)\mapsto W_N(D^{is}f)\).
The occupation-domain, standardness and modular formulas are explicit in [Dereziński, §9.3, Theorem 40](https://arxiv.org/pdf/math-ph/0511030); they originate in Araki–Woods theory. The test-domain requirement is part of the statement, not an infrared detail to suppress.

**Theorem B.2 — a sufficient regular CCR extension.** If bounded positive N_n→N strongly on a common complex one-particle space, with \(\sup_n\|N_n\|<\infty\), and N injective, then the represented fixed Weyl operators and their actual modular actions converge strongly, uniformly on compact modular-time sets, provided each physical approximating modular pair is faithful. Endpoint assignments can be used only for comparison or after a stated faithful regularization.

**Proof.** Continuous functional calculus gives D_n→D strongly and both square-root components of j_Nn converge strongly. B.1, or its simpler one-endpoint proof for \(x^{is}\), gives compact-time strong convergence of D_n^{is}. Uniform boundedness of the square-root factors and compactness of each limiting unitary orbit imply \(j_{N_n}D_n^{is}f\to j_ND^{is}f\) uniformly in s. Weyl operators are strongly continuous in the Fock test vector, and this continuity is uniform on compact vector sets when applied to a fixed Fock vector. Hence the claimed strong operator convergence. Actual modular identification uses the stated Araki–Woods theorem. ∎ **P/L**

For unbounded occupations a sufficient replacement is a common physical test space on which **both** square-root components converge, including their images under bounded-time modular flows. These conditions must be verified; strong-resolvent convergence of N or strong convergence of D alone does not imply them. An explicit failure uses

\[
N=I,\quad N_n=I+(n^4-1)|e_n\rangle\langle e_n|,
\qquad f_j=\frac{\sqrt6}{\pi j}.
\tag{B.8}
\]

D_n→I/2 strongly and their modular phases converge, but
\(\langle f,N_nf\rangle=1+(n^4-1)6/(\pi^2n^2)\to\infty\).
Thus \(\omega_{N_n}(W(f))\to0\), whereas \(\omega_I(W(f))=e^{-3/4}\). Even the states fail to converge on this fixed Weyl observable. Moreover Weyl continuity is generally **not norm continuity**: for nonzero displacement f−g the corresponding Weyl difference has norm 2 in a regular Fock representation, because the displacement generator has full real spectrum. The CAR fixed-field norm conclusion must not be copied to CCR. **P/N**

### B5. Relative modular and non-Gaussian versions

For a fixed finite matrix algebra in its Hilbert–Schmidt standard form, let faithful normalized states \(\rho_n\to\rho\), \(\sigma_n\to\sigma\), with all eigenvalues bounded below by m>0. Then

\[
\Delta_{\sigma_n|\rho_n}=L_{\sigma_n}R_{\rho_n^{-1}},\quad
\Delta_{\sigma_n|\rho_n}^{is}(X)=\sigma_n^{is}X\rho_n^{-is},
\]
\[
\sup_{|s|\le T}\|\Delta_{\sigma_n|\rho_n}^{is}-\Delta_{\sigma|\rho}^{is}\|
\le\frac{T}{m}(\|\sigma_n-\sigma\|+\|\rho_n-\rho\|).
\tag{B.9}
\]

The integral formula for the logarithm gives its norm Lipschitz bound 1/m on positive matrices ≥m, and Duhamel gives the unitary bound. Left and right actions commute. Here the canonical conjugation \(JX=X^\dagger\) is fixed by the standard form; no moving algebra comparison has been solved by this finite fact. Nonfaithful limits require support/domain analysis and can violate the phase conclusion. **P**

For a general common Hilbert space, suppose the **actual** positive self-adjoint relative modular operators A_n and A have \(A_n\to A\) in strong resolvent sense and \(\ker A=0\). The bounded transforms
\(C_n=A_n(1+A_n)^{-1}\to C=A(1+A)^{-1}\)
converge strongly. C has no endpoint atoms: zero is excluded by \(\ker A=0\), and one cannot be an eigenvalue of this bounded transform of a self-adjoint operator. B.1 therefore proves

\[
A_n^{is}\to A^{is}\quad\text{strongly, uniformly on compact }s.
\tag{B.10}
\]

For cutoff kernels assign arbitrary bounded endpoint phases as in B.1. This is a conditional non-Gaussian theorem. It does not infer strong-resolvent convergence of actual relative modular operators from a two-point covariance or from abstract algebra isomorphism.

One useful sufficient route is convergence of the actual closed quadratic forms
\(q_n(\xi)=\|A_n^{1/2}\xi\|^2\) in the Mosco sense: (i) weakly convergent vectors obey the lower-limit inequality; (ii) every vector admits a strongly convergent recovery sequence with the upper-limit inequality. To see the resolvent consequence, minimize
\(q_n(x)+\|x\|^2-2\operatorname{Re}\langle y,x\rangle\).
The lower/recovery conditions identify every weak limit with its unique limiting minimizer \((1+A)^{-1}y\), and convergence of the minimum plus uniform convexity gives strong convergence. This supplies (B.10) if the forms arise from the actual relative Tomita data and all changing-system embeddings are independently constructed. No general non-Gaussian existence theorem for those hypotheses is proved here. **P/O**

### B6. Conjugations and intersections require more information

Even exact agreement of modular operators does not determine modular conjugations for moving algebras. On Hilbert–Schmidt M2, use normalized Hermitian Pauli basis \((I,X,Y,Z)\), vacuum \(\Omega=I/\sqrt2\), left matrix algebra M, \(\Delta=1\) and coefficient conjugation J. Let \(U=\mathrm{diag}(1,i,1,1)\), which fixes Ω, and alternate \(M_n=M\) and \(UMU^*\). Every modular operator remains 1, but the conjugations alternate J and \(UJU^*\), with distance 2. The corresponding algebra embeddings do not converge; the example proves that modular phases alone cannot replace them. **P/N**

A sufficient extra condition can be stated precisely. For actual Tomita operators \(S_n=J_n\Delta_n^{1/2}\), define the bounded antilinear transforms

\[
T_n=S_n(1+\Delta_n)^{-1/2}
=J_n[\Delta_n/(1+\Delta_n)]^{1/2}.
\tag{B.11}
\]

If T_n→T strongly and the bracketed positive factors converge strongly to R^{1/2} with dense range, then J_n→J strongly: on a dense vector \(R^{1/2}\eta\), subtract \(R_n^{1/2}\eta\), use the isometry of J_n and convergence of T_n, then extend by boundedness. Thus convergence of the polar modulus alone is insufficient; a controlled bounded transform of the **antilinear Tomita operator** supplies the missing phase. **P**

Even this does not make intersections continuous. On \(\mathbb C^2\), let D be the diagonal algebra, \(\Omega=(1,1)/\sqrt2\), and

\[
U_\theta=e^{i\theta(X-I)},\quad D_\theta=U_\theta D U_\theta^*,\quad\theta\downarrow0.
\]

U fixes Ω; all these pairs are cyclic and separating, with modular operator 1. Their conjugations converge, and their finite-dimensional algebra-space projections converge in norm. Nevertheless
\(D\cap D_\theta=\mathbb CI\) for small nonzero θ, whereas \(D\cap D=D\).
The intersection dimension jumps from one to two. Hence no rule commuting a scaling limit with intersections is justified by these convergence data alone. The four saved angles demonstrate the exact algebraic calculation. **P/N**

### B7. A substrate-independent localization-compatibility theorem

The correct general statement includes the physical identifications that an abstract Hilbert space lacks. Suppose an operational relational diagram supplies regional generators, embeddings, a reference state and admissible instruments. Assume:

1. Declared scaling maps give a common limiting representation in which the operational generators and their state correlations converge, and their limiting von Neumann closures are specified.
2. Their actual regional modular actions converge by an independently verified theorem such as those in §§B2–B5, with the required local cyclicity and separation.
3. In this **already constructed** limit the field or observable net has the exact duality/additivity or other localization property needed to identify the proposed modular intersections with those generator closures.
4. The identifications intertwine regional embeddings, reference states and the declared accessible operations. Any grading, compact gauge action and vacuum-sector compression are the same on both descriptions.

Then operational and modular localization agree as state-equipped algebra diagrams, with precisely the ordinary, graded or fixed-point formulation justified by assumption 3. **Proof:** generator convergence identifies the operational limiting closures; physical modular convergence identifies the modular actions of those closures; the verified limiting localization property identifies the intersections; intertwining of embeddings and instruments gives the diagram equivalence. Fixed points can then be applied to an established field equality. No intersection-limit interchange is used. ∎ **P, conditional**

This is a checkable compatibility theorem, not a way to define the operational algebra to equal a desired modular answer. In WP14 its nontrivial hypotheses were established for the same actual characteristic generators and the free Hardy vacuum net, yielding
\[
\mathcal A_{\rm op}(D)=
[\mathcal F_{\rm mod}^{\rm twisted}(D)]^{U(1)}|_{\mathcal H_0}.
\]
It did not prove the ordinary relative-commutant version for the full global neutral two-chirality net. In another realization a different duality theorem and operation class may be appropriate. Causal diamonds can be distinguished limiting regions when controlled reachability and relativistic modular covariance have both been established; they are not primitive objects of the abstract relational data. Causal order, a calibrated Lorentzian continuum and a dynamical gravitational metric remain separate levels.

The universal theorem target is therefore achieved at the level of B.1, with explicit CAR/regular-CCR applications and a conditional standard-form extension. Universal physical fiber selection, arbitrary non-Gaussian scaling and automatic localization-intersection convergence remain open. The controls are small analytic examples, not another large fermionic simulation.

---

## 3. Physical equilibrium and the information missing from conditional states

28 November 2026. **Result:** relative entropy, complete passivity and constrained information projection supply precise equilibrium principles once their physical comparison, dynamics, reference and measure are specified. They do not independently determine those inputs. Two exact results sharpen the missing step: a moving self-reference has an entire zero-relative-entropy valley, and normalized conditional states lose a scalar state-counting contribution that can change the force on relational geometry. Neither result is a no-go theorem for a genuinely joint geometry–matter statistical theory.

The positive information-projection theorem below applies to noncommuting constraints and a moving family with independently supplied comparison maps. Its geometric envelope derivative shows exactly which force information must be provided. WP15D constructs a separate physical joint-system example, F addresses local transfer, and E tests action/entropy mixed derivatives. No area-dependent prior is selected to manufacture Einstein equilibrium.

P = proved below; L = imported primary result; N = small reproducible illustration; A = physical input; O = unresolved. [Sources](ledgers/modular_equilibrium_sources.md), [baseline](ledgers/modular_equilibrium_baseline.md), [code](code/universal_modular_equilibrium.py), [data](data/equilibrium_information_controls.json). Known ingredients are identified as such; the package-specific organization and obstructions are not historical novelty certifications.

### C1. The exact principle and its domain

For normalized finite densities on a fixed declared algebra and faithful σ,

\[
K_\sigma=-\log\sigma,\quad
\mathcal F_\sigma(\rho)=\operatorname{Tr}\rho K_\sigma-S(\rho),\quad
\mathcal F_\sigma(\rho)-\mathcal F_\sigma(\sigma)=D(\rho\Vert\sigma)\ge0.
\tag{C.1}
\]

Thus \(\delta\mathcal F_\sigma=0\) at σ for every normalized tangent. The first law is
\(dS_\sigma(X)=\operatorname{Tr}K_\sigma X\), not \(dS_\sigma(X)=0\).
The quantum statistical Hessian is

\[
g_\sigma(X,Y)=\operatorname{Tr}[X\,D\log_\sigma(Y)],\qquad
D\log_\sigma(Y)=\int_0^\infty(\sigma+t)^{-1}Y(\sigma+t)^{-1}dt,
\tag{C.2}
\]

with \(D(\sigma+sX\Vert\sigma)=s^2g_\sigma(X,X)/2+O(s^3)\). It is positive on nonzero Hermitian X. This proves a distinguishability minimum, not maximum entropy, dynamical stability or a geometric equation.

For a general von Neumann algebra use normal states in a common standard form and Araki relative entropy,
\(D(\rho\Vert\sigma)=-\langle\xi_\rho,\log\Delta_{\sigma|\rho}\,\xi_\rho\rangle\),
with the usual support and extended-positive-value convention. Positivity and monotonicity survive without regional density matrices. Separately writing \(S(\rho)\) and \(\langle K_\sigma\rangle\) can produce divergent terms in type III; finite relative entropy does not justify subtracting unspecified infinities. A finite first-law pairing requires its own state/domain/renormalization hypotheses. See [Araki 1976](https://www.jstage.jst.go.jp/article/kyotoms1969/11/3/11_3_809/_article/-char/en) and the nonfaithful extension [Araki 1977](https://www.wall.org/~aron/lectures/partII.pdf). **L/P**

Every faithful state has its own modular KMS structure. Defining physical dynamics to be the flow of the state one wishes to select therefore makes KMS satisfaction tautological. In a finite factor this is simply choosing \(H_\sigma=-\beta^{-1}\log\sigma\) after σ is known. A further physical dynamics, conservation law, admissible work process or prior is needed to turn the mathematical equilibrium into a selection rule.

### C2. Complete passivity: a strong physical theorem with explicit inputs

Let \((\mathcal A,\alpha_t)\) be a C*-dynamical system with independently fixed strongly continuous evolution and generator δ. Cyclic perturbations are bounded self-adjoint time-dependent controls that vanish before and after a finite interval, with the differentiability/domain assumptions of the theorem. The equivalent unitary test uses the identity-connected unitaries in \(\mathrm{Dom}\,\delta\):

\[
W_{\rm on}(U)=-i\,\omega(U^*\delta(U))\ge0.
\tag{C.3}
\]

For \(\delta(A)=i[H,A]\), this is
\(\operatorname{Tr}\rho(U^*HU-H)\ge0\).
A passive state cannot supply positive extracted work through the specified cycles. Complete passivity requires the same condition for **every finite tensor power**, with product reference states and the summed physical dynamics. The primary [Pusz–Woronowicz, Definitions 1.1/1.3 and Theorems 1.2/1.4](https://www.researchgate.net/publication/225232187_Passive_states_and_KMS_states_for_general_quantum_systems) characterize the completely passive states as nonnegative-temperature KMS states or ground states. The manuscript is author-uploaded; exact inspection depth is in the ledger. **L**

The theorem does not assume a spatial manifold, so it is available for an abstract relational dynamical algebra. It does assume a time-evolution group, an energy/work convention, copies and the full stated cyclic-operation class. It does not derive these structures. If one permits only unitaries commuting with H, work is identically zero for every state and the resulting restricted passivity condition has no selection power. If controls consume an external resource, its work cost must be included. Replacing tensor copies by a different constrained composition requires a new theorem.

In a nontrivial finite full matrix algebra, faithful completely passive states are Gibbs states \(Z^{-1}e^{-\beta H}\), β≥0. Complete passivity does not determine β; an infinite system can also have multiple KMS phases for the same β and dynamics. Chemical potentials concern independently defined charges and the appropriate work/charge combination; one cannot silently exchange passivity for H with passivity for \(H-\sum\mu_aQ_a\).

**Zero-H and degeneracy control.** If H=0, every state and every tensor power has zero extracted work. Every state is a ground state in the dynamical sense, while finite-β KMS for the trivial dynamics requires a trace. Thus the ground-state alternative matters: complete passivity does not select the maximally mixed state or force entropy stationarity. Degenerate ground spaces similarly allow ground-state distributions. These facts do not contradict Pusz–Woronowicz.

**Passivity is weaker than complete passivity.** For energies (0,1,2), \(p=(0.5,0.4,0.1)\) is diagonal with populations decreasing with energy, hence passive for one copy. In three copies, the ordered configuration (0,0,2) has energy 2 and probability 0.025, while (1,1,1) has energy 3 and probability 0.064. Swapping them extracts

\[
(0.064-0.025)(3-2)=0.039.
\tag{C.4}
\]

This is an explicit allowed three-copy cycle, not an asymptotic assertion. The code verifies the calculation and a Gibbs three-copy control. A finite list of unactivated copy numbers would not certify complete passivity. **P/N**

Passivity therefore supplies a non-tautological equilibrium requirement when dynamics and operations are independent. It can act on a joint Hilbert space containing physical relational geometry and matter, without a prior spatial Hamiltonian density. Whether that joint system reconstructs spectral geometry and has local generalized-entropy equilibrium is an additional question. WP15D/F investigate that stronger transfer; C does not equate it with (C.3).

### C3. What comparison is required when algebras vary

A family \((\mathcal A_R(q),\omega_R(q))\) is not automatically a family of density matrices on one physical sample space. Several valid comparison choices exist, with different meanings.

| Comparison | Independent data needed | Meaning and limitation |
|---|---|---|
| Fixed parent algebra | Actual regional embeddings and global states | Restrictions are physical; different regional algebras still need a comparison channel or transported observable frame for cross-q relative entropy |
| Fixed finite standard bimodule | Labelled left/right actions and faithful states | Gives actual relative modular operators; an abstract equal dimension does not select a physical map |
| Unitary transported subalgebras | Specified U(q) and which states/operations are transported | Changes only access if the global state is held fixed; simultaneous whole-diagram conjugation is relabelling |
| Direct-sum sectors | Physical sector labels, trace weights, probabilities and multiplicities | Can include quantum geometric labels and centers; hidden block probabilities affect entropy |
| Physical channel to a comparison algebra | Independently justified CPTP map and reference treatment | Relative entropy can decrease; equality requires a sufficiency condition, not mere overlap consistency |
| Relative modular cocycle | Two faithful states/weights on the same algebra | Transports modular flows there; does not manufacture an identification between unrelated regional algebras |

For finite dimensions, let a physical comparison channel \(\Phi_q\) send a regional density into a fixed parent/comparison matrix algebra, and put \(r=\Phi_q(\rho)\). For a specified faithful reference s(q), the derivative is

\[
dD(r\Vert s)=\operatorname{Tr}[dr(\log r-\log s)]
-\operatorname{Tr}[r\,D\log_s(ds)],
\quad dr=\Phi_q(d\rho)+(d\Phi_q)(\rho).
\tag{C.5}
\]

The channel/embedding term cannot be dropped. The formula follows by differentiating the trace logarithm and using normalization; it assumes r remains faithful on the declared fixed support. If the dimension/support changes, a direct-sum or other actual comparison must first be constructed.

Changing a comparison convention can change the functional. If both compared states and every relevant observable are conjugated by the same unitary, relative entropy, regional entropy and all physical expectation comparisons are unchanged. If only the accessible algebra moves relative to a fixed parent state, its marginal can change; this is an actual accessibility change **if** the operational controls specify it. In the saved two-qubit example, \(\rho_A=\mathrm{diag}(0.8,0.2)\), \(\rho_B=\mathrm{diag}(0.3,0.7)\), and a partial-swap rotation of the embedding changes regional entropy. Conjugating the whole state and embedding together recovers the original marginal to roundoff. Neither an arbitrary coordinate change nor an unconstrained choice of embeddings is gravitational backreaction. **P/N**

Petz sufficiency identifies when a specified coarse-graining preserves the relative distinguishability of an actual state family. For a normal-state pair with the required finiteness/faithfulness conditions, [Petz, Theorem 4](https://math.bme.hu/~petz/pdf/29suff.pdf) relates equality of restricted relative entropy to inclusion of the relative cocycle and equivalent sufficient-map conditions. This does not say that an arbitrary regional restriction preserves relative entropy, or that recovery implies entropy stationarity. A proper state-preserving conditional expectation in a common cyclic representation remains subject to WP6's obstruction; calling it a recovery map does not remove the hypotheses. **L**

### C4. A moving-reference null-direction theorem

**Theorem C.1 — self-reference cannot select a geometry along its own diagonal.** Let σ(q)>0 be any C2 family of normalized densities after an independently specified comparison. If the admissible domain contains the graph \(\rho=\sigma(q)\), then

\[
\mathcal F(q,\rho)=D(\rho\Vert\sigma(q))
\]

has a zero minimum at **every** point of that graph. For \(\rho(s)=\sigma_0+sX+O(s^2)\) and \(\sigma(q(s))=\sigma_0+sY+O(s^2)\),

\[
D(\rho(s)\Vert\sigma(q(s)))
=\frac{s^2}{2}g_{\sigma_0}(X-Y,X-Y)+O(s^3).
\tag{C.6}
\]

In particular geometry directions with \(X=Y\) have zero Hessian, even when their state entropies, accessible observables or reconstructed geometry change.

**Proof.** Relative entropy is nonnegative and vanishes for equal arguments, proving the entire diagonal valley. At a faithful common point the first derivatives in both normalized arguments vanish. The second derivative in the first argument is g. Differentiating the cross term \(-\operatorname{Tr}\rho\log\sigma\) gives \(-g(X,Y)\); symmetry of the logarithm differential makes the two mixed derivatives equal. Differentiating the identity \(D(\sigma(s)\Vert\sigma(s))=0\) fixes the second-argument Hessian to g. The quadratic form is therefore \(g(X,X)-2g(X,Y)+g(Y,Y)\). Terms involving path accelerations vanish because the first differential is zero. ∎ **P**

The finite example uses \(\sigma(q)\propto\exp[-(0.7+q)Z-0.2qX]\); its entropy changes while diagonal relative entropy is identically zero. A transverse noncommuting variation verifies (C.6) by symmetric finite differences. This is not an obstruction to a domain independently restricting q, or to a prior/reference specified by additional physics. It proves that the self-referenced relative-entropy functional itself supplies no force along that freely admissible graph. Adding a q-dependent term may remove the valley, but that term needs an independent physical origin.

### C5. Information projection and its geometric envelope

Jaynes' [1957 paper](https://journals.aps.org/pr/abstract/10.1103/PhysRev.106.620) formulates maximum entropy as inference from specified partial information. His [1968 paper, §§I–III](https://knuthlab.org/courses/2020/BayesianDataAnalysis/resources/papers/jaynes-1968.pdf), explicitly distinguishes constraint information from the extra invariant-measure issue on continuous parameter spaces. In WP15 the physical enumeration and measure must therefore be supplied or derived from additional physical structure; C.3 below proves a precise limitation of normalized conditional data. Quantum relative-entropy projection uses a faithful prior τ. The relation to quantum exponential families and sufficiency is developed by [Jenčová–Petz, §5](https://arxiv.org/pdf/math-ph/0412093). **L/P**

**Theorem C.2 — conditional information projection.** On a fixed finite matrix algebra let τ>0 be normalized, let Q_a be independently supplied self-adjoint constraints, and suppose real multipliers λ_a produce

\[
\sigma=\frac{\exp(\log\tau-\sum_a\lambda_aQ_a)}{Z},
\qquad\operatorname{Tr}\sigma Q_a=c_a.
\tag{C.7}
\]

For every normalized ρ with these same constraint expectations,

\[
D(\rho\Vert\tau)=D(\rho\Vert\sigma)+D(\sigma\Vert\tau).
\tag{C.8}
\]

Thus σ is the unique minimizing information projection. Noncommuting Q_a are allowed. Existence of an interior solution and feasibility of c are separate hypotheses; a boundary minimizer requires support analysis.

**Proof.** Subtract the first two relative entropies. Their difference is \(\operatorname{Tr}\rho(\log\sigma-\log\tau)=-\sum\lambda_ac_a-\log Z\), equal to the same expression with σ. Positivity gives the minimum and uniqueness. ∎ **P, standard identity**

Now let τ(q), Q_a(q) vary smoothly through a physically specified comparison, keep c_a fixed, and suppose the faithful minimizer and multipliers are differentiable. The optimized value \(F(q)=D(\sigma(q)\Vert\tau(q))\) satisfies

\[
\boxed{dF=-\operatorname{Tr}\sigma\,d\log\tau
+\sum_a\lambda_a\operatorname{Tr}\sigma\,dQ_a.}
\tag{C.9}
\]

**Proof.** From (C.8), \(F=-\sum\lambda_ac_a-\log Z\). Differentiating the trace exponential by the Duhamel formula and cyclicity gives
\(d\log Z=\operatorname{Tr}\sigma(d\log\tau-\sum\lambda_a dQ_a-\sum Q_a d\lambda_a)\).
The dλ terms cancel the derivative of the first term. ∎ **P**

Equation (C.9) is a genuine joint-variable envelope theorem. It makes no claim that q is dynamical merely because it is a parameter: q must represent independently identified physical relational degrees of freedom or collective coordinates with a statistical measure, as in D. Minimizing only over ρ at each q leaves the q-force unextremized. An extremum of F over physically admissible q is a further selection rule with the prior and constraint force shown explicitly, not an automatic consequence of the quantum first law.

For a positive **unnormalized** counting operator \(\Theta(q)=e^{L(q)}\), consider instead
\(\Psi(q,\rho)=\operatorname{Tr}\rho(\log\rho-L(q))\).
Its constrained minimizer is \(\sigma\propto e^{L-\sum\lambda Q}\), and its optimized derivative is

\[
d\Psi_*=-\operatorname{Tr}\sigma dL
+\sum_a\lambda_a\operatorname{Tr}\sigma dQ_a.
\tag{C.10}
\]

Writing \(\tau=\Theta/\operatorname{Tr}\Theta\) gives the **same conditional minimizer**, but

\[
F(q)=\Psi_*(q)+\log\operatorname{Tr}\Theta(q).
\tag{C.11}
\]

The additional scalar changes the geometric force. Information projection relative to a normalized prior and statistical extremization with an unnormalized counting measure are therefore different joint-q principles, even when they select identical conditional matter states.

The noncommuting test uses \(L(q)=qZ+0.4X\), \(Q=Z\), c=0.2 and q=0.3. The exact Pythagorean residual is approximately \(-2.1\times10^{-17}\). The optimized normalized-prior force is 0.0772703, the counting-measure force is −0.2, and the missing normalization force is 0.2772703. No area term is involved. This finite example tests the force distinction, not another conventional fixed-geometry Gibbs maximum. **N**

### C6. Scalar normalization invisible to conditional modular information

**Theorem C.3 — normalization ambiguity of a conditional-state reconstruction.** Let \(\Theta(q)>0\) be a smoothly varying finite counting/statistical operator and let φ(q) be real. Define

\[
\widetilde\Theta(q)=e^{\phi(q)}\Theta(q).
\tag{C.12}
\]

Then the normalized conditional density \(\Theta/\operatorname{Tr}\Theta\), all its state–algebra modular data in the same representation, and all conditional-state relative entropies remain unchanged. The same holds for normalized constrained states generated from \(\log\Theta-\sum\lambda_aQ_a\). However,

\[
\log\widetilde Z(q)=\log Z(q)+\phi(q),\quad
d\log\widetilde Z=d\log Z+d\phi.
\tag{C.13}
\]

Thus normalized conditional state/modular information alone cannot determine the geometric force of that unnormalized statistical measure.

**Proof.** The scalar factor cancels in every normalized density. In the constrained exponential it is a scalar identity contribution commuting with all operators and cancels identically on normalization. Modular operators and relative entropies of identical normalized pairs coincide. Taking the logarithm of the unnormalized trace gives (C.13). ∎ **P**

This is a statement of **missing physical data**, not a claim that two different measures are the same physical theory. If q is a dynamical degree of freedom, multiplying its statistical weight by \(e^{\phi(q)}\) changes its distribution, effective force and generally the joint theory. A measured joint state including q probabilities can detect the change. The theorem concerns reconstruction from conditional matter states and their modular data, which do not contain those weights. Actual integer multiplicities, microscopic energies, a trace convention, boundary contributions or a q-measure can remove the ambiguity when independently known. It does not license arbitrary geometry-dependent rescaling after the measure is specified.

The effect is also distinct from a q-independent global normalization, which changes no force. It is related to, but stronger than, the familiar fact that adding a scalar to a fixed modular Hamiltonian changes no automorphism: here the scalar depends on a physically varied coordinate and can change an equilibrium condition. E retains the additional requirement that action and replica entropy use the same fully specified measure. D's independently counted sector multiplicities are possible physical data of precisely the kind absent from conditional modular reconstruction.

### C7. What a viable relational equilibrium principle must supply

The preceding results support a hierarchy of valid, distinct principles:

| Principle | What it proves with its own inputs | What it does not select by itself |
|---|---|---|
| Relative-entropy minimum | Distinguishability minimum relative to a specified state | Reference state, geometry or counting force |
| KMS for physical dynamics | Analytic thermal equilibrium for that evolution and β | Evolution, β, phase or a unique vacuum |
| Complete passivity | Ground/KMS structure under all stated copy cycles | Geometry measure, local entropy stationarity or gravitational coupling |
| Conditional information projection | Unique constrained minimum and exact Pythagorean identity | Physical prior, accessible algebra or q-equilibrium |
| Joint counting ensemble | Genuine statistical force when q and multiplicities are physical | Spectral-area identification or regional transfer without further hypotheses |
| Joint action principle | Stationarity of an independently defined effective action | Replica derivative stationarity without E's mixed-derivative condition |
| Minimal gravitational equilibrium postulate | The conditional spectral–modular Einstein implication in G | Its deeper microscopic origin |

These can be formulated on relational algebras without a prior spatial metric. The necessary physical content lies in the allowed transformations, work accounting, actual q degrees of freedom, charges, comparison maps and measure. Supplying those inputs is not a defect; claiming that the information identities derive them would be.

A defensible candidate for a stronger QRT principle is therefore a **physically specified joint statistical system** with independently counted geometric sectors or dynamical collective variables, a common measure and charges, and a sufficient local-transfer theorem. Its conditional states may then be characterized by C.7 or by passivity, while D/F/E test the genuinely additional geometric and regional equations. It becomes a gravitational derivation only after independent spectral area/curvature, modular matter energy, nontrivial coupled variations and universal normalization have been identified. In their absence Jacobson equilibrium remains the minimal theory's explicit physical postulate, not an inferred consequence of self-KMS or D≥0.

None of the WP13/WP14 fixed-geometry failures refutes such a coupled physical construction. Conversely, a frozen reference, exact whole-diagram relabelling, or a prior chosen to force a target entropy balance does not count as that construction. The whole-region/global Gibbs obstruction is addressed by F's actual extension/conditional-entropy terms; Markov saturation controls a particular entropy combination rather than automatically extremizing every region.

### C8. Reproduction and contribution

~~~powershell
python -X utf8 WP15_quantum_relational_theory_foundations_and_variational_principles/code/universal_modular_equilibrium.py
~~~

The script passes 15 small analytic-control checks across B/C and writes `data/modular_universal_controls.json` and `data/equilibrium_information_controls.json`. It uses NumPy/SciPy and no inherited implementation imports. The finite values check exact counterexamples and differential formulas; they do not establish universal physical equilibrium by simulation.

The strongest general contributions here are the explicit separation of conditional information projection from the joint measure force, the scalar-normalization reconstruction obstruction, and the moving-reference Hessian null directions. Their role is constructive: they identify precisely what additional physical information a successful relational variational theory must contain. They do not assume that this additional information is unavailable in every quantum-relational substrate.

---

## 4. Statistical mechanics of dynamical quantum shapes

28 November 2026. **A finite system with physical quantum shapes, vacancy motion and matter exchange admits independently counted joint statistical equilibrium and nonzero, compensating geometric and matter entropy responses. The cancellation is proved on its complete physical tangent space. It is a statistical shape result: neither a spectral-area law nor Jacobson equilibrium is derived.**

Status: **[P]** proved here; **[N]** reproducible computation; **[A]** supplied physical model or statistical premise; **[L]** established literature; **[O]** unresolved physical implication. These are not historical novelty labels. Source and reading scope are in [statistical_sources.md](ledgers/statistical_sources.md) and [statistical_baseline.md](ledgers/statistical_baseline.md).

### D1. A quantum geometry variable is an observable, not an external parameter

The microscopic model is fixed before its entropies are calculated. A geometry cell has physical Hilbert space

\[
\mathcal H_c=\mathbb C|\emptyset\rangle\oplus
\operatorname{Inv}_{SU(2)}[(\mathbb C^2)^{\otimes4}],
\qquad \dim\mathcal H_c=3.
\tag{D1}
\]

The empty state and two occupied singlets are distinct physical configurations. Four labeled ports support four such cells, and \(m\) matter qubits support ordinary excitations:

\[
\mathcal H_G=\mathcal H_c^{\otimes4},\qquad
\mathcal H_M=(\mathbb C^2)^{\otimes m}.
\]

The labels and permitted exchanges are supplied physical architecture; permutations are not declared gauge. Declaring them gauge would require changing the physical Hilbert space and its count. SU(2) is an internal frame redundancy imposed on each occupied cell. It does not supply spatial diffeomorphism or Hamiltonian constraints. **[A]**

In the singlet basis inherited from WP12,

\[
|0\rangle=|s_{12}s_{34}\rangle,\quad
|1\rangle=(|t_+t_-\rangle-|t_0t_0\rangle+|t_-t_+\rangle)/\sqrt3,
\]

\[
Q_{12}=\begin{pmatrix}-3/4&0\\0&1/4\end{pmatrix},
\quad Q_{13}=\begin{pmatrix}0&-\sqrt3/4\\-\sqrt3/4&-1/2\end{pmatrix},
\quad T=\frac{[Q_{12},Q_{13}]}i=\frac{\sqrt3}{4}\sigma_y .
\tag{D2}
\]

We set \(\hbar=\kappa=1\) for numerics. \(Q_{ij}\) are rotationally invariant area-normal correlators, so they are physical shape observables. They do not all commute. The occupation \(o_c\) projects onto the occupied cell and the shape excitation \(n_c=|1\rangle\langle1|\) obeys

\[
Q_{12,c}=n_c-\tfrac34o_c,\qquad
\widehat V_c=\sqrt{\tfrac29|T_c|}=v_0o_c,\quad
v_0=\sqrt{\sqrt3/18}=0.3102016197007.
\tag{D3}
\]

The \(2/9\) normalization comes from the classical tetrahedral identity \(V^2=2|\mathbf E_1\cdot(\mathbf E_2\times\mathbf E_3)|/9\), followed by the explicit positive spectral quantization. It is not an assertion about every LQG volume prescription. On an occupied spin-\(1/2\) cell positive volume is scalar, whereas the oriented triple and shape are not. **[P]**

The full four-cell volume is nonconstant. Its eigenvalues \(nv_0\), \(n=0,\ldots,4\), have multiplicities

| Occupied cells \(n\) | 0 | 1 | 2 | 3 | 4 |
|---:|---:|---:|---:|---:|---:|
| Multiplicity \(\binom4n2^n\) | 1 | 8 | 24 | 32 | 16 |

We select the independently measurable, nonextremal sector \(V=3v_0\). There is one vacancy at four possible ports, explaining the factor \(v=4\) below. Shape and vacancy position remain quantum degrees of freedom. A hard spectral-sector constraint has a smooth state domain on its support; one should not use the differential rank of \(V\), which is zero after compression, as though this were a regular level surface of the entire ambient density space.

This supplies quantum intrinsic shape data, not a sharply reconstructed classical tetrahedron at this smallest spin. WP12's larger-spin intertwiners establish a separate semiclassical route; they do not make this example semiclassical by assertion. No connected Regge complex, compatible Strassen metric, continuum ball or spectral area is constructed here. In particular, a changing \(Q_{12}\) is a genuine quantum shape response but is not already a measured variation of a continuum metric. **[O]**

### D2. Independent charges, dynamics and measure

Define

\[
Q=N_G+N_M,\qquad
N_G=\sum_{c=1}^4n_c,\qquad N_M=\sum_{a=1}^m n_a.
\]

The geometric excitation can be read by an invariant \(Q_{12}\) measurement. The matter excitation is read in its specified energy basis. We select \(Q=1\), jointly with \(V=3v_0\). These commuting observables have an exact joint eigenspace \(\mathcal S\). **[A]**

For concreteness take \(\omega=1,J=0.37,t=0.23\) and

\[
H=\omega Q+
J\sum_{c,a}(b_c^\dagger s_a^-+b_c s_a^+)
+t\sum_{\langle c,d\rangle,s=0,1}
\bigl(|\emptyset,s\rangle\langle s,\emptyset|_{cd}
+\mathrm{h.c.}\bigr),
\tag{D4}
\]

where \(b_c^\dagger=|1\rangle\langle0|_c\) vanishes on the vacancy, and the four geometry ports form a ring for the last term. The shape–matter exchange is a conditional complete bipartite coupling. Each term is an allowed operator on the physical singlet spaces. \(H\) preserves \(V,Q\), but not \(N_G\), individual shapes or vacancy position. The basis, couplings, clock and volume prescription are physical inputs, selected without consulting an entropy or area formula. **[A/P]**

Within \(\mathcal S\), every vacancy position has three geometry-excitation states and \(m\) matter-excitation states:

\[
\dim\mathcal S=D=4(3+m),\qquad
\sigma=P_{\mathcal S}/D.
\tag{D5}
\]

The measure is the ordinary physical Hilbert trace. Equivalently \(\sigma\) is the Haar average of pure states in this supplied subspace. Neither that identity nor maximum entropy proves that this specific small closed Hamiltonian thermalizes. Equal statistical weighting of the physical shell is the statistical premise, independent of any geometric entropy target. This is the distinction already emphasized in [Jaynes's maximum-entropy construction](https://journals.aps.org/pr/abstract/10.1103/PhysRev.106.620); typicality gives a further kinematic justification only with appropriate environment and dimension hypotheses. [Popescu–Short–Winter, §§II–III](https://arxiv.org/pdf/quant-ph/0511225).

Here \(V,Q\) are **sharp**, but energy is fixed **in expectation**:

\[
\operatorname{Tr}\sigma H=\omega,\qquad
\operatorname{Var}_\sigma H=0.5165\quad(m=3).
\]

Thus this is an exact charge/volume shell and the \(\beta=0\) member of a charge-resolved energy ensemble; it is not a sharp-energy microcanonical ensemble. Since \([H,P_{\mathcal S}]=0\), the reference is dynamically stationary. Neighboring variational states need not commute with \(H\). They are physical preparations preserving the declared budgets, not additional equilibrium states.

For any state supported in \(\mathcal S\),

\[
\log D-S(\rho)=D(\rho\Vert\sigma)\ge0.
\tag{D6}
\]

Consequently the reference is the unique joint entropy maximum even after imposing the independent mean-energy budget. Its Hessian on normalized affine tangents is

\[
d^2S_\sigma[X,X]=-D\,\operatorname{Tr}X^2.
\]

The algebraic theorem is standard. Its new physical use here is that the optimization includes actual shape and occupancy observables and a matter-coupled physical Hamiltonian, rather than a family \(\rho(q)\) with an external c-number geometry. On the \(m=3\) shell the real tangent dimension at fixed normalization and mean \(H\) is \(24^2-2=574\); it contains a positive two-sided neighborhood and is not a frozen vacuum.

### D3. Exact count-derived compensation on the complete tangent space

The useful theorem is more general than the example. Suppose the physical charge-one shell is

\[
\mathcal S=(\mathcal G_1\otimes\mathcal M_0)
\oplus(\mathcal G_0\otimes\mathcal M_1),
\]

with

\[
\dim\mathcal G_0=v,\quad\dim\mathcal G_1=vg,\quad
\dim\mathcal M_0=1,\quad\dim\mathcal M_1=m.
\]

These are physical dimensions, not area-dependent weights. Let \(D=v(g+m)\) and \(\sigma=P_{\mathcal S}/D\). Its marginal eigenvalues are

\[
\sigma_G|_{\mathcal G_1}=I/D,\quad
\sigma_G|_{\mathcal G_0}=mI/D,\quad
\sigma_M|_{\mathcal M_0}=g/(g+m),\quad
\sigma_M|_{\mathcal M_1}=I/(g+m).
\]

For reference marginal modular Hamiltonians \(K_G=-\log\sigma_G\), \(K_M=-\log\sigma_M\), direct multiplication gives

\[
P_{\mathcal S}(K_G\otimes I+I\otimes K_M)P_{\mathcal S}
=a_G P_G+a_M P_M,
\]

\[
a_G=\log\frac{v(g+m)^2}{g},\qquad
a_M=\log\frac{v(g+m)^2}{m},\qquad
a_G-a_M=\log(m/g).
\tag{D7}
\]

**Theorem D.1.** The joint uniform-shell equilibrium is stationary for \(S(\rho_G)+S(\rho_M)\) on **every** traceless Hermitian supported tangent if and only if \(g=m\). If equal counts hold, adding independent constraints such as fixed mean \(H\) preserves this conclusion. If \(g\ne m\) and the branch-transfer tangent preserves the physical budgets, it disproves that stationarity. **[P]**

*Proof.* The first law gives the derivative as the trace of the tangent against (D7). All traceless supported tangents are annihilated exactly when that operator is scalar. Equation (D7) is scalar precisely for \(g=m\). This is a consequence of independently counted spaces and their embedding. We have not defined the physical domain as the kernel of an entropy derivative.

An explicit integrable family is

\[
\rho(p)=\frac p{vg}P_G+\frac{1-p}{vm}P_M,\qquad 0<p<1.
\tag{D8}
\]

Because the off-diagonal exchange/transport terms have zero expectation in these diagonal states, \(\operatorname{Tr}\rho(p)H=\omega\) exactly. \(V,Q\) are fixed sharply. The equilibrium value is \(p_*=g/(g+m)\). Its entropies, with \(h(p)=-p\log p-(1-p)\log(1-p)\), are

\[
\begin{aligned}
S_{GM}(p)&=h(p)+\log v+p\log g+(1-p)\log m,\\
S_G(p)&=h(p)+\log v+p\log g,\\
S_M(p)&=h(p)+(1-p)\log m,\\
I(G:M)&=h(p).
\end{aligned}
\tag{D9}
\]

For \(g=m=3,v=4\), at \(p_*=1/2\),

\[
\boxed{dS_G=\log3\,dp,\qquad dS_M=-\log3\,dp,\qquad dS_{GM}=dI=0.}
\tag{D10}
\]

The full joint entropy and sum of marginal entropies are different functions. Their first derivatives agree here because the mutual information is itself stationary. In fact the sum has a global maximum at this reference's marginals: pinching into the charge blocks can only increase each entropy, and maximally mixing each block gives the upper bounds in (D9); their sum is maximized at \(p=1/2\) when \(g=m\). This does not make the joint state the unique maximizer of the sum, since distinct correlations can share marginals.

The quantum geometry responds:

\[
\frac{d}{dp}\left\langle\sum_cQ_{12,c}\right\rangle=1,\qquad
\frac{d}{dp}\left\langle\sum_cQ_{13,c}\right\rangle=-\tfrac12,\qquad
\frac{d\langle V\rangle}{dp}=0.
\tag{D11}
\]

The second identity concerns the diagonal preparation family; \(Q_{13}\) retains its noncommuting off-diagonal part in the physical algebra. No classical nonlinear length is inferred by substituting these small-spin means.

This demonstrates the requested nonzero compensation as **geometric-subsystem statistical entropy plus matter entropy**. It does not identify \(S_G\) with a gravitational UV entropy. Both quantities are ordinary von Neumann entropies of explicitly specified physical tensor factors. There is no extra edge factor and no renormalized continuum entropy in this construction.

### D4. The unequal-count control identifies the missing condition

Keep exactly the same geometry and Hamiltonian prescription, but use \(m=2\) or \(m=4\) matter qubits. At the corresponding global maximum \(p_*=3/(3+m)\),

\[
\left.\frac{dS_G}{dp}\right|_*=\log m,\quad
\left.\frac{dS_M}{dp}\right|_*=-\log3,\quad
\left.\frac{d(S_G+S_M)}{dp}\right|_*=\log(m/3).
\tag{D12}
\]

| Matter modes \(m\) | Shell dimension | \(dS_G/dp\) | \(dS_M/dp\) | Sum |
|---:|---:|---:|---:|---:|
| 2 | 20 | 0.69314718 | −1.09861229 | −0.40546511 |
| 3 | 24 | 1.09861229 | −1.09861229 | 0 |
| 4 | 28 | 1.38629436 | −1.09861229 | 0.28768207 |

The nonzero sum equals \(dI/dp\), while \(dS_{GM}=0\) in every row. Unlike a fixed-geometry counterexample, these controls retain genuine geometry response and coupling. They show exactly why arbitrary joint statistical equilibrium is insufficient for the desired additive decomposition. Equal accessible mode counts are a meaningful finite model condition, not a universal quantum-gravity law. No symmetry of the full unequal-dimensional geometry/matter Hilbert spaces is asserted.

The Shannon term \(h(p)\) is the uncertainty in which subsystem carries the charge. The terms \(p\log g,(1-p)\log m\) count ordinary excitation locations; \(\log v\) counts the vacancy position. The branch projectors are **not** central in the full physical shell algebra: the exchange Hamiltonian mixes them. Regional charge-neutral algebras may have a center; that does not turn all these conditional multiplicities into boundary edge modes. In particular, neither \(\log3\) nor \(\log4\) has been assigned an area.

An actual finite count is available without interpreting a continuous probability as a number of states. For \(L\) independent copies with exactly \(k\) geometry-excitation branches,

\[
\Omega_L(k)=\binom Lk(vg)^k(vm)^{L-k}.
\tag{D13}
\]

The uniform trace gives a binomial branch distribution, with mean \(k/L=g/(g+m)\) and variance \(gm/[(g+m)^2L]\). Stirling's formula yields (D9)'s joint entropy density, up to \(O(\log L/L)\), and its count maximum selects the same population. The code checks \(L=20,100,500\). This is a finite charge-counting derivation and a controlled many-copy statistical limit; it is not a continuum spatial or gravitational limit.

### D5. General ensembles and the genuine force question

On a fixed full physical Hilbert space containing geometry, independently specified operators \(H,V,Q_a\) give the joint maximum-entropy state

\[
\sigma=Z^{-1}\exp[-\beta H-\nu V-\sum_a\lambda_aQ_a],
\tag{D14}
\]

or the corresponding expression compressed to hard sectors. Noncommuting charges are allowed as expectation constraints. Their simultaneous sharp eigenspaces may not exist; they must not be multiplied as commuting projectors without proof. For example, \(\sigma_x,\sigma_z\) have no common eigenstate, and \(\mathrm{Var}(\sigma_x)+\mathrm{Var}(\sigma_z)\ge1\). Approximate microcanonical constructions for averaged noncommuting charges require additional many-copy hypotheses. [Yunger Halpern–Faist–Oppenheim–Winter, Definition 2 and Theorem 5](https://arxiv.org/pdf/1512.01189).

If an independently justified coarse description separates geometric configurations \(q\) into physical blocks, the multiplicities and conditional matter trace can generate an effective \(q\)-weight. A saddle of that weight can then give a statistical force equation. If instead \(q\) merely labels externally supplied Hamiltonians, the old missing condition remains

\[
\operatorname{Tr}\sigma(q)
\left(dL(q)-\sum_a\lambda_a\,dQ_a(q)\right)
=d_q\log Z(q)=0
\]

at fixed multipliers. Nothing in relative-entropy positivity across each separate fiber makes this derivative vanish. Quantizing geometry supplies an enlarged physical domain and a trace to optimize; it does not universally select a smooth saddle, local effective action or spectral-area law. Here (D13) supplies a real population saddle, and (D7) separately decides whether its marginal entropies balance. The two steps are logically distinct.

The selected \(\beta=0\) state is not a vacuum. One may purify it in an ancilla to represent marginal entropies as entanglement, but that changes neither the statistical premise nor the missing vacuum and locality inputs. An isolated unitary orbit preserves full entropy and cannot carry \(\sigma\) into the preparations (D8), because \(\sigma\) is invariant under all shell unitaries. The variations are changes of ensemble preparation. This is exactly the appropriate distinction between a variational domain and a single equilibrium trajectory.

### D6. Dynamics, locality and evidence

For the actual Hamiltonian (D4), \([H,N_G]\ne0\) and the commutator with a vacancy-position projector is also nonzero. Starting from \(\rho(0.72)\), numerical unitary evolution changes geometric excitation and \(\sum Q_{12}\), while preserving total mean energy and joint entropy to numerical precision. The evolution develops correlations; compensation at the equilibrium reference does not claim entropy conservation separately or constant marginal-sum entropy along every remote trajectory. No ergodicity or approach to equilibrium is inferred from this short finite evolution.

The script independently checks the exact shape commutator, volume spectrum, physical shell, marginal density matrices, full projected modular-gradient certificate, randomly sampled coherent admissible tangents, positivity intervals, finite differences, negative BKM Hessian, shape responses, unequal-count controls and actual exchange dynamics. The full balanced gradient residual after removing normalization and physical \(H\) is \(5.55\times10^{-15}\). The \(p\)-path exists on \(-1/2<t<1/2\), and the first-law slopes agree with finite differences to below \(10^{-9}\).

A fixed-occupancy six-site ring with geometry at sites \(0,2,4\) and matter at \(1,3,5\) is a simpler submodel, using \(H=I+0.37A_{C_6}\), where \(A_{C_6}\) is the ring adjacency matrix in the charge-one basis. WP15E evaluates replicas of this same trace. WP15F uses it to construct explicit charge-preserving local extensions for bounded regions containing one, two or three geometry/matter pairs. The local compensation follows from its count-derived modular coefficients and an independently fixed local charge budget, not from overlapping marginals alone. The full vacancy model and the fixed-occupancy ring have different Hamiltonians; their identities are not combined as though they were one matrix.

Run:

~~~text
python -X utf8 WP15_quantum_relational_theory_foundations_and_variational_principles/code/dynamical_relational_equilibrium.py
~~~

Outputs are [relational_joint_equilibrium.json](data/relational_joint_equilibrium.json), [relational_exchange_trajectories.json](data/relational_exchange_trajectories.json) and [relational_local_transfer.json](data/relational_local_transfer.json).

**Assessment.** Gates 4 and 8 have an explicit finite quantum-shape realization with actual nontrivial allowed responses. Gate 5 has an independently declared physical Hilbert measure and charge-resolved statistical principle, not a derivation of equilibration from this Hamiltonian. Gate 7 has the exact local sufficient conditions in F and a bounded-region illustration. Gate 6 remains open: fixed face Casimir areas coexist with changing \(S_G\), so this model itself provides no area law. Gates 9–10 do not follow. The model advances the joint statistical question while leaving the gravitational identification separate.

---

## 5. Local transfer, physical constraints and modular charges

28 November 2026. **Local equilibrium transfers from a joint variational principle only when a specified physical extension controls the complement and correlation terms. An exact finite charge-sector extension provides such control and allows nonzero, compensating shape and matter responses. Neither modular kinematics nor global equilibrium alone provides that extension.**

Proofs here are finite-dimensional or ordinary smooth differential statements. Infinite local algebras, moving regions and continuum entropies require additional domain, comparison and renormalization hypotheses. The explicit quantum-shape model and its independent measure are in [WP15D](WP15D_relational_geometry_statistical_mechanics.md); source scope is in [statistical_sources.md](ledgers/statistical_sources.md).

### F1. The annihilator test and its physical meaning

On a regular physical manifold \(\mathcal M\), let \(V,C_a\) be independently defined constraints with constant-rank differential at the reference. If \(\mathcal T=\ker d(V,C_a)\) is the integrable fixed-budget tangent space, then

\[
dS_{\rm gen}|_{\mathcal T}=0
\quad\Longleftrightarrow\quad
dS_{\rm gen}\in\operatorname{span}\{dV,dC_a\}.
\tag{F1}
\]

This follows from the elementary annihilator identity for a finite-rank linear map. It is a criterion, not a constraint-producing principle. Assigning \(C=S_{\rm gen}\), or defining allowed tangents as its kernel, would satisfy (F1) without adding physical information.

For a faithful density on a fixed support \(P\), and affine expectation constraints \(\operatorname{Tr}\rho Q_a=q_a\), (F1) becomes the operator certificate

\[
P(K_\sigma+L)P\in
\operatorname{span}\{P,PQ_aP\},
\qquad K_\sigma=-\log\sigma,
\tag{F2}
\]

for \(S_{\rm gen}=S(\rho)+\operatorname{Tr}\rho L\). Noncommuting \(Q_a\) cause no problem for this expectation-constraint theorem. \(L\) must already have an independent physical interpretation such as an extension's state count. It cannot be inferred from the desired zero residual.

A hard sector is treated by choosing \(P\) first and using the interior state space on \(P\mathcal H\). At a pure state or a boundary expectation such as a unique Hamiltonian ground energy, the tangent cone need not equal the kernel of first derivatives. Formal directions with \(d\langle H\rangle=0\) can fail to integrate to physical states with the same exact energy. This is the WP13 frozen-vacuum qualification.

In D, \(V=3v_0\) and \(Q=1\) are hard constraints from explicit quantum operators. The support has dimension 24 and the uniform reference is faithful there. Fixed mean \(H\) is one further independent affine constraint, yielding 574 real tangent dimensions. Every sufficiently small Hermitian tangent in this space integrates to positive states \(\sigma+tX\). The derived geometry–matter entropy balance therefore holds on a substantial domain; it is not stationary only because all variations were removed.

### F2. An exact local-transfer theorem with its boundary term

Let the physical total system admit a specified finite factorization \(R\bar R\) or a specified algebraic extension with the same entropy identities. Let \(\sigma\) be a global reference. Let \(\mathcal E_R\) be a **fixed, physically defined extension** of a regional preparation family, with

\[
\operatorname{Tr}_{\bar R}\mathcal E_R(\rho_R)=\rho_R,\qquad
\mathcal E_R(\sigma_R)=\sigma.
\]

It is enough to define it on an independently selected physical algebra/domain; it need not extend every state of a larger, inadmissible algebra. Require that its paths preserve the global volume and charges whenever the specified regional budgets are preserved. No comparison map is inferred from a desired entropy result.

For the generalized functionals

\[
F_\Omega(\rho)=S(\rho)+\langle L_\Omega\rangle_\rho,\qquad
F_R(\rho_R)=S(\rho_R)+\langle L_R\rangle_{\rho_R},
\]

the exact chain rule \(S_\Omega=S_R+S_{\bar R}-I(R:\bar R)\) gives, along an admissible extension,

\[
\boxed{dF_R=dF_\Omega-dS_{\bar R}+dI(R:\bar R)
+d\langle L_R\rangle-d\langle L_\Omega\rangle.}
\tag{F3}
\]

**Theorem F.1 (local transfer).** If \(dF_\Omega=0\) on the extended physical paths and the final three terms in (F3) vanish on the regional budget tangent space, then \(dF_R=0\) on that space. The boundary/correlation condition is necessary as well as sufficient for this extension. **[P]**

The equivalent fixed-reference operator condition is

\[
B_R=\mathcal E_R^*(K_\sigma+L_\Omega)-(K_{\sigma_R}+L_R),
\qquad
B_R\in\operatorname{span}\{I,Q_{R,a}\},
\tag{F4}
\]

where the adjoint is taken on the actual regional algebra and \(Q_{R,a}\) are its independent affine budgets. For nonlinear extensions use their derivative and its adjoint at the reference. Formula (F4) is useful as an audit of an independently derived extension. Assuming it without deriving the extension or coefficients is only the balance criterion in a new notation.

Two structural cases explain when this criterion has content.

1. **Fixed product reservoir.** If \(\mathcal E_R(\rho_R)=\rho_R\otimes\tau_{\bar R}\), the complement entropy is constant and the mutual information is identically zero. If the global additive charges restrict to the regional ones and \(L_\Omega=L_R\otimes I+I\otimes L_{\bar R}\), local transfer follows. The product/reservoir structure is strong supplied physics; it is not obtained from overlap consistency.
2. **Charge-sector reservoir.** A complement can depend on a regional charge sector through independently counted states. Then \(B_R\) need not vanish, but it can be a known function of a conserved charge. Fixing that charge controls the term. F3 constructs this mechanism explicitly from the charge-one shell without an entropy-designed constraint.

A weaker conditional-entropy conclusion needs less. At fixed complement state and \(L_\Omega-L_R\) fixed in expectation, global stationarity implies \(dS(R|\bar R)+d\langle L_R\rangle=0\). Ordinary regional entropy differs by \(I(R:\bar R)\); its derivative must still be accounted for. Markov saturation controls a conditional combination, not every individual regional entropy. Exact recovery alone likewise does not fix \(B_R\).

### F3. A physical charge-sector extension and a family of bounded regions

Use the six-site fixed-occupancy model shared with WP15E. Geometry shape qubits occupy sites \(0,2,4\), matter qubits sites \(1,3,5\). Total volume is \(3v_0\), total excitation is \(Q=1\), and the physical Hamiltonian on this shell is the nearest-neighbor ring matrix

\[
h_{ij}=\omega\delta_{ij}+J\,\mathbf1_{\{i,j\}\text{ ring neighbors}},
\quad \omega=1,\quad J=0.37.
\]

The reference is \(\sigma=I_6/6\), defined by the same physical trace as in D. The ring is a fixed-occupancy submodel with a specified different exchange pattern, not an identification of the vacancy Hamiltonian with a ring matrix.

Let \(R\) contain \(r\) sites, with \(c=6-r>0\) exterior sites. The charge-neutral regional algebra on the accessible support is

\[
\mathcal A_R=\mathbb C P_{R,0}\oplus M_r.
\]

A density has vacuum weight \(p_0=1-q_R\) and unnormalized one-excitation block \(\rho_{R,1}\). The actual local operations preserve this charge-block algebra. Choose the complement one-excitation reservoir to be the ordinary uniform trace \(\tau_{\bar R,1}=I_c/c\). Define

\[
\mathcal E_R(\rho_R)=
\rho_{R,1}\otimes|0_{\bar R}\rangle\langle0_{\bar R}|
+p_0|0_R\rangle\langle0_R|\otimes\tau_{\bar R,1}.
\tag{F5}
\]

This is a linear, completely positive, trace-preserving map on the direct-sum physical algebra: it embeds the positive one-excitation block and prepares a fixed complementary state from the scalar block. Tracing out the complement returns \(\rho_R\), and \(\mathcal E_R(\sigma_R)=I_6/6\). The total charge is sharply one for every output. At fixed \(q_R\) its complementary state is fixed, and the same spin/volume sector is preserved.

Listing the eigenvalues of the two orthogonal blocks proves

\[
S(\mathcal E_R(\rho_R))=S(\rho_R)+(1-q_R)\log c.
\tag{F6}
\]

The extension defect is therefore \(B_R=\log c\,P_{R,0}\), a physical count-derived charge function. It is annihilated by the independent budget \(dq_R=0\). This is the concrete mechanism behind (F4), rather than a postulate that the entropies balance. For the full region \(r=6\), the complement is absent and the extension is the identity; the \(p_0\log c\) expression is not used.

Mean energy is also controlled. Every output of (F5) has no coherence between an excitation in \(R\) and one in \(\bar R\), so the hopping boundary terms have zero expectation. The complement hopping expectation is zero in its chosen trace. Thus fixing the regional internal hopping expectation, together with \(q_R\), preserves the full mean-energy budget. All diagonal branch-transfer paths used below already satisfy this condition. This controls an **expectation budget**, not a sharp energy eigenspace.

This extension is physically realizable as a charge-respecting regional preparation plus the specified reservoir. It is not generally a unitary operation on the closed six-site system, and the ring Hamiltonian does not conserve every \(Q_R\): charge can cross its boundary. The local budget is an additional independent preparation/isolation condition. Global charge conservation does not impose it.

Now take \(R\) to contain \(k\) geometry and \(k\) matter sites, \(k=1,2,3\), for example the first \(k\) adjacent geometry/matter pairs. These are actual bounded tensor-factor algebras; no conformal or spacetime modular localization is claimed. At the reference, the geometry subregion has vacuum eigenvalue \(1-k/6\) and \(k\) excitation eigenvalues \(1/6\). The matter subregion has the same eigenvalues. Consequently, on their physical supports,

\[
K_{G_R}=a_kI+\log(6-k)N_{G_R},\qquad
K_{M_R}=a_kI+\log(6-k)N_{M_R},
\quad a_k=-\log(1-k/6).
\tag{F7}
\]

Compressing their sum to the regional charge-zero/one space gives

\[
P_R(K_{G_R}+K_{M_R})P_R
=2a_kP_R+\log(6-k)Q_R.
\tag{F8}
\]

**Corollary F.2.** For every supported regional tangent with fixed \(q_R\), the geometry–matter marginal entropy sum is stationary. This includes nonzero geometry and matter changes and every allowed coherence within the one-excitation block. The physical mean-energy constraint may be imposed in addition. **[P]**

For an explicit two-sided global path, raise each of the \(k\) geometry-site probabilities by \(t/k\) and lower each of the \(k\) matter-site probabilities by \(t/k\); keep exterior probabilities unchanged. Positivity holds for \(|t|<k/6\). Its extension is exactly (F5); global and regional charge and mean energy are fixed, and

\[
dS_{G_R}=\log(6-k)\,dt,\qquad
dS_{M_R}=-\log(6-k)\,dt.
\tag{F9}
\]

| \(k\) | Geometry entropy slope | Matter entropy slope | Joint regional slope | Complement slope |
|---:|---:|---:|---:|---:|
| 1 | 1.60943791 | −1.60943791 | 0 | 0 |
| 2 | 1.38629436 | −1.38629436 | 0 | 0 |
| 3 | 1.09861229 | −1.09861229 | 0 | 0 |

The entropy extension identity is checked below \(10^{-13}\); finite differences agree with (F9) below \(10^{-8}\). The corresponding \(\sum_{c\in G_R}Q_{12,c}\) derivative is one and total volume is fixed. Equal local mode counts lead to equal modular charge coefficients. They are a calculable condition, not a universal area coefficient.

This family is not limited to these three displayed regions: the calculation applies to any subset with equal geometry and matter counts. Each region has its own physically specified preparation budget and extension, all preserving the same reference. It does not prove that arbitrary simultaneous choices of regional perturbations glue into a single global perturbation, nor that a refinement limit produces causal diamonds. Those are further consistency and continuum questions.

There are two distinct entropy splits. Formula (F6) transfers the entropy of the **joint regional algebra** from global equilibrium. Formula (F8) then proves stationarity of the **sum of the geometry and matter marginal entropies**. The second statement additionally controls their mutual-information derivative. Conflating the two steps would repeat the earlier global-to-local error.

### F4. Required local negative controls

**Omit the local budget.** In the same ring, let \(R=\{0,1\}\) and move population \(t\) from exterior matter site 3 to geometry site 0. Global normalization, \(Q=1\), volume and mean \(H\) remain exactly fixed. The regional charge changes, and

\[
\frac{dS_R}{dt}=\log4\ne0.
\tag{F10}
\]

The full uniform reference is still the joint entropy maximum. Its global entropy derivative is zero. Equation (F6)'s exterior count explains precisely how the regional derivative survives. This failure occurs in a quantum-geometry model, not merely on a fixed fermionic background.

**Unequal geometry and matter counts.** D's \(g=3,m=2,4\) models retain volume, gauge invariance, physical exchange and nontrivial geometry responses, but (D7) is not scalar. The explicit conserved-budget path has marginal-sum derivative \(\log(m/3)\). Hence global statistical equilibrium and a physical geometry variable together still need an independently checked local/modular coefficient relation.

**Unrestricted conditional charge weights.** Gauge charge matching can preserve a direct-sum regional embedding while leaving the probabilities of its sectors free. Intrinsic modular automorphisms do not see a central \(-\log p_z\) shift. An independent reservoir, state count or physical charge equation must govern those weights. D's full-shell branches are mixed by physical exchange; their counting was obtained in the actual Hilbert trace, not from a fictitious superselection center.

**Arbitrary multiplicity as area.** Appending a physical \(d_z\)-dimensional boundary factor in state \(I/d_z\) adds \(\sum_zp_z\log d_z\) to an extended entropy. This is true state counting once that extension is specified. It does not make \(\log d_z=\eta A_z\). The face Casimir areas in D remain fixed while \(S_G\) changes. No spectral-area equality is inferred.

**Unitary relabeling.** A common conjugation of state, observables, constraints and embeddings preserves every measured prediction and is a change of presentation. D varies the density with respect to fixed physical \(Q_{12},Q_{13},V,H\). Their expectation changes and \([H,N_G]\ne0\) distinguish this response from a common-unitary relabeling.

**Frozen reference.** D's state is full rank on a 24-dimensional physical shell and its demonstrated paths have open positivity intervals. A unique ground-state energy constraint would instead force a pure state and remove such paths; that is not the tested mechanism.

### F5. Which modular quantities can be physical charges?

The following objects have different definitions and transformation properties.

| Object | Definition | What it supplies |
|---|---|---|
| Regional modular Hamiltonian | \(K_R=-\log\sigma_R\) on the declared support/algebra | The entropy first-law gradient and intrinsic modular automorphisms |
| Central entropy term | A scalar on each regional superselection block, e.g. \(-\log p_z+\log d_z\) | An entropy derivative when sector weights vary; no nontrivial automorphism inside a block |
| Full standard-form modular generator | \(-\log\Delta_R\), represented for a pure bipartition by \(K_R-K_{\bar R}\) | Relative action of algebra and commutant; annihilation of the reference is kinematic |
| Physical conserved charge | A separately specified observable commuting with the dynamics | A measurable conservation law and admissible expectation/spectral constraints |
| Gauge generator | A specified redundancy with physical invariant observables or constrained states | Gauge reduction; internal Gauss closure alone is not spacetime deformation symmetry |
| Effective geometric charge | A derived collective generator with a tested geometric response | Potential link to area/curvature, requiring an independent reconstruction and normalization |

The regional first law uses the fixed reference operator \(K_R\):

\[
dS_R=\operatorname{Tr}(d\rho_R K_R).
\]

If \(K_R(\rho_R)=-\log\rho_R\) is varied simultaneously, the extra expectation of its derivative has to be treated; one must not silently switch between a fixed reference charge and a state-dependent operator family.

In D's balanced full shell, the **compression** of \(K_G+K_M\) is a scalar. In F's balanced local regions it is affine in \(Q_R\). These statements are derived physical-subspace identities and explain the allowed entropy balances. They do not say that the uncompressed modular sum is a gauge constraint, or that a generic modular Hamiltonian commutes with the microscopic Hamiltonian. In fact the local \(Q_R\) need not be conserved by the full ring dynamics across its boundary.

For a pure reference, the standard relation

\[
(K_R-K_{\bar R})|\Omega\rangle=0
\]

follows term by term in a Schmidt basis. It does not identify \(K_{\bar R}\) with minus a geometric modular charge. Along changing Schmidt weights, the two regional entropies can have equal nonzero derivatives. The signs therefore cannot be repurposed to derive geometry-plus-matter balance. D and F obtain their sum identities from independent counts and charges instead.

To reach the gravitational statement one would still need

\[
\operatorname{Tr}(\delta\rho K_{\rm geom})=\eta\,\delta A_{\rm spec}|_V,
\qquad
\operatorname{Tr}\delta\rho(K_{\rm geom}+K_{\rm matter})=0
\]

on a common physically derived comparison domain. The first identification is absent here. If the established spectral convention is used, it reads
\(\eta\delta A|_V=-2\pi\eta\,\delta\mathcal S_{\rm spec}[w]\), with the sign fixed by the area–volume Green identity. Neither \(\log3\) nor the arbitrary exchange coefficient \(J\) is a Newton coupling.

### F6. What the earlier obstructions did and did not rule out

WP11 distinguished noise protection, internal gauge constraints and physical dynamics; it did not derive hypersurface deformation symmetry from a singlet algebra. Its sign and continuum qualifications remain in force. WP12 constructed the same noncommuting tetrahedral shape algebra used here, and showed that generic fixed-volume quenches change regional entropy. That was an absence of automatic equilibrium, not an impossibility of choosing an independent physical ensemble.

WP13 showed that QEC relative-entropy identities, compatible overlapping marginals and global Gibbs equilibrium do not determine the regional stationarity domain. WP14 strengthened the diagnosis using actual modular embedding/translation covariance and center-preserving gluing. Its principal geometry and process budgets were fixed, so it did not test a compensating quantum geometric response. None of these results is a universal no-go for Jacobson's gravitational principle.

WP15's added content is specific: a quantum shape/occupancy sector, an independent shell measure, physical matter exchange, an exact whole-tangent count certificate, and a charge-sector local extension. It makes possible the nonzero responses absent from the old fixed-geometry principal models. Its own unequal-count and omitted-local-charge controls show which extra structure does the work.

A boundary-charge or gravitational gluing law could supply stronger local conditions in another theory, but importing one derived from an existing gravitational action would not derive that theory from bare relational kinematics. The earlier primary audit of [Donnelly–Freidel's boundary phase-space construction](https://arxiv.org/pdf/1601.04744) and [Kabel–Brukner–Wieland's gravitational reference frames](https://arxiv.org/abs/2302.11629) remains conditional on their supplied gauge/gravitational dynamics. The explicit finite mechanism here needs neither an assumed ADM algebra nor an area penalty.

### F7. Result and remaining theorem gate

Theorems F.1 and F.2 give exact local-transfer and local compensation results with a fixed physical extension, explicit charge constraints and nontrivial allowed paths. Their hypotheses are independently checkable, and the finite model calculates rather than assumes the relevant modular coefficients.

The achievement has limited scope. These are finite statistical entropies of quantum shapes and matter in specified algebras. The reference is not a relativistic vacuum, regions are not reconstructed causal diamonds, and \(S_G\) is not a spectral-area entropy. A strong QRT gravitational equilibrium theorem still requires a physical realization of those missing identifications and compatibility across a sufficiently rich continuum family. A rigorous finite statistical mechanism does not close that gap by itself.

---

## 6. Common partition functions and the replica variational bridge

28 November 2026. **Result:** a common quantum measure fixes a compatible action/replica calculation, but action stationarity alone does not imply entropy stationarity. The missing condition is a projected configuration–replica mixed derivative. A family of moving replica saddles generally fails that condition. We prove the criterion, give a stable two-state Hilbert-trace counterexample, and independently evaluate replicas of D/F's dynamical shape–matter charge sector. None of these results assigns an area to a state-counting multiplicity.

Labels: **P** proved under stated assumptions; **N** executable check; **L** primary literature; **A** physical input; **O** unresolved. [Implementation](code/replica_variational_bridge.py), [validation](data/replica_validation.json), [source ledger](ledgers/action_realization_sources.md), [baseline](ledgers/action_realization_baseline.md).

### E1. What is being varied and integrated?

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

### E2. Exact common-measure replicas and their normalization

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

### E3. The projected mixed-derivative theorem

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

#### Replica saddles move

**Corollary E.3.** Suppose q_n∈N is a C¹ family with d_NΓ_R(q_n,n)=0 and q_1=q_*. Let H_N be the Hessian of f_1 at q_* as a map T_qN→T_q*N. Then

\[
H_N\dot q_1+d_N\partial_n\Gamma_R|_1=0,
\qquad
\boxed{d_NS_R=-H_N\dot q_1/\hbar.}
\tag{E.7}
\]

*Proof.* Differentiate the saddle equation in any local chart of the fixed manifold N. At the critical point its Hessian is coordinate independent. Substitute E.5. ∎

If H_N is invertible, entropy stationarity is equivalent to \(\dot q_1=0\). If it is singular, only \(\dot q_1\in\ker H_N\) is required; an implicit-function argument then needs additional hypotheses. The ambient constrained Hessian is the tangent restriction of the Lagrangian Hessian, including constraint curvature, not just the unconstrained matrix Γ_qq. Existence of a smooth saddle family by itself supplies neither condition.

#### Eliminated variables, moving constraints and boundary work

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

### E4. A minimal genuine-trace counterexample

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

### E5. Normalized conditional states do not fix the mechanical force

For any smooth real f(q), replace H(q) by H(q)+f(q)I. The conditional state ρ(q), its intrinsic modular automorphisms and all conditional observables are unchanged. However

\[
\mathcal Z_n\mapsto e^{-n\beta f(q)}\mathcal Z_n,
\quad\Gamma(q,n)\mapsto\Gamma(q,n)+n\hbar\beta f(q),
\quad d\Gamma_1\mapsto d\Gamma_1+\hbar\beta\,df.
\tag{E.14}
\]

The replica combination annihilates this n-linear term, so S is unchanged. This is also a direct check of the subtraction in E.6: both terms change and cancel. A normalized state determines the conditional statistics but loses this scalar action information.

When q is genuinely dynamical, f is a different physical potential: it changes q forces, work and generally the joint equilibrium distribution. It is **not** a gauge equivalence of the complete QRT dynamics. Consequently neither conditional modular information nor conditional resource statistics alone select the geometric force or vacuum-energy response. E.14 locates missing physical information without denying its observability. The code tests f(q)=0.37q and obtains force shift 0.37 with identical conditional states. **P/N**

### E6. Replicas of the actual D/F dynamical shape–matter sector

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

### E7. Common geometric coefficient: what the induced benchmark proves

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

### E8. When can action equilibrium imply local entropy equilibrium?

There are several valid sufficient routes, each with additional physical premises.

1. **Replica robustness on physical local tangents:** a single q_* solves the regional replica action equation to first order in n−1 on independently allowed local variations, with fixed constraints and boundary data. E.5 then implies regional entropy stationarity. This is a testable missing property, not yet a mechanism deriving it.
2. **Independent thermodynamic charge balance:** for an actual canonical system S=β(E−F), at fixed β one has dS=β(dE−dF). Thus action/free-energy stationarity plus independently fixed mean energy gives entropy stationarity on that common tangent domain. To use this regionally requires an actual regional thermal/modular energy and a physical local extension theorem; fixed total energy alone does not fix each regional charge or its mutual-information response.
3. **A derived gravitational variational identity:** once a genuine gravitational action, solution/constraint sector, boundary charges and entropy prescription have been established, its first laws can relate entropy and charge variations. Holding the relevant charges fixed then gives a conditional entropy statement. Importing Einstein dynamics to obtain the identity cannot subsequently be counted as a microscopic derivation of the same dynamics from entropy.

A local action's global Euler–Lagrange equations transfer to compactly supported regional variations when extensions and boundary terms are controlled. That fact concerns dΓ_1. It still does not remove the mixed derivative in E.5. Likewise a Gibbs or microcanonical entropy maximum for the entire relational system need not extremize every regional entropy; D/F formulate the required additional transfer conditions.

**Decision:** a common action/entropy origin and the exact obstruction are established. The D/F model provides genuine dynamical statistical compensation, independently confirmed by replicas. No common higher-dimensional realization yet supplies independently reconstructed spectral area, universal η, physical local constraints and the mixed-derivative condition needed for Jacobson equilibrium. This leaves the minimal QRT postulate meaningful and the stronger variational derivation open.

### E9. Reproduction and numerical scope

```powershell
python WP15_quantum_relational_theory_foundations_and_variational_principles/code/replica_variational_bridge.py
```

The executable writes only `data/replica_*.json` in WP15. It checks 169 identities: independent cyclic contractions, normalized and unnormalized moments, a stable nonstationary-entropy saddle, actual replica saddle roots and their Hessian response, a noncommuting susceptibility, the scalar-potential ambiguity, the eliminated-variable correction, and common D/F charge-sector thermal/regional replicas. A separate small Fock trace control checks the normalization issue discussed in H. Finite differences validate analytic formulas; they are not substituted for their proofs. No previous executable or saved result is overwritten.

---

## 7. Conditional spectral–modular gravitational equilibrium

28 November 2026. This report gives a substrate-independent **conditional** gravitational theorem. It does not derive its entropy-equilibrium premise. Reports D and F obtain a new statistical mechanism for coupled entropy stationarity, but do not identify that mechanism with spectral area or a relativistic vacuum.

### G1. Geometry, before equilibrium

Let \((U,g)\) be a smooth bounded spatial domain of dimension \(n\ge2\), with outward normal \(n^a\), mean curvature \(H=\operatorname{div}n\), and scalar-curvature linearization
\[
DR_g[\gamma]=\nabla^a\nabla^b\gamma_{ab}
-\Delta\operatorname{tr}_g\gamma-\operatorname{Ric}^{ab}\gamma_{ab},
\qquad
DR_g^*w=\operatorname{Hess}w-g\Delta w-w\operatorname{Ric}.
\tag{G.1}
\]
The WP14 arbitrary-domain theorem is retained:
\[
\delta A-\lambda\delta V=-\frac12\int_Uw\,DR_g[\gamma]\,dV
\tag{G.2}
\]
for every smooth independent metric variation and boundary normal displacement if and only if
\[
DR_g^*w=\lambda g,\qquad w|_{\partial U}=0,\qquad
\partial_nw=-1,\qquad H=\lambda.
\tag{G.3}
\]
The last condition also follows from the preceding ones at a sufficiently regular boundary. Restricted physical tangent spaces give only a projected identity; they do not imply the full differential equation.

**Proof of the implication used here.** Twice integrate the two divergence terms of \(DR\) by parts. With \(w=0\) on the boundary the result is
\[
\int_UwDR[\gamma]
=\int_U\gamma:DR^*w
+\int_{\partial U}\partial_nw\,
(\operatorname{tr}\gamma-\gamma_{nn}).
\]
Insert (G.3) and use
\(\delta V=\frac12\int_U\operatorname{tr}\gamma+\int_{\partial U}f\) and
\(\delta A=\frac12\int_{\partial U}(\operatorname{tr}\gamma-\gamma_{nn})
+\int_{\partial U}Hf\).
The displacement terms cancel. Conversely arbitrary interior \(\gamma\) forces the adjoint equation; arbitrary boundary normal derivatives of \(\gamma\) force \(w=0\); arbitrary boundary traces force \(\partial_nw=-1\); and arbitrary \(f\) forces \(H=\lambda\). These independent boundary jets can be prescribed in a collar. \(\square\)

For connected bounded Euclidean \(U\), (G.3) forces a ball:
tracing gives \(\Delta w=-n\lambda/(n-1)\); integrating and using the flux gives
\(\lambda=(n-1)A/(nV)>0\).
Then \(\operatorname{Hess}w=-\lambda g/(n-1)\). Completing the square yields
\(w=\lambda(\ell^2-|x-x_*|^2)/(2(n-1))\).
Every boundary component is a full sphere of that same center and radius: it is an open and closed embedded hypersurface in that sphere. There can be only one, and boundedness selects its interior. The normal derivative fixes \(\ell=(n-1)/\lambda\).

This is a geometric characterization, not a microscopic selection principle. Curved domains need additional hypotheses: the product cylinder
\((0,\pi/k)\times S^{n-1}(r_0)\), \(k^2=(n-2)/r_0^2\), with \(w=\sin(kt)/k\) and \(\lambda=0\), obeys (G.3) for \(n\ge3\) and is not a ball. In \(n=1\), \(DR^*=0\), so the curvature rigidity argument is unavailable. WP14D contains the complete boundary derivation and a quantitative estimate under explicit convexity and uniform residual assumptions.

### G2. Spectral curvature and nested regions

Suppose genuine compatible resource prices independently realize the shared-label simplex valuations of an actual shape-matched three-dimensional Regge geometry. With the specified interior convention,
\[
dQ_a=\sum_{e\ {\rm interior}}\epsilon_e\,d\ell_e
\ \longrightarrow\ \frac12R^{(3)}\,dV,
\qquad
\mathcal S_{\rm spec}[w]=\frac1{2\pi}\int w\,dQ.
\tag{G.4}
\]
Boundary hinge terms belong to the full Regge identity; they are not silently inserted into the restricted interior measure. The weighted quantity is a curvature functional of realized spectral geometry, **not a new semiring homomorphism**.

For a finite signed curvature measure and independently calibrated radius \(r\),
\[
w_\ell(r)=\frac{(\ell^2-r^2)_+}{2\ell},\qquad
\int w_\ell\,dQ=\frac1\ell\int_0^\ell s\,Q(\{r<s\})\,ds.
\tag{G.5}
\]
Indeed \(w_\ell(r)=\ell^{-1}\int_0^\ell s\,1_{\{r<s\}}ds\); finite total variation permits Fubini. Edge segments crossing a subregion are restricted as measures, rather than being replaced by a newly completed boundary action. A monotone relabelling of a nested family preserves order while changing (G.5); nesting alone cannot determine \(r\) or \(\ell\).

At a flat reference, under convergence of the **first variations** as well as the measures, (G.2) becomes
\[
\delta A_{\rm spec}-\frac2\ell\delta V_{\rm spec}
=-\frac12\int_{B_\ell}w_\ell\,\delta R^{(3)}dV
=-2\pi\,\delta\mathcal S_{\rm spec}[w_\ell].
\tag{G.6}
\]
The derivative of \(w\) or \(dV\) times the reference curvature vanishes here. At a curved reference those terms require reference subtraction and the appropriate space-form lapse; they cannot be dropped. Weak convergence of \(Q_a\) alone does not imply convergence of derivatives. Uniformly small functions \(a\sin(t/a^2)\) already show the failure.

If \(\delta R^{(3)}\) is approximately constant, (G.6) reduces to
\(\delta A|_V\simeq-(2\pi\ell/5)\delta S_{\rm spec}^{\rm int}\).
The weighted form is the correct statement for spatially varying perturbations.

### G3. Minimal gravitational postulate and the comparison problem

**Postulate EE.** On an independently specified physical family of coupled geometry–matter variations about a local vacuum reference,
\[
\left.dS_{\rm gen}(B)\right|_{dV_{\rm spec}=0,\ dC_a=0}=0,\qquad
S_{\rm gen}=\eta A_{\rm spec}+S_{\rm matter}+S_{\rm other},
\tag{G.7}
\]
for the required regions and timelike normals. The density \(\eta>0\) is universal in one physical metric and regulator convention. “Other” includes independently derived contact, center, higher-curvature or boundary contributions; its first variation must be included or shown negligible at the order used.

The domain may not be defined by deleting directions that fail (G.7). It must contain actual integrable nonzero geometry and matter responses. A unique exact ground-energy shell, a pure change of frame, or a fitted \(A\)-dependent multiplicity does not meet this requirement.

Changing the geometry may change the algebra, trace, accessible center and comparison maps. The fixed-algebra first law \(dS=\operatorname{Tr}(d\rho\,K_0)\) is then insufficient by itself. One needs a specified pullback to common observables or a common microscopic model and must account for measure/embedding variations. For the theorem below assume the resulting **total retained infrared first variation**, including any such comparison terms, has the independently verified form
\[
dS_{\rm matter}+dS_{\rm other}
=\frac{2\pi}{\hbar}\int_{B_\ell}w_\ell\,\delta\langle T_{uu}\rangle\,dV
+r_{\rm m}(\ell).
\tag{G.8}
\]
If an additional scalar, boundary work or nonlocal term survives at order \(\ell^4\), it changes the conclusion. Equation (G.8) is a physical hypothesis, not a consequence of naming an operator “modular Hamiltonian.”

In a type-III continuum algebra a sharp-region density matrix and finite von Neumann entropy need not exist. Use a common regulator, finite relative-entropy first variations or another justified subtraction. The regional stress integral in (G.8) is a pairing for the variation under those assumptions. It is not automatically a sharply localized self-adjoint operator equal to the full standard modular generator, which includes complementary action.

The explicit equilibrium premise follows the conditional strategy of [Jacobson](https://arxiv.org/abs/1505.04753). The present derivation below is given in full to expose the additional spectral realization and error assumptions.

### G4. Conditional gravitational theorem

**Theorem G1.** Assume, in one physical model and one scaling/comparison scheme:

1. the operational regions admit a common \(3+1\) Lorentzian continuum and independently calibrated spatial geometry, with (G.4)–(G.6);
2. actual modular data give (G.8), with the same radius, clock and stress tensor;
3. the physical area density is \(\eta=1/(4\hbar G)\), fixed independently of the variations;
4. EE holds on the declared coupled fixed-volume domain;
5. the reference slice has vanishing extrinsic curvature, the reference is flat, and the stress tensor is reference-subtracted with \(T^{(0)}_{ab}=0\) in a fixed subtraction/comparison convention for the stated linearized formula;
6. all geometric, modular, equilibrium and regulator residuals in the resulting weighted equation are \(o(\ell^4)\), uniformly for each fixed tested perturbation, point and normal.

Then the corresponding weighted linearized Einstein equation holds up to those errors:
\[
\int_{B_\ell}w_\ell
\left(\delta G_{uu}-8\pi G\,\delta\langle T_{uu}\rangle\right)dV
=o(\ell^4).
\tag{G.9}
\]
If the family contains shrinking balls at every point and an open set of timelike unit normals, the same physical tensor perturbation \((\delta g,\delta T)\) is admissible in the comparisons for those normals, and the response tensor is continuous, it determines the local linearized tensor equation on those physical variations. Different perturbations selected separately for different normals would not suffice.

**Proof.** At fixed volume, combine EE, (G.6) and (G.8):
\[
\frac{2\pi}{\hbar}\int w_\ell\,\delta T_{uu}
=\frac{\eta}{2}\int w_\ell\,\delta R^{(3)}
+o(\ell^4).
\]
The Gauss identity is
\(R^{(3)}+K^2-K_{ab}K^{ab}=2G_{uu}\).
At \(K_{ab}=0\), its first variation gives
\(\delta R^{(3)}=2\delta G_{uu}\), with the normal varied consistently in the geometric contraction. The flat reference has \(G^{(0)}_{ab}=0\), and the stated stress subtraction has \(T^{(0)}_{ab}=0\); therefore the normal-variation terms vanish and both contractions are of the same fixed linearized tensor with the reference normal. Without that subtraction one must retain \(2T^{(0)}_{ab}u^a\delta u^b\), or linearize a consistently matched nonzero background equation instead. Substituting \(\eta\) gives (G.9).

The positive kernel has mass
\[
\int_{B_\ell}w_\ell\,dV=\frac{4\pi\ell^4}{15}.
\]
Dividing by that mass gives a normalized approximate identity. For continuous \(F\), its average tends to \(F(x)\), since the average error is bounded by \(\sup_{|y-x|\le\ell}|F(y)-F(x)|\). The normalized residual tends to zero. Thus the symmetric tensor \(E_{ab}=\delta G_{ab}-8\pi G\delta T_{ab}\) has \(E_{ab}u^au^b=0\) for an open set of timelike unit vectors. Homogeneity extends this to an open timelike cone, and a quadratic polynomial vanishing on an open set has all coefficients zero. \(\square\)

For \(C^4\) test responses in the flat reference, the normalized average is
\[
F(x)+\frac{\ell^2}{14}\Delta F(x)+O(\ell^4).
\tag{G.10}
\]
This follows from isotropy, odd-moment cancellation and
\(\langle x_ix_j\rangle_w=\delta_{ij}\ell^2/7\).
It explains the needed small-ball control. A fixed radius is insufficient: the Fourier multiplier is \(15j_2(|k|\ell)/(|k|\ell)^2\), which vanishes at nonzero roots of \(j_2\). A plane-wave response at such a frequency is invisible to all translated averages at that radius. The new code verifies the moments and an explicit blind mode, without presenting it as a microscopic gravity simulation.

The continuum small-ball statement means a controlled regime with regulator length divided by \(\ell\) tending to zero while \(\ell\) is small compared with curvature and excitation scales. Sending \(\ell\) below a fixed microscopic cutoff is not justified.

The fixed-flat-reference theorem has no arbitrary cosmological term added after the fact. In the locally maximally symmetric comparison formulation, or a trace-free constraint formulation, the reference scalar remains an additional freedom. If the resulting equation is \(G_{ab}-8\pi G T_{ab}=\Phi g_{ab}\), stress conservation and the Bianchi identity imply \(\nabla_b\Phi=0\), hence a cosmological constant. A single linearized result does not prove a nonlinear field theory; that needs compatible hypotheses about every relevant local background and the corresponding nonlinear physical domain.

### G5. Can the equilibrium postulate now be derived?

| Route | New or retained theorem | What is still needed for gravitational EE |
|---|---|---|
| Relative-entropy equilibrium | Fixed-reference constrained Gibbs projection; varying-reference zero valley and force-normalization obstruction (C) | Independent dynamics, geometry measure/force, physical comparison and an area-entropy identification |
| Relational statistical mechanics | Actual quantum shape and matter variables; exact shell counting; local-transfer conditions; nonzero compensating entropy directions (D/F) | Same-model spectral area, relativistic vacuum, rich regions/normals and a controlled common limit |
| Common action–entropy origin | Exact trace replica identity; mixed-derivative theorem and authentic stationary-action counterexample (E) | A physical geometric action and a condition on its replica mixed derivative or independently derived constraint/Ward identity |

The strongest new positive result is the second route at finite statistical level. It establishes that nontrivial compensation can be derived from independent state counts and a physical domain. It does **not** establish the specific \(\eta A_{\rm spec}\) term. Equality of two branch counts is not a universal gravitational law.

The third route needs more than an \(n=1\) saddle. On a fixed constraint manifold, \(d\Gamma_1=0\) yields entropy stationarity precisely when \(d\,\partial_n\Gamma|_1=0\). A moving replica saddle can have nonzero response, and E computes one from an actual two-level trace. Thus a common action/entropy origin gives a controlled explanation of coefficient consistency, but is not a general stationarity implication.

Known gravitational first laws can give entropy stationarity using gravitational equations and boundary charges. That is a valid equivalence inside a gravitational theory, but does not derive gravity from nongravitational relational data. [Jacobson–Visser, §4.3](https://arxiv.org/abs/1812.01596) explicitly distinguishes these variation settings.

### G6. Normalization and UV accounting

The corrected WP11 common-scalar-measure benchmark is preserved:
\[
G_{\rm ind}^{-1}=\frac{\hbar(1-6\xi)}{12\pi}J,\qquad
\eta_{\rm ind}=\frac{1-6\xi}{48\pi}J
=\frac{G_{\rm ind}^{-1}}{4\hbar}.
\tag{G.11}
\]
Here \(J\) is the same regulated proper-time integral in both calculations and the nonminimal contact contribution is included. This is a consistency result for that determinant, not a measurement of the physical \(\eta\) of the shape model or of the QCA vacuum. Depending on matter, bare terms and subtraction, positivity of the full coupling needs its own check.

A Wilsonian split must count integrated UV modes once: their entropy contribution is represented in renormalized geometric/contact terms, while \(S_{\rm matter}\) contains the retained modes. Adding the full UV entanglement again to an already induced geometric coefficient double counts. A 1PI action, Wilsonian action and Lorentzian Hamiltonian have different definitions and domains; Report E keeps them distinct.

Therefore WP15 establishes G1 as a model-independent implication and advances its statistical premise in a separate finite realization. It does not report derived Jacobson equilibrium, a measured Newton constant, or a common microscopic gravitational model.

---

## 8. Substrate-independent realizations and alternatives

28 November 2026. **Result:** different substrates realize different parts of QRT. WP14 remains a qualified compatible localization realization. WP15 D/F adds a finite dynamical shape–matter statistical realization with nonzero compensating entropy derivatives. These are separate systems. Group field theory provides an additional way to make geometric occupation and collective variables fluctuate, but no source examined here establishes the required genuine spectral fiber, common modular spacetime localization, independent spectral-area entropy and local gravitational equilibrium together.

The complete [nine-column realization dictionary](testbed_realization_dictionary.md) records inputs, derived structures and missing bridges. [Primary-source ledger](ledgers/action_realization_sources.md); [baseline/read audit](ledgers/action_realization_baseline.md). Status labels are those of E. This report does not propose GFT, a network or a QCA as QRT's mandatory microscopic ontology.

### H1. What counts as a realization?

A testbed supplies a realization only after maps identify its physical operations, state, algebra embeddings and resource conversions with the abstract QRT data. Matching an entropy number or one propagation speed is insufficient. A state may have many tensor-network presentations; an internal bond and a physical communication channel need not coincide. A graph vertex may label a representation, an event, a laboratory or a basis state, with different allowed interventions.

Four comparisons must be checked independently:

1. A physical resource preorder must respect the asserted coherent sum/tensor product and admit the required Strassen hypotheses. The mathematical tensor semiring is available as a formal representation, but arbitrary energetic prices, min-cuts or graph metrics are not thereby spectral points.
2. Modular operators belong to a particular algebra/state pair with specified embedding. Intrinsic finite modular flow requires a faithful state on the declared algebra, or an explicitly justified support reduction; geometric localization, common standardness and continuum relative commutants need additional proofs.
3. Geometric variables must be observables or genuine collective coordinates affected by physical dynamics. Varying an externally chosen Hamiltonian parameter is a change of model unless it is separately made dynamical.
4. A statistical measure must count physical states/configurations with known constraints and gauge multiplicities. A fitted entropy–area relation, a min-cut called area, or an area chosen to equal log d does not meet independent reconstruction.

These requirements allow useful partial realizations. Their absence in one testbed is not a universal impossibility theorem.

### H2. WP14's transferable localization theorem

The exact shift QCA has an independently specified path of ports, acyclic tick structure, charge-preserving controls, two chiralities and two internal flavors. Controlled route tomography gives a checkerboard reachability order and its finite intervals. A central characteristic section identifies the free-evolution CAR algebra exactly. Standardized predecessor Bell services at those same events have independently counted communication budgets; the homogeneous line fiber agrees with arrival times after one scale calibration. This relies on declared local non-Gaussian number-preserving entangling gates and successful-branch instruments, not quadratic routing alone.

The modular reference is a separate allowed preparation: a product over checkerboard wire components with chiral half-band covariances. The resource experiment starts with product auxiliary registers and does not consume the reference vacuum as free entanglement. Shared ports, shifts and access conventions make this one process/service family; they do not make the preparations identical or the prices vacuum-derived.

WP14's continuum proof combines strong covariance convergence, absence of limiting endpoint eigenvectors, a physically identified quasifree representation and an independently established free-field net. It obtains its twisted field-localization equality and then the global U(1) fixed point on the neutral vacuum space. It does not interchange limits and arbitrary algebra intersections, identify separately neutral half-lines with the complete neutral regional algebra, or derive a general non-Gaussian modular limit. B abstracts the bounded functional-calculus part.

Preserved controls are decisive: the original one-site half-band reference becomes a product state on the selected even sublattice; arbitrary positive service tariffs change spectral lengths while leaving transport unchanged; adding storage changes parity/reachability; a Hamiltonian with tails needs a threshold/scaling theorem. The QCA's one-dimensional line has no nonzero intrinsic three-dimensional scalar curvature. Its reference and architecture are supplied and its geometry is not gravitationally dynamical. This is **R2 with qualifications**, not R3 or R4. No new lattice convergence run is needed.

### H3. Quantum shapes and the new statistical mechanism

WP12's reduced intertwiner spaces contain actual gauge-invariant quantum shapes. Fixed face labels determine areas only after an external area conversion κ; operators such as Q_12 and Q_13 need not commute. Distinct coherent tetrahedral shapes can have identical singleton marginal spectra and associated singleton quantum-functionals; this does not settle shape dependence of the complete multipartite spectrum. Gluing coherent intertwiners through a single invariant shared leg also gives a flat selected interface spectrum independent of the two shapes. Neither that spectrum nor face-area matching proves face-shape matching or a complete spectral resource identification.

D/F uses this distinction constructively. A geometry cell contains a vacancy plus the two-dimensional singlet shape space of four spin-one-half representations. Exchange interactions couple its shape occupation \(n=Q_{12}+\tfrac34o\), where \(o\) is the occupied-cell projector, to matter occupation. On the occupied singlet block this reduces to \(n=Q_{12}+3/4\). Shape expectations respond to the physical state and exchange dynamics. The independently supplied quantum volume counts occupied cells; fixing three occupied cells is a real restriction of a larger physical space with different volume sectors. Its variable volume is not obtained by redefining entropy.

The charge-one, fixed-occupancy submodel contains three geometry and three matter qubits. The physical trace counts six excitation positions. At the uniform state, changing the geometry excitation probability p gives

\[
dS_G=(\log3)dp,\qquad dS_M=-(\log3)dp,
\qquad dS_{\rm joint}=dI(G:M)=0.
\]

E6 independently verifies these derivatives through cyclic replicas and full-space partial traces using the same Hamiltonian (ω=1, J=0.37). Uniform mixing over the four permitted vacancy positions adds independently counted log4 terms without changing the slopes. No area-dependent degeneracy was introduced. The stationarity comes from a physical constrained statistical ensemble and a demonstrated entropy/charge identity, not from defining constraints to annihilate the entropy gradient.

This is a finite **R3 toy realization of coupled quantum geometry and matter**, with no claimed semiclassical manifold. Its geometry sector changes genuine quantum shape observables, but its fixed spin labels still hide that change from the inherited simple interface spectra. A reconstructed dynamical spectral metric/area and a universal geometric entropy density are not obtained. The statistical mechanism therefore does not imply R4 or Jacobson equilibrium. It also does not inherit the QCA's modular localization merely because both examples have finite Hilbert spaces.

### H4. What group field theory adds

[Kotecha–Oriti](https://arxiv.org/html/1801.09964), §§III–V, constructs Fock-space statistical ensembles using volume, internal translations, and a deparametrized matter-clock Hamiltonian. These are distinct notions of equilibrium with distinct inputs. The volume ensemble uses specified geometric eigenvalues and maximum-entropy constraints; it is not already equilibrium under physical spacetime time evolution. [Gielen–Oriti–Sindoni](https://arxiv.org/html/1311.1238), §§IV–V, uses condensate states and truncated Schwinger–Dyson equations to extract effective collective dynamics under a chosen GFT action. Their geometric reconstruction, truncation and semiclassical assumptions remain essential. **L**

Here is the precise structure that makes this candidate useful for QRT. At a representation cutoff, one may choose a finite-dimensional one-particle space of invariant group-field modes and its bosonic Fock space. Occupation numbers, shape labels and correlations are then quantum variables, rather than an externally fixed spatial lattice. Creation/annihilation interactions can change constituent number or correlations. A collective field σ_α=〈a_α〉 and one-body densities 〈a†_αa_β〉 supply candidate slow variables. A connectivity description can arise from correlators or selected gluing states; it is not identical to the occupation basis. These are mathematical capabilities, not a demonstrated QRT spacetime phase. **P/A**

For a finite set of positive one-particle volume eigenvalues v_α, the elementary free volume ensemble is

\[
\rho_{\beta,\mu}=Z^{-1}e^{-\beta(V-\mu N)},\quad
V=\sum_\alpha v_\alpha a_\alpha^\dagger a_\alpha,
\quad
Z=\prod_\alpha[1-e^{-\beta(v_\alpha-\mu)}]^{-1}.
\tag{H.1}
\]

**Proposition H.1.** On unrestricted finite-mode bosonic Fock space, β>0 gives a normalized state exactly when μ<min v_α. With infinitely many modes, positivity of each gap must be supplemented by

\[
\sum_\alpha-\log[1-e^{-\beta(v_\alpha-\mu)}]<\infty.
\tag{H.2}
\]

*Proof.* Sum the nonnegative geometric occupation series independently for each mode. A zero gap makes one factor Σ_{n≥0}1 infinite, and a negative gap makes its terms grow. Infinite products converge precisely under the logarithmic summability condition. ∎

This corrects an endpoint that must not be imported uncritically from the non-strict μ≤v_0 statement in the source's Eq. (18)/Appendix B: boundedness is weaker than trace class. The code retains the elementary zero-gap control Z_{N_max}=N_max+1. Fixing particle number or bounding occupation changes the ensemble and removes that particular divergence. An infinite-mode fixed-N trace still requires spectral summability. A condensation limit needs a declared large-system limit; a finite set of bounded occupations has no thermodynamic singularity.

Interactions can change these conditions. For example, on M finite modes an independently chosen positive term uN(N−1)/2, u>0, dominates a linear chemical-potential term. Since the N-particle multiplicity is \(\binom{N+M-1}{M-1}\), a polynomial in N, the resulting partition sum converges for every finite μ. This elementary stability proof illustrates why a free-volume ensemble and an interacting dynamical GFT cannot be interchanged. It does not select u or a gravitational action.

To use a GFT candidate for the stronger QRT conjecture, one must independently specify the kinetic/interaction kernels and a controlled physical measure, then reconstruct the relevant resource operations and regional algebras. A formal oscillatory amplitude or divergent perturbative diagram sum is not already a positive normalized statistical state. Quotient symmetries, cutoffs, renormalization, relational clocks and operator domains matter. If the input kernels already encode gravitational simplicity constraints or a Regge/gravitational amplitude, recovering a gravitational semiclassical equation is a realization of those inputs; it is not a derivation of gravity from unspecified quantum relationships.

The decisive new opportunity is that geometric occupations and shape correlations can enter one dynamical statistical trace with matter. The unresolved questions are the physical selection of the ensemble, genuine spectral compatibility, independent spectral area, modular regional localization and E's mixed-derivative condition. GFT offers a candidate mechanism for fluctuating geometric microstates, not a replacement for QRT or a completed stronger theory.

### H5. Dynamical tensor histories and quantum graphity

The fresh WP2 code audit matters. `relational_rewriting.py` constructs rewrite histories and computes ball-growth statistics and history min-cuts. `rewriting_history_geometry.py` compares graph distances. Neither constructs quantum event tensors, a coherent sum over histories, a density operator, a statistical action or a modular operator. Their evidence supports changing incidence and kinematic cut bounds; it does not already establish an exact random-tensor entropy, quantum confluence, a hyperbolic continuum or a physical partition function.

A proposed upgrade must specify event maps and their consistency, a physical clock/composition rule, initial and boundary states, and the ensemble or coherent history amplitudes. If histories yield nonorthogonal boundary vectors |ψ_h〉, then

\[
\left\|\sum_hc_h|\psi_h\rangle\right\|^2
=\sum_{h,h'}\overline c_hc_{h'}\langle\psi_h|\psi_{h'}\rangle.
\tag{H.3}
\]

Counting h as independent orthogonal microstates drops physical interference. Adding orthogonal history flags is a different enlarged model. A classical mixture Σ_hp_hρ_h is yet another preparation; its entropy is not generally H(p)+Σ_hp_hS(ρ_h) unless the supports are distinguishable. This provides a concrete measure audit before any emergent action claim.

On a fixed tensor network, a cut bounds the boundary Schmidt rank because contraction factors through the cut bond space. This upper bound is elementary and does not identify entropy with independent geometric area. [Hayden et al., §2 and §7](https://arxiv.org/html/1601.01694) obtains controlled approximate entropy/min-cut behavior for specified random ensembles and bond-dimension limits. Those hypotheses must be supplied to a history ensemble before its result is imported. A replica computation would then glue the actual boundary density matrices with their retained interference/flags and normalization. **P/L/O**

[Konopka–Markopoulou–Severini](https://arxiv.org/html/0801.0861), §§II–III, supplies a Hamiltonian on edge variables of a complete labeled graph and studies candidate low-energy graph phases and their stability. Incidence is genuinely dynamical; the preferred valence/cycle terms and microscopic state spaces are inputs. Such models can test physical state counting and coupled connectivity–matter changes. They do not make arbitrary shortest-path metrics genuine Strassen geometries, nor establish a physical modular spacetime from the graph alone. In a finite permutation-invariant system a symmetric equilibrium need not select one classical graph; a phase/observable/conditioning analysis is required. **L/P/O**

### H6. Other partial realizations and the next discriminating tests

Quantum causal histories supply algebra/process composition on a causal structure. [Hawkins–Markopoulou–Sahlmann](https://arxiv.org/html/hep-th/0302111), §§2,5,7, makes causal-set and compatibility assumptions explicit and recovers unitary maps for appropriate complete pairs. A fixed history does not automatically provide a sum over geometries, a thermal state, or modular localization. It is useful for defining admissible regional channels before any statistical sum is introduced.

AQFT supplies state–algebra and relativistic localization structures under its net/covariance/standardness hypotheses. It is a strong target language for modular limits, but a supplied background net does not alone make the metric dynamical. Fluids and other many-body systems provide genuine statistical measures and collective response; their acoustic/effective propagation metrics can vary with physical matter variables. WP11's fluid Hessian audit already shows that such collective dynamics does not automatically have gravitational lapse/shift constraints or an independent Einstein metric phase space. Neither case is discarded as a possible partial realization.

The next useful tests should follow a mechanism:

- In a finite GFT/spin statistical truncation, independently count modes and constraints, prove trace existence, and compute both action and regional replicas on the same physical space. Test E.5, rather than merely finding an action saddle.
- For an admissible process-history ensemble, establish whether histories are coherent, flagged or classical; build the corresponding positive state and regional comparison maps before using entropy or a replica derivative.
- For a model with genuinely variable reconstructed geometry, measure spectral generator data separately from state multiplicities, and test whether their geometric entropy/area derivatives agree on held-out physical directions. A three-dimensional area relation cannot be inferred from a line or a fixed-spin interface.

These are criteria for choosing a future testbed, not unfinished numerical work promised by WP15. The present minimal test already fulfills its narrower purpose: it distinguishes a successful statistical compensation mechanism from the additional spectral-area and local gravitational conditions still needed. No achievement from an unrelated substrate is added to it.

---

## 9. Unified theory, conjectures and scientific status

28 November 2026. **WP15 supplies a coherent model-independent conditional theory, a general modular scaling mechanism, and a genuine finite statistical realization with variable quantum geometry. It does not derive gravitational entanglement equilibrium.** The new statistical result improves the physical variation domain; the missing spectral-area and relativistic-vacuum identifications remain explicit.

### I1. The strongest general statement

**Conditional QRT theorem.** Consider an operational quantum process/algebra diagram with positive states, specified accessible operations, embeddings, comparison maps and resource composition. Suppose:

- its declared resource preorder admits genuine compatible spectral extensions realizing an independently calibrated intrinsic geometry;
- its actual state–algebra scaling produces a common standard relativistic net with operational/modular localization agreement, using the required duality or intersection hypotheses;
- the same physical theory supplies area, volume, curvature, stress, a universal geometric entropy density and a nontrivial coupled variation domain;
- a justified local equilibrium principle, or the explicit minimal-QRT postulate, makes generalized entropy stationary at fixed physical volume and charges;
- all hypotheses of G1 hold: the weighted area–curvature response, correctly normalized ball modular-stress first law, \(\eta=1/(4\hbar G)\), the flat time-symmetric reference with consistent stress subtraction (or a separately justified curved extension), and the same tensor perturbation across rich normals with the stated small-region/regulator error control.

Then the resource and algebraic descriptions are mutually compatible on the identified observables, and their first-order gravitational response obeys the weighted Einstein relation and, for a sufficiently rich shrinking family, the local linearized Einstein equation.

**Proof and scope.** A2/A3 establish a common description and invariance under proper representation equivalences when the stated resource realization exists. B1 establishes genuine extension rather than an arbitrary price assignment; B.1–B.7 supply scaling and localization under their physical identification hypotheses. G1 combines the independently realized weighted curvature response with the matter first law and the specified joint stationarity, then uses an approximate identity and all-normal tensor separation. The conjunction is independent of whether the realization uses fermions, spin intertwiners, bosons, tensor networks or another substrate. It is not independent of the listed physical assumptions. \(\square\)

This theorem does not say every operational quantum theory is geometric, every modular flow is relativistic, or every equilibrium is gravitational. It is a conditional research architecture with measurable failure tests.

### I2. What changed at the variational level

The complete-passivity theorem can identify equilibrium relative to an independent dynamics and work convention; it does not select that dynamics or geometry. Conditional information projection gives exact noncommutative Gibbs identities, but its moving-reference diagonal has no restoring force. The normalization theorem shows why: conditional normalized states can discard scalar measure information that matters for a dynamical geometry.

WP15 therefore constructs a joint statistical system rather than varying an external parameter through unrelated state spaces. Four quantum geometry cells admit an empty state and a two-dimensional four-spin singlet shape space. Physical volume is nonconstant on the ambient space, and exchange/transport dynamics change shape observables and vacancy position. An independently specified sharp volume/charge shell and ordinary Hilbert trace give a finite joint entropy maximum.

At the balanced count, the complete supported marginal modular sum is scalar. Consequently every admissible traceless tangent has zero derivative of \(S_G+S_M\), including a positive two-sided path with
\[
dS_G=(\log3)\,dp,\qquad dS_M=-(\log3)\,dp,\qquad
dV=dQ=d\langle H\rangle=0.
\]
The same path changes invariant shape observables. This is not a frozen state, a common unitary relabelling, or a fitted area penalty. Statistical equilibrium is a supplied, independently defined shell principle; relaxation to it is not proved for the finite Hamiltonian.

Changing only the independently specified matter-mode count leaves global equilibrium but changes the marginal-sum derivative to \(\log(m/3)\). Thus the count symmetry is doing real work. The entropy of the geometric subsystem is an ordinary physical marginal entropy, not an independently demonstrated \(\eta A_{\rm spec}\). Its face Casimir areas remain fixed while its entropy varies. That last fact prevents an unjustified gravitational reading of the success.

F gives both an abstract extension theorem and a bounded-region realization. Local conservation/charge budgets and complement/conditional-entropy control are indispensable. A global maximum does not by itself select the required constraints in every small spacetime region.

### I3. Seven theorem targets

| Requested target | Result | Limit |
|---|---|---|
| 1. General relational representation | A1–A3: control-induced factorization, simultaneous resource/state realization and operational equivalence | Conditional finite tensor-resource class, not an equivalence of all possible quantum theories and semirings |
| 2. Universal modular scaling | B.1: strong positive-contraction logit-phase convergence without uniform gaps; actual CAR, regular CCR and conditional relative-modular extensions | Actual state identification, occupation regularity, Tomita conjugations and localization need additional hypotheses |
| 3. Relational statistical equilibrium | C2 information projection; D independent quantum shape–matter shell and constrained maximum | Physical statistical premise is specified; neither vacuum selection nor thermalization is derived |
| 4. Local equilibrium transfer | F extension/conditional-entropy theorem and exact finite local-charge certificate | Local constraints and realizable extensions are required; not arbitrary-region equilibrium |
| 5. Common action–entropy principle | E exact replica construction, constrained mixed-derivative theorem and saddle-response formula | Common measure does not make \(n=1\) action stationarity sufficient |
| 6. Model-independent spectral–modular gravity | G1 and I1 conditional linearized theorem | Requires independently identified spectral area, universal density and physical EE |
| 7. Strong quantum relational equilibrium | A meaningful falsifiable mechanism programme, with positive finite statistical progress | **Not established for gravitational generalized entropy** |

The proofs are in the reports, not deferred to an unspecified future paper. Imported mathematical theorems are separately identified in the source ledgers. The numerical checks illustrate exact mechanisms and expose failure domains; they do not substitute for an infinite-dimensional or gravitational existence proof.

### I4. Ten decision gates

| Gate | Decision for WP15 |
|---|---|
| 1. General foundations | Achieved as a coherent proposed operational architecture with explicit assumptions and representation limits |
| 2. Spectral geometry | General extension/realization conditions retained and clarified; universal physical fiber selection unproved |
| 3. Modular relativity | General analytic scaling theorem established; physical reconstruction remains conditional, with WP14's qualified example retained |
| 4. Dynamical relational geometry | Achieved at quantum intrinsic-shape/occupancy level in D; no classical continuum metric claimed |
| 5. Independent statistical measure | Achieved for the declared physical Hilbert trace and charge/volume shell; derivation of equilibration remains separate |
| 6. Geometric entropy versus spectral area | **Not achieved**; counts and geometric marginal entropy are independent, but no area law follows |
| 7. Local relational equilibrium | Exact sufficient transfer theorem and finite region/charge examples achieved; general modularly localized gravitational regions remain open |
| 8. Nontrivial coupled variations | Achieved in D/F with nonzero shape and compensating entropy responses at fixed volume/charges/mean energy |
| 9. Derived Jacobson equilibrium | **Not achieved** |
| 10. Unified gravitational consequence | Conditional theorem achieved; a common physical gravitational realization is not |

Passing Gates 4, 5, 7 and 8 in the shape model does not insert Gates 2, 3 and 6 into that model.

### I5. Separate foundational and realization levels

**Foundational assessment:** F1, F2 and F3 are attained as definitions and conditional theorems. There is substantive **partial F4** progress: independently counted relational statistical mechanics supplies genuine coupled and restricted local equilibrium conditions. The physically relevant *gravitational* equilibrium conditions still lack the spectral-area/vacuum/common-limit bridges, so **F3 is the highest unqualified foundational gravitational level**. F5 is not attained.

**Realization assessment:** WP14 remains a **qualified R2** example through its twisted-field/global-fixed-point localization equality. WP15 adds an **R3 quantum intrinsic-shape realization** in the sense specified by the brief: physically variable geometry and matter with independently specified dynamics and constraints. These are different models. No single model is shown to combine WP14's compatible modular geometry with WP15's statistical quantum shapes. R4 is not attained.

These two classifications are not a cumulative numerical score. A limited R3 test can coexist with an unresolved common R2–R3 bridge; that limitation is part of its name and evidence.

### I6. Minimal and strong versions

Minimal QRT uses a physical generalized-entropy stationarity postulate and states the geometric/modular premises needed to obtain gravity. It is meaningful even while a complete microscopic realization is absent. It should not claim that “modular equilibrium” alone is the postulate's origin.

Strong QRT proposes that an independently specified joint microscopic dynamics, constraint system and measure produce the necessary phase, area density and local equilibrium law. The [conjecture ledger](ledgers/physical_postulates_and_conjectures.md) turns that proposal into realization-specific tests. The central new diagnostic is not a renamed entropy cancellation: the microscopic dynamics/counts must be fixed before evaluating the marginal modular gradient or the mixed replica derivative.

A successful strong realization must pass at least two different variation checks. At the state-statistical level it must control local transfer and correlations. At an action description it must explain the projected mixed derivative
\[
d_N\partial_n\Gamma|_1
\]
at its \(n=1\) saddle. A nonzero replica saddle velocity with a nondegenerate Hessian gives a concrete failure. Independent conservation laws can sometimes force the relevant derivative to vanish; importing the target gravitational constraint as an unexplained axiom cannot count as deriving it.

### I7. Independent contribution of Strassen theory

Strassen theory constrains **resource convertibility under composition**, not merely pairwise correlation. Its genuine spectrum supplies polynomial consistency and extension conditions, calibrated compatible shared-label geometry, and invariants not fixed by ordinary network cuts. It can distinguish physically infeasible price assignments and can support a curvature representation without selecting a unique point throughout an irrelevant fiber.

It does not recover all normalized-state probabilities, phases, symplectic forms, state counts or dynamical actions. The GHZ filtering example, quantum-shape tests and scalar-normalization obstruction show different ways such information can be missing. Those must be supplied by the richer relational object.

Accordingly the strongest justified position is that genuine asymptotic resource theory is a distinctive, mathematically restrictive component of this proposed QRT programme. It is **not proved logically necessary** for every possible quantum-gravity theory, nor sufficient for Einstein dynamics. The physical question is whether independent conversion experiments and modular/stress measurements agree in one phase with one scale.

### I8. Relation to other approaches and choice of next realization

| Approach | Relation to this programme | Extra bridge still required |
|---|---|---|
| Relational quantum mechanics | Relational interpretation of quantum descriptions; compatible motivation | Resource geometry, physical modular net and gravitational variational law |
| Thermal time | State-dependent modular time is a physical hypothesis | State selection, clock calibration, localization and geometry force |
| Algebraic QFT/modular reconstruction | Strong rigorous tools for standardness, symmetry and localization | Operational selection, microscopic geometry dynamics and measure |
| Spin networks | Actual noncommuting intrinsic geometry and constraints; finite shape model works | Physical spectral prices, shape matching/continuum, relativistic matter and area entropy |
| Group field theory | Additional candidate for dynamical geometry quanta, many-body statistics and coarse collective equations | Actual operational algebra/resource dictionary, trace existence, modular continuum and common entropy response |
| Tensor-network/holographic constructions | Explicit entropy and recovery identities in suitable models | Physical measure/dynamics and noncircular gravitational constraint/domain |
| Graphity/causal histories | Variable incidence or compositional causal relations | Coherent quantum measure, state selection, genuine spectral geometry and controlled locality |
| Induced gravity/causal-diamond mechanics | Common action/entropy and gravitational first-law benchmarks | Derivation of the metric domain, common microscopic regulator and independent nongravitational starting law |

The [nine-attribute realization dictionary](testbed_realization_dictionary.md) and H contain the primary-source comparison. GFT is useful because it explicitly treats geometry quanta statistically; it is not adopted as QRT's ontology. In particular a proposed bosonic ensemble must first be trace class: the chemical potential cannot equal the lowest mode's cost in an unrestricted Fock trace, and infinitely many modes need a summability condition.

The next useful test is a finite extension of the shape system with independently measurable **variable spectral area**, a specified physical resource protocol and a common regional entropy construction. It should first test whether count-derived geometric entropy tracks that area on an open physical tangent space, with negative controls. Local modular continuum work can proceed independently, but the two branches must eventually share the same model and scaling maps. Enlarging a free-fermion grid or adding an area penalty would not resolve this identification.

### I9. Scientific boundary

The strongest result is a more precise general theory with a newly demonstrated nontrivial statistical mechanism, not a solved quantum-gravity theory. The claim “action and entropy have the same microscopic origin” is now accompanied by the exact condition needed for their extrema to agree. The claim “global equilibrium should imply local balance” is now accompanied by explicit extension and correlation conditions, a positive coupled example and a count-imbalance failure.

These results make the remaining strong-QRT question more constrained and testable. They do not turn a hypothesis into a theorem by combining conclusions from unrelated testbeds. The comprehensive manuscript reflects that distinction in its title and claims.

---


---

## Reproducibility and audit appendices

The [reproduction guide](README.md) runs the independent finite calculations and validates the package. The [validation record](data/package_validation.json) distinguishes analytic proofs, finite numerical checks, source-level assertions and artifact integrity. The audit also checks that the preserved WP12–WP14 artifacts and the original WP15 request have unchanged hashes relative to the recorded baseline.

The mathematical and physical assumptions are indexed in the [foundational axiom ledger](ledgers/foundational_axioms.md), the [theorem-dependency graph](ledgers/theorem_dependencies.md), the [postulate/conjecture ledger](ledgers/physical_postulates_and_conjectures.md), the [variational comparison](ledgers/variational_principle_comparison.md), and the [negative-result ledger](ledgers/negative_results.md). Primary-source reading depth and unresolved access limitations are recorded in the linked topical source ledgers.

The finite state-counting equilibrium is not a relativistic vacuum. The shape subsystem entropy is not a derived spectral-area entropy. The action-saddle counterexample is a mechanical trace model, not an emergent metric. The conditional gravitational theorem uses a common physical geometry, stress tensor, entropy density and nontrivial comparison domain that no current realization in this programme supplies simultaneously. These are scientific boundaries of the result, not omitted steps in a claimed proof.

This is a research manuscript draft. No journal submission or external correspondence is part of its preparation.
