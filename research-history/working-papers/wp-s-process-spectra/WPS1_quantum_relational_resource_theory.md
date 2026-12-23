# WP-S1 — Quantum relational resource objects

28 November 2026. **Conclusion:** a contextual quantum process is the appropriate general object. The available operational data define a resource category once free transformations are specified. They do not automatically define a Strassen semiring. Two established sectors are usable: pure preparation under LOCC, and output distinguishability under common postprocessing. Neither should be renamed as a newly discovered relational spectrum.

Status labels throughout this package: **[L]** established source result; **[P]** proof given here, without a priority claim; **[A]** additional assumption; **[N]** reproducible finite calculation; **[C]** open proposal; **[I]** interpretation. A numerical check does not prove a general theorem. See the [source ledger](LITERATURE_VERIFICATION.md), [synthesis](WPS6_synthesis_and_publication_recommendation.md), and [reproduction instructions](experiments/README.md).

## 1. Context recovered and WP7 compatibility

The proposal; WP1; WP2; WP3B; WP4A, C, E; WP5F, G; and WP6A, B, C, D, G supply the prior mathematical context. Important inherited corrections are retained: computational decompositions are not physical histories; rank trajectories need not be pointwise constant merely because their short-arc supremum is fixed; a formal log-sum-exp is not a physical partition function; and a curvature identity is not action selection.

WP7 was being written independently during this investigation. Initially only provisional `research-history/experiments/07-continuum/` code was present. Subsequently the main draft, introduction, foundations and result ledger became available. In particular, [WP7 Definition 2.1 and its interface/intervention axioms](../../../manuscripts/foundations/sections/02_foundations.tex) specify

\[
\mathfrak Q=(\mathcal A,\omega,\mathcal T,\circ;\mathscr R,\mathscr I),
\]

with optional costs. Ports, their incidence, admissible preparations/instruments, coherent retention and independent preparation are declared. WP7 distinguishes operational, causal and geometric locality. WP-S uses these declarations; it does not presume that dynamics selects them. No WP7 file was edited, and this package is not a prerequisite for that manuscript. The separate original WP7 brief was not recovered; the actual provisional foundations were read instead. [Observed source hashes](sources/CONTEXT_MANIFEST.json) record the version inspected; WP7 may subsequently evolve.

## 2. General resource and two different equivalences

**[A]** In a finite-dimensional controlled sector, take

\[
X=(\mathsf P;\tau,\mathscr R,\mathscr I,\mathscr K,b),
\]

