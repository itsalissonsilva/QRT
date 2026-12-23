# WP3D: Synthesis

**Date:** 27 Nov 2026. **Inputs:** `WP3A_quantum_relational_dynamics.md`, `WP3B_spectral_actions_discrete_gravity.md`, `WP3C_quantum_thermodynamic_consistency.md`. Code and data are in `../03-causal-rewriting/` (one folder per package; `D/` holds the WP2 audits).

---

## Consolidated executive summary

### 1. Strongest verified mathematical results

| Result | Status | Novelty |
|---|---|---|
| **Spectral Regge identity (3D).** The alternating sum of shared-label prices over a 3D simplicial complex with flat simplices equals (3D Euclidean Regge action + Hartle–Sorkin boundary term)/2π. Its stationary points are flat (Schläfli). | theorem; numerically exact to 10⁻¹³ | new as a statement about [EG] prices; the underlying piecewise-flat geometry is classical (Cheeger–Müller–Schrader, Hartle–Sorkin) |
| **Degree-1 homogeneity obstruction.** No linear combination of [EG] prices can equal a 4D Einstein–Hilbert, GHY or Regge action. | theorem (from [EG] Thm 1.1(3)) | elementary, but decisive for the programme |
| **Quotient holonomy law.** For small triangles in CP¹ = S³/U(1), δ_G = per/2 + Φ²/(4Σ_k d_k/r_k) + …, with Φ = Ω/2 the Bargmann phase. | derived; checked to 8·10⁻⁵ | new (WP2, now audited and generalised) |
| **Free-energy reading.** ⊕-additivity makes F_S a partition function over alternatives, with H = W·log F a free energy at temperature W(S). An e^{iS_spec} prescription has no basis in the axioms. | theorem (reformulation) | new framing |
| **Trace invariance and five-way distinction of confluence notions.** Gauge copies are Mazurkiewicz traces; quantum consistency is a polynomial system (Yang–Baxter, pentagon). | theorem / known | known ingredients, organised for this programme |
| **GHY correspondence, audited.** Valid only for convex hulls, unsubtracted, d = 3, Euclidean. | theorem | classical (Steiner, Hadwiger) |

### 2. Strongest numerical results

- **Exact quantum confluence with entangling, overlapping events.** Bell-braid rewriting has order dependence 5·10⁻¹⁶, against 9.2 for a Haar control. The Fibonacci pentagon is rigid: its unique solution is θ = arccos(1/φ).
- **Critical-chain benchmarks.** The BW modular state matches ρ_A with fidelity ≥ 0.99998. Modular-flowed correlators agree to within 0.003. The local Clausius relation δS = Σβδ⟨h⟩ holds to 0.7% (XX) and 9% (XXZ, N = 16). One IR velocity is shared by modular flow, collective modes and ground-state propagation, but not by T = ∞ fronts (WP2).
- **Rewriting histories with Haar isometries** produce entanglement S ≈ 0.84·mincut, universal across four states, with 7–9% held-out error.
- **Matter lapse.** Competition between a matter rule and the geometry rule slows local relational updating by 3–4%. The effect is species-independent and K-independent, with a linear global expansion deficit (about 8.5 events per token).
- **Foliation-robust spatial dimension** (about 2.16 ± 2%) in the WP2 rule.

### 3. Most important negative results

