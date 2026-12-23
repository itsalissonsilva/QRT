# WPM-A — Abstract quantum relational structures

28 November 2026. **Result:** a minimal, spacetime-free substrate for WP-M, with an explicit ledger of which components can be derived from the others and which must be supplied. It also gives a six-way classification of relational information, with counterexamples showing that no single kind of relation determines the rest. Allocation ≈15% (shared with B). Proofs are in [WPM_proofs.md](WPM_proofs.md); assumption labels refer to the [minimal-assumption ledger](ledgers/minimal_assumption_ledger.md).

## A1. The substrate

The core object is
\[
\mathfrak Q=(\mathcal A,\omega,\mathcal T,\circ;\mathscr R,\mathscr I).
\]
- \(\mathcal A\) is a family of operator algebras (C\(^*\) or W\(^*\)) attached to *interfaces*, the abstract ports where systems can be accessed.
- \(\omega\) is a state.
- \(\mathcal T\) consists of admissible transformations: normal unital CP maps between interface algebras, closed under sequential composition \(\circ\) and, where types allow, parallel composition \(\otimes\).
- \(\mathscr R\) is a resource relation, a preordered semiring of resource objects.
- \(\mathscr I\) is the class of admissible interventions (instruments).

The enriched operational formulation is
\[
\mathfrak O=(\mathcal C,\mathscr R,\mathcal A_{(-)},\iota,\omega,\mathscr I;\mathcal S,\nu).
\]
- \(\mathcal C\) is a (partial) symmetric monoidal process category whose objects are interface types.
- \(\mathcal A_{(-)}\) assigns observable algebras to interfaces and to operational regions (sets of events).
- \(\iota\) are the embeddings: injective normal unital *-homomorphisms.
- \(\mathcal S=(\mathcal S,\oplus,\otimes,\preceq)\) is a Strassen preordered semiring.
- \(\nu\) is the price-selection convention.

**Incidence versus geometry.** \(\mathfrak O\) contains *incidence and compositional data*: which interfaces compose, which events follow which in a process, which algebras embed in which. It contains no metric, manifold, light cone, wedge, diamond or volume. A geometric localization structure would be a map from events into a manifold with a Lorentzian metric. That structure appears only in conclusions: as a hypothesis in conditional theorems (E.4, labelled), or as an output (E.2, E.3, G.1, G.2). This distinction is kept in every report. Wherever a theorem uses a wedge, the wedge is either defined order-theoretically from the operational order or flagged as supplied incidence (see [D](WPM_D_general_modular_reconstruction.md) on BDFS and Kähler–Wiesbrock).

## A2. What can be derived from what

| Component | Derivable from | Status / obstruction |
|---|---|---|
| Regional states \(\omega|_{\mathcal A(R)}\) | \(\omega,\iota\) | Derived |
| Influence relation | \(\mathcal C,\mathscr I,\mathcal A_{(-)}\) (B.1–B.2) | Derived **relative to a declared intervention class**; changing the class changes the relation (B.2) |
| Partial order | Influence + supplied grading + relay condition (B.3) | Derived given grading; grading (arrow of time, acyclicity) supplied |
| Regional algebras | Retained unitary processes (C.1); channels give operator systems (C.2) | Derived for retained unitary processes; otherwise access must be declared |
| Modular data \(\Delta,J\) | \((\mathcal A(R),\omega)\) with \(\omega\) faithful/standard | Derived (Tomita–Takesaki) |
| Translation group, Möbius group, boosts | Modular data of specific configurations (D, E) | Derived under the hypotheses of E.2/E.3; not in general |
| Spectral prices | \(\mathcal S\) and \(\nu\) | \(\nu\) is **not** derivable from \(\mathcal A,\omega\) (control 20); F.2 shows covariance under a common symmetry is the bridge |
| Interfaces / tensor factorization | \((\mathcal A,\omega,H)\) | **Not derivable** (A.1 below) |
| Gauge group and access convention | — | Supplied (WP14 C6; D5) |
| Continuum/manifold phase | — | Supplied hypothesis; never a property of a locally finite order (B.6) |

