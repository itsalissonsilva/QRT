# WP15A — Model-independent foundations of Quantum Relational Theory

28 November 2026. Status: proposed operational framework, elementary representation theorems, and explicit limits. “Proved” means proved below; historical priority is not asserted.

## A1. The object and the scope of the proposal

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

## A2. Six different meanings of relation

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

## A3. Theorem: subsystem structure from specified controls

**Theorem A1 (finite control-algebra reconstruction).** Let \(\mathcal H\) be finite dimensional. Suppose unital subalgebras \(\mathcal B_i\subset B(\mathcal H)\) are full matrix factors, commute pairwise, and jointly generate \(B(\mathcal H)\). Then there are Hilbert spaces \(\mathcal H_i\) and a unitary
\[
U:\mathcal H\longrightarrow\bigotimes_i\mathcal H_i
\]
such that \(U\mathcal B_iU^\dagger=B(\mathcal H_i)\otimes I_{\ne i}\). Their dimensions are fixed by \(\mathcal B_i\simeq M_{d_i}\), and the identification is unique up to factorwise unitary choices and relabelling of indistinguishable factors.

**Proof.** Multiplication defines a unital *-homomorphism
\(\Phi:\bigotimes_iM_{d_i}\to B(\mathcal H)\). Commutation makes it multiplicative. Its kernel is an ideal of a full matrix algebra, hence zero because the homomorphism is unital. Joint generation makes it surjective. Thus \(\dim\mathcal H=\prod_i d_i\), and a *-isomorphism between full complex matrix algebras is unitarily implemented. Each original factor is the image of its corresponding tensor factor. Changing a matrix-unit frame is inner on each factor, yielding the stated freedom. \(\square\)

The mathematical hypotheses reconstruct a tensor product. The physical interpretation still requires that the claimed controls and independent preparations are available with the declared costs. Centers, gauge constraints and non-type-I continuum algebras require different decompositions; pairwise commutation alone is insufficient.

This supplies a positive correction to overly broad earlier statements that interfaces can never be derived. They can be reconstructed from independently supplied control algebras. Their derivation from only \((\omega,U_{\rm global})\) has not been established. The operational perspective and algebraic reconstruction have explicit prior art in [Zanardi, Lidar and Lloyd](https://arxiv.org/abs/quant-ph/0308043); A1 is a finite elementary formulation, not a new historical claim.

## A4. Theorem: one finite quantum model supports both descriptions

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

## A5. Representation equivalence and what networks preserve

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

## A6. The three pillars and their logical separation

**Strassen pillar.** A genuine spectrum supplies globally compatible conversion monotones; its extension constraints can rule out an arbitrary graph metric and can identify a fiber sufficient for selected geometric observables. This contributes something unavailable from a single entropy or adjacency matrix. It loses state/probability/symplectic data under ordinary restriction and is not logically necessary for every possible derivation of gravity.

**Tomita–Takesaki pillar.** A faithful standard state/algebra pair supplies a modular automorphism group. Positive translations and relativistic localization require extra inclusion, spectrum, duality and compatibility hypotheses. Report B separates abstract scaling from physical modular identification and from localization.

**Jacobson pillar.** A physical entropy–geometry equilibrium principle, a universal area density, a common matter modular stress tensor and sufficiently rich regions imply a gravitational response under Report G's hypotheses. Neither a resource spectrum nor a modular identity supplies that equilibrium principle by itself.

No universal arrow between pillars is justified just by their coexistence in notation. Reports C–F investigate the missing physical arrows: state selection, independently counted geometry, local transfer, mixed replica derivatives and genuine constraints.

## A7. Minimal QRT and strong QRT

**Minimal QRT** is a conditional architecture: (A.1), selected operational resource geometry, a compatible modular continuum and an **explicit gravitational entanglement-equilibrium postulate** on an independently defined coupled variation domain. It makes the assumptions visible and yields the conditional theorem in G.

**Strong QRT** adds a research claim: an independently defined microscopic dynamics/constraint system and measure select the relevant phase and imply that equilibrium postulate, including the spectral-area entropy density, rather than choosing allowed tangents by the desired cancellation. It must predict nonzero coupled responses and survive changes of regulator, region and normal with one calibration. This remains a conjectural programme.

Both versions must say what counts as a physical comparison across geometries. A collection of unrelated Gibbs states indexed by external \(q\) is not yet quantum geometry. An arbitrary change of algebra labels is not a physical variation.

## A8. Relation to earlier terminology

QRT here is not a new name for [Rovelli's relational quantum mechanics](https://arxiv.org/abs/quant-ph/9609002), which concerns relational state descriptions and an interpretation/reconstruction of quantum mechanics. Nor is it [Weaver's quantum relations](https://arxiv.org/abs/1005.0354), a precise operator-bimodule notion. The [Connes–Rovelli thermal-time hypothesis](https://arxiv.org/abs/gr-qc/9406019) is an important precedent for relating modular flow to physical time; its physical identification is additional to the formal self-KMS property and does not alone select the state.

A targeted exact-name search found no primary source establishing this specific three-pillar programme under the exact title “Quantum Relational Theory.” This is not exhaustive nomenclature clearance, proof that the name is unused, or a priority claim. The framework should retain this qualification.

The [axiom ledger](ledgers/foundational_axioms.md) identifies assumptions individually; the [historical ledger](ledgers/historical_development.md) records corrections to earlier claims instead of editing the predecessors.
