# WP7A — Foundations and axioms

28 November 2026. The manuscript is [manuscripts/foundations/Quantum_Relational_Theory_Foundations.pdf](../../../manuscripts/foundations/Quantum_Relational_Theory_Foundations.pdf), §2 ([source](../../../manuscripts/foundations/sections/02_foundations.tex)).

**Status labels**

| Label | Meaning |
|---|---|
| [P] | Proved here; no priority claimed |
| [L] | Cited literature |
| [N] | Reproduced numerically in `research-history/experiments/07-continuum/` |
| [C] | Conjecture |
| [A] | Assumption |

## A1. Primitive structure

𝔔 = (𝒜, ω, 𝒯, ∘; ℛ, ℐ), with an optional cost C.

| Component | Primitive? | Content |
|---|---|---|
| 𝒜 | yes | Unital C\*-algebra of observables (von Neumann algebra when normality matters) |
| ω | yes | Reference preparation state |
| 𝒯 | yes | UCP processes in the Heisenberg picture: channels, unitaries, *-endomorphisms |
| ∘ | yes | Associative partial sequential composition with identities; defines *process order* |
| ℛ | **yes** | Interface data: input and output ports (commuting, independent subalgebras) and their incidence |
| ℐ | yes | Admissible instruments (port ⊗ ancilla), preparations, readouts, retention rule |
| C | optional | Cost: norm, success probability, energy, protocol length |
| Output windows, influence relation, causal order, records, modular data | **derived** | Manuscript §3, §5, §6 |

The interface data ℛ are listed as primitive *because they cannot be derived*. Theorem 4.1 of the manuscript shows that no selection rule covariant under isomorphisms of (ω, U) can output a nontrivial tensor-product interface when U has nondegenerate spectrum. This is stated openly in the manuscript, not hidden.

The optional resource structure C enters only through the cost bounds (Theorem 5.2) and the access discussion. No algebraic result depends on it.

## A2. Axioms

These form a staged sufficient set. **Neither minimality nor full independence is claimed.** Independence is asserted only where a counterexample is given.

### Q1 — Operational quantum consistency

- **Formulation.** Positive normalised states, UCP processes, CP instruments with unital sum.
- **Motivation.** Reproducible statistics.
- **Assumed.** Quantum (algebraic) state space; GPT alternatives are possible.
- **Consequences.** GNS, Stinespring and the multiplicative domain.
- **Counterexample to the weaker form "positive maps".** Transposition is not ancilla-extendable, and Theorem 3.7 quantifies over ancillas.

### Q2 — Sequential composition and process order

- **Formulation.** (𝒯, ∘) is a category.
- **Motivation.** Experiments are sequences.
- **Consequences.** Combs and networks are well defined, and windows are defined relative to composites.
- **Process order ≠ physical time.** The same composite can be realised with arbitrary step durations, and the statistics are unchanged.

### Q3 — Interface axiom

- **Formulation.** Ports commute and are operationally independent (product preparations and joint readout are admissible). ⊗ means operational independence, not spatial separation.
- **Motivation.** Independent laboratories, detectors and registers (Zanardi; Zanardi–Lidar–Lloyd).
- **Consequences.** Windows, influence and causal order become definable.
- **Relation to the other axioms.** Not implied by Q1, Q2, Q4, Q5, Q6 together with (𝒜, ω, 𝒯); this is Theorem 4.1 [P].
- **Counterexamples to weaker forms.**
  - Commuting algebras with a nontrivial common centre do not admit arbitrary product preparations.
  - Spectrum-only selection fails (binary encoding; Theorem 4.1 and Table 3).

### Q4 — Admissible interventions and resources

- **Formulation.** By default the *complete class*: every instrument on port ⊗ any finite ancilla, and every background (including entangled ones).
- **Consequences.** Influence is well defined and falsifiable.
- **Counterexample to the weaker form "fixed maximally mixed background".** CNOT (Proposition 3.8) [P,N]. This corrects the WP4 error.

### Q5 — Retention and access

- **Formulation.** Declared retained registers, with full coherent access or restricted effects.
- **Consequences.** Windows are algebras under full access and operator systems under restricted access (Theorem 3.4(ix), Proposition 3.5).
- **Independence from Q3.** The same ports with different retention give different structures [P,N].

### Q6 — Causal consistency

- **Formulation.** Composites are causally ordered combs; terminality holds.
- **Consequences.** History consistency, and no signalling from the future.
- **Relation.** Process matrices satisfy Q1 locally but violate Q6, so Q6 is a restriction.

### Q7 — Controlled continuum regime (optional)

- **Formulation.** Declared regulated family, comparison maps, convergence topology and observables.
- **Counterexample to a weaker form.** Fitted spectra or correlators do not control modular generators, entropies or determinants.

**Dependencies.**

- Q5 presupposes Q3.
- Q4's influence presupposes Q3.
- Q6 presupposes Q2.
- Q7 is used only in §6.

## A3. Locality notions (Definitions 2.2–2.4) and their separation (Proposition 2.5 [P])

The three notions are defined separately:

- **Operational locality.** Interventions act within ports, commute across ports, and can be read out jointly.
- **Causal locality on a graph Γ with radius r.** One-step influence occurs only within Γ-distance r.
- **Geometric locality.** Influence embeds into the causal relation of a Lorentzian metric, with a common cone for all species and calibrated clocks.

None implies the next:

1. **Operational ⇏ causal.** A Haar unitary on qubit ports has complete influence.
2. **Causal ⇏ geometric.** Two walks with speeds 1 and 2 are causally local with radius 2, yet have no common cone.
3. **Influence graph ≠ decomposition graph.** A circuit followed by its inverse has no influence.

## A4. Representation covariance and gauge (Definition 2.6, Proposition 2.7 [P])

- **Isomorphism.** A *-isomorphism that preserves the state, intertwines processes, maps ports to ports and maps admissible interventions (with their costs) to admissible interventions.
- **Gauge.** A change of decomposition β is gauge exactly when it extends to an automorphism (ωβ = ω and βT = Tβ). Then every admissible experiment has unchanged statistics.
- If any admissible experiment changes, the change of decomposition is physical.

Theorem 4.1 identifies the commutant gauge group G of a single dynamics. G-equivalent interfaces are indistinguishable given (ω, U). They become distinguishable once held-out dynamics or non-invariant preparations are admitted, and those data are themselves interface information.

## A5. Decisions

- Interfaces are kept as an explicit axiom (Q3), together with a proof that the weaker data are insufficient. This is the "acceptable partial closure" route of the brief.
- Process order and physical time are kept distinct throughout. Time calibration appears only as supplied structure (Dirac walk; collision limit).
- Parallel composition is operational independence, never spatial separation.
