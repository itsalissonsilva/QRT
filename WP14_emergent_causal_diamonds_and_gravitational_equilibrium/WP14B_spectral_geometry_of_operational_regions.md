# WP14B — Genuine spectral geometry on the same operational sections

28 November 2026. **Result:** standardized Bell services implemented by the principal shift QCA select a genuine laminar geometric fiber on its actual central event sections. Source budgets and arrival times are calculated independently and agree after one scale calibration in the homogeneous service model. Heterogeneous costs and delay controls break that comparison. The result concerns an explicitly declared successful-branch resource convention, not universal minimum preparation time, a unique complete spectral point, or nonzero three-dimensional curvature.

Status labels and baseline boundaries are those of A. [Code](code/operational_intervals.py), [spectral data](data/spectral_sections.json), [validation](data/operational_validation.json), [sources](ledgers/spectral_sources.md). No supplied-ball Regge experiment is repeated.

## B1. From actual events to resource parties

Use the interval D_L reconstructed in A and its central tick section

\[
V_L=\{(x_j,L):x_j=-L+2j,\quad j=0,\ldots,L\}.
\]

These are the same events used by the characteristic-algebra construction in A/C. Adjacent section parties are separated by two microscopic links. The central section is selected by the supplied symmetric endpoint/clock structure; its existence does not prove that an arbitrary partial order has a preferred foliation.

Each party has fixed-charge logical registers: two internal flavors with one excitation. Two such logical registers at one laboratory can be entangled by a local number-preserving unitary. Number is conserved including ancillary registers and discarded fixed-charge systems. Logical filters that reduce the number of retained registers can therefore be implemented without falsely assuming that an actual excitation is destroyed. Independent copies or extra registered flavors provide parallel capacity. A fixed finite-capacity wire is not allowed unlimited transmissions in one tick.

This local control class explicitly includes non-Gaussian encoded entangling gates and instruments. It is larger than the quadratic chirality/flavor mixing sufficient for routing. For example, with logical flips X_R=R_0†R_1+R_1†R_0 and X_L=L_0†L_1+L_1†L_0, the local gate exp(−iπX_RX_L/4) sends |00> to (|00>−i|11>)/√2; a local phase gives a Bell pair. Both flips and their product preserve number, but the product is quartic in the fermionic fields. Quadratic number-preserving mixing alone would map a two-particle Slater preparation to another Slater preparation; the displayed Bell state's one-body covariance is I_4/2 and is not a rank-two projection. Thus Bell preparation is a declared admissible local service, not a consequence of the free shift or its quasifree reference.

The resource preparation experiment begins with product auxiliary registers across sites, freely prepared locally. The correlated modular reference state is not supplied as free consumable entanglement in this cost model. Allowing it as a resource would change the optimization and require its own accounting. Local preparation has zero **communication** cost, not zero physical energy, apparatus complexity or duration by a derived law.

## B2. The QCA realizes the source services at the section deadline

For adjacent section targets x,x+2 at tick L, prepare a logical Bell pair at the intervening event (x+1,L−1). Put its halves in opposite chiralities. The next QCA step sends one half to (x,L) and the other to (x+2,L). This source event lies in D_L. Two actual logical-qubit channel crossings occur, and both outputs arrive on the same target section. No stationary memory or parity-violating wait is added.

The Bell service costs c_j=2 transmitted logical qubits, counted from its actual two trajectories. Its two-unit cost is not defined from a distance or an arrival time. Independent ideal channel tomography verifies one perfect qubit channel on each trajectory, including coherent superpositions; the number-conserving fermionic implementation fixes the known exchange phases by a consistent register ordering. The spectral tensor is the logical fixed-charge tensor, not the odd CAR generator itself.

At the final section, local equality/fusion filters turn the parallel neighboring Bell resources into a shared label. For m consecutive target parties and q-level Bell states, write the normalized source as a sum over its m−1 edge labels. At each internal party apply

\[
K|i,j\rangle=\delta_{ij}|i\rangle.
\]

