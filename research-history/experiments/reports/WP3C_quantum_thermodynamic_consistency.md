# WP3C: Quantum, relativistic and thermodynamic consistency

**Date:** 27 Nov 2026.
**Code:** `../03-causal-rewriting/C/` (`history_entanglement.py`, `scalar_probe.py`, `modular_first_law.py`), results in `C/results/`. Fixed-Hamiltonian chains are used **only as calibrated benchmarks**.
**Labels:** [T] theorem, [PS] proof sketch, [N] numerical, [I] interpretation, [L] known literature.

---

## 0. Summary

1. **History min-cuts versus actual entanglement [N].**
   - **Haar brickwork histories:** S/(log q · mincut) has mean 0.87, 0.88 and 0.89 for q = 2, 3, 4. At early times it rises with q (0.58 → 0.62 → 0.72), so saturation requires large local dimension [L: random-circuit "line tension"].
   - **Quantum-confluent (Bell-braid) histories:** they saturate the cut early but **disentangle completely** by t = 2L.
   - **Rewriting histories with Haar isometries:** S ≈ a·mincut with a = 0.82–0.85 across four independent states, and 7–9% held-out error. Copy isometries give S ≡ 0.

   **Consistency (confluence) and RT-like genericity are in tension.**
2. **Lorentz consistency with no prescribed space [N].**
   - The Bisognano–Wichmann (BW) structure of a free scalar *probe* degrades with geometric quality: entanglement-spectrum mismatch is 9–11% on lattices, 12.6% on the rewriting slice and 22% on a geometry-free random graph.
   - On the rewriting slice, the modular velocity (0.87) and the infrared wave velocity (0.74–0.76) agree to about 15%. The c_IR estimator itself has up to 30% systematic spread on lattices.

   This is preliminary, but no contradiction with a common limiting velocity is seen.
3. **Modular flow beyond spectrum gaps (critical-chain benchmark) [N].**
   - The full reduced state matches the BW state (trace distance 5·10⁻⁴ for XX, 3·10⁻³ for XXZ; fidelity ≥ 0.99998).
   - BW reproduces modular-flowed correlators to within 0.003.
   - The **local first law / Clausius relation** δS = δ⟨K_BW⟩ = Σ β(x)δ⟨h_x⟩ holds to 0.7% (XX, N = 14) and 9% (XXZ, N = 16), but fails at N = 14 XXZ (ratio 2.5), where 33–57% of the perturbation sits in the entanglement-spectrum tail.
4. **RT / G_eff [N + obstruction].** Within one rewriting model, the fitted entropy-per-cut a = 0.84 ± 0.01 is universal across regions and independent states. But **no independently reconstructed geometric area exists** (WP3A/B), so this is *not* an RT test. Comparison with the B5 matter coupling is **not possible**: different, unrelated units and definitions.
5. **Thermodynamics.** The ingredients of Jacobson's argument (local equilibrium via BW, Unruh-type β(x), first law) are verified **only** in the critical-chain benchmark. Our relational histories lack the local Rindler horizons (no manifold-like causal order) to which they would apply.

---

## 1. Entanglement of relational histories (C1)

### 1.1 Assumptions behind S(A) ≈ log D · mincut

