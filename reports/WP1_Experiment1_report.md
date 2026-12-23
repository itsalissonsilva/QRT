# Work package 1 and Experiment 1: first results

**Project:** *From the Asymptotic Spectrum of Tensors to Emergent Spacetime* (see `../emergent_spacetime_research_proposal.md`)
**Date:** 27 November 2026
**Status:** Exploratory research notes. The proofs are careful sketches that rely on results stated in the OpenAI paper (cited as **[EG]**). Nothing here has been peer reviewed. Every numerical claim can be reproduced with `../experiment1/` (see its README).

---

## 0. Summary

The proposal says to begin with one question (§15):

> Can the asymptotic physical cost of creating multipartite quantum correlations obey the Euclidean mean-width law when the geometry is independently reconstructed from bipartite correlations?

The headline answers:

1. **The spectral axioms already have a physical realisation, but it cannot see amplitudes or time.** Strassen's restriction preorder is exactly SLOCC convertibility. Direct sums are branches flagged by a label every party can read locally. So the "missing physical principle" of §2 exists: it is asymptotic SLOCC entanglement theory. But I prove (Theorem A) that **no Strassen spectral price can register how strongly or for how long couplings acted**. For any Hamiltonian trajectory, an arbitrarily short evolution already reaches the trajectory's maximal spectral value. The Hamiltonian cost functional of §4.1 therefore cannot be a spectral price. Amplitudes can only enter through the LOCC asymptotic spectrum of Jensen and Vrana (scaling exponent α > 0). There I show (Proposition E) that any amplitude-sensitive price system has a **minimal length**: every wire costs at least κ, the price of one bit of success probability. Continuum Euclidean flats therefore force amplitude blindness.

2. **For the most natural physical price, the multipartite cost is computable exactly in small cases.** Define the *network price* of a tensor as the cheapest asymptotic budget of bipartite wires, each priced by a length (for example 1/|J_ij|), from which the tensor can be obtained. Then (Theorem B):
   - a wire costs the shortest-path distance;
   - a shared bit on any **3** sites costs half the perimeter in **every** network, so the proposal's GHZ₃ formula holds automatically and cannot discriminate between models;
   - on **4** sites the cost is exactly **half the shortest tour (TSP/2)**;
   - in general, HK/2 ≤ P_net(Δ_S) ≤ TSP/2, where HK is the Held–Karp bound. The upper bound uses a k-cycle generalisation of the triangle restriction in [EG] (Lemma D, checked by brute force). I have not found it stated in this form, but it may be folklore in the graph-tensor literature.

3. **For network prices, the mean-width law holds exactly when the sites are in convex position in a plane, and fails otherwise** (Corollary C; proved for planar convex sets of any size and for all 4-site sets, and confirmed numerically up to 8 sites):
   - **Interior site:** adding a site inside the triangle of three others raises the network price by exactly half the cheapest detour. A spectral flat raises it by **0**. The proposal's "striking prediction" is therefore *false* for network prices, and the size of the violation is a closed formula.
   - **Three dimensions:** every non-coplanar quadruple violates the law. For the regular tetrahedron the network price is 2 against a mean width of 1.825 (+9.6%).
   - **High dimensions:** for a regular k-simplex the network price is k/2, while the mean width grows only like √(π·2 ln k).

4. **A cheap "level 0" test that the proposal is missing.** [EG, Thm 4.3] implies that every spectral wire metric satisfies the CAT(0) four-point inequality (4.5). The ring and grid lattices, the proposal's *positive controls*, violate it. Their network metrics (cycle and Manhattan) **cannot be wire metrics of any spectral point**. Intrinsic metrics of spheres and loops fail the same way. Of the seven coupling ensembles studied, only the hierarchical (tree/ultrametric) one passes.

5. **Quantum numerics (Experiment 1, N = 10 XXZ, seven ensembles; §5).**
   - **Dynamics beats entanglement as a geometry probe.** OTOC arrival times track the coupling network in every structured ensemble (rank correlation 0.89–0.98, linear causal residual 0.08–0.18). They also recover a hidden 2D geometry best (0.94).
   - **Ground-state mutual information fails under disorder.** Its correlation with the network drops to 0.28 for lognormal couplings, because near-singlets absorb the entanglement (monogamy).
   - **Neither raw quantity is a metric.** Up to 28% of triples violate the triangle inequality.

6. **Single-copy optimal-control costs (§6).** Elapsed time fails three spectral axioms outright:
   - two independent Bell pairs take 0.475, not the 0.818 that additivity requires;
   - GHZ₃ undershoots the flat triangle law by 14.5%;
   - unitary-only time is not even monotone under restriction (GHZ_ABCD is faster than GHZ_ABC).

   This confirms the theory: finite-copy times are not proxies for spectral prices.

7. **Continuum limit (§7).** For geometric coupling ensembles up to N = 3200:
   - the network wire metric converges to a Euclidean metric (distortion 7% → 0.36%; four-point violations 15% → 1%);
   - the mean-width residual goes to 0 on convex quadruples but stays at about 0.6% on non-convex ones, close to the 0.45% predicted by Corollary C.

8. **Recommended pivots** (§8): restate H1 and H4. Use 4-site configurations with one interior site as the decisive test (3-site tests cannot discriminate). Use the CAT(0) four-point inequality as a pre-filter. Move amplitude-sensitive costs to the LOCC spectrum. Treat Euclidean spectral prices as **dual certificates (shadow prices)** of physical conversion problems, not as costs.

---

## 1. What [EG] proves that this programme can use

[EG] is OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors* (24 Nov 2026). It was read from the PDF; section numbers below are the paper's own.

