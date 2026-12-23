# WP3A: Quantum relational dynamics

**Programme:** *From the Asymptotic Spectrum of Tensors to Emergent Spacetime*. **Date:** 27 Nov 2026.
**Code and data:** `../03-causal-rewriting/common/` (rewriting engine, causal-set tools), `../03-causal-rewriting/A/` (`confluence.py`, `causal_spacetime.py`) and `A/results/*.json`.
**Claim labels:** **[T]** theorem with proof, **[PS]** proof sketch, **[C]** conjecture, **[N]** numerical observation, **[I]** interpretation, **[L]** reproduces known literature.

---

## 0. Summary

- **Q1, partial answer.**
  - A quantum relational rewriting theory *can* have exactly order-independent quantum amplitudes for overlapping, non-commuting, entangling events, with no external time. Exact examples: braid rewriting with the Kauffman–Lomonaco Bell-braid matrix, and Fibonacci F-move rewriting. Order dependence is ≤ 5·10⁻¹⁶ against 9.2 for a Haar control **[N]**. In both cases the consistency conditions are known algebraic identities (Yang–Baxter, pentagon) **[L]**, and they are *rigid*: isolated solutions **[N]**.
  - The expanding rule that gave the WP2 geometry is **not** confluent. 14% of critical pairs fail to rejoin within two steps, and the multiway graph branches as 1 → 3 → 17 → 148 states **[N]**. WP2's "statistical stability" therefore does not upgrade to causal invariance.
- **A causal partial order arises from composition alone.** Equivalent histories are Mazurkiewicz traces and are counted once **[T, L]**.
- **Emergent causal spacetime (A4).**
  - Spatial dimension is robust across foliations (2.12–2.19 for the WP2 rule) **[N]**.
  - **The causal order is not that of a 2+1-dimensional Lorentzian manifold.** Its Myrheim–Meyer dimension is 1.90, while the estimator is calibrated at 2.00 and 3.05 on 2D and 3D sprinklings. Its interval abundances grow with interval size, unlike any sprinkling **[N]**.
- **The WP2 "hyperbolic bulk" claim is withdrawn.** History Gromov δ (3 → 3.5) is indistinguishable from a random 3-regular expander. Logarithmic history distances are reproduced by a *non-local*, growth-matched branching control. Hyperbolicity is not established **[N]**.
- **Overall verdict.** None of the relational models studied admits a justified effective Lorentzian spacetime interpretation at accessible sizes. The obstruction is identified: bounded in-degree of the dependency graph (two parents per event), which makes the order too sparse. Models that would cure it are proposed in §6.

---

## 1. Framework (A1)

### 1.1 Objects

- **Configuration:** a finite directed multigraph or hypergraph 𝒢 (relations between abstract elements; no coordinates, no metric).
- **Rule:** r = (L → R), a pair of relation patterns. Variables in R not occurring in L are fresh elements.
- **Event:** e = (r, match). It consumes relations in(e) and produces relations out(e).
- **Dependency:** e₁ ≺ e₂ iff some relation produced by e₁ is consumed by e₂; the transitive closure is the **causal order**. *No time parameter enters.* Time functions are linear extensions (foliations), and proper time is longest-chain length.
- **Event tensor:** each relation carries a space V; each event a linear map T_e: V^{⊗|in(e)|} → V^{⊗|out(e)|}.
- **History:** a finite set of events closed under dependency (a causal-graph prefix). Its amplitude A(𝓗) is the contraction of the event tensors along consumed/produced relations: a tensor network whose graph is the causal graph plus open legs.

### 1.2 What kind of maps?

| Choice | Normalisation | Variable degrees of freedom | Comment |
|---|---|---|---|
| unitary (|in| = |out|) | automatic | no growth | circuits; fixed format, so Theorem A applies to continuous families of gates |
| **isometric** (|in| ≤ |out|) | ‖A(𝓗)ψ‖ = ‖ψ‖ for each history | natural: relations are created | used in WP3C; growing format |
| completely positive | trace-preserving if each event is | natural | needed for coarse-graining or open subsystems; loses pure-state amplitudes |
| general linear (SLOCC-like) | none | yes | the [EG] restriction preorder lives here; no probabilistic interpretation |

