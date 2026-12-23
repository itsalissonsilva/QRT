# WP7G — Final synthesis and open problems

28 November 2026. This is the culmination of WP1–WP7.

**Primary deliverable:** [manuscripts/foundations/Quantum_Relational_Theory_Foundations.pdf](../../../manuscripts/foundations/Quantum_Relational_Theory_Foundations.pdf) (33 pages), with its [supplement](../../../manuscripts/supplements/Quantum_Relational_Theory_Foundations_Supplement.pdf).

**Reproducibility:** [research-history/experiments/07-continuum/](../07-continuum/README.md), 17 tests passing. The result ledger is [research-history/experiments/07-continuum/RESULT_LEDGER.md](../07-continuum/RESULT_LEDGER.md).

**Nothing has been submitted, and no journal has been contacted.**

## G1. Final theory structure and theorem dependencies

```
Q1 (quantum consistency) ── Q2 (process order) ── Q6 (causal consistency)
        │                                   │
        └──── Q3 (interfaces) ── Q4 (interventions) ── Q5 (retention)
                   │                    │                   │
     Thm 4.1 (Q3 not derivable)   Thm 3.7 / Prop 3.9   Thm 3.4, Prop 3.5
                   │                    │                   │
          Conj 4.2 (families)     causal order (§6.1) ── windows lattice
                                        │                   │
                              Thm 6.2 (Dirac; supplied     Lemma 3.3 ──► Thm 3.4(x)
                               cells + Q7)                  │
                                        │            Thm 5.1 ─► Thm 5.2, Prop 5.3, Thm 5.4
                              Prop 6.3/6.4, Thm 6.5         │
                              (universality: L4 open)   §6.4 modular test (conditional)
                                                            │
                                                  §7 gravity benchmark (L5 open)
```

## G2. Answers to Q1–Q12

**Q1. What exactly is quantum relational theory, as formulated here?**
It is an operational framework 𝔔 = (𝒜, ω, 𝒯, ∘; ℛ, ℐ). Observable algebras, states and composable CP processes are equipped with declared interfaces and an admissible intervention and retention class. The physically meaningful relations are *derived* from these: output windows, influence, causal order, records and access costs. It is a framework for locality, not a new dynamical theory.

**Q2. What are its primitive assumptions?**
The axioms Q1–Q6, with Q7 optional:

- quantum operational consistency;
- sequential composition (process order, not time);
- interfaces (operational independence, not spatial separation);
- a complete intervention class with optional costs;
- retention and access;
- causal ordering of composites;
- a declared continuum regime where used.

The interfaces are primitive *by theorem*: they cannot be derived from (ω, U).

**Q3. What is the precise definition of locality through quantum information flow?**
Input port i influences output port j iff some ancilla-assisted intervention at i, with some background, changes j's statistics. This holds iff the output window of j fails to commute with the input algebra of i (Theorem 3.7). The quantitative strength satisfies κ ≤ S ≤ (9/2)κ. On this basis:

- *causal locality* means that influence is confined to a graph neighbourhood;
- *operational locality* means that interventions act within ports, commute across ports and can be read out jointly.

**Q4. Which structures and relations are derived?**

- Window algebras with isotony, intersections, joins, commutation and relative commutants.
- History consistency, covariance and state independence.
- Operator systems under restricted access, dilation-independent at channel level.
- Absence of state-preserving expectations onto correlated windows.
- The influence relation and causal partial order.
- Records as abelian windows.
- Adjacency from port transition weights.
- Conditional cost bounds.

**Q5. What is genuinely new?**
Modestly (see WP7F F3):

- the primitive/derived separation, with three locality notions proved distinct;
- restricted-access and dilation-independence statements;
- the commutant-gauge insufficiency theorem, with the absence of a covariant selector and the family study;
- constant-one quantitative corollaries and the compactness gap.

The pullback construction, causality ⇔ commutation, the Takesaki obstruction, Dirac walks and RG universality are established and are cited.

**Q6. How does the theory distinguish operational locality from informational isolation?**
Isolation means exact equilibrium projection, i.e. a state-preserving conditional expectation. Theorem 5.1 shows it is incompatible with proper common-standard inclusions, and Theorems 5.2 and 5.4 quantify the cost. Operational locality instead uses windows, which remain correlated with their complement and admit no preserving expectation (Theorem 3.4(x)), yet are independently accessible under declared resources. Cyclicity, the split property and recovery are kept distinct.

**Q7. What are the strongest constructive models and falsifiable consequences?**
Models:

- the collision model, with exact windows, transmission and a controlled amplitude-damping limit;
- the record-plus-transmission hybrid;
- the Dirac walk, with a band error bound, held-out boosts and exact causal support;
- the one-loop Yukawa flow.

Falsifiable consequences:

- held-out influence predictions under selected interfaces;
- the fixed-background test fails, while the complete-class test succeeds;
- the velocity-mismatch law δ ∝ (log)^{−7/15} in the stated model;
- exact splitting in 1+1 Gaussian models;
- the conditional preparation-cost bounds.