K is a contraction; a flag and a failure Kraus operator complete a physical instrument. The successful normalized output is q^−1/2Σ_i|i>^⊗m and the joint success probability is q^−(m−2). All flags are retained. For omitted intermediate target sites, use a local Bell/equality contraction that removes their output label; the success probability changes, while the cut-rank resource statement remains valid. Classical records can be compared later. This branch-conditioned resource at a recorded section is not an already announced deterministic entangled state available to every party at that same tick.

**N.** The executable constructs the resulting tensors for q=2,3 and m=2,…,5, checking the normalized state and exact success probability. For m=5 the probabilities are 1/8 and 1/27. The q=3 source is an asymptotic qubit-rate example, not a claim that one two-flavor logical qubit has dimension three: many copies encode q^n labels in ceil(n log_2 q) logical qubits, with vanishing rate overhead. The record's noninteger general-q crossing number is a rate, not a literal fractional channel use.

The operational resource convention is consequently precise: standardized Bell-source services whose outputs occupy the section; additive transmitted-qubit budgets; free local encoded tensor restrictions with recorded nonzero branches; and asymptotic independent copies. This is ordinary restriction, with physical implementations and success records. If expected retries, guaranteed delivery, causal announcement of Pauli frames, energy, or a fixed hard capacity/deadline are included in the objective, it becomes a different resource problem. The present cost theorem must not be silently transferred to it.

## B3. Source cost theorem and genuinely spectral completion

**P B.1.** In the declared path service model, the asymptotic source cost of Δ_S(q), a q-dimensional shared label on a subset S of section parties, is

\[
C(\Delta_S(q))=\log_2q\sum_{j:\,C_j\text{ splits }S}c_j,
\qquad c_j=2.
\tag{B.1}
\]

*Lower bound.* Cut the path between section parties j and j+1. The target has Schmidt rank q across this cut exactly when S meets both sides. Each Bell bit on this source edge contributes at most a factor two to that rank; local restrictions cannot increase it. The source preparation realizes that bit by two distinct microscopic-cut crossings, one on each side of its intervening source. Each relevant microscopic spatial cut therefore requires at least n log_2q transmitted qubit dimensions for n output copies. Initial auxiliary resources are product across cuts and there is no alternate route. Summing the independent edge requirements in the additive budget gives the lower bound. Ignoring a nonzero success probability cannot evade a rank bound.

*Upper bound.* Supply ceil(n log_2q) Bell bits on every edge of the minimal section path connecting S. Independent parallel copies realize them at the section deadline. Local equality filters fuse the labels; contractions remove parties outside S. Binary compression/restriction supplies q^n shared labels. Dividing by n removes rounding. ∎

Equation (B.1) is exact under the specified service rules. It is not a global optimum over all possible controls, initial reference-state entanglement or probability-sensitive objectives. Nevertheless it is a real improvement over an unrelated abstract source layer: the services, their crossing counts and their target events are implemented by the same QCA that produced D_L.

Now reconstruct coordinates from measured service budgets:

\[
y_0=0,\quad y_j=\sum_{k<j}c_k,\quad W(V)=\sum_jc_j,
\quad\mu_j=c_j/W(V).
\]

The cuts C_j are nested. The genuine noncrossing **upper** quantum functional gives a completion with

\[
F(\Delta_S(q))=q^{p(S)},\qquad
p(S)=\sum_j\mu_j1_{C_j\text{ splits }S}
=\frac{\max_{i\in S}y_i-\min_{i\in S}y_i}{W(V)}.
\tag{B.2}
\]