- **Spectral point** on a finite party set J (§2.1): a map F from tensors to ℝ≥0 with F(0)=0 and F(1)=1. It is monotone under restriction (local linear maps), multiplicative under ⊗ and additive under ⊕. The **price** is H = log₂F. **Flattening rank across a fixed cut is a spectral point.**
- **Wire metric** (§2.2): d(a,b) = H(E_ab(2)) is a pseudometric. diam(S) ≤ δ(S) := H(Δ_S(2)) ≤ (length of any Steiner tree joining S) (eq. 2.1).
- **Theorem 1.1:** over any field there is a compatible system of prices for tensors placed in a real Hilbert space. A wire costs its length, and H(Δ_S(q)) = W(S) log₂ q, where W is the mean width normalised so a segment has its length (equivalently the first intrinsic volume V₁). On each finite S, H = W(S)·log₂F_S for a single spectral point F_S.
- **Theorem 5.3:** on any Euclidean flat inside a spectral space the shared-label price is *forced* to be the mean width. The interior-point statement ("copying a label to z ∈ conv(I) is free") follows from convexity of prices in leg positions (Lemma 5.1, Cor. 3.4).
- **Triangle restriction** (§5.1): three wires of dimension n around a triangle restrict to a shared label of size n^{2−o(1)} (Behrend / Salem–Spencer). Hence δ(abc) ≤ ½·perimeter.
- **Theorem 4.3 (curvature):** every spectral space embeds, with prices preserved, into a complete geodesic CAT(0) spectral space. In particular, for all A, B, C, D:

  d(A,C)² + d(B,D)² ≤ d(A,B)² + d(B,C)² + d(C,D)² + d(D,A)²    (4.5)

- **Norm rigidity (Lemma 4.2):** spectral wire metrics on an open set of a normed plane force the norm to be Euclidean. So ℓ₁ (Manhattan) geometry is excluded.
- **Lemma 2.1 (closure at fixed placement):** an upper bound on H holds on the Zariski closure of any set of tensors on which it holds.
- **Important practical caveat:** the existence of flats (Thm 1.2) is proved **by contradiction** (Parts II–III). The Euclidean spectral points are not constructive. Their values are known only on wires, shared labels, graph tensors and things built from these, plus bounds for other tensors. **Nobody can "evaluate F_S on a Hamiltonian ground state."** Experiment 1 as written in the proposal must therefore work with quantities that are computable: network prices, flattening ranks and bounds.

---

## 2. The "missing physical principle" (§2 and §4 of the proposal)

### 2.1 The restriction preorder is physical: it is SLOCC

T ≤ U (local linear maps take U to T) holds iff the normalised state |U⟩ can be converted to |T⟩ by **stochastic LOCC** with nonzero probability (Dür, Vidal and Cirac, PRA 62, 062314 (2000)). Concretely, a local map A_i is implemented as a Kraus operator A_i/‖A_i‖, and the success probability is the product of the normalisation factors. The direct sum T ⊕ U puts the two summands in orthogonal blocks at every party. A local projective measurement of "which block" gives the same outcome at every party, so ⊕ is "one of two branches, flagged by a classical label everyone can read".

So the proposal's obstacle ("local linear restrictions are not deterministic physical operations") has a precise answer. Spectral points are exactly the additive and multiplicative monotones of **asymptotic SLOCC with arbitrary (even exponentially small) success probability**, and Strassen duality is the statement that these monotones decide asymptotic convertibility (Lemma 2.2 of [EG]).

**Economic reading.** The duality is LP duality. Asymptotic restrictions are feasible trades, and spectral points are consistent linear *exchange rates*. A price system is a spectral point, and the cost of a target relative to available resources is the **supremum over all spectral points** of the ratio of prices. This reading drives everything below.

### 2.2 Theorem A: spectral prices are blind to time and to coupling strength

> **Theorem A.** Let ψ(t) = e^{−iHt}ψ₀ be any trajectory in a fixed tensor format over ℂ, and F any spectral point. Then for every ε > 0
> sup_{0<t<ε} F(ψ(t)) = sup_{t∈ℝ} F(ψ(t)).
> In particular, no cost C with C(ψ(t)) → 0 as t → 0 (time, integrated interaction strength, energy, circuit depth) can equal a positive multiple of log F along a trajectory on which log F is somewhere positive. Such a C would force sup_{(0,ε)} log F → 0.

*Proof.* The coordinates of ψ(t) are exponential polynomials, hence real-analytic in t. If a polynomial p in the tensor coordinates vanishes on {ψ(t) : 0 < t < ε}, then p(ψ(t)) is analytic and vanishes on an interval, so it vanishes for all t. The Zariski closure of the short arc therefore contains the whole trajectory. Apply [EG, Lemma 2.1] with B = sup_{0<t<ε} H(ψ(t)). ∎

**Two-qubit corollary.** Every entangled two-qubit pure state √λ|00⟩ + √(1−λ)|11⟩ with 0 < λ < 1 is restriction-equivalent to a Bell pair, via diag(√λ, √(1−λ)) and its inverse. So *every* spectral point gives it exactly the wire price d(a,b), whatever the coupling strength or time that produced it.

**Consequence for the proposal.** In Model A, the supremum of any Strassen price along a trajectory is reached at arbitrarily short times. A global rescaling J → cJ only rescales t, so it cannot change that supremum. Spectral prices register *which* states become reachable (orbit-closure data), never how long or how strongly the couplings acted. Section 4.1's functional R(𝒫) = ħ⁻¹∫‖H_int‖dt cannot be a spectral price, and neither can elapsed time. This is stronger than the proposal's worry about direct-sum additivity: the obstruction is already in monotonicity together with continuity.