1. **Relational causal orders are not manifold-like.** The WP2 rule's causal order has Myrheim–Meyer dimension 1.90, while its spatial dimension is about 2.2 (a 2+1 manifold would give about 3). Interval abundances are anomalous. The cause is bounded in-degree of the dependency graph.
2. **The WP2 rule is not confluent** (86% of critical pairs rejoin within 2 steps; branching multiway graph).
3. **"Hyperbolic history bulk" (WP2) is withdrawn.** Gromov δ equals that of an expander control, and logarithmic distances are generic to exponential growth (a non-local control reproduces them).
4. **Confluence versus genericity.** Exactly confluent dynamics revives (entanglement returns to 0), while min-cut saturation needs generic, non-integrable tensors.
5. **Curvature estimators fail calibration at accessible sizes.** The causal-set estimator gets AdS wrong (+0.51 against −2 at N ≈ 3600). Ollivier–Ricci curvature at unit scale misses sphere and tree curvature. Both are uninterpretable on emergent histories.
6. **No discrete Einstein test is possible.** Emergent slices are not manifolds (7% of edges lie in two triangles; no cycle links), so there is no Regge reconstruction.
7. **No universal coupling to an independently defined energy.** The matter response tracks token number, not matter activity.
8. **Spectral prices cannot be 4D actions (Theorem H) or Lorentzian actions** (no Lorentzian [EG] theory).

### 4. Status of each consistency level

| Level | Status | Evidence |
|---|---|---|
| 0 Mathematical consistency | **partial** | exact confluence for fixed-format braid and F-move systems; isometric history amplitudes well defined; branch amplitudes for non-confluent growth *not fixed* |
| 1 Relational geometry | **achieved for a class of rules** | d ≈ 2.2 spatial, foliation-robust; not universal (tree, 1D and fragmented rules) |
| 2 Causal spacetime | **not achieved** | MM 1.9 ≠ d+1; non-manifold interval abundances |
| 3 Discrete covariance | **exact only without growth; statistical with growth** | growing rules not confluent |
| 4 Universal relativistic dynamics | **benchmarks only** | IR velocity universality in chains; emergent slice consistent to about 15–20%, estimator-limited |
| 5 Quantum geometric consistency | **partial** | min-cut-scaled entanglement (a ≈ 0.84); approximately local modular flow on the emergent slice (12.6% mismatch against 22% for the no-geometry control) |
| 6 Gravitational response | **initial** | universal local lapse effect; no T_μν |
| 7 Discrete Einstein dynamics | **only 3D Euclidean, with supplied structure** | Theorem R; Route I impossible for current models |
| 8 Holographic / thermodynamic | **benchmarks only** | Clausius and BW in chains; RT untestable; G_eff cross-check impossible |
| 9 Continuum gravitational theory | **not achieved** | – |

### 5. Assumed versus emergent structures

| Structure | C5 relational rewriting | C6+C7 modular / hydrodynamic | C3 spectral auxiliary |
|---|---|---|---|
| Time parameter | **emergent** (partial order from composition) | assumed (Hamiltonian t) | – |
| Causal order | **emergent**, but not manifold-like | assumed (Lieb–Robinson / IR light cone) | – |
| Spatial adjacency | **emergent** (relations) | assumed (lattice / couplings) or probe on emergent graph | supplied (placement) or quotient |
| Dimension | emergent (about 2.2, rule-dependent) | assumed | supplied |
| Tensor-product structure | assumed (one factor per relation) | assumed | – |
| Lorentz invariance | not obtained | **emergent in IR** (benchmarks) | none (Euclidean only) |
| Curvature | not measurable yet | – | emergent via holonomy (quotient); exact 3D Regge (Theorem R) |
| Gravitational dynamics | lapse response only | Clausius ingredients (benchmarks) | 3D vacuum Regge as stationary points |
| Quantum amplitudes | assumed event tensors (isometries); confluence constrains them | assumed Hamiltonian | none (spectral points are positive) |

### 6. What genuinely advances beyond the literature (cautiously)

- Linking [EG] prices to Regge calculus (Theorem R) and the degree-1 obstruction (Theorem H): new statements, though mathematically elementary given [EG] and Cheeger–Müller–Schrader.
- The holonomy law for quotient shared-label prices: new.
- The free-energy reading of spectral points: new framing.
- Diagnosing Wolfram-type causal graphs as non-manifold via Myrheim–Meyer and interval abundance, with the bounded-in-degree mechanism: to our knowledge not previously quantified for these rules.
- The confluence–genericity tension, demonstrated with braid revivals against isometric min-cut scaling: known ingredients, new relevance.
- The matter-competition lapse effect: a new toy observation.
- Everything else reproduces known physics (BW on lattices, random-circuit line tension, causal-set estimator behaviour, YBE and pentagon coherence), or audits it (Gorard).

