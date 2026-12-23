# WP2: Comparative exploration of microscopic frameworks

**Project:** *From the Asymptotic Spectrum of Tensors to Emergent Spacetime*
**Date:** 27 November 2026
**Builds on:** `WP1_Experiment1_report.md`. [EG] is OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors* (24 Nov 2026).
**Status:** Exploratory. Each framework received a preliminary analytical *and* numerical probe; none received a full investigation. Code and data: `../02-microscopic-models/` (one script per probe; outputs in `results/`).

---

## 0. Executive summary

**Audit (§1).** The WP1 negative results are narrower than they first looked:
- **Theorem A** concerns continuous-time, fixed-format trajectories. Discrete event dynamics escape it, and so do growing relational structures and amplitude-sensitive (α > 0) points.
- **Proposition E** is a *minimal-length* statement about microscopic amplitude-sensitive geometry. It does not obstruct continuum geometry in a scaling limit.
- **Theorem B and Corollary C** concern recipe-type prices over *local, additively priced* resources. That is not a bipartite effect: dense local multipartite resources give the same answer (§3.1).
- **The CAT(0) test** obstructs only the *identification* of physical distance with spectral wire distance. Quotients evade it (§2).
- **Intrinsic to Strassen's spectrum** are Theorem A's analytic core, the four-point inequality, and a newly explicit sandwich for three sites: per/ω ≤ δ(abc) ≤ per/2 in *every* spectral space, where ω is the matrix-multiplication exponent.

**Main findings of the probes.**
1. **Spectral geometry works better as an auxiliary structure than as physical space (§2).** Take a quotient of a spectral flat by price-preserving isometries (gauge, relabelling, best matching).
   - It can have nontrivial topology and positive curvature, and it violates the four-point inequality: 14% of quadruples on a torus, 19% on CP¹.
   - On the quotient, shared labels **detect curvature that wires cannot**. For small triangles on CP¹ the shared-bit price exceeds half the quotient perimeter by Ω²/(16·per), where Ω is the enclosed solid angle (the Pancharatnam–Berry phase); numerically the coefficient is 0.0615–0.0625 against 1/16 = 0.0625.
   - In three dimensions the mean width of a convex region equals (1/2π)×(its Gibbons–Hawking–York boundary term), to 5·10⁻⁴ numerically. So **[EG] shared-label prices are boundary gravitational actions in 3D**.
2. **Multipartite resources (§3).** Dense *local* multipartite resources priced additively reproduce the WP1 obstruction (moat-packing argument). The small-N hypergraph LP was too coarse to resolve the effect and is reported as inconclusive. A *collective* interface-priced resource gives the mean-width law exactly, interior-site freeness included, from an isoperimetric principle. But it does so only (i) in two dimensions and (ii) under a connectivity requirement; without that requirement the geometry trivialises (shown numerically).
3. **Relational rewriting (§4)** is the framework most aligned with the long-term goal. It has no external time, an intrinsic causal order, and it escapes Theorem A. In a concrete Wolfram-model rule:
   - the emergent spatial dimension (2.17–2.19) is stable across update orders;
   - history min-cuts obey a **boundary law** (median min-cut/boundary = 0.98);
   - history distance grows **logarithmically** with spatial distance (about 2.9 per doubling), i.e. a **hyperbolic, holographic bulk**.

   Spectral quantities sit naturally on *histories*.
4. **Entanglement and algebraic approaches (§5).** Regional entropies of all 2047 bipartitions of N = 12 ground states are a graph-cut function to 0.5–1.3%: the entanglement is "network-like". Yet the fitted network, CMI screening and MI all recover the hidden geometry *worse* than the couplings or dynamics do (rank correlation 0.52–0.55 against 0.92–0.94). Ground-state entanglement of generic disordered toy models carries weak geometric information.
5. **Hydrodynamic and modular structure (§6).** In XXZ chains the **modular Hamiltonian is a boost generator whose velocity equals the collective-mode velocity**. The Bisognano–Wichmann entanglement-spectrum fit gives 3.995 against an exact 4.000 (XX), 5.160 against 5.196 (XXZ), and is within 2% for a non-integrable chain. Ground-state propagation agrees to within 7%, but the infinite-temperature OTOC front does **not**: 4.40 against 5.20 for interacting XXZ. Universal Lorentzian structure therefore emerges as an infrared, collective property, which also means WP1's T = ∞ light cones measured the wrong regime.
6. **Dynamical connectivity (§7).** A local matter perturbation reshapes links locally, with total connectivity nearly conserved. But the symmetric ground state carries no geometry: geometry exists only *conditionally* (relationally), which points back to the quotient picture of §2.

**Selection (§9).** For the next phase I recommend:
- **(I) Quantum relational rewriting with event tensors** (history-first).
- **(II) The entanglement–modular–hydrodynamic framework** (state-first, with collective scaling limits).
- **(III) Spectral geometry as an auxiliary quotient/history structure**, as the mathematical bridge used inside (I) and (II), rather than a microscopic model in its own right.

Discrete LOCC (minimal length), shadow prices and tree metrics are retained as secondary lines inside (I) and (III). The fixed-Hamiltonian bipartite network (Model A) is retired as a candidate and kept as a calibrated baseline.

---

## 1. Audit of the WP1 negative results

### 1.1 Five categories

| | Category | Meaning |
|---|---|---|
| **S** | Intrinsic to Strassen's asymptotic spectrum | holds for every spectral point, over any field, under any interpretation |
| **P** | Specific to SLOCC as the physical reading | depends on taking restriction = stochastic LOCC as the free operations |
| **R** | Specific to the resource model | elementary resources, additive pricing, cost defined as the cheapest recipe |
| **H** | Specific to the Hamiltonian and protocols | XXZ, N ≤ 12, the chosen ensembles, single-copy GRAPE |
| **G** | Obstruction to *identifying* spectral geometry with physical geometry | not an obstruction to using spectral geometry at all |