**Q8. Under what conditions does the theory admit a relativistic continuum?**
When the following are supplied:

- interfaces with homogeneous finite-range dynamics on a lattice;
- a declared scaling (t = na, momentum band);
- a convergence topology (Q7).

Then a 1+1 Dirac causal continuum follows with explicit error ta|m|K. Background-independent selection of the lattice is *not* achieved.

**Q9. Which additional principles are required for universal Lorentzian geometry and physical time?**

1. A universal cone across species. Possible sources are shared marginal couplings (logarithmic, fine-tuning-prone) or an additional symmetry principle.
2. A calibration of process steps to clocks, with universal clock coupling (an equivalence-principle-type assumption, not derived).
3. Selected interfaces in a continuum field theory.
4. Optionally, a modular route requiring genuinely common-standard half-sided inclusions, which no selector has produced.

**Q10. How does it connect to gravitational effective actions, entropy and the asymptotic spectrum of tensors?**

- **Gravity.** Only through a benchmark on supplied geometry: induced G and conical entropy with matched regulator and contact terms. Six derivations are missing (WP7E E3).
- **Tensor spectrum.** It survives as auxiliary degree-one resource geometry, together with a 3D Regge identity. The 4D degree-two version has no quantum spectral interpretation, and the homogeneity and filtering obstructions apply.

There is no derived gravitational dynamics.

**Q11. What are the strongest remaining obstructions?**

1. Interface selection from global dynamics is impossible under covariance; families may suffice but are unproven, and search is hard.
2. Common standardness and type III are absent in all selected (non-supplied) structures.
3. Universal cones are only logarithmically attracted.
4. There is no independent geometry, so no G_response.
5. There is no single microscopic model combining selected interfaces, a continuum and universality.

**Q12. What is the precise contribution of the manuscript?**
A rigorous operational framework in which:

1. locality notions are separated and their non-implications proved;
2. output-window structures and influence are characterised with complete hypotheses and quantitative bounds;
3. the interface-selection gap is closed *negatively* for single dynamics (theorem), with a conditional positive picture for families (numerics and a conjecture);
4. the equilibrium-isolation route is quantitatively excluded;
5. the continuum and universality frontiers are mapped by controlled models.

It is a foundational and clarifying contribution, not a theory of emergent spacetime.

## G3. Division of results

| Class | Contents |
|---|---|
| **Established theory** (cited) | Takesaki / Accardi–Cecchini criterion; causality ⇔ commutation; observable-induced tensor-product structures; locality from the spectrum; HSMI, Borchers, BDFS; Reeh–Schlieder; split property; universal recovery; Dirac quantum walks; repeated-interaction limits; RG velocity attraction; induced gravity and conical entropy |
| **Constructive mathematical results** (proved here) | Theorem 3.4; Lemma 3.3; Proposition 3.5; Theorem 3.7; Propositions 3.8–3.9; Theorem 4.1 with Lemma A.1; Theorems 5.1, 5.2, 5.4 and Proposition 5.3; Theorem 6.2; Proposition 6.4; Theorem 6.5 (one loop); Proposition 2.5; Proposition 2.7 |
| **Demonstrated realisations** (reproduced) | Collision windows and transmission; operator system ≠ algebra; CNOT counterexample; interface-selection study; obstruction diagnostic; Dirac table and ports; universality flows |
| **Conditional extensions** | Family identifiability (Conjecture 4.2); universality under shared marginal couplings; modular reconstruction given HSMI; induced-gravity benchmark given geometry |
| **Unresolved questions** | Interfaces in QFT from detector couplings; non-logarithmic universality; a selected HSMI; L4/L5 spacetime; a unified microscopic model |

## G4. Milestones (cumulative)

| Milestone | Status |
|---|---|
| Operational subsystem and window structure | Achieved |
| Information-flow locality and influence | Achieved (with corrected intervention class) |
| Interface selection | Partially closed: axiom plus insufficiency theorem plus conditional family result |
| Modular compatibility | Not achieved; exact route obstructed |
| Lorentzian continuum | L3 on supplied cells; L4 open |
| Gravity | Benchmark only |

## G5. Deferred research problems (precise)

1. Prove or refute Conjecture 4.2, separating identifiability from hardness. A first step is an exact characterisation of the minimisers of C_F for m ≥ 3 on n = 3 or 4.
2. Interface selection in quasifree fields with detector couplings whose locality is not assumed. Test it against held-out detector responses.
3. Find a mechanism for universal cones beyond logarithmic RG attraction (symmetry, or strong coupling with an exponent bound), or prove a no-go.
4. Construct, or rule out, operational selectors yielding common-standard half-sided inclusions in a continuum limit, respecting Theorem 5.4.
5. Derive a curved fluctuation operator and stress response within one relational dynamics; only then compare G_action, G_entropy and G_response.
6. Close the source gaps (Bhat; Buchholz–Wichmann; Kähler–Wiesbrock) before any claim depends on them.