### 7. Major unresolved obstructions

1. Manifold-likeness of relational causal orders.
2. Confluence (consistency) versus genericity (holography and chaos).
3. Branch amplitudes and normalisation for non-confluent growth.
4. Theorem H: no linear spectral route to 4D gravity; no Lorentzian spectral theory.
5. Calibrated curvature estimation at accessible sizes.
6. An independently defined, universally coupled stress-energy.
7. Independent area reconstruction: RT and G_eff cross-checks are currently impossible.

### 8. Ranking of subsequent directions (WP4)

| Rank | Direction | Why |
|---|---|---|
| 1 | **Manifold-like relational growth** (unbounded causal in-degree; Poissonised local growth); target MM = d_spatial + 1 | unlocks levels 2–8; failure would be decisive against rewriting-type ontologies |
| 2 | **Gauge-confluent, generic quantum rewriting** (consistency imposed only on spacelike / gauge overlaps; branch amplitudes for genuine alternatives) | resolves obstructions 2–3; needed for any quantum relational theory |
| 3 | **Matter-lapse programme** (conserved matter current; lapse-versus-distance profile; universality across rules) | the only gravitational-response signal found |
| 4 | **Modular / hydrodynamic consistency on emergent slices at scale** (Gaussian probes to 10⁴ sites; Clausius on emergent graphs) | extends level 4–5 evidence beyond lattices |
| 5 | **Spectral geometry as invariant and curvature probe** (quotient holonomy; 3D Regge identity; search for non-linear or Lorentzian extensions that evade Theorem H) | mathematically sound, gravitationally limited |
| 6 | Clifford-scale history simulations (power-law correlations; min-cut saturation at about 10³ qubits) | tests WP2 predictions left open |

---

## D1. Independent geometric reconstructions compared

| Reconstruction | Critical chain (benchmark) | Emergent spatial slice (WP2 rule) | Rewriting history |
|---|---|---|---|
| causal order | – | – | MM 1.90, not manifold-like |
| spectral / quotient | – | no flat placement exists | – |
| entanglement (min-cut, regional) | – | – | S ≈ 0.84·mincut |
| collective (probe IR velocity) | exact | 0.74–0.76 (±30% estimator systematics) | – |
| modular (BW) | v to 0.1–2%, full state | v_mod = 0.87, 12.6% mismatch | – |
| curvature | – | OR −0.125 (uncalibrated) | causal-set estimator uninterpretable |

**Common Lorentzian geometry: only in benchmarks.** On the emergent slice, modular and collective structure are mutually consistent to about 15–20%, which is weak evidence. There is no causal-geometry counterpart to compare with. **No model yet exhibits a sufficiently universal notion of spacetime.**

## D2. What spectral geometry is (best-supported interpretations)

| Interpretation | Verdict | Evidence |
|---|---|---|
| physical spatial metric | **not supported** | CAT(0) obstruction; lattice and loop failures (WP1) |
| auxiliary configuration-space / **quotient geometry** | **supported** | positive curvature and topology via quotients; holonomy-sensitive shared labels (WP2, audited) |
| geometric **action** | **supported only in 3D Euclidean** | Theorem R; excluded in 4D (Theorem H) and Lorentzian signature |
| boundary functional | supported (3D, unsubtracted) | GHY audit |
| invariant of transformations / histories | **supported** | rank and min-cut functionals; trace-invariant; escape Theorem A combinatorially only |
| collective thermodynamic quantity | supported as *free energy over alternatives* | ⊕-additivity |
| dual certificate | supported (WP1) | Strassen duality |