Its existence is the imported [Vrana–Zuiddam noncrossing upper theorem](https://arxiv.org/html/2611.34664v1). It is not the assertion that a geometric mean of flattening ranks is additive on arbitrary tensors. On shared-label generators the lower and upper bounds coincide, which is all (B.2) requires. For a line, V1 of the convex hull is its span. Thus the measured service data select a genuine normalized Euclidean line fiber after the measurements, not by first inserting Euclidean coordinates.

More generally retain the actual full-party tensor semiring, its coherent block sum and inherited restriction preorder. Let A_V be the actual image generated by Δ_S(2), rather than a free formal polynomial semiring with forgotten relations.

Here coherent block sum is the declared composition of resource tensors with shared coherent flags; it is not classical randomization over source outputs and is not asserted to be a free preparation of those flags. Fixed-charge encodings can represent the flagged logical spaces with suitable charged ancillas. This distinction is necessary when connecting the physical services to the mathematical semiring.

Under the Strassen-preorder hypotheses the exact extension criterion is

\[
\Delta_p\ne\varnothing\iff
\forall P,Q\in\mathbb N[x_S],\quad
P(\Delta)\le Q(\Delta)\Longrightarrow P(2^p)\le Q(2^p).
\tag{B.3}
\]

Resource equalities in both directions make evaluation well defined, the condition gives monotonicity on A_V, and the spectral extension theorem along an order embedding supplies a full point. Comparison with neighboring powers of two fixes other integer q. The [Wigderson–Zuiddam extension theorem](https://www.math.ias.edu/~avi/PUBLICATIONS/Wigderson_Zuiddam_Final_2025.pdf) and the [Euclidean-price existence theorem](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) retain their WP-S2 hypotheses. (B.3) is an infinite criterion; finite screens are rejection certificates, not a sufficient algorithm.

## B4. Independent causal–spectral comparison under one calibration

First-arrival time is independently inferred from the routed QCA channels. For section parties i,j, the fastest signal takes |x_j−x_i| ticks: a route of that duration exists and one link per tick is the measured upper speed. The source cost is independently obtained from the cut lower bound and the service trajectories. Calibrate c using only the first neighboring section pair:

\[
c=\frac{d_{spec}(0,1)}{t_{arrival}(0,1)}=\frac2{2\tau}.
\]

Then all other pairs satisfy d_spec(i,j)=c t_arrival(i,j). After giving each budget unit physical length a, the physical speed is a/τ, and the central-section spacing is 2a. The equality follows from independently counted crossings and perfect homogeneous routing; it was not imposed as a distance definition.

**N.** L=6 gives seven actual central events. One pair fixes the scale and twenty held-out pairs agree exactly. All 127 nonempty shared-label subset prices satisfy (B.2). The dataset retains the source events, individual crossing records, routing arrivals, normalized weights and reconstructed coordinates. These are exact-model measurements; channel noise and finite tomography would require confidence intervals on both independently estimated quantities.

This compares a symmetric communication budget with first directed arrivals in a homogeneous bidirectional process. Causal order alone has no clock normalization, no preferred spatial length, no source price and no volume density. A clock standard and the service convention are essential; the metric is not selected by vacuum correlations.

**Negative controls.** Keep the exact QCA transport and change independently declared positive source tariffs to (1,1.5,.7,2,1.2,.9). The resulting source prices remain a valid weighted line/laminar fiber, but the first-pair calibration misses other pair costs by as much as 2.8 budget units. The tariff is an additional resource convention, so identical dynamics cannot select it uniquely. Separately, charge-preserving delay registers can hold information for prescribed extra ticks before the same unit-capacity transmission, leaving crossing capacity unchanged while changing elapsed arrival times. The stored illustrative service times (2,6,2,4,2,2) cannot all match equal costs (2,…,2) under one scale. This delay-line extension includes storage and has a different reachability relation; it is not inserted into the parity-preserving principal model. Direction-dependent propagation would be another obstruction to matching a symmetric price with both directed times.

In two dimensions even unweighted graph costs can fail spectral compatibility. A square with sides one and graph diagonals two gives squared-diagonal sum eight against squared-side sum four, violating the necessary spectral four-point inequality. Graph distance must not be promoted to a Euclidean spectral geometry by definition. The line theorem does not repair this higher-dimensional obstruction.

## B5. Restrictions, overlaps and geometric observable sufficiency

For a positive-width region U of the same selected section, define λ_U=W(U). The inherited normalized restriction has

\[
e_U=\log_2F_V(\Delta_U(2))=\lambda_U/\lambda_V,
\qquad F_U(T)=F_V(\iota T)^{1/e_U}.
\]

Padding is not a homomorphism for the two different full-party block sums; the exponent must not be omitted. The dimensionful identity is

\[
\lambda_U\log_2F_U(T)=\lambda_V\log_2F_V(\iota T).
\tag{B.4}
\]

For normalized wire lengths d_U, λ_Ud_U=λ_Vd_V on overlaps. Transition factors c_UV=λ_U/λ_V obey c_UV c_VW=c_UW. The global measured path width trivializes this positive scale cocycle, and normalized nested restrictions compose. A singleton or zero-width region does not admit the displayed nontrivial normalization; keep its zero price separately.

The numerical section audit checks every overlapping wire for three positive-width regional windows and the triple scale cocycle. The known global upper point supplies full normalized restrictions if that completion is chosen. Measured generator agreement by itself establishes only agreement on the generated resource subsemiring; it is not a measurement of every overlap tensor. Nor is spectral overlap equality an identification of the physical algebras or their modular embeddings; A/C supply those separately.

Full-fiber uniqueness remains unnecessary for fixed geometric observables. If all admissible completions agree on the finite scaled generators used in an observable, any fixed function of those values agrees throughout the fiber. In a nondegenerate Euclidean simplex realization this includes edge Gram matrices, angles and volumes, and the required alternating V1 sums. It does not identify the full state, arbitrary tensor evaluations or symplectic structure. The ordinary complete profile still loses GHZ amplitudes and phases under reversible filtering.

The construction works on the specified central sections and overlapping windows of a common section. A tilted maximal antichain need not have the same service deadlines, characteristic algebra, width or local resource convention. Comparing different foliations requires explicit process maps and scale transport; no foliation-independent spectral spatial geometry is inferred from a finite poset alone.

## B6. Probability and the remaining curvature boundary

Preserve WP13's short-pulse control. With a logical H=gZ⊗Z and input |++>, every 0<t<π/(4g) already has Schmidt rank two. A Bell filter succeeds with p=2sin²(gt)∼2g²t². Free nonzero postselection collapses the infimum pulse-time cost to zero, while that protocol's expected retry time t/p diverges as t→0. The finite-capacity communication budget in B.1 remains positive because nonlocal rank requires channel crossings from initially product resources. These two resource costs are different experiments.

Even in the present constructive protocol, expected repetition of all fusion filters costs more than the successful-branch source budget: q^(m−2) repetitions for the displayed consecutive m-party protocol. Better probability-sensitive protocols may exist, but are not analyzed by ordinary restriction. Deterministic Bell fusion with classically propagated correction frames is a valid further protocol only when its records, causal delivery times and storage are priced or explicitly free. No equality between its deadline cost and (B.1) is claimed.

When operationally realized shape-matched pure three-dimensional complexes with manifold edge links become available, the preserved identity is

\[
2\pi\mathcal S_{spec}^{int}=\sum_{e\,int}l_e\epsilon_e,
\qquad \mathcal S_{spec}^{int}\longrightarrow\frac1{4\pi}\int R^{(3)}dV
\]

under the established boundary subtraction, metric-scale, nondegeneracy/fatness and controlled refinement hypotheses. Weighting that curvature measure requires an independently reconstructed lapse. B's line region has no nonzero intrinsic three-dimensional scalar curvature, and the 1+1 algebraic bridge in C/E does not validate a 3D Regge experiment. This higher-dimensional implication remains conditional.

**Gate 2:** passed for the actual QCA central sections and the declared source-budget convention, including genuine completion, independent propagation comparison and normalized overlaps. A vacuum-selected unique full spectrum, universal price–arrival equivalence, arbitrary-section equivalence and three-dimensional physical curvature remain unestablished.