**[I]** Isometries are the minimal choice compatible with growth and a probabilistic reading. A *more fundamental principle* replacing unitarity is not derivable from the composition structure alone: the composition laws are those of a monoidal category, and positivity or norm structure must be added.

### 1.3 Equivalent histories and overcounting

> **[T, L] Trace invariance.** If e and e′ act on disjoint relation sets, then T_e and T_{e′} act on different tensor factors and commute. Two linear orderings of the same causal graph that differ by swapping adjacent independent events therefore give the same A(𝓗). The equivalence classes are exactly the Mazurkiewicz traces of the dependence alphabet, and each has a canonical Cartier–Foata normal form.

Consequently the physically distinct alternatives are **causal graphs, not sequences**. Summing over foliations of one causal graph would overcount by the number of linear extensions, which is a gauge redundancy. Gauge copies are identified by passing to the trace (Foata normal form). *Branch-like* alternatives (incompatible matches competing for the same relation) are genuinely distinct histories.

### 1.4 Amplitudes for distinct alternatives

**Option (a): confluent (causal-invariant) systems.** All branches reconverge, and if the amplitudes agree on reconvergence (§2) the final amplitude is unique. There is no sum over histories, and the "multiway" structure is pure gauge. Normalisation is inherited from the event maps.

**Option (b): non-confluent systems.** Branches end in different configurations, so a quantum multiway state lives on ⊕_𝒢 V^{⊗E(𝒢)}. Unitarity of the *global* step requires branch amplitudes c_b with Σ|c_b|² = 1 on orthogonal configurations. Those amplitudes are new data, not fixed by the event tensors. Born probabilities then attach to configurations (relational outcomes). **[I]** This is where an effective "Hamiltonian" could emerge, as the generator of the branch weights. Nothing in the composition structure fixes it.

**Causal order from composition [T].** The dependency relation is defined by which outputs feed which inputs. It is a strict partial order by construction (acyclic because every event consumes existing relations), and it is invariant under trace equivalence. No external time is required.

---

## 2. Quantum confluence and discrete covariance (A2)

### 2.1 Five distinct notions

1. **Independent-event commutativity:** automatic for disjoint supports (§1.3).
2. **Classical confluence** (Church–Rosser): critical pairs of overlapping matches rejoin.
3. **Causal-graph isomorphism** (Wolfram/Gorard "causal invariance"): the causal graphs of all evolutions are eventually isomorphic.
4. **Quantum consistency:** for every critical pair, the composed event tensors along the two joining paths are *equal*, not merely the configurations.
5. **Physical equivalence under foliation change:** observables computed in different linear extensions agree. This follows from 1 within one trace, and from 4 across branches.

The logical relations are 4 ⇒ 2 for the supports, 2 ⇏ 4, and 3 ⇏ 4. Notion 4 is a set of polynomial equations on the event tensors.

### 2.2 Explicit consistency conditions

- **Overlapping transpositions** (sorting rewriting ba → ab on strands). The critical pair s_i s_{i+1} s_i vs s_{i+1} s_i s_{i+1} requires R̂_i R̂_{i+1} R̂_i = R̂_{i+1} R̂_i R̂_{i+1}: the braid (Yang–Baxter) relation **[L]**. With far commutativity and Matsumoto's theorem, any two rewriting orders reaching the same permutation give the same amplitude **[PS]** (Newman's lemma applies because sorting terminates).
- **F-moves on fusion trees** (2–2 moves on trivalent spin-network-like graphs). The critical overlap is the pentagon. Path independence is Mac Lane coherence, so the pentagon equation is the full quantum-consistency condition **[L]**.
- **Higher-dimensional rewriting** (Pachner moves). Consistency conditions are the 2–3 and 1–4 identities of state sums (Turaev–Viro type) **[L]**. Not computed here.

### 2.3 Numerical results (`confluence.py`)