**Proposition A.1 (interfaces are not determined by state and dynamics; retains WP7/WP15A).** Let \(\mathcal A=B(\mathcal H)\), \(\dim\mathcal H<\infty\), with density matrix \(\rho\) and Hamiltonian \(H\). For any unitary \(V\) commuting with \(\rho\) and \(H\), the decompositions \(\mathcal H=\mathcal H_1\otimes\mathcal H_2\) and \(V(\mathcal H_1\otimes\mathcal H_2)\) carry identical state-and-dynamics data. Generic such \(V\) (whenever \(\rho\) and \(H\) have a common degenerate eigenspace, or more generally when their commutant is not contained in the decomposition's stabilizer) do not preserve the subsystem algebras. Hence \((\mathcal A,\omega,H)\) does not select a subsystem decomposition. *Proof:* \(\operatorname{Ad}V\) is an automorphism fixing \(\rho\) and \(H\), and it maps \(B(\mathcal H_1)\otimes1\) to a different subalgebra unless \(V\) lies in that algebra's normalizer. Control-induced factorization (Zanardi–Lidar–Lloyd, inspected in WP15) is the operational resolution: interfaces come from the declared controls, i.e. from \(\mathscr I\) and \(\mathcal C\).

## A3. Classification of relational information

Six kinds of relation, what each retains, and what each loses:

| Relation | Mathematical object | Retains | Loses |
|---|---|---|---|
| 1. Entanglement/correlation | \(\omega\) on a declared bipartition; correlation functionals | Statistical dependence of declared subsystems | Dynamics, interventions, causal direction, the subsystem choice itself |
| 2. Resource conversion | Strassen preorder and asymptotic spectrum \(\Delta(\mathcal S)\) | Asymptotic convertibility under free operations; multipartite prices | Phases, symplectic form (WP12A), positions not encoded in resources, dynamics |
| 3. Operational transmission | Influence relation B.1 relative to \(\mathfrak G_i\) | Controllable signalling and its direction | The state (influence is state-independent), correlations, magnitude ordering of non-witnessed links |
| 4. Algebra inclusion | Diagram \(\{\mathcal A(R),\iota\}\) | Which observables are accessible where | State, modular data, metric |
| 5. Modular transformations | \(\Delta^{it}_R,J_R\), modular groups | State-and-algebra symmetry, KMS structure | Without a configuration theorem (D): any geometric meaning. The scalar spectrum alone loses \(\Delta\) itself (WP9/WP10C Petz counterexample) |
| 6. Symmetry / gauge | Group actions, fixed-point algebras | Redundancy of description; superselection | Charged-field localization information is reduced (D5) |

**Proposition A.2 (no single relation determines the others).** For each ordered pair \((X,Y)\) of distinct relations there are two systems with the same \(X\)-data and different \(Y\)-data. Representative witnesses (each elementary):
- (1⇏3) Same entangled state with dynamics \(\mathrm{id}\) or SWAP: correlations agree, influence differs.
- (3⇏1) Same channel, different input states.
- (4⇏5) Same inclusion \(M_2\otimes1\subset M_2\otimes M_2\) with vector states of different Schmidt spectra: \(\Delta\) differs.
- (5⇏4) The same modular operator \(\Delta=1\) arises for many different algebras (WP15B §B6: \(M\) and \(UMU^*\)).
- (5-scalar⇏5) The Petz family is one scalar spectral measure and does not determine \(\Delta\) (WP9/WP10C, dimensions 2 vs 3).
- (2⇏5) Two bipartite pure states of equal Schmidt rank \(r\) are restriction-equivalent (related by local invertible maps), so every spectral point agrees on them (\(F=r^{p}\)). Their reduced density matrices, and hence \(\Delta\), differ unless the Schmidt spectra coincide.
- (6⇏4) The fixed-point algebra and its ordinary commutant do not determine the charged localization (D.11, control 17).

Network representations (graphs of correlations, tensor networks, spin networks, process diagrams) present *subsets* of these data. They are therefore never taken as fundamental: a graph distance built from correlations fails the spectral four-point condition (control 19), and a correlation graph has no intervention direction.

## A4. Scope

The substrate is deliberately weak. Everything geometric in WP-M is either a theorem from \(\mathfrak O\) plus labelled hypotheses, or a labelled hypothesis. The [minimal-assumption ledger](ledgers/minimal_assumption_ledger.md) lists every hypothesis, says why it cannot be omitted, and gives an example that violates it.
