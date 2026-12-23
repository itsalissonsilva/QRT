# Operational causality and physical boundaries

Canonical **Theorem IV**. Status: **D** for the mathematical implications, **P/C** for their physical access and composition hypotheses, **R** for the explicitly specified shift/interface models, and **O** for the obstructions. These are sufficient working assumptions, not a uniquely weakest axiom system. The complete consolidated proofs are in [the operational modular proof note](../proofs/operational_modular_theorems.md). Corrections to inherited statements are recorded in [Audit 3](../audits/Audit_3_modular_reconstruction.md).

## E1. Influence belongs to a process and an intervention class

Let a normal unital completely positive Heisenberg map \(T:\mathcal B_j\to\mathcal A\) represent the actual process from the declared input algebra to an output algebra. The input control algebra is \(\mathcal A_i\subset\mathcal A\). Assume all its unitary conjugations are admitted, the accessible input normal states separate the relevant effects, and the output readouts separate output states. Then

\[
\boxed{\text{no intervention influence }i\to j
\iff T(\mathcal B_j)\subseteq\mathcal A_i'\cap\mathcal A.}
\tag{IV.1}
\]

Indeed equality of every intervened and unintervened expectation gives \(u^*T(b)u=T(b)\); commuting with every unitary is equivalent to commuting with the whole algebra. Conversely this commutation makes every admitted expectation unchanged. This is a state-independent structural criterion: its existence witness need not occur in a single chosen reference state. An entangled state with a product process does not signal. Noncommutation between two arbitrary spatially labelled algebras, without a temporally ordered physical intervention and readout, is not itself a causal signal.

For an arbitrary restricted class \(\mathscr I_i\), replace the commutant by the common fixed-point operator space \(\operatorname{Fix}\mathscr I_i\). For neutral unitaries it becomes \( (\mathcal A_i^G)'\cap\mathcal A\). This is ordinary commutation with the accessible neutral algebra. **It does not derive graded locality of a larger charged field net**; that is a separate CAR/net property. This corrects WP-M C1's overly compressed sentence about graded commutation. A gauge constraint can make a number effect inaccessible to one-site interventions while a charge-preserving two-site exchange can change it.

If a normal conditional expectation \(E_i:\mathcal A\to\mathcal A_i'\cap\mathcal A\) actually exists, (IV.1) is equivalent to \(E_iT=T\). Finite tensor factors admit the usual normalized partial-trace erasure. No expectation onto an arbitrary type-III commutant is assumed. The condition is existence, not a blanket classification by algebra type. A faithful divergence can test equality of output states, but a scalar divergence at one fixed background does not replace a separating family.

## E2. Reachability requires one executable schedule

Events are typed intervention/readout occurrences. A supplied strict grading increases along every admitted elementary influence link. The reflexive transitive closure is then a partial order. To identify that graph order with physical relay reachability, require a **global prefix-extension condition**: every witnessed finite prefix has a compatible protocol, background and retained carrier contrast, and this same protocol can be extended across the next link without destroying that contrast. Conversely an admitted relay protocol must factor through the declared events and links. Under those hypotheses graph reachability equals implemented end-to-end influence. **D/C**

Direct influence is not transitive. Even pairwise compatible relay tests are insufficient: take three successive classical bit channels and a control fixed for the complete run that disables exactly one. Every pair can be jointly enabled, but every full run erases the initial bit. This is a quantum-channel counterexample on diagonal algebras. It corrects WP-M B.3's induction from a two-link condition. A sufficient composable class consists of binary channels of nonzero determinant, compatible adaptors and a common background; the carrier contrast is multiplied by the nonzero product of the determinants. This gives finite reachability, not a uniform long-chain signal bound. **O/D**

Coarse cells additionally need compatible entry-to-exit path lifting. A cell entered at its late event cannot use an available early-to-late internal relay to reach an exit at its early event. Internal chronological reachability alone, as in WP-M B.5, does not exclude that false coarse path.

In a supplied chiral continuum, finite event windows have widths \(r_j\) in both null coordinates. An increasing-time direct overlap link obeys \(\Delta u_j,\Delta v_j\ge-(r_j+r_{j+1})\). Therefore a continuum limit with convergent endpoints and

\[
E_k=\sum_j(r_{k,j}+r_{k,j+1})\longrightarrow0
\tag{IV.2}
\]

has only future-causal endpoint pairs. Maximum width tending to zero is insufficient: \(k\) links with width (1/k) and displacement ((-1/k,6/k)) accumulate the spacelike displacement ((-1,6)). For the converse, independently accessible nonabelian chiral carriers, preparations, readouts, a local swap between the two chiral factors, and globally admissible finite composition give one-link null and two-link timelike relays. This is a comparison theorem in a supplied continuum net; no bounded-energy implementation of arbitrarily small swaps is claimed. **D/C/O**

## E3. Inner generation of observable content

For retained unitary histories \(W_t\), pull actual output access back to one common input representation:

\[
\mathcal W_{I,t}=W_t^*\mathcal B_IW_t,\qquad
\mathcal A_{\rm op}(R)=\bigvee_{(I,t)\in R}\mathcal W_{I,t}.
\tag{IV.3}
\]

These are represented algebras, with isotony, compatible embeddings and compatible restrictions of a common state. Commutation of an earlier full control window with a later output window is precisely absence of its unitary-intervention influence. The conclusion changes with the intervention class. Ordinary locality of observable windows and graded locality of field windows must be distinguished.

General UCP pullbacks give self-adjoint unital operator spaces; take the appropriate ultraweak closure when required. They need not be multiplication closed, and their raw ranges need not be ultraweakly closed. The trine qubit measurement/preparation map has image \(\operatorname{span}\{1,X,Z\}\), missing \(XZ=-iY\). Membership of the source algebra in the multiplicative domain certifies a homomorphic pullback; it is not necessary merely for the image to happen to be an algebra. An invertible depolarizing map has full matrix image but is not multiplicative. Closing an effect space under products requires an independently justified implementation/access prescription. **D/O**

A time slice is an access/dynamics statement: if every regional generator is generated by the slice's accessible windows, their von Neumann closures agree. A maximal antichain need not satisfy it. In the shift process, early rank levels are maximal antichains with fewer characteristic modes than the central level. Under time-slice completion the algebra assignment is consequently noninjective on arbitrary subsets. On a selected causally complete region class, factoriality, nontrivial local content and the separation condition “\(R_1\not\subset R_2\) admits a nontrivial \(K\subset R_1\) commuting with \(\mathcal A(R_2)\)” suffice for order reflection: algebra inclusion would otherwise put \(\mathcal A(K)\) in the factor center. These are sufficient conditions, not individually proved necessary.

## E4. Physical boundary data are independent

A boundary prescription must specify actual access, shared subsystem embeddings, comparison maps, gauge constraints, reference state and physical trace \(\tau_{\rm phys}\). Several constructions have different meanings:

| Construction | What it supplies |
|---|---|
| Literally shared quantum buses | One common noncommutative edge algebra, with actual overlapping embeddings |
| Copied classical labels | A duplicated commuting record; not duplicated arbitrary quantum edge operators |
| Gauge-preserving local algebra | Operations preserving the constraint; it can have seam or charge centers |
| Auxiliary tensor-network bond | A contraction index until an access/entropy interpretation is established |
| Physical interface subsystem | Its own material subsystem entropy; not automatically vacuum entanglement between macroscopic banks |
| Extended Hilbert space | A specified entropy convention requiring an independently justified physical extension |

No-broadcasting prevents an isometric copying rule for a classical basis from supplying two independently accessible copies of a full noncommutative algebra. In WP17 the same buses are shared from the outset. Preserving the full shared two-bus algebra does **not** make arbitrary joint two-bus unitaries free: the service operations act at individual buses and hubs.

For a constrained code \(P\mathcal H\), \(a\mapsto P(a\otimes1)P\) need not be a homomorphism or have algebraic image. The constraint-preserving local algebra is instead \(\{a:[a\otimes1,P]=0\}\), represented on the code. A physical ambient slot partial trace is a distinct, well-defined extension. In WP17 the seam completion sets determine the actual matrix blocks; the diagonal reference makes the first entropy gradients of the block algebra and slot extension agree, although their entropies can differ on coherent states. These are material-interface facts, not gravitational entropy identifications. **D/R/O**

## E5. What is and is not obtained

Commuting full type-I control factors that jointly generate \(B(\mathcal H)\) determine their tensor decomposition up to local frames and named-factor permutations. A bare state and Hamiltonian generally do not: a unitary preserving those global data but moving the subsystem presentation is a precise obstruction. Supplying physical controls resolves the conditional reconstruction problem, not their universal selection.

A locally finite order with a finite open interval and the stated interval topology cannot be a positive-dimensional manifold if that topology is \(T_1\): subtract the other finitely many closed points to obtain an isolated open singleton. This does not classify every topology or rule out a continuum scaling limit. Causal-order uniqueness theorems compare already existing suitably regular distinguishing spacetimes; they do not prove manifold existence. In (1+1), independent increasing null-coordinate homeomorphisms can be nonsmooth. Clocks, volume and metric scale require independent data.

WP14 is the actual same-process (1+1) shift realization with supplied component-resolved quasifree reference, declared dual-rail/collective neutral access and independently specified line service. WP-M's bosonic current net is a supplied continuum comparison. WP17 realizes a connected material interface and conditional statistical transfer. None inherits a higher-dimensional relativistic geometry or gravitational normalization from the others. No completed WP18 or WP-M3 directory was present in the final baseline.