**Overall assessment.** Spectral geometry is mathematically rich and produces exact 3D Euclidean gravitational structure and curvature-sensitive invariants. **On current evidence it is not a route to 4D Lorentzian gravitational dynamics.** Its role should be treated as auxiliary: an invariant of histories and quotients, and a 3D Euclidean action. That changes only if a non-linear or Lorentzian extension evading Theorem H is found. We do not keep it central merely because it motivated the programme.

## D3. Fundamental-object selection

- **Histories modulo gauge** (traces of event-tensor networks) give the best combination of properties.
  - *Background independence:* no time, no space.
  - *An intrinsic causal order.*
  - *Combinatorial escape from Theorem A.*
  - *Boundary states* as derived objects.
- **States and observable algebras** are where the infrared thermodynamic and modular structure lives (C6+C7). In the history picture they are *boundary data* of histories.
- **Relational configurations** are cuts (antichain slices) of histories. **Tensor-product decompositions** are quotient data: the choice of factorisation is a gauge-like redundancy (WP2 §5).
- **Unifying candidate [C].** Event tensors are morphisms in a dagger (symmetric monoidal) category; histories are string diagrams. Causality is the requirement that discarding outputs commutes with composition, as in process theories (Coecke, Kissinger) and quantum causal histories (Markopoulou). States, algebras and configurations are then different representations of one structure, the category of histories, and a Hamiltonian would be an emergent generator of branch weights. WP4 should formalise this and ask whether the manifold-likeness and confluence–genericity obstructions are properties of the category or of particular rules.

---

## Audit of WP2's novel mathematical claims

| WP2 claim | Audit result |
|---|---|
| Quotient holonomy law δ_G = per/2 + Ω²/(16 per) | **Confirmed to leading order and generalised.** The exact law is per/2 + Φ²/(4Σd_k/r_k); the simple form is accurate to 0.25% for triangle sizes < 0.1 and about 6% at size 0.4. Φ = Ω/2 is confirmed to 10⁻¹⁶. |
| Prop. L (local multipartite resources inherit Cor. C) | **Valid with a correction.** Moats around different terminals must be shrunk by the resource diameter ε to prevent double crossings. The correction is O(ε) and vanishes in the dense limit. The WP2 numerical test remains inconclusive. |
| GHY identity W = (1/2π)∫tr K | **Correct but classical.** It holds only for convex hulls, unsubtracted, d = 3, Euclidean (WP3B §1). The "4G × action" phrasing needs the unsubtracted convention flagged. |
| "Generic tensors typically saturate the rank bound" | **Incorrect as stated.** Quantum max-flow can be strictly below min-cut (Cui et al. 2016). Saturation holds asymptotically or for large bond dimension; our two small examples happen to saturate. |
| Logarithmic history distance ⇒ hyperbolic / AdS-like bulk | **Withdrawn.** It is generic to exponential growth (non-local control), and Gromov δ matches an expander. |
| Update-order stability | **Confirmed statistically** (dimension ±2% across foliations). Exact causal invariance fails (non-confluence). |

---

## Answers to the four central questions

- **Q1.** *Yes, for fixed-format systems.* Exactly order-independent quantum amplitudes exist for overlapping, entangling events: braid and F-move rewriting. *Not yet for growing systems.* The growing rules tested are non-confluent, and confluent dynamics is integrable, which conflicts with generic entanglement. No external time is needed in either case.
- **Q2.** *Partly.* An intrinsic alternating spectral functional yields the exact 3D Euclidean Regge action, given flat simplices. Spectral quantities on histories are trace-invariant but combinatorial (blind to amplitudes), and **linear spectral functionals cannot give 4D actions**.
- **Q3.** *Not testable yet.* Emergent histories are not manifold-like, so discrete Einstein residuals are undefined. The only gravitational-like signal is a universal local lapse response to matter.
- **Q4.** *Only in calibrated benchmarks.* Causal, modular, entanglement and hydrodynamic reconstructions converge for critical chains. For relational models the causal reconstruction fails, and modular and collective agree only to about 15–20%. The gravitational coupling cannot yet be compared across routes.