### 2.3 Elapsed time also breaks multiplicativity

Independent preparations run in parallel, so T(X ⊗ Y) = max(T(X), T(Y)) when X and Y have disjoint supports. A spectral price needs the *sum*. The single-copy numerics in §6 show this directly.

### 2.4 Where amplitudes can enter: the LOCC spectrum

Jensen and Vrana ([arXiv:1807.05130](https://arxiv.org/abs/1807.05130), IEEE TIT 2020) built the asymptotic spectrum of **LOCC transformations** on unnormalised states. The squared norm counts success probability, and the spectral points satisfy f(√p·ψ) = p^α f(ψ) with α ∈ [0,1]. At α = 0 one recovers Strassen-type points. For α > 0 the points see amplitudes. On bipartite states f_α(ψ) = Σᵢ λᵢ^α, so the "wire price" of a partially entangled pair is (1−α)·H_α(λ), an amplitude-sensitive Rényi quantity. Vrana ([CMP 2023](https://link.springer.com/10.1007/s00220-023-04731-8), arXiv:2008.11108) constructed a multipartite family of such points. Vrana and Christandl ([arXiv:1805.09096](https://arxiv.org/abs/1805.09096), IEEE TIT 2019) obtained GHZ distillation with *vanishing error* rather than vanishing probability, using Coppersmith–Winograd combinatorics.

**This is the correct home for the proposal's §4.3 ("derive the spectrum from a physical preorder").** It already exists, so the open question becomes concrete:

> **Q1.** Do the Euclidean spectral flats of [EG] extend to points of the LOCC spectrum with α > 0? Equivalently, is there an amplitude-sensitive price system whose wires cost Euclidean lengths?

The strong ("flat") form of Q1 has a negative answer:

> **Proposition E (amplitude-sensitive geometry has a minimal length).** Let f be a point of the LOCC spectrum with scaling exponent α. Then its wire metric d_f(a,b) = log₂ f(⟨2⟩_ab) satisfies d_f(a,b) ≥ α for all a ≠ b. More generally, take a compatible price system in the sense of [EG] built from LOCC spectral points, with H = W(S)·log₂F_S on each finite S. Then κ := W(S)·α_S is independent of S: it is the price of one bit of success probability, H(T/√2) = H(T) − κ. Every wire between distinct sites costs **at least κ**.

*Proof.* The normalised Bell pair ⟨2⟩_ab/√2 can be converted to a product state ⟨1⟩ by deterministic LOCC (discard and re-prepare). Monotonicity, scaling and normalisation give 2^{d_f(a,b)}·2^{−α} = f(⟨2⟩_ab/√2) ≥ f(⟨1⟩) = 1. For the system statement, compatibility applied to √p·T on S ⊂ S′ forces W(S)α_S = W(S′)α_{S′}. Multiplying the first bound by W(S) gives d(a,b) ≥ κ. ∎

So **a Euclidean flat, or any space with arbitrarily close distinct sites, forces κ = 0, i.e. amplitude blindness**. Amplitude-sensitive spectral geometry is necessarily *discrete* at the scale κ. In such a system a normalised Bell pair at distance d costs d − κ, and κ plays the role of a minimal length set by the exchange rate between probability and wire length. As an example, the α = 1 point f = ‖·‖² puts every pair at exactly distance κ.

What remains of Q1 is the **discrete** version: is there an LOCC price system with κ > 0 whose wire metric is Euclidean on finite configurations with separations ≥ κ, and what are its shared-label prices? None of the [EG] machinery visibly extends, because its existence proof is by contradiction over finite fields. I flag this as the central open problem for H1.

---

## 3. Network prices and the answer to §15

### 3.1 Definition

Fix sites V and a symmetric wire price ℓ_ab > 0 on some pairs. Examples are ℓ = 1/|J_ab| for a coupling, or ℓ = Euclidean distance. A rate vector r on wires buys the graph tensor G_r = ⊗_e E_e(2)^{⊗ r_e n}, which can be produced by running couplings in many parallel copies. The **network price** of a tensor T is

  P_net(T) = inf { Σ_e r_e ℓ_e : G_r^{⊗(1+o(1))} ≥ T^{⊗n} asymptotically }.

This is the proposal's C^∞_H in a form compatible with Theorem A: each use of a link is priced, and restrictions (SLOCC) are free. Amplitudes are deliberately not priced here; they belong to the LOCC setting of §2.4. Write d for the shortest-path metric of ℓ, and Δ_S for a shared bit on S.

### 3.2 Lemma D (k-cycle restriction)

> **Lemma D.** Let C_k(n) be a cycle of k wires of dimension n. Then C_k(n) ≥ Δ_k(n^{2−o(1)}) by restriction.

*Proof.* Let edge label i_j sit on the edge v_j v_{j+1}, so party v_j holds (i_{j−1}, i_j). Take B ⊂ [1, n/k] with no non-trivial solution of b₂ + … + b_k = (k−1)b. Behrend's sphere construction gives |B| = n^{1−o(1)}, because the equation is "convex": points on a sphere averaging to a point on the same sphere must coincide. Party v_j (j ≥ 2) keeps the pairs with i_j − i_{j−1} ∈ B, and v₁ keeps those with i_k − i₁ ∈ (k−1)B. Any surviving tuple has consecutive differences b_j ∈ B summing to (k−1)b, so they are all equal. The survivors are exactly the arithmetic progressions (a, a+b, …, a+(k−1)b), and any one party's pair determines the whole progression. The restricted tensor is therefore a unit tensor of size ≥ (n/k)|B| = n^{2−o(1)}. ∎

For k = 3 this is the restriction used in [EG, §5.1]. `sgeom/behrend.py` verifies the support and local-injectivity claims by brute force for (k, n) = (3, 30), (4, 16) and (5, 11).

### 3.3 Theorem B (network prices of wires and shared labels)

> **Theorem B.** For any network with wire prices ℓ and shortest-path metric d:
> 1. P_net(E_ab) = d(a,b).
> 2. HK_d(S)/2 = cutLP_d(S) ≤ P_net(Δ_S) ≤ TSP_d(S)/2,
>    where cutLP is the Steiner undirected cut relaxation, HK is the Held–Karp (subtour) bound and TSP is the shortest tour, all on the metric closure.
> 3. If |S| ≤ 4, then P_net(Δ_S) = TSP_d(S)/2. In particular, for |S| = 3, P_net(Δ_S) = ½(d₁₂ + d₂₃ + d₁₃) **in every network**.
> 4. If the sites lie in a Hilbert space with ℓ = Euclidean length, then W(S) ≤ P_net(Δ_S).

*Proof sketch.*
(2, lower bound) For any cut C splitting S, flattening rank across C is a spectral point. It gives E_e(2) value 2 when e crosses C and 1 otherwise, and gives Δ_S(2) value 2. Monotonicity and multiplicativity then force Σ_{e∈δ(C)} r_e ≥ 1 for every such cut. The equality cutLP = HK/2 for metric costs is the parsimonious property of Goemans and Bertsimas (Math. Prog. 60, 1993); `test_core.py` also checks it numerically.
(2, upper bound) Route a tour through S along shortest paths. Lemma D at rate ½ per tour edge gives Δ_S at cost TSP/2, and contraction at relay vertices is a restriction.
(1) This is the case |S| = 2: the cut LP is the shortest path, achieved by swapping along it.
(3) For |S| = 4 the degree equations force x_AB = x_CD, x_AC = x_BD and x_AD = x_BC, with sum 2 and each ≤ 1. The subtour polytope is then the triangle whose vertices are the three tours, so HK = TSP. The case |S| = 3 is immediate.
(4) The prices of [EG, Thm 1.1] form a spectral price system with wire price equal to Euclidean length. Monotonicity and multiplicativity give W(S) ≤ Σ r_e ℓ_e. ∎

**Remark.** Combining (2) and (4) recovers a classical Cauchy–Crofton inequality, V₁(conv S) ≤ ½·(length of any closed curve through S). This is a useful consistency check on [EG]. Numerically the bounds in (2) usually coincide, which pins down P_net exactly. They agreed on every planar instance with up to 8 terminals (benchmark A1) and on every instance with ≤ 5 terminals. Gaps (cutLP < TSP/2) first appear at 6 terminals: in 120 random instances per (k, type), k = 6: 1 graph metric; k = 7: 3 graph, 3 3D; k = 9: 8 graph, 7 3D, 3 2D. In those cases the exact network price is open.

### 3.4 Corollary C: when do network prices obey the mean-width law?

> **Corollary C.** Let S ⊂ ℝ^m with Euclidean wire prices.
> (a) If S is in convex position in some 2-plane (any |S|), then P_net(Δ_S) = W(S) = ½·perimeter(conv S).
> (b) If |S| = 4, then P_net(Δ_S) = W(S) **iff** S is a planar convex quadrilateral (degenerate cases included).
> (c) If D ∈ conv{A,B,C}, then P_net(Δ_{ABCD}) − W(ABCD) = min over edges XY of ABC of ½(|XD| + |DY| − |XY|) > 0 unless D lies on an edge. In any spectral flat the difference is 0 [EG, Thm 5.3].
> (d) For a regular k-simplex with unit edges, P_net = k/2, while W = √π·E max(g₁, …, g_k) ≈ √(2π ln k).

*Proof.* (a) The lower bound is Theorem B(4). For the upper bound, the shortest tour is the hull boundary, so TSP/2 = per/2 = W. (b) Order S along an optimal tour A→B→C→D. For each direction u, the width of conv S in direction u is at most ½·Σ over the four tour edges of |⟨e, u⟩|, with equality iff the projection is unimodal along the tour. If the diagonals AC and BD are disjoint segments, which happens for every non-planar quadruple and every planar quadruple with a point inside the triangle of the others, a plane strictly separates {A, C} from {B, D}. That gives an open set of directions with strict inequality, so W < TSP/2 = P_net. If the diagonals meet, S is a planar convex quadrilateral and (a) applies. (c) The three tours on 4 points are exactly "insert D into one edge of ABC", and W(ABCD) = W(ABC). (d) The tour bound and the degree bound both give k/2, and the Gaussian formula gives W. ∎

**Numerical confirmation** (`results/geometry_benchmarks.json`, `fig_geometry_benchmarks.png`):

| Configuration | n | Law holds | Residual ε_W = (P_net − W)/W |
|---|---|---|---|
| planar, convex position, 4–7 sites | 357 | 100% | 0 (all) |
| planar, ≥1 interior site, 4–8 sites | 783 | 0% (all proved by the cut LP) | median 0.28% (k=4) to 4.0% (k=8); max 15.6% |
| 4 uniform points in a square | 4000 | non-convex fraction 0.306 (Sylvester: 11/36 = 0.3056) | interior-site increment = half the detour in 100% of cases |
| Gaussian clouds, d = 3, 4, 6, k = 4–6 | 1350 | 0% | medians 0.65%–15% |
| regular simplex k = 4 / 6 / 10 | – | no | +9.6% / +34% / +83% |

**Explicit certificate (equilateral triangle ABC, side 1, D at the centre).** Weight the singleton flattening ranks, which are spectral points, by y_A = y_B = y_C = ½ and y_D = 1/√3 − ½ ≈ 0.0774. Each wire's load is at most its length: y_A + y_B = 1 = |AB| and y_A + y_D = 1/√3 = |AD|. Each singleton flattening gives Δ_ABCD(2) the value 2. So P_net(Δ_ABCD) ≥ Σ_v y_v = ½·3 + 0.0774 = 1.5774. The 4-cycle A→B→C→D→A attains this, since half its length is (1 + 1 + 2/√3)/2 = 1.5774. The flat value is W = 1.5. The binding certificate is a positive combination of singleton cuts, i.e. vertex quantum functionals, and the Euclidean flat point plays no role in it.

**Interpretation.** P_net is a *supremum over the whole spectrum*. The Euclidean flat point is one dual certificate among many, and it is binding only for planar convex configurations. Whenever a site is interior or the configuration is non-planar, flattening ranks across cuts charge every site its singleton cut, and they dominate. Physically: *a network pays to reach every site; a spectral flat does not.* The interior-point prediction of §5.3 is the cleanest discriminator, and Corollary C(c) gives its size exactly.

**Experimental-design consequence (see also §7).** Residuals for planar configurations are small: the median is 0.3% among non-convex random quadruples in a square, and an equilateral triangle with its centre gives 5.2%. A finite-copy simulation that wants to see them needs better than 10⁻³ relative precision on multipartite costs, or must use the extremal configurations: centred interior sites, high dimensions, simplices.

---

## 4. A level-0 consistency test: the CAT(0) four-point inequality

Any candidate wire metric, whether from mutual information, arrival times or costs, can be the wire metric of a spectral point only if it satisfies the triangle inequality and (4.5) for every quadruple and each of its three diagonal pairings. These conditions are necessary, not sufficient, and cost O(N⁴) to check.

Immediate consequences:
- **Manhattan (ℓ₁) metrics fail.** On the unit square the diagonals give 8 against 4. The asymptotic network metric of a square lattice is ℓ₁, so **the regular lattice is not a valid positive control** for spectral-price geometry. Norm rigidity [EG, Lemma 4.2] says the same thing in the continuum.
- **Cycles and loops fail.** Opposite points on a cycle give the same violation, so ring couplings fail.
- **Intrinsic metrics of spheres fail.** Take N, S and two antipodal equator points: 2π² against π². This makes the proposal's caveat about "positively curved spatial slices" precise. Suppose a geodesic space's intrinsic metric is a spectral wire metric. By Thm 4.3 it embeds isometrically in a CAT(0) space, where its geodesics stay geodesics, so its image is convex and the space is itself CAT(0): nonpositively curved and contractible. *Intrinsic* positively curved or non-simply-connected geometries are therefore excluded. Their chordal (embedded Euclidean) metrics are not.
- **Tree metrics and ultrametrics pass**, since they are CAT(0). Euclidean metrics pass.

Large-N network metrics of the Model A ensembles (`results/network_geometry_largeN.json`):

| Ensemble | Quadruples violating (4.5) | Worst relative violation | Negative Gram mass | d_H (volume) | d_s (heat kernel) | 4-site law holds* |
|---|---|---|---|---|---|---|
| ring, N=400 | 20.2% | 96% | 0.25 | 1.01 | 1.03 | 100% (collinear) |
| grid 20×20 | 17.3% | 83% | 0.23 | 1.63 | 1.88 | 59% |
| random geometric 2D, N=400 | 4.2% | 46% | 0.13 | 1.63 | 1.43 | 2.5% |
| random geometric 3D, N=512 | 5.0% | 43% | 0.24 | 2.05 | 1.87 | 0.3% |
| random 3-regular, N=400 | 6.0% | 100% | 0.38 | 1.83 | 2.64 | 0.8% |
| hierarchical (tree), N=512 | **0%** | 0 | **0.00** | 1.03 | 2.21 | 0% |
| random weighted complete, N=400 | 2.0% | 64% | 0.39 | 2.64 | 0.64 | 0% |

\*Among quadruples whose 4×4 network metric is Euclidean-embeddable, the fraction with P_net = W (to 10⁻⁶).

Only the **hierarchical** couplings produce a wire metric that passes every necessary condition: it is an ultrametric, hence a tree metric, hence CAT(0) and Euclidean-embeddable. That points toward tree- or hyperbolic-like geometries (MERA and p-adic holography) as the natural home of network-price geometry, not flat lattices. Even there, the network price fails the mean-width law on every quadruple, because an ultrametric quadruple embeds as a non-planar tetrahedron.

The dimension estimates at these sizes are rough, with clear finite-size drift (grid d_H = 1.63 instead of 2). They are reported for completeness, not as evidence.

---

## 5. Experiment 1, quantum part: N = 10 XXZ ground states and OTOCs

**Setup** (`scripts/run_xxz_ensembles.py`, post-processed by `scripts/analyse_xxz_results.py`; figure `results/fig_xxz_ensembles.png`). The model is H = Σ J_ij(XX + YY + 0.5·ZZ) + Σ h_i Z_i with weak random fields h_i ∈ [−0.05, 0.05]. N = 10 (hierarchical: N = 8). Only the coupling matrix enters H. For each ensemble:
- **d_J:** network wire metric, the shortest path with price 1/|J|;
- **d_I = −log₂(I_ij/2):** ground-state mutual information, using the two-qubit maximum I₀ = 2 bits. With the first-pass choice I₀ = max I, the strongest pair always sits at distance 0, which collapses translation-invariant models;
- **τ_ij:** infinite-temperature OTOC arrival time, the first t with 2^{−N}Tr|[Z_i(t), Z_j]|² ≥ 0.2, computed by exact evolution with typicality over two random states.

ρ is Spearman rank correlation and ε_c the causal residual of §10 of the proposal. "(4.5) viol." is the fraction of quadruples violating the CAT(0) four-point inequality after metric closure. "Δ-ineq viol." is the fraction of triangle-inequality violations of the raw matrix.

| Ensemble | ρ(d_J,τ) | ρ(d_J,d_I) | ρ(d_I,τ) | ε_c(d_J,τ) | ε_c(d_I,τ) | (4.5) viol. d_J | (4.5) viol. d_I | (4.5) viol. τ | Δ-ineq viol. d_I | Δ-ineq viol. τ |
|---|---|---|---|---|---|---|---|---|---|---|
| ring (lattice control) | 0.98 | 0.98 | 0.95 | 0.10 | 0.28 | 0.38 | 0.00 | 0.38 | 0.00 | 0.28 |
| grid 5×2 (lattice control) | 0.97 | 0.95 | 0.98 | 0.16 | 0.26 | 0.24 | 0.02 | 0.26 | 0.00 | 0.27 |
| fully connected | – | – | 0.01 | – | 0.02 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| random 3-regular | 0.93 | 0.62 | 0.62 | 0.15 | 0.37 | 0.33 | 0.27 | 0.38 | 0.09 | 0.19 |
| random weighted (lognormal) | 0.97 | **0.28** | 0.35 | 0.16 | 0.55 | 0.11 | 0.03 | 0.00 | 0.10 | 0.18 |
| hierarchical (N = 8) | 0.89 | 0.65 | 0.58 | **0.08** | 0.31 | 0.00 | 0.04 | 0.07 | 0.07 | 0.00 |
| random geometric 2D (hidden) | 0.95 | 0.76 | 0.79 | 0.18 | 0.41 | 0.00 | 0.05 | 0.00 | 0.14 | 0.19 |

For the two ensembles with known geometry, the rank correlation with the hidden Euclidean distance is:

| Ensemble | d_J | d_I | τ |
|---|---|---|---|
| grid | 0.98 | 0.98 | 0.98 |
| random geometric 2D | 0.91 | **0.71** | **0.94** |

**Findings.**
1. **Dynamics reconstructs geometry better than ground-state entanglement.** Information-propagation arrival times track the coupling network in every structured ensemble (ρ = 0.89–0.98), and in the hidden-geometry ensemble they recover the hidden distances best (0.94). Ground-state mutual information works for clean lattices but degrades badly with disorder: ρ = 0.28 for lognormal couplings. The MI maps (figure, middle row) show why. Strong bonds form near-singlets, as in a random-singlet phase, and monogamy concentrates MI on those pairs. Hierarchical couplings show this most clearly, with MI only on the strongest dimers. This argues against using d_I as the proposal's reference distance outside clean systems.
2. **A light-cone relation already holds at N = 10.** τ is close to linear in d_J for lattices and regular graphs, with a front velocity of about 5J (the XX magnon velocity is 4J) and a fixed threshold offset. The linear causal residual is ε_c(d_J, τ) = 0.08–0.18 against 0.26–0.55 for d_I. For exponentially decaying couplings (geometric ensemble) τ is convex in d_J, because d_J then charges a per-hop overhead. This is a test of H5 at the level of *network* distance. It cannot be a test of spectral distance, since no spectral price of these states is computable (§1).
3. **Neither raw τ nor raw d_I is a metric.** About 18–28% of triples violate the triangle inequality for τ, and up to 14% for d_I. Both must be metrically closed before any geometric reading. After closure, τ inherits the network's (4.5) violations for lattices and regular graphs (0.26–0.38) and passes for weighted and geometric couplings.
4. **The fully connected model has no geometry.** Every pair is equivalent: τ ≈ 0.082 for all pairs, with a 5% spread from the weak fields. The gap is tiny (0.004), and d_I is uncorrelated with τ.

---

## 6. Single-copy optimal-control costs (finite-copy proxies)

**Setup** (`scripts/run_control.py`, `results/control_costs.json`). This is the proposal's "Bell / GHZ preparation cost by quantum optimal control". The drift is an always-on XXZ coupling (Δ = 0.5), with fast bounded local fields (X and Y on every qubit, |u| ≤ 10J). GRAPE uses exact gradients, 36 slices and 4 random restarts, with target fidelity F ≥ 0.99 starting from |0…0⟩. T_min is found by a scan followed by bisection. These are single-copy, finite-fidelity numbers, so local optimisation can only *overestimate* T_min.

| Test (what a spectral price would require) | Measured T_min | Spectral requirement |
|---|---|---|
| Additivity on disjoint supports, path 0–1–2–3: T(E₀₁ ⊗ E₂₃) = T(E₀₁) + T(E₂₃) | 0.475 | 0.409 + 0.409 = 0.818 |
| Flat triangle law, path 0–1–2: T(GHZ₀₁₂) = ½(T₀₁ + T₁₂ + T₀₂) | 0.597 | ½(0.409 + 0.409 + 0.578) = 0.698 |
| General spectral bounds: diam ≤ T(GHZ₀₁₂) ≤ ½·perimeter | 0.578 ≤ 0.597 ≤ 0.698 | satisfied |
| Triangle inequality: T₀₂ ≤ T₀₁ + T₁₂ | 0.578 ≤ 0.818 | satisfied |
| Interior site (equilateral + centre, J ∝ e^{−r/0.5}): T(GHZ_ABCD) = T(GHZ_ABC) | 0.306 vs 0.353 | equality |
| Restriction monotonicity: T(GHZ_ABC) ≤ T(GHZ_ABCD), since measuring D is a restriction | **0.353 > 0.306** | must hold |

Bell pairs in the triangle-plus-centre configuration: T(E_AB) = 0.275 and T(E_AD) = 0.252.

**Findings.**
1. **Elapsed time is grossly non-additive.** Two independent wires take 0.475, only 16% more than one wire, instead of twice as long. The 16% excess is the cost of suppressing the middle coupling with local control. Single-copy time cannot converge to a spectral price, as §2.3 and Theorem A predict.
2. **The flat triangle law fails for time by 14.5%,** although the general spectral bounds hold. A three-site test cannot separate "a spectral price on a non-flat space" from "not a spectral price at all". This is another reason the decisive test must use ≥ 4 sites.
3. **Unitary-only time is not even monotone under restriction.** With the centre strongly coupled to every corner, the four-site GHZ state is *faster* to make (0.306) than the three-site one (0.353), because without measurements the centre must be actively decoupled. Spectral prices treat that decoupling as free: a local measurement of D is a restriction. Allowing one final local measurement gives T(GHZ_ABC) ≤ 0.306, and the two values then become compatible with the flat law's equality. Single-copy time therefore cannot discriminate the interior-site prediction either way. The asymptotic network price can: it gives 1.577 against 1.5 (§3.4).

These single-copy numbers are useful as *protocol* benchmarks. They should not be read as estimates of asymptotic prices.

---

## 7. Continuum limit of network geometry

Do geometry-free couplings produce a network wire geometry that becomes a *valid* spectral wire metric in a continuum limit, and does the mean-width law then hold?

**Setup** (`scripts/run_continuum_limit.py`, `results/continuum_limit.json`). Hidden points are uniform in the unit square, with J_ij = exp(−r_ij/ξ) for r < 3ξ, ξ = 0.04, and wire price 1/J. Only J enters. The cheapest hop has length ξ, so in a dense network d_J → (e/ξ)·Euclidean. Statistics use 1500 quadruples with all hidden separations above 6ξ.

| N | mean degree | fitted scale (theory e/ξ = 68.0) | median distortion | quadruples violating (4.5) | ε_W, hidden-convex quadruples | ε_W, hidden-non-convex quadruples |
|---|---|---|---|---|---|---|
| 200 | 7.8 | 110.3 | 7.1% | 15.4% | 0.80% | 1.62% |
| 400 | 16 | 85.6 | 4.9% | 4.6% | 0.45% | 1.05% |
| 800 | 33 | 75.7 | 2.0% | 5.0% | 0.14% | 0.92% |
| 1600 | 65 | 71.4 | 0.85% | 2.1% | 0.062% | 0.66% |
| 3200 | 132 | 69.6 | 0.36% | 1.1% | **0.018%** | **0.62%** |

The exact continuum prediction from Corollary C for the same quadruple ensemble is 0 for convex quadruples and a median of **0.45%** for non-convex ones; 26.5% of these quadruples are non-convex.

**Reading.**
1. The network geometry of a geometry-free model *does* converge to a Euclidean wire metric. The scale tends to e/ξ, distortion falls to zero, and violations of (4.5) decay. **H2 and H3 survive** at the level of network prices.
2. In that same limit the mean-width law holds for convex quadruples (residual → 0). For non-convex quadruples it fails by an amount that does **not** vanish and approaches the exact half-detour prediction. **H4 fails, in exactly the pattern Corollary C predicts.**
3. Modelling remark: with J ∝ r^{−p} the dense-network wire price is ℓ ∝ r^p. Here p = 1 is marginal and gives Euclidean geometry directly. For p > 1 the metric collapses under relaying; for p < 1 it gives "snowflake" metrics r^p. Exponentially decaying couplings act like p = 1 at scales above ξ.

---

## 8. Revised hypotheses and next steps

### 8.1 Status of the proposal's hypotheses after WP1

| ID | Original hypothesis | Status | Suggested restatement |
|---|---|---|---|
| H1 | A physical resource theory admits spectral points | **Realised but degenerate.** SLOCC *is* Strassen's preorder (§2.1), but its prices cannot see J or t (Thm A). | **H1′:** an LOCC price system with minimal length κ > 0 (Prop. E) has a Euclidean wire metric on configurations with separations ≥ κ (discrete version of Q1; the continuum version is ruled out). |
| H2 | Binary prices define a nondegenerate metric | **Yes for network prices** (shortest path, Thm B1). Spectral consistency additionally needs (4.5), which lattices and rings fail. | Keep, and add the four-point test (4.5) as a pre-filter. |
| H3 | Some phases have low-dimensional continuum geometry | Geometric ensembles give d ≈ 2–3 at the network level and approach Euclidean metrics (§7). Lattices are excluded by (4.5). | Keep. Replace lattice positive controls with geometric ensembles. |
| H4 | Multipartite prices obey the mean-width law | **False for any network of two-body resources**, except planar convex configurations (Cor. C). 3-site tests are vacuous (Thm B3). | **H4′ (falsifiable alternative):** multipartite network prices equal TSP/2 on ≤ 4 sites. **H4″:** the flat point is the *binding dual certificate* only for planar convex sets. |
| H5, H6 | Common Lorentzian structure; universal IR Lorentz symmetry | See §5 (OTOC arrival times versus network distance). | Keep. Test with OTOCs on geometric ensembles at larger N. |
| H7 | Correlation changes induce geometric responses | Thm A: SLOCC prices of states are constant on Zariski-open sets of a trajectory, so state dependence is invisible at α = 0. | Experiment 2 must use LOCC (α > 0) or vanishing-error conversion rates. |

### 8.2 What the results say about the programme

1. **Treat spectral prices as shadow prices, not costs.** Operational costs are suprema over the spectrum (Strassen duality), while the [EG] flat point is one consistent exchange rate. The Euclidean point is tight on every wire of a Euclidean network, and it remains the *binding* certificate for shared labels exactly in the planar convex case. A sharper version of the programme: *define emergent geometry as the binding dual certificate of physical conversion problems*. Then ask when that certificate is a Euclidean flat point rather than a mixture of cut functionals.
2. **Interior-site freeness cannot come from bipartite (two-body) resources.** If every elementary resource is bipartite, the singleton cut at an interior site always charges it (Cor. C(c)). Rescuing the mean-width law operationally needs elementary multipartite resources whose price is the mean width of their support, which comes close to assuming the geometry. This is the most important conceptual finding of WP1.
3. **Tree-like geometry is the natural home of network prices.** Hierarchical couplings are the only ensemble that passes (4.5). On tree metrics the network price of a shared label is the Steiner length (TSP/2 = Steiner on trees). An open question: is there a single spectral point on a finite tree metric whose shared-label price is the Steiner length? If so, network prices and spectral prices would coincide exactly on trees, which connects naturally to MERA and p-adic holography.
4. **De-prioritise finite-copy optimal control as a route to spectral prices.** Theorem A and the parallelism obstruction show single-copy times cannot converge to spectral prices. Use optimal control only as a source of *protocols*, and evaluate costs by resource counting.

### 8.3 Concrete next steps, in priority order

1. **Q1, discrete version (theory, highest value):** continuum flats at α > 0 are ruled out (Prop. E). Next, ask whether a κ-separated Euclidean configuration, such as a lattice with spacing ≥ κ or the vertices of a simplex, carries an LOCC price system. Start with graph tensors and shared labels, where Jensen–Vrana values are explicit. On states supported on a pair (a,b), with Schmidt weights λᵢ of the unnormalised state, the price must be H = d(a,b)·log₂ Σλᵢ^{κ/d(a,b)}, with d in price units. This follows from the subset normalisation of [EG, §2.2] together with Jensen and Vrana's bipartite spectrum f_β = Σλ^β, β ∈ [0,1]. It is a Rényi-type wire price that interpolates between log-rank at large d and the norm at d = κ.
2. **Decisive 4-site test in the amplitude-sensitive regime.** Use an equilateral triangle plus its centre with Euclidean wire prices. The network price (SLOCC) is 1.577 against the flat value 1.5. Compute LOCC rates with vanishing error (Vrana–Christandl combinatorial degeneration) to see whether the 5.2% gap survives at α > 0.
3. **Shadow-price computation:** for each target, extract the dual-optimal certificate (cut moats versus Euclidean point) and map where the Euclidean point is binding.
4. **Trees:** test the Steiner-price conjecture for spectral points on small tree metrics using the extension theorem [EG, Thm 3.1].
5. **Numerics:** push OTOC causal-structure tests to N = 14–16 (Krylov methods) on geometric ensembles with power-law J ∝ r^{−1}. This is the choice for which the dense-network wire price is exactly linear in distance, as explained in §7.

---

## 9. References used in this note

- [EG] OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, 24 Nov 2026, [github.com/openai/math](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf).
- W. Dür, G. Vidal, J. I. Cirac, *Three qubits can be entangled in two inequivalent ways*, PRA 62, 062314 (2000).
- A. K. Jensen, P. Vrana, *The asymptotic spectrum of LOCC transformations*, IEEE TIT 66 (2020), [arXiv:1807.05130](https://arxiv.org/abs/1807.05130).
- P. Vrana, *A family of multipartite entanglement measures*, CMP (2023), [arXiv:2008.11108](https://arxiv.org/abs/2008.11108).
- P. Vrana, M. Christandl, *Distillation of Greenberger–Horne–Zeilinger states by combinatorial methods*, IEEE TIT 65 (2019), [arXiv:1805.09096](https://arxiv.org/abs/1805.09096).
- M. Christandl, V. Lysikov, V. Steffan, A. H. Werner, F. Witteveen, *The resource theory of tensor networks*, Quantum 8, 1560 (2024), [arXiv:2307.07394](https://arxiv.org/abs/2307.07394).
- M. Christandl, P. Vrana, J. Zuiddam, *Asymptotic tensor rank of graph tensors: beyond matrix multiplication*, Comput. Complexity 28 (2019), [arXiv:1609.07476](https://arxiv.org/abs/1609.07476).
- M. X. Goemans, D. J. Bertsimas, *Survivable networks, linear programming relaxations and the parsimonious property*, Math. Prog. 60 (1993).
- A. M. Childs, D. W. Leung, F. Verstraete, G. Vidal, *Asymptotic entanglement capacity of the Ising and anisotropic Heisenberg interactions*, QIC 3 (2003), [arXiv:quant-ph/0207052](https://arxiv.org/abs/quant-ph/0207052).
- F. A. Behrend, *On sets of integers which contain no three terms in arithmetical progression*, PNAS 32 (1946); the convex-equation version is in, e.g., [arXiv:2306.08567](https://arxiv.org/abs/2306.08567).