| Event tensor | Braid residual | Neighbour commutator | Entangling power | Max order-dependence over rewriting orders (n = 5) |
|---|---|---|---|---|
| Bell-braid B | 1.3·10⁻¹⁶ | 2.83 | 0.206 (max 2/9) | **4.8·10⁻¹⁶** |
| Haar U (control) | 4.62 | 3.71 | 0.167 | 9.25 |

- The Fibonacci pentagon residual is 1.1·10⁻¹⁶.
- **Rigidity:** for the one-parameter unitary deformation of F^{τττ}_τ, the residual is 1.86, 0.92, 0.31, 0.013 and 0.26 at θ = 0.2, 0.6, 0.8, 0.9 and 1.0. It vanishes only at θ* = arccos(1/φ) = 0.9046 **[N]**, consistent with Ocneanu rigidity **[L]**.

**Answer to "construct a nontrivial exact example".** The Bell-braid rewriting system is exactly quantum-confluent with overlapping, non-commuting, near-maximally entangling events. Its limitations are a fixed format (no growth) and integrability. WP3C shows that integrability prevents the generic, min-cut-saturating entanglement needed for RT-like behaviour: a genuine tension between consistency and holography-like genericity.

### 2.4 The WP2 expanding rule is not confluent

`confluence.py` explores the multiway system to depth 4, identifying states up to isomorphism with Weisfeiler–Lehman hashes, which is approximate and errs toward false joins.
- **WP2 rule:** of 150 critical pairs, 86% rejoin within 2 steps; distinct states per step are 1, 1, 3, 17, 148.
- **Alternative star rule:** 77% rejoin within 2 steps.

**[N]** Neither is locally confluent at this depth, so exact causal invariance fails or is at best "eventual" in Gorard's limiting sense, which is untested. **If exact confluence is too restrictive**, the statistical route remains: WP2's update-order stability of the dimension, and here foliation stability (§4). This gives *approximate discrete covariance of coarse observables only*.

---

## 3. Model comparison (A3)

| Model | Assumed at initialisation | Obtained from dynamics |
|---|---|---|
| Wolfram-2d (WP2 rule) | rule, seed {{0,0},{0,0}}, maximal updating | spatial d ≈ 2.16 (foliation-robust); causal order with MM ≈ 1.90; no confluence |
| alt-star rule | rule, seed | spatial d ≈ 2.25–2.47 (more foliation-dependent); MM ≈ 1.92 |
| alt-path rule | rule, seed (triangle) | fragmented spatial graph (no stable ball dimension); MM ≈ 2.07 but chain-dimension 5.1 (inconsistent) |
| tree rule | rule | exponential (tree) slices, ball "dimension" 3.0–3.3 (meaningless); causal order is a forest (no intervals) |
| subdivision-1d | rule, triangle seed | d = 0.98 (1D, exact); causal forest |
| matter + geometry (B5) | two rules, token placement | local lapse response (WP3B) |
| brickwork circuit (quantum causal history) | lattice of gates (assumed 1+1 structure) | MM 1.71 (regular-lattice bias), chain-dim 2.15 |
| braid / F-move systems (quantum confluent) | strands or trees, fixed format | exact consistency; no growth, no geometry |
| transitive percolation (Rideout–Sorkin) | probability p | MM 2.62, chain-dim 3.49 (inconsistent; non-manifold, as known **[L]**) |
| non-local branching (control) | growth sizes only | MM 2.67, logarithmic distances |

**Robustness.** "2D-like" spatial dimension recurs for two different binary-pattern rules (2.16, about 2.3), but not for all rules. It is a property of a class, not universal. None of the models yields a causal order matching its spatial dimension plus one.

---

## 4. Emergent causal spacetime (A4)

`causal_spacetime.py` computes, on transitive closures, the following.