where \(\mathsf P\) is a CP instrument or causally ordered comb, \(\tau\) specifies all input/output types and allowed wiring, \(\mathscr R\) the interfaces, \(\mathscr I\) the admissible testers, \(\mathscr K\) the retention rule, and \(b\) a budget if implementation costs matter. A preparation is an input-trivial special case. A state–process pair supplies a reference input when the task requires one. A bare observable algebra lacks transition probabilities and an intervention task; a channel forgets intermediate interventions and memory correlations; a gate history contains presentation information that may be unobservable. A comb retains the latter correlations without promoting every circuit diagram to a physical distinction. This choice follows the established [quantum-network framework](https://arxiv.org/abs/0904.4483) and [process-tensor framework](https://arxiv.org/abs/1512.00589), with operational context made explicit.

**Operational equivalence** \(X\cong_{\rm op}Y\) means that an allowed, type-preserving identification of their interfaces/testers yields identical outcome probabilities for every admissible experiment, including ancillas and success/failure records. Where budgets are part of the object, feasible experiments at each budget must correspond. Full channel tomography implies channel equality; restricted testers can give a coarser quotient. Exact equivalence must be a *congruence*: no allowed larger circuit may distinguish the two representatives. Equality under a single background state is insufficient.

**Resource equivalence** \(X\simeq_{\mathfrak F}Y\) means free convertibility both ways. It can identify operationally distinguishable resources. For example, different pure states related by free local unitaries can give different statistics for a fixed, untransported measurement. A spectral monotone must respect resource equivalence; it is not expected to be a complete operational observable. Conflating these equivalences would incorrectly promise sensitivity to every measurable phase.

**[P] Representation invariance.** Jointly transport the state, process, ports, interventions and readout effects by a *-isomorphism. Every circuit probability is preserved by cancellation of adjacent isomorphisms. Consequently every function defined on the resulting operational equivalence classes is invariant. Changing the state and keeping the old ports fixed is a different physical assignment. The experiment makes this distinction explicit.

## 3. Physical preorder and composition

Choose a class \(\mathfrak F\) of admissible **free** supermaps, not merely all physically possible interventions. Define

\[
X\preceq_{\mathfrak F}Y\quad\Longleftrightarrow\quad
\exists\Theta\in\mathfrak F:\ \Theta[Y]\cong_{\rm op}X.
\]

**[P]** Identity supermaps imply reflexivity; closure under well-typed sequential composition implies transitivity. Closure under independent parallel composition implies monotonicity of \(\boxtimes\). Closure under allowed block control is needed separately for any proposed \(\boxplus\). These are assumptions on \(\mathfrak F\), not consequences of positivity.

The distinction between admissible and free is substantive. WP7 permits port instruments and costs but does not thereby declare all preparations, communication, memory or coherent control to be costless. LOCC additionally makes classical communication free. This is a useful entanglement resource convention but cannot simultaneously measure the physical duration or distance of classical communication.

Independent composition uses disjoint, separately preparable copies with product resources and compatible tester classes. Two overlapping output windows of one correlated run are not independent copies. Serial composition is typed, generally noncommutative and partial; it is not the commutative semiring product. If costs are retained, use budget-graded arrows with \(b_{21}\le b_2+b_1\) where this cost convention is justified. A fixed-budget relation alone need not be transitive.

Approximate simulation requires a declared operational error, such as the supremum over admissible tester distinctions. Composition of two approximate simulations adds error under contractive deterministic wiring; a fixed nonzero tolerance therefore need not define a preorder. Keep exact order first, then specify an asymptotic error sequence and success exponent. Postselection can amplify errors, so conditional and unconditional error must not be interchanged.

## 4. Two immediate obstructions

**Proposition S1.1 — unrestricted-superchannel collapse [P].** On unrestricted finite channels, suppose every deterministic superchannel is free. For any \(N:A\to B\) and \(M:C\to D\), preprocess \(\rho_C\) to \(\tau_A\otimes\rho_E\), with \(E\cong C\); apply \(N\) only to \(A\); discard its output; and apply \(M\) to the bypass memory. The resulting superchannel sends \(N\) to \(M\). Reversing their roles proves universal convertibility. Every order monotone is constant on channels of this theory. Thus free processing must constrain the bypass, the laboratories, the target implementation or its cost. This uses the permitted circuit form of [Chiribella–D'Ariano–Perinotti, Theorem 1](https://arxiv.org/pdf/0804.0180), not a claim that all superchannels are free in established resource theories.

**Proposition S1.2 — normalized-alternative obstruction [P].** A class in which every nonzero object's normalization functional equals one cannot have that functional additive for nontrivial ordinary direct sums: \(1=1+1\) would follow. A flagged normalized state is instead
\(p\rho\oplus(1-p)\sigma\), with explicit weights. Its power trace is \(p^\alpha\operatorname{Tr}\rho^\alpha+(1-p)^\alpha\operatorname{Tr}\sigma^\alpha\).

Coherent alternatives, classical flags, instrument outcomes and unnormalized block objects are different constructions. For a general channel there is an additional phase issue: \(U\) and \(-U\) define the same channel, but coherently controlling these implementations relative to a reference branch changes a control qubit's interference. Hence an implementation-independent channel quotient does not automatically support a canonical coherent sum. Pure preparation resources avoid this particular ambiguity only after quotienting by free local transformations on the branch flags.

## 5. Candidate comparison

| Candidate | Objects and equivalence | Free order and composition | Normalization/rates | Decision |
|---|---|---|---|---|
| Tensor spectrum | Fixed-party tensors, local invertible changes or mutual restriction | Local linear restriction; coherent block sum; grouped tensor product | Unit product tensor; GHZ\(_r\mapsto r\); asymptotic restriction duality | Correct algebraic sector; forgets nonzero scalar costs |
| Jensen–Vrana | Unnormalized pure vectors, local-unitary/zero-padding classes | Finite LOCC with trace-nonincreasing success maps; coherent sum; independent tensor product | Norm ratio retains success; exact-target success-exponent rates | Use as a conditional preparation sector, not generic channels |
| Quantum dichotomies | Positive pairs with support inclusion, simultaneous unitary/zero-padding equivalence | Common CP trace-nonincreasing map with target first component bounded above by its image and exact second image; block sum/product | Unnormalized hypothesis weights; generalized spectral duality | Use for declared process-output comparisons |
| Channel resource theories | Channels with type/context and free channels/superchannels | Allowed pre/postprocessing, memories and assistance; parallel use | CPTP normalization; one-shot and asymptotic distillation/simulation tasks | Appropriate general architecture; no automatic additive spectrum |
| Combs/process tensors | Multitime CP processes with causal trace constraints | Causal supermaps/link composition, independent experiments | Tester normalization and intervention slots | Retains memory and intervention information; sum semantics unresolved |
| Network resources | Channels/states at declared laboratories, available links and assistance | Distributed protocols, composition over legal interfaces | Task-dependent communication rates/costs | Encodes an operational network; does not derive sites from nothing |
| Graph/quantum-graph spectra | Confusability graphs/operator systems, appropriate graph equivalence | Cohomomorphism orders, including specified quantum or entanglement assistance; disjoint union/direct sum and product | Edgeless graph/diagonal operator system as classical unit; zero-error capacities | Genuine known spectra, but zero-error quotient loses noise strengths |
| Resource categories/ordered monoids | Processes plus a free subtheory, or convertibility classes | Typed composition and independent product | Currency and regularization hypotheses determine rate theorems | Honest general level when no addition is available |
| Modular/relative-entropy data | State or state pair on a specified accessible algebra with trace/representation | Appropriate channels/recovery; tensor composition | State, reference and support/continuum conditions | State sensitive; no universal semiring or spatial interpretation |
| Information geometry | Tester probability profiles or statistical models | Statistical postprocessing; product experiments | Metric/divergence depends on the discrimination task | Auxiliary capability geometry, not automatically an asymptotic spectrum |

The categorical and monoid precedents are [Coecke–Fritz–Spekkens](https://arxiv.org/abs/1409.5531) and [Fritz](https://arxiv.org/abs/1504.03661). Channel-rate bounds and irreversibility depend on the free operation class; see [Liu–Yuan](https://arxiv.org/abs/1904.02680). [Li–Zuiddam](https://arxiv.org/abs/1810.00744) already provide genuine quantum/entanglement-assisted graph spectra. These works preclude a novelty claim based merely on applying the word “spectrum” to processes.

## 6. Selected scope

Proceed with the contextual resource category as the general definition, and only invoke a spectral theorem on a fully specified sector. Preserve implementation-independent probabilities and success records. The pure-preparation sector gives the strongest precise tensor correspondence; the dichotomy sector gives the strongest reference-dependent response extension. Their physical interface assumptions and free orders differ. No theorem amalgamating them into a unique intrinsic spectrum of all WP7 processes is established.