### 1.2 Result by result

| Result | Precise quantifiers and assumptions | Category | What it does *not* rule out |
|---|---|---|---|
| **Theorem A** (time blindness) | ∀ Strassen spectral points F over ℂ, ∀ *real-analytic* curves ψ(t) in a *fixed finite format* (fixed parties and local dimensions), ∀ ε: sup over (0,ε) = sup over ℝ. Uses [EG, Lemma 2.1] (Zariski closure). Applies equally to unitary families e^{−iHt} viewed as tensors. | **S** (analytic core) + **H** (its use against time/energy costs) | (a) **discrete event dynamics** (circuits, rewriting): no analytic interpolation is forced, and prices can grow event by event (Prop. A′ below); (b) **growing formats** (new relations or parties); (c) LOCC points with α > 0; (d) costs attached to histories or event counts rather than to states on a continuous trajectory |
| **Proposition E** (minimal length) | ∀ points of the Jensen–Vrana LOCC spectrum with exponent α: wire ≥ α. For [EG]-type compatible systems of such points: every wire ≥ κ (the price of one bit of probability). Assumes discarding is free and the [EG] compatibility convention. | **P** (LOCC normalisation) + **G** (wires on a continuum of sites) | Continuum geometry *emerging* in a scaling limit κ/L → 0; discrete microscopic geometry (arguably desirable); α > 0 structures used auxiliarily. **It is a structural prediction, not a no-go.** |
| **Theorem B** (network prices) | Resources are wires E_ab(2) with additive prices ℓ_ab; cost = infimum over asymptotic restrictions (cheapest recipe). Lower bounds use flattening ranks, which are spectral points over every field. | **R** | Collective, non-recipe resources; shadow-price readings; resources not built from local pieces |
| **Corollary C** (mean-width law only for planar convex sets) | As Theorem B, with Euclidean ℓ. The obstruction is the *singleton-cut* charge. | **R**: holds for every operation class contained in SLOCC (LOCC, vanishing error), because cut entropies are monotones there too | Collective resources that are not sums of local pieces (§3.2). Not specific to *bipartite* resources: dense local multipartite resources inherit it (§3.1). |
| **CAT(0) four-point test** | Wire metrics of spectral spaces satisfy (4.5); geodesic spaces whose intrinsic metric is a spectral wire metric are CAT(0). | **S** (spectral side) + **G** (identification) | Physical geometry obtained by **quotient, projection or coarse-graining** of spectral geometry (§2: tori, CP¹ and spheres all arise) |
| **Experiment 1 numerics** (MI vs OTOC, control times) | XXZ with Δ = 0.5, N ≤ 10, ground states, T = ∞ OTOCs, GRAPE with bounded local fields | **H** | Everything outside these models |

### 1.3 Two refinements that change the picture

> **Proposition A′ (discrete events escape Theorem A).** Let a state be produced by contracting event tensors along a history network 𝓗 with bond dimensions D_ℓ. For every bipartition A|Ā of the final legs,
> log₂ rank_{A|Ā}(final state) ≤ min-cut_𝓗(A) := min Σ_{ℓ∈cut} log₂ D_ℓ.
> For random event tensors in the large-bond limit, the Rényi entropies across A|Ā approach the same min-cut (Hayden et al., JHEP 2016). Generic tensors typically saturate the rank bound as well.

Flattening ranks are Strassen spectral points. So spectral prices of the produced state are governed by the *history*, and they grow with the number of events as long as the format grows. Nothing like Theorem A's instantaneous saturation occurs. The proof is the standard tensor-network cut bound: contract each side of a minimal cut separately.

> **Proposition S (three-site sandwich, intrinsic to the spectrum).** In every spectral space, for every three sites,
> per(abc)/ω ≤ δ(abc) ≤ per(abc)/2,
> where per = d_ab + d_bc + d_ca and ω is the exponent of matrix multiplication. In particular, **if ω = 2 the triangle law δ = per/2 holds in every spectral space**, flat or not.

*Proof.* The upper bound is the Behrend triangle restriction [EG §5.1]. For the lower bound, the triangle of wires is the matrix-multiplication tensor ⟨n,n,n⟩, of asymptotic rank n^ω. So ⟨n,n,n⟩^{⊗k} ≤ Δ_abc(n^{ωk+o(k)}). Monotonicity and multiplicativity then give k·per·log n ≤ (ωk + o(k))·δ·log n. ∎

This makes explicit the remark in [EG] that asymptotic-rank bounds constrain the triangle prices. With ω < 2.3714 the triangle price is pinned to [0.422, 0.5]·per in *any* spectral geometry. A companion preprint in the [EG] collection claims ω ≤ 9/4; I have not checked it. This is why WP1 found three-site tests uninformative: they are nearly forced by algebra.

### 1.4 Corrected summary of what WP1 showed

WP1 showed that **(i)** continuous-time Hamiltonian costs and **(ii)** cheapest-recipe costs over local resources cannot be Euclidean spectral prices. It also showed that **(iii)** physical space cannot be *literally* a spectral wire metric when it has loops or positive curvature. It did **not** show that spectral geometry is irrelevant to emergent spacetime, nor anything about discrete, relational, collective or auxiliary uses of it.

---

## 2. Spectral geometry as an auxiliary structure

Script: `quotient_geometry.py`; data: `results/quotient_geometry.json`.

### 2.1 Quotients evade the CAT(0) obstruction