| | MM dim (median, IQR) | Chain dim | Interval abundance N₁…N₆ / N₀ | Spectral dim (links) | Spatial dim (final / random foliations) |
|---|---|---|---|---|---|
| **Mink 2D sprinkle** | 2.00 (1.96–2.06) | 1.83 | 0.84, 0.74, 0.68, 0.64, 0.60, 0.59 | 4.9 | – |
| **Mink 3D sprinkle** | 3.05 (2.86–3.17) | 2.35 | 0.57, 0.42, 0.34, 0.29, 0.25, 0.23 | 5.1 | – |
| **dS 2D sprinkle** | 1.94 | 1.57 | 0.83, 0.71, 0.64, … | 4.1 | – |
| **AdS 2D sprinkle** | 1.85 | 1.45 | 0.81, 0.73, 0.66, … | 4.2 | – |
| Wolfram-2d | 1.90 (1.77–2.02) | 2.18 | **1.16, 1.34, 1.25, 1.37, 1.06, 0.95** | 2.6 | 2.16 / 2.12–2.19 |
| alt-star | 1.92 | 2.41 | 1.14, 1.32, 1.23, … | 2.6 | 2.47 / 2.25–2.35 |
| transitive percolation | 2.62 | 3.49 | 2.06, 3.04, 3.45, … | 4.8 | – |
| non-local branching | 2.67 | 2.89 | 1.92, 3.40, 4.69, … | 3.8 | – |
| brickwork lattice | 1.71 | 2.15 | oscillating | 2.1 | – |

**Calibration.** MM is accurate on sprinklings (2.00 and 3.05). The longest-chain estimator is biased low by 10–20% at N = 1500 (1.83 and 2.35), so its readings carry that systematic error.

**Findings.**
- **[N] Foliation robustness of spatial structure.** Four random linear extensions cut at 60% of the events give spatial dimensions within ±2% (WP2 rule). Coarse spatial structure is approximately foliation independent: a statistical form of discrete covariance.
- **[N] Not manifold-like.** A 2+1-dimensional spacetime needs MM ≈ 3. The emergent orders give about 1.9, and their interval abundances *increase* with k (sprinklings decrease monotonically). The spectral dimension of the link graph (2.6) differs from all sprinklings (4–5). **[I]** The reason is structural: every event has exactly two parents, so the Hasse diagram has bounded in-degree. Poisson-manifold causal sets have unbounded, density-growing link numbers.
- **[N] Hyperbolicity not established.** For the undirected history graph δ_max = 3.0 → 3.5 as the diameter goes 12 → 15. Controls:
  - binary tree: δ = 0 (hyperbolic);
  - 2D grid: δ/diam = 0.34 (non-hyperbolic);
  - random 3-regular: δ = 3.5–4, δ/diam about 0.33 (expander, small-world).

  The history is statistically indistinguishable from the expander control at these sizes. The growth-matched *non-local* branching control also has short (logarithmic) distances, with diameter 9 against 16. **The WP2 logarithmic-distance observation is generic to exponential growth and does not indicate an AdS-like bulk.** Spatial slices have δ/diam of 0.32 → 0.25 (flat-like).
- **Controlled geometries.** dS and AdS sprinklings are distinguished from Minkowski by curvature estimators only marginally at N ≈ 3600 (WP3B §4). Interval statistics alone (table) do not separate them at N ≈ 760.

**Primary deliverable.** On current evidence, **none of the relational histories admits an effective Lorentzian spacetime interpretation**. Spatial structure is robust; causal structure is not manifold-like.

---

## 5. Unsuccessful approaches and their implications

- Exact confluence of growing Wolfram-type rules was not found; the rules tried are not locally confluent.
- Gromov-δ hyperbolicity cannot be decided at about 10³ events, because expander controls mimic it.
- The causal-set curvature estimator cannot be applied to bounded-in-degree histories (WP3B §4).

---

## 6. Recommendations

1. **Rules with unbounded causal in-degree.** For example, events that consume all relations of a local neighbourhood, or rewriting on hypergraphs whose hyperedge arity grows. Re-test MM-dimension consistency (MM = d_spatial + 1).
2. **Growing quantum-confluent systems.** Search for rewriting rules with growth whose critical pairs admit isometric solutions. Candidates are the triangulation 1–3/2–2 moves with Turaev–Viro data: consistent, but topological, so no local degrees of freedom. The open problem is to find a growing rule that is both consistent and non-topological.
3. **Sprinkling-like randomisation.** Poissonised event placement (random-order growth with locality) as a bridge between rewriting and causal sets.