- **Upper bound (always) [T]:** log₂ rank ≤ mincut (WP2 Prop. A′), so S_vN ≤ mincut·log D.
- **Saturation needs genericity.** For random tensor networks with large bond dimension, Rényi entropies approach the min-cut [L: Hayden et al. 2016].
  - For *fixed* small D, even the generic **rank** can be strictly below D^{mincut}: quantum max-flow < min-cut [L: Cui, Freedman, Sattath, Stong, Minton, *J. Math. Phys.* 2016, [arXiv:1508.04644](https://arxiv.org/abs/1508.04644)].
  - **This corrects WP2**, which said generic tensors "typically" saturate the rank bound. In two small test networks (`D/audit_wp2_claims.py`) we found saturation, but counterexamples exist in general.
- **Unitary dynamics** adds further structure (light cones, conservation laws), so saturation is not guaranteed.

### 1.2 Results

**Brickwork (1+1) histories** (product initial state; contiguous regions, all depths up to 2L):

| Event tensor | Mean S/(log q · mincut) | Median | Early times (t ≤ 3) | Late-time S/(a log q) |
|---|---|---|---|---|
| Haar, q = 2 (L = 12) | 0.87 | 0.94 | 0.58 | 0.97 |
| Haar, q = 3 (L = 8) | 0.88 | 0.96 | 0.62 | 0.97 |
| Haar, q = 4 (L = 6) | 0.89 | 0.94 | 0.72 | 0.96 |
| **Bell-braid (exactly confluent)**, q = 2 | 0.75 | 1.00 | 0.81 | **≈ 0 (complete revival)** |

**Rewriting histories** (WP2 rule, 9 events, 20 qubits, 60 random regions per state):

| Event tensors | a (train) | Test error | corr(S, mincut) | corr(S, \|A\|) | Fraction S ≥ 0.9·mincut |
|---|---|---|---|---|---|
| Haar isometries, 4 states | 0.820, 0.849, 0.837, 0.836 | 7–9% | 0.983–0.987 | 0.963–0.975 | 0.45–0.55 |
| copy isometries | 0 | – | – | – | 0 |

**Mutual information of pairs of final relations (Haar).**
- *By history distance:* 0.102 at 0 (24 pairs), 0.0108 at 1, 0.0017 at 2, 0.00048 at 3, roughly a factor 6–10 per step: **exponential decay in history distance**.
- *By spatial distance:* 0.021 at 0, 0.018 at 1, 0.012 at 2.
- **The power-law prediction cannot be tested at 20 qubits**, because the spatial range is 0–2. This is an explicit obstruction. Testing it needs stabilizer (Clifford) event tensors at about 10³ qubits, or tensor-network methods.

**Interpretation [I].**
- Min-cut scaling is approximately realised by *generic* isometric histories, with an O(1) factor a ≈ 0.84 at D = 2. That factor is the finite-D "line tension" correction, and it approaches 1 only as D → ∞.
- Exactly confluent (integrable) dynamics does *not* produce stable min-cut entanglement: it revives.
- Since quantum confluence (WP3A) and RT-like generic entanglement pull in opposite directions, a viable model must have **consistency on gauge copies but genericity across physically distinct alternatives**. That narrows the search to non-integrable growth rules whose confluence acts only on independent or gauge-related overlaps.

---

## 2. Emergent Lorentzian structure without a prescribed space (C2)

**Probe.** A free scalar on the emergent graph, d²φ/dt² = −(L + m²)φ, i.e. the hydrodynamic wave equation on the relational structure. This is a *test field*, not fundamental dynamics. Velocities:
- **v_mod:** fit of the 12 lowest modular energies of a graph ball to the Casini–Huerta–Myers/BW ansatz β(r) = (2π/v)(R_e² − r²)/(2R_e), with r the graph distance.
- **c_IR:** rising-edge (half-maximum) velocity of a low-pass-filtered retarded signal. The older peak estimator is shown in brackets.
- **c_front:** 10⁻³-threshold arrival velocity.

| Graph | BW mismatch (graph metric) | v_mod | c_IR (alt. estimator) | c_front | Exact IR c |
|---|---|---|---|---|---|
| square lattice 31² | 11.1% | 1.11 (Euclidean metric: 1.07, 10.0%) | 1.45 (1.12) | 1.59 | 1 |
| triangular lattice | 8.9% | 1.25 (Euclidean: 1.70, 10.6%) | 1.20 (failed) | 1.58 | √1.5 = 1.22 |
| **Wolfram-2d slice** | **12.6%** | **0.87** | **0.76 (0.74)** | 1.33 | unknown |
| random 3-regular (no geometry) | 22.1% | 0.71 | 0.64 | 1.39 | – |

**Findings.**
1. **[N] BW-type local modular structure is graded by geometric quality.** The emergent slice (12.6%) sits close to lattices (9–11%) and far from the no-geometry control (22%).
2. **[N] Velocities.** v_mod agrees with the exact IR velocity on the triangular lattice (1.25 against 1.22), and with c_IR on the emergent slice to about 15%. **The c_IR estimators disagree by up to 30%** (square lattice), so velocity agreement better than about 20% cannot be claimed.
3. **[N] Fronts.** c_front exceeds c_IR everywhere (1.3–1.6), consistent with WP2: UV fronts ≠ IR light cone. Lattice wave equations have exponentially small superluminal tails, so threshold fronts are not microcausal light cones. *Finite propagation speed is not Lorentz covariance.*
4. **Not tested** (explicit obstruction): boost symmetry of correlation functions; universality across excitation species (only one probe); update-order independence of the probe (one slice); infrared suppression of Lorentz-violating terms (needs much larger N).

---

## 3. Modular flow and horizon thermodynamics (C3)

**Benchmark.** Critical XXZ chains (open, N = 14, 16; half-chain A), with
K_BW = (1/v)Σ_b s_b h_b and s_b = 2L(cos(πx_b/L) − cos(πx_c/L))/sin(πx_c/L).

| | v_BW | Trace distance ρ_A vs ρ_BW | Fidelity | Max \|ΔC(s)\| (modular-flowed ⟨Z Z⟩, s ≤ 0.4) | First-law ratio δS/δ⟨K_BW⟩ (local bond excitation) | Weight of δρ on p < 10⁻⁸ |
|---|---|---|---|---|---|---|
| XX, N = 14 | 3.975 | 5.5·10⁻⁴ | 0.999996 | 0.003 | **0.993** | 36% |
| XXZ Δ = 0.5, N = 14 | 5.127 | 3.2·10⁻³ | 0.999986 | 0.003 | 2.47 | 33% |
| XXZ Δ = 0.5, N = 16 | 5.160 | 2.8·10⁻³ | 0.999989 | 0.001 | **1.088** | 57% |

**Findings.**
- **[N]** BW describes the full reduced state and its modular dynamics on observables, not just spectrum gaps.
- **[N]** The **local Clausius relation** δS = Σ_x β(x)δ⟨h_x⟩ (δQ = TδS with T(x) = 1/β(x) = v/(2π·dist) near the cut) holds within 1% (XX) and 9% (XXZ, N = 16). It is UV-sensitive when the perturbation populates the entanglement-spectrum tail.
- For the excited-state mixing test the first-order δS vanishes identically (selection rule), so it is uninformative.
- **Unruh form [I].** β(x) ≈ (2π/v)·d near the cut gives T = v/(2πd) = ħa/(2πck_B), with a = v²/d and c = v. This is the BW–Unruh correspondence [L]. The new content is only its quantitative confirmation in these benchmarks.
- **Identities versus dynamics.** δS = δ⟨K⟩ with the *exact* K is an identity for any ρ [T]. The physics is in K ≈ K_BW: locality plus the Unruh profile, which is a dynamical property of the Lorentz-invariant IR.
- **Horizons in WP3A histories.** None exist. Local Rindler wedges need a manifold-like causal order, which is absent. The thermodynamic relations cannot yet be applied to the relational models.

---

## 4. Ryu–Takayanagi and holographic consistency (C4)

- **What was done:** within rewriting histories, S = a·mincut with a fitted on half the regions predicts the other half to 7–9%, and a = 0.84 ± 0.01 is universal across four independent states.
- **Why this is not an RT test.** A min-cut in the history network is not an independently reconstructed extremal surface. The history network has no manifold-like geometry (WP3A §4), so no area functional exists to compare against. Using min-cuts as "areas" and then checking entropy against them would be circular with the history construction.
- **G_eff comparison with B5:** impossible as things stand. The B5 response (events per token) and the RT-type coefficient (bits per cut link) have no common unit or bridge. **Explicit obstruction.**
- **HRT (covariant):** not attempted; it needs a Lorentzian bulk geometry.

---

## 5. Hydrodynamic and thermodynamic limits (C5)

- **Effective metric.** The scalar probe's wave equation ∂_μ(f^{μν}∂_νφ) = 0 on the graph defines the hydrodynamic metric through the graph Laplacian. Its modular flow is approximately local and boost-like in the graph-distance metric (§2). For the triangular lattice the graph metric outperforms the Euclidean embedding as the "modular metric" (8.9% against 10.6% mismatch), and the velocity matches the exact IR value. **[I]** The relational (graph) metric is the one the probe's modular flow selects. That is the right direction for emergence, but on lattices only.
- **Comparison with causal (WP3A) and curvature (WP3B) geometries:** not possible. The causal order is not manifold-like, and curvature estimators are uncalibrated on histories.
- **Jacobson conditions, microscopically:**
  - *heat flux* = δ⟨K_BW⟩ = Σβδ⟨h⟩;
  - *horizon entropy* = δS of a Rindler region;
  - *local equilibrium* = K ≈ K_BW (verified in benchmarks).

  The remaining assumptions are the entropy–area relation and the existence of local causal horizons everywhere. Both are **untested in relational models** and must not be imposed.
- **Dissipation.** The N = 14 XXZ failure, where perturbations populate high entanglement energies, is the kind of departure from local equilibrium that would yield corrections to Einstein dynamics. Its origin is the UV tail, not hydrodynamic entropy production.