Let Σ be a spectral space (for example a flat inside the [EG] Hilbert-space system) and G a group of isometries of Σ. By [EG, Thm 1.1(3)], prices depend only on labelled distances, so **every isometry of the Hilbert space preserves all prices**. Physical sites are G-orbits, and physical distance is the orbit distance d([a],[b]) = inf_g |a − g·b|. This is Barbour's *best matching* and the standard construction of a relational configuration space. Facts:
- **Topology:** Γ\Σ can be a torus (ℝⁿ/ℤⁿ), a compact hyperbolic manifold, and so on.
- **Curvature:** quotients can raise curvature (O'Neill). CP¹ = S³/U(1) ⊂ ℂ²/U(1) is a round sphere.
- **Numerically**, the four-point inequality (4.5) fails for 100% of equally spaced circle quadruples, 14.4% of random torus quadruples and 19.3% of random CP¹ quadruples. For comparison, the intrinsic S² metric fails in 26.5%.

So positively curved and topologically nontrivial *physical* spaces are compatible with spectral geometry, provided physical space is a quotient.

### 2.2 Multipartite prices on a quotient detect curvature

The natural quotient price of a shared label is the cheapest lift, δ_G(S) = inf over lifts of W(lifted S). It is not a spectral price (an infimum of additive functions), but it is computable. For CP¹:
- The lifted chord lengths carry relative phases θ_k whose sum is fixed: it equals the **Bargmann (Pancharatnam) phase**, which is Ω/2 for a geodesic triangle of solid angle Ω. The numerics reproduce this identity to 10⁻¹⁵.
- So the lifts cannot all be aligned, and δ_G(abc) > per_G/2 whenever Ω ≠ 0. Minimising with the phase constraint gives, for small equilateral triangles,

  **δ_G(abc) = per_G/2 + Ω²/(16·per_G) + O(ε⁵).**

  Numerically, excess × per/Ω² = 0.0615, 0.0623, 0.0625 at triangle sizes 0.2, 0.1, 0.05 (theory 1/16 = 0.0625).
- Over 60 random triangles the relative excess is 0.003%–9.1%, with rank correlation 0.93 with Ω.
- An interior site (the centroid) is **not** free on the quotient. It adds 0.02%–0.92% (median 0.38%), against 0 on a flat and about 5% for networks.

**Reading.** Wires see only the quotient metric; *shared labels see holonomy, i.e. curvature*. This is a structural role for multipartite spectral prices that does not identify them with distances. It is also directly measurable, because Bargmann invariants are three-state overlaps.

### 2.3 Spectral prices of convex regions are boundary actions in 3D

For a convex body K ⊂ ℝ³, the Steiner formula gives W(K) = V₁(K) = (1/2π)∫_{∂K} tr K_ext dA. For polytopes this is (1/2π)Σ_edges ℓ_e(π − θ_e), exactly the Hartle–Sorkin Regge form of the Gibbons–Hawking–York (GHY) term. Numerically the identity holds to 5.5·10⁻⁴ (Monte Carlo noise), including an ellipsoid with semi-axes (1,2,3): 8.4007 against 8.3991. In flat Euclidean 3-space the Einstein–Hilbert bulk term vanishes, so the on-shell action of a region is the GHY term: I_E = −(1/8πG)∫K dA = −W/(4G). Hence

  **price of a shared bit on S = 4G·|I_E(conv S)|**, in three dimensions only.

Caveats. By Hadwiger's theorem, every rigid-motion-invariant, continuous valuation on convex bodies that is homogeneous of degree 1 is ∝ V₁, so part of this is uniqueness rather than physics. Even so, it reframes [EG] prices as *actions of regions*, close in spirit to "complexity = action" (Brown et al., PRL 2016). It also suggests attaching spectral prices to *histories*, so that a price becomes an action (§4).

### 2.4 Other auxiliary readings

- **State space:** projective Hilbert space is itself a quotient of a flat (CP^n = S^{2n+1}/U(1)) with the Fubini–Study metric. §2.2 is literally spectral geometry *of the space of states*.
- **Histories:** events placed in a spectral space, with prices of history networks given by link lengths plus shared-label widths, i.e. Regge-like actions (§2.3, §4).
- **Open issue:** which group G is physical. Candidates are gauge or phase redundancy (§2.2), relabelling (§7) and update-order equivalence (causal invariance, §4). Each gives a different testable quotient.

---

## 3. Irreducible multipartite resources

Script: `multipartite_resources.py`; data: `results/multipartite_resources.json`. No prices were assigned by hand: every resource has unit price or a microscopic energy.

### 3.1 Local multipartite resources inherit the obstruction

> **Proposition L.** Suppose the elementary resources have support diameter ≤ ε and unit price, and in the dense limit there are resources advancing ≈ ε along every direction. Then the large-scale shared-label prices equal ε⁻¹ × the Euclidean network prices of WP1, and Corollary C applies unchanged (interior site costs half the detour).

*Sketch.* Lower bound: moat packing. Each resource crosses concentric moats of total width ≤ its diameter, so the WP1 dual certificate rescales by 1/ε; for example the singleton moats of radius ½ and 1/√3 − ½ for the equilateral triangle plus centre. Upper bound: chains of resources advancing ≈ ε, with the Behrend k-cycle Lemma D. ∎

What matters is *locality plus additivity*, not bipartiteness. The direct numerical test failed to resolve this. With 3-body GHZ resources on a 900-point random Delaunay triangulation, the exact hypergraph cut LP gave ratio 1.00 for ABCD against ABC. That is a discreteness artefact: the interior site lay exactly on a hop geodesic (6 + 7 = 13 hops, while the Euclidean detour is 7.8%). Resolving a 5% effect needs about 100 hops, which is beyond the LP sizes used here. **Status: theory only; numerics inconclusive.**

### 3.2 Collective interface-priced resources

Take an ordered phase on a *geometry-free* graph with unit bond energy. The cat branch "flip a domain R" shares one label among all sites in R, at energy |δR|. Define price(S) = min |δR| over admissible domains R ⊇ S.
- **Unconstrained domains trivialise the geometry (numerics).** On a 20,000-site random planar graph the minimiser is a set of disjoint one-site domains. The single-site price is 7.1 and wires cost about 13 at every length (the fitted slope is even negative). On a 34³ cubic lattice every wire costs exactly 12 = 2 × 6. So a cat of distant small flips is "cheap" energetically. Energy is not a preparation cost for nonlocal coherence.
- **Connected domains give the mean-width law exactly in 2D (analytic).** For connected R ⊇ S in the plane, per(R) ≥ per(conv R) ≥ per(conv S), and conv S attains it. So price = σ·per(conv S) = 2σ·W(S). That is *exactly* the [EG] law: wires cost length, three sites cost half the perimeter, and **interior sites are free**, from an isoperimetric principle with no geometry assigned by hand. This is the simplest model found in which the singleton-cut obstruction is genuinely avoided. The reason is that the resource is one collective object priced by its boundary, not a sum of local pieces.
- **In 3D the law fails.** Connected domains are thin tubes whose area per unit length is lattice-scale. Prices then scale like Steiner-tree length at large sizes (on a cubic lattice tubes beat hull slabs beyond a side of about 8), so interior sites off the Steiner tree cost again. In d dimensions interfaces have dimension d − 1, which matches the dimension of wires only when **d = 2**.

**Lessons.** (i) The connectivity requirement is a nonlocal constraint that a microscopic model must enforce dynamically, for example by growth from a seed. (ii) Interface pricing violates ⊕-additivity, since energy does not scale like log q. So it is a *collective realisation of the shared-label prices*, not of a spectral point. (iii) The dimension selection mirrors WP1's planar-convex result. Mean-width behaviour keeps appearing as a *two-dimensional, boundary* phenomenon. In 3D, the matching boundary object is the GHY functional of §2.3, which interface energies do not produce.

---

## 4. Relational rewriting (Wolfram-inspired)

Scripts: `relational_rewriting.py`, `rewriting_history_geometry.py`; data in `results/`.

### 4.1 A concrete framework

- **Configurations:** finite hypergraphs 𝒢 (relations among abstract elements, no coordinates).
- **Events:** applications of a rule L → R at a match; events are partially ordered by dependency (e₁ ≺ e₂ if e₂ consumes a relation produced by e₁). This gives the **causal graph**, with no external time parameter. Time is a choice of foliation, and longest chains define proper time, as in causal sets.
- **Event tensors:** each relation carries a local space V; an event carries a linear map T_e: V^{⊗in} → V^{⊗out}. A **history** 𝓗 is the tensor network contracted along causal links. Its amplitude A(𝓗) is a tensor on the final relations; a quantum multiway state is Ψ = Σ_𝓗 A(𝓗).
- **Causal invariance as gauge:** reordering spacelike-separated (non-overlapping) events leaves A(𝓗) unchanged automatically, because the tensors commute. For overlapping (branch-like) matches, consistency of amplitudes across orderings is a **quantum confluence condition** on the T_e, analogous to Yang–Baxter or braid relations. That is a precise algebraic target.
- **Spectral quantities live on histories (Prop. A′):** flattening-rank prices of the produced state are bounded by history min-cuts, and they grow event by event. Theorem A does not apply. Prices of history networks at a placement of events are sums of link lengths (and widths): discrete actions, compare §2.3.

### 4.2 Numerical probe

Rule {{x,y},{x,z}} → {{x,z},{x,w},{y,w},{z,w}}, initial condition {{0,0},{0,0}}, 12 generations, maximal non-overlapping updates.

| Update order | Events | Edges | Spatial ball dimension |
|---|---|---|---|
| canonical | 1598 | 3198 | 2.17 |
| random 1 | 1666 | 3334 | 2.19 |
| random 2 | 1612 | 3226 | 2.18 |
| random 3 | 1711 | 3424 | 2.17 |

- **Statistical update-order invariance.** Dimension, event counts per generation (±4%) and degree distributions agree across orders. Exact causal-graph isomorphism was not tested.
- **Boundary law from histories.** For balls in the final slice, the history min-cut tracks the region's boundary, not its volume. For r ≥ 3, min-cut/boundary has median 0.98 (interquartile range 0.82–1.08), while min-cut/volume falls to 0.39. Log-log slopes are 1.19 against boundary and 0.66 against volume. By Prop. A′ this bounds, and for random event tensors fixes, the entanglement of spatial regions: an **area law with coefficient set by the history**.
- **Hyperbolic history.** Distance between two final relations *through the history* grows logarithmically with their spatial distance. The mean history distance is 3.0, 6.5, 9.4 and 12.1 at spatial distances 1, 5, 10 and 19, i.e. about 2.9 per doubling. Correlation with log(spatial) is 0.80. The history of an expanding relational universe behaves as a **hyperbolic bulk whose boundary is the current spatial slice**, the structure of MERA and AdS tensor networks, *produced by the dynamics rather than postulated*.

- **A hypothesis that failed** (`history_interior_test.py`). Hyperbolic metrics make detours through "interior" points cheap, so I expected shared labels priced *through the history* to weaken the singleton-cut obstruction. For 40 spatially well-separated triples with D their spatial 1-median, the result was the opposite. The history-metric increment had median 8.3% and was never zero. The spatial hop metric gave zero increment in 95% of cases, because at these sizes the spatial graph behaves like a median (tree-like) metric. Caveat: "interior" was defined spatially. Defining it intrinsically in the bulk is the right next test.

**Falsifiable prediction.** For random event tensors on such histories, equal-time correlations decay exponentially in *history* distance, hence as a **power law in spatial distance**, and entanglement follows the history min-cut (Ryu–Takayanagi in the causal graph). Both can be tested with modest quantum simulations of small rewriting systems.

---

## 5. Entanglement-based and algebraic approaches (Van Raamsdonk, beyond pairwise MI)

Script: `entanglement_algebraic.py`; data: `results/entanglement_algebraic.json`. Setup: N = 12 XXZ ground states (Δ = 0.5), regional entropies of **all 2047 bipartitions**.

| Ensemble | Graph-cut fit residual of S(A) | ρ(regional network, hidden) | ρ(CMI screening, hidden) | ρ(MI, hidden) | ρ(couplings, hidden) |
|---|---|---|---|---|---|
| random geometric 2D | **0.52%** | 0.52 | 0.53 | 0.55 | 0.92 |
| grid 4×3 | 1.35% | 0.87 | 0.86 | 0.94 | 0.97 |
| lognormal weighted (no hidden geometry; ρ with couplings) | 0.59% | 0.39 | 0.37 | 0.41 | – |

- **Regional entanglement is almost exactly a network cut function**, the entropy vector of a graph model (holographic-entropy-cone type; bit threads). That is a strong structural regularity.
- **But the network is not the geometry.** Neither the best-fit network, nor CMI-based screening (min over |B| = 2 of I(i:j|B)), nor MI recovers the hidden geometry nearly as well as the couplings do. In WP1, OTOCs recovered it at ρ = 0.94. Ground states of generic disordered 2-local models carry weak geometric information, because strong bonds absorb the entanglement (monogamy).
- **Connection to spectral geometry, without identifying prices with entropies:**
  1. Regional Rényi entropies are bipartite points of the LOCC spectrum, and flattening ranks are Strassen points. Van Raamsdonk data are *evaluations of cut-type spectral points*.
  2. For network-like states, Crofton's formula gives E_{random hyperplane}[S(cut)] = c·Σ w_ij |x_i − x_j| = c·H_[EG](G_w; x). The [EG] price of the state's entanglement network at a placement *is* the average entanglement across random planar cuts. This gives a computable, geometry-selecting functional on placements.
- **Subsystem emergence.** Cotler, Penington and Ranard (2017) and Cao, Carroll and Michalakis (2017) recover tensor-product structure and geometry from the spectrum or Hilbert space. Later work stresses non-uniqueness (equivalence classes). In this programme the subsystem decomposition would be a *quotient datum* (§2): equivalent decompositions form the group G.

---

## 6. Hydrodynamic and thermodynamic approaches

Script: `modular_velocities.py`; data: `results/modular_velocities.json`.

### 6.1 Spectral points are thermodynamic-limit objects

Spectral points concern T^{⊗n} as n → ∞, so they are *collective* by construction. Quantum functionals are maximum-entropy variational principles: log F^θ(T) is the maximum, over the moment polytope of the orbit closure, of Σθ_i H(λ_i) (Christandl–Vrana–Zuiddam). In thermodynamic language they are free-energy-like potentials, and Strassen duality is a Legendre-type duality. The composition laws need therefore hold only *asymptotically*. That is the same logic as hydrodynamics, where conservation laws and Lorentzian effective metrics are exact only in scaling limits.

### 6.2 Universal Lorentzian structure: three velocities

Scripts: `modular_velocities.py`, `bw_entanglement_spectrum.py`; data `results/modular_velocities.json` and `results/bw_entanglement_spectrum.json`. Chains H = Σ J(XX + YY + Δ ZZ) [+ J₂ next-nearest]. Four independent velocity estimates:

| Model | v_Bethe (exact) | v_CFT: ground-energy finite-size scaling, periodic N = 8–18, c = 1 | v_BW: modular / entanglement-spectrum match, open N = 16, ℓ = 8 (match error) | v_OTOC, ground state, N = 12 | v_OTOC, T = ∞, N = 12 |
|---|---|---|---|---|---|
| XX (Δ = 0) | 4.000 | 3.999 | **3.995** (0.07%) | 4.28 | 4.27 |
| XXZ (Δ = 0.5) | 5.196 | 5.198 | **5.160** (0.10%) | 5.12 | **4.40** |
| XXZ + J₂ = 0.15 (non-integrable) | – | 4.389 | **4.302** (3.2%) | 4.38 | 4.47 |

How v_BW was obtained: BW with the boundary-CFT profile predicts K_A = (1/v)·Σ_b s_b h_b, with s_b = 2L(cos(πx_b/L) − cos(πx_c/L))/sin(πx_c/L). The lowest ten entanglement-spectrum gaps are fitted by a single 1/v. A direct operator fit of K_A was also tried and rejected as ill-conditioned: with an odd cut, only about 12 Schmidt states survive, in Sz doublets.

**Findings.**
1. **Modular flow is a Lorentz boost with the collective-mode velocity.** v_BW agrees with v_CFT to 0.1% (XX), 0.7% (XXZ) and 2% (non-integrable), and the whole low entanglement spectrum is matched to 0.07–3%. That is level 6 of the proposal's consistency ladder (modular flow / Unruh structure), reached at N = 16 *from a Hamiltonian with no Lorentz symmetry put in*. The local "entanglement temperature" is β(x) ≈ (2π/v)·(distance to the entangling point), an Unruh-type profile.
2. **Ground-state information propagation shares the same velocity** to within 7% (finite-N front broadening).
3. **Infinite-temperature propagation does not.** For interacting XXZ the T = ∞ front moves at 4.40 against 5.20, 15% slower. Universal Lorentzian structure is an **infrared** property. This also corrects WP1: its T = ∞ OTOC light cones probe UV transport, not the emergent metric.
4. **Spectral prices and collective data.** Quantum functionals and LOCC points are *asymptotic*, so they are natural objects of the same IR/collective regime. A concrete bridge: a bipartite LOCC spectral point evaluated across a cut, f_α = Σλ^α with λ = e^{−ξ}, is a function of the modular spectrum alone. BW fixes that spectrum by an IR boost generator with velocity v, so these cut-type spectral evaluations are *Lorentz-covariant in the IR*.

---

## 7. Dynamical connectivity (quantum graphity, Model B)

Script: `quantum_graphity.py` (5 matter + 10 link qubits).
- **Symmetric ground manifolds carry no geometry.** The ground level is degenerate (4–5-fold). Averaged over permutation symmetry, link occupations are uniform and the state is a superposition of graphs with 4.9 ± 1.2 edges (out of 10) at μ = 0.5. Geometry exists only *conditionally*: given measured links, or relative to a reference subsystem. That is precisely the quotient or relational construction of §2.
- **Matter shapes connectivity locally.** A field h = 0.6 on matter site 0 lowers the occupation of the four links at site 0 by 0.111 and raises the other six by 0.069. Net change: −0.03, so total connectivity is nearly conserved.
- **Status.** Plausible as a mechanism for state-dependent geometry (H7). Its link resources are bipartite and local, though, so recipe-type prices inherit Corollary C.

---

## 8. Comparison of candidate frameworks

Each card gives the ten requested attributes. "Assumed" lists geometric or temporal structure put in by hand; "Emergent" lists what this work found to come out, preliminarily.

**C1. Fixed-Hamiltonian bipartite networks (Model A; WP1 baseline)**
- *Fundamental object:* tensor-product Hilbert space plus a fixed coupling matrix J.
- *Physical principles:* locality of interactions; cost = cheapest recipe.
- *[EG] connection:* spectral prices as costs. That reading is ruled out for continuous-time costs (Thm A) and for recipe costs beyond planar convex sets (Cor. C).
- *Assumed:* the relational structure (support of J) and an external time t.
- *Emergent:* network metric with d ≈ 2–3 at large N; Euclidean continuum limit (WP1 §7); a T = ∞ light cone.
- *Literature:* Lieb–Robinson bounds; emergent-geometry-from-couplings models.
- *Obstructions:* Thm A; Cor. C; lattice controls fail the four-point test.
- *Minimal experiment:* done in WP1.
- *Falsifiable prediction:* multipartite price = TSP/2 on ≤ 4 sites; the interior increment is half the detour.
- *Lorentz / dynamics potential:* low. Time and geometry are inputs.

**C2. Dynamical connectivity (quantum graphity, Model B)**
- *Object:* matter ⊗ link qubits.
- *Principles:* energetics of connectivity.
- *[EG] connection:* link resources are bipartite, so Cor. C applies to recipe prices.
- *Assumed:* the complete set of possible links and an external time.
- *Emergent:* state-dependent connectivity; local response to matter (§7). No geometry in symmetric ground states.
- *Literature:* Konopka–Markopoulou–Severini; Hamma et al.
- *Obstructions:* symmetry ⇒ no state-level geometry; small accessible sizes; known difficulty getting low-dimensional phases.
- *Minimal experiment:* conditional (measured-link) geometry statistics against N.
- *Prediction:* the matter→link response is local and approximately connectivity-conserving.
- *Lorentz / dynamics:* moderate, via state dependence (H7). External time remains.

**C3. Spectral geometry as an auxiliary quotient / state-space / history structure**
- *Object:* a spectral space Σ (for example [EG] flats) with a group G of price-preserving isometries; physical space Σ/G.
- *Principles:* relationalism (best matching), gauge redundancy, projective state space.
- *[EG] connection:* direct. Uses the existing theorems; prices of shared labels on quotients measure holonomy.
- *Assumed:* Σ and G (the choice of G is the open physics question).
- *Emergent:* arbitrary topology; positive curvature; curvature-sensitive multipartite prices Ω²/(16 per); GHY actions in 3D.
- *Literature:* Barbour best matching; Fubini–Study / Bargmann invariants; Hadwiger; Hartle–Sorkin.
- *Obstructions:* quotient prices are not spectral (infima), and G is not yet derived.
- *Minimal experiment:* done (§2). Next: a quotient by update-order equivalence in C5.
- *Prediction:* the shared-label excess over half the wire perimeter equals Ω²/(16 per) (a measurable Berry phase) for small triangles in any CP-type configuration space.
- *Lorentz / dynamics:* indirect. It supplies a geometry and action calculus to the other frameworks.

**C4. Collective multipartite resources (interfaces, ordered phases, hyperedges)**
- *Object:* a geometry-free graph or hypergraph plus collective (domain) excitations.
- *Principles:* interface energy; isoperimetry; connectivity of domains.
- *[EG] connection:* reproduces the shared-label prices (mean width, interior freeness) exactly in 2D, but not as a spectral point (⊕ fails).
- *Assumed:* the connectivity requirement and a 2D isotropic coarse-grained tension.
- *Emergent:* the mean-width law in 2D; Steiner-type prices in 3D.
- *Literature:* isoperimetry; domain walls and coarsening.
- *Obstructions:* dimension selection (works only in d = 2); unconstrained domains trivialise; local hyperedges inherit Cor. C (Prop. L).
- *Minimal experiment:* growth-from-seed dynamics enforcing connectivity; measure prices.
- *Prediction:* 3D interface prices cross over from area-type to Steiner-type at a lattice-set scale.
- *Lorentz / dynamics:* low.

**C5. Quantum relational rewriting with event tensors (Model D)**
- *Object:* hypergraphs, rewriting rules and event tensors; histories as tensor networks.
- *Principles:* relationalism; causal order from dependency; causal invariance as discrete covariance; locality of events.
- *[EG] connection:* spectral prices of states are bounded by history min-cuts (Prop. A′), which escapes Thm A; prices of history networks are Regge-like actions (§2.3); update-order equivalence supplies the group G of C3.
- *Assumed:* the rule (and the event tensors) only. **No time, no space, no fixed format.**
- *Emergent:* spatial dimension about 2.2, stable across update orders; causal partial order; boundary-law entanglement bounds; a hyperbolic history bulk (§4).
- *Literature:* Wolfram 2020; Gorard 2020 (discrete covariance, curvature); causal sets; random tensor networks.
- *Obstructions:* proving causal invariance (quantum confluence); continuum limits; choosing rules non-arbitrarily; exponential growth limits simulation size.
- *Minimal experiment:* simulate small rewriting systems with random event isometries. Measure entanglement against history min-cut, and correlations against history distance.
- *Prediction:* entanglement of spatial regions ≈ log D × history min-cut (area law), and power-law spatial correlations (from logarithmic history distance).
- *Lorentz / dynamics:* **high**. Causal structure is fundamental, and Lorentz covariance can be posed as invariance under foliation changes.

**C6. Entanglement–algebraic (regional entropies, CMI, modular data, emergent subsystems; Model C)**
- *Object:* a state on an algebra of observables; subsystem decompositions as data.
- *Principles:* entanglement ↔ connectivity (Van Raamsdonk); Markov / CMI structure; modular theory.
- *[EG] connection:* regional Rényi entropies are evaluations of cut-type spectral points; Crofton averages of cut entropy equal [EG] prices of the entanglement network.
- *Assumed:* a Hilbert space and (in practice) its tensor factorisation; external time for dynamics.
- *Emergent:* network-like regional entanglement (0.5–1.3% residual); weak geometry in disordered ground states (§5).
- *Literature:* Van Raamsdonk; Cao–Carroll–Michalakis; Cotler–Penington–Ranard; holographic entropy cone; bit threads.
- *Obstructions:* monogamy makes ground-state entanglement a poor geometric probe in disordered systems; tensor-product-structure non-uniqueness.
- *Minimal experiment:* regional-entropy networks and modular Hamiltonians at N = 14–20, in systems with known IR field theories.
- *Prediction:* the cut-function residual stays small with N, and the modular Hamiltonian is local with BW profile (§6).
- *Lorentz / dynamics:* high via modular flow (Bisognano–Wichmann) and Jacobson / entanglement equilibrium.

**C7. Hydrodynamic and thermodynamic collective IR structure**
- *Object:* coarse-grained (thermodynamic-limit) data: conserved currents, low-energy modes, modular flow.
- *Principles:* universality; effective field theory; maximum entropy; local equilibrium.
- *[EG] connection:* spectral points are thermodynamic-limit (n → ∞) objects; quantum functionals are max-entropy potentials; GHY reading of prices.
- *Assumed:* a microscopic Hamiltonian, external time and a tensor factorisation.
- *Emergent:* one IR velocity shared by modular flow (BW), collective modes and ground-state propagation (0.1–2%, §6.2); an Unruh-type entanglement-temperature profile. Not shared by T = ∞ transport.
- *Literature:* Bisognano–Wichmann; Giudici et al. 2018; Unruh; Jacobson 1995/2016; analogue gravity.
- *Obstructions:* emergent Lorentz invariance is generically an IR property (OTOC fronts at T = ∞ need not share it); gravity is not yet dynamical.
- *Minimal experiment:* the three-velocity test of §6.2, extended to 2D lattices.
- *Prediction:* v_BW = v_CFT for every Lorentz-invariant IR, with T = ∞ butterfly velocities generically different. Confirmed here for three chains, including a non-integrable one; next is 2D.
- *Lorentz / dynamics:* **high for Lorentzian structure**; the thermodynamic route to Einstein dynamics is standard but needs local horizons.

**C8. Retained spectral-side directions (discrete LOCC κ, shadow prices, tree metrics)**
- Mathematically sharp and tractable, but they do not by themselves supply microscopic dynamics.
- κ (Prop. E) becomes a minimal-length prediction inside C5.
- Shadow prices formalise the "binding certificate" reading inside C3.
- Tree metrics are the only network geometries passing the four-point test, and they match C5's hyperbolic histories.

---

## 9. Ranking and selection

Scores run from 1 (weak) to 5 (strong), and are judged on the evidence gathered here, not on reputation.
- **Foundational promise:** how much is output rather than input.
- **Consistency:** absence of known contradictions; well-posedness.
- **Explanatory power:** how many of space, causality, Lorentz symmetry and gravitational dynamics it can address.
- **Novelty:** relative to the existing literature.
- **Tractability:** what can be computed or proved in the next 3–6 months.

| Framework | Foundational | Consistency | Explanatory | Novelty | Tractability | **Total** |
|---|---|---|---|---|---|---|
| **C5** quantum relational rewriting + event tensors | 5 | 3 | 4 | 5 | 3 | **20** |
| **C6+C7** entanglement–modular–hydrodynamic | 4 | 4 | 5 | 3 | 4 | **20** |
| **C3** spectral geometry as auxiliary quotient/history structure | 4 | 4 | 3 | 4 | 4 | **19** |
| C8 discrete LOCC / shadow prices / tree metrics | 2 | 5 | 2 | 4 | 4 | 17 |
| C4 collective interface / multipartite resources | 3 | 3 | 3 | 4 | 3 | 16 |
| C1 fixed-Hamiltonian bipartite networks (baseline) | 1 | 5 | 2 | 2 | 5 | 15 |
| C2 dynamical connectivity (graphity) | 3 | 3 | 3 | 2 | 3 | 14 |

**Justification of the top three.**
- **C5** is the only framework in which *time, causal order and the relational structure itself* are outputs. Spectral quantities escape Theorem A there by construction (Prop. A′). First numerics already give three non-trivial emergent features: an update-order-stable dimension, a boundary law for history min-cuts, and a logarithmic (hyperbolic) history metric. Its weaknesses are mathematical (causal invariance, continuum limits) and computational (exponential growth), so consistency and tractability score lower.
- **C6+C7** (merged: the entanglement data *are* the collective data) is the best-established route to Lorentzian structure (modular flow ↔ boosts) and to gravitational dynamics (Jacobson, entanglement equilibrium). §6.2 tests its key prediction directly. It presupposes a Hilbert-space factorisation and an external time, which caps its foundational score. The §5 finding that ground-state entanglement is a poor geometric probe in disordered models is a warning: the framework should be pursued through *modular and dynamical* data, not static MI.
- **C3** is not a microscopic model. It is the mathematical bridge that lets the [EG] theorems be used *without* identifying wire distance with physical distance. It gave the two most unexpected positive results: curvature detected by shared labels through holonomy (Ω²/(16·per)), and prices as GHY actions in 3D. It supplies C5's quotient (update-order equivalence) and C6's Crofton functional.

**Why not the others (yet).**
- *C4* realises the mean-width law exactly, but only in 2D and only with an imposed connectivity constraint. Its lesson, that boundary-priced collective objects avoid singleton-cut charges, is carried into C5, where history min-cuts are boundary-priced collective quantities.
- *C8* is retained inside C3 and C5. κ becomes a minimal-length prediction in C5; tree metrics match C5's hyperbolic histories; shadow prices formalise C3.
- *C1* is retired to a calibrated baseline (all its WP1 numbers remain valid controls).
- *C2* is retained as a mechanism for state-dependent connectivity, but its symmetric ground states carry no geometry without the relational (C3) construction.

### 9.1 Recommended next steps

1. **C5, quantum confluence.** Characterise event tensors whose amplitudes are update-order independent for overlapping matches (Yang–Baxter-type equations). Then simulate a small quantum rewriting system (≤ 24 qubits) with random event isometries, and test entanglement = log D × history min-cut and power-law spatial correlations.
2. **C5 × C3.** Define physical space as the quotient of history placements by update-order equivalence. Compute quotient shared-label prices and check for holonomy (curvature) signatures, as in §2.2.
3. **C6+C7.** Extend the three-velocity test to 2D lattices (N ≈ 16–20) and to non-integrable chains. Add the entanglement first law with local modular Hamiltonians as the first step toward Jacobson-type dynamics.
4. **C3 theory.** Derive the general holonomy formula for quotient shared-label prices on CP^n, beyond small triangles. Ask whether the GHY reading extends to curved quotients (Regge-type deficit angles).
5. **Keep C4 as a lemma.** Look for a growth-from-seed microscopic dynamics that enforces domain connectivity, and test whether it fixes d = 2 or can be generalised (codimension-2 interfaces in 3D).

None of these commits the programme to a single framework. Steps 1–2 and 3 can proceed in parallel, with C3 as shared mathematics.

---

## 10. References

- [EG] OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, 24 Nov 2026.
- A. K. Jensen, P. Vrana, *The asymptotic spectrum of LOCC transformations*, IEEE TIT 66 (2020), [arXiv:1807.05130](https://arxiv.org/abs/1807.05130).
- M. Christandl, P. Vrana, J. Zuiddam, *Universal points in the asymptotic spectrum of tensors*, JAMS 36 (2023).
- P. Hayden, S. Nezami, X.-L. Qi, N. Thomas, M. Walter, Z. Yang, *Holographic duality from random tensor networks*, JHEP 11 (2016) 009.
- J. Gorard, *Some relativistic and gravitational properties of the Wolfram model*, Complex Systems 29 (2020), [arXiv:2004.14810](https://arxiv.org/abs/2004.14810); S. Wolfram, [arXiv:2004.08210](https://arxiv.org/abs/2004.08210).
- J. B. Hartle, R. Sorkin, *Boundary terms in the action for the Regge calculus*, GRG 13 (1981) 541, [doi:10.1007/BF00757240](https://link.springer.com/doi/10.1007/BF00757240).
- A. R. Brown, D. A. Roberts, L. Susskind, B. Swingle, Y. Zhao, *Complexity equals action*, PRL 116 (2016) 191301.
- J. Cotler, G. Penington, D. Ranard, *Locality from the spectrum*, [arXiv:1702.06142](https://arxiv.org/abs/1702.06142); C. Cao, S. Carroll, S. Michalakis, *Space from Hilbert space*, PRD 95 (2017).
- N. Bao et al., *The holographic entropy cone*, JHEP 09 (2015) 130; M. Freedman, M. Headrick, *Bit threads and holographic entanglement*, CMP 352 (2017).
- G. Giudici, T. Mendes-Santos, P. Calabrese, M. Dalmonte, *Entanglement Hamiltonians of lattice models via the Bisognano–Wichmann theorem*, PRB 98 (2018) 134403, [arXiv:1807.01322](https://arxiv.org/abs/1807.01322).
- T. Jacobson, PRL 75 (1995) 1260; PRL 116 (2016) 201101. M. Van Raamsdonk, GRG 42 (2010) 2323.
- T. Konopka, F. Markopoulou, S. Severini, *Quantum graphity*, PRD 77 (2008).
- J. Barbour, *The End of Time* / best-matching papers; B. O'Neill, *The fundamental equations of a submersion*, Michigan Math. J. 13 (1966).
- H. Hadwiger, *Vorlesungen über Inhalt, Oberfläche und Isoperimetrie* (1957).
