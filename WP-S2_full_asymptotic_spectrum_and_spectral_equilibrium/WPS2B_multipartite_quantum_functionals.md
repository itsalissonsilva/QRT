# WP-S2B — Genuine multipartite quantum functionals

28 November 2026. **Result:** exact discrimination beyond every fixed-state bipartite Schmidt spectrum; an exact isometric-process lift beyond the complete Hilbert–Schmidt support-weight hierarchy; and a sharp limitation of singleton-weighted geometric prices. See [data](results/multipartite.json), [process data](results/process_witness.json), and [code](code/run_experiments.py).

## B1. Precise definitions and current theorem status

Fix nonzero T∈⊗_i C^{d_i}. Let X_T be the projective orbit closure under ∏_i GL(d_i), represented by unit vectors. Taking a projective closure avoids treating the zero vector as a normalized state. For θ_i≥0, Σ_iθ_i=1, define

\[
 E_\theta(T)=\max_{\psi\in X_T}\sum_i\theta_i S(\rho_i^\psi),\qquad F_\theta(T)=2^{E_\theta(T)}.
\]

S in this report means von Neumann entropy in **base two**; Rényi entropy is written H_α. F(0)=0. The formula uses local filtering orbit data, not the entropies of the actual normalized input alone.

**L.** For singleton weights, upper and lower quantum functionals agree and are genuine spectral points over C. For general bipartition weights the orbit-entropy formula defines the **lower** functional. The upper functional uses the supremum of weighted entropies H(λ^(b)/n) over n and tuples of partitions whose joint isotypic projector acts nontrivially on T^{⊗n}. Noncrossing bipartitions have commuting projectors. These are the definitions of [Christandl–Vrana–Zuiddam, §3](https://arxiv.org/html/1709.07851).

The source audit changes the inherited literature status:

| Result | Status at 28 November 2026 |
|---|---|
| Singleton upper/lower quantum functionals | Universal spectral points |
| Strassen **upper support** functional over C | Equals singleton quantum functional: [Sakabe–Doğan–Walter, Theorem 1.1](https://arxiv.org/html/2601.21553v1) |
| Lower functional with genuinely nonsingleton bipartition mass | Not universally spectral in general; explicit separation from upper: [Botero et al., Theorems 3.1, 3.14](https://arxiv.org/html/2604.18283v1) |
| Upper functional supported on pairwise noncrossing cuts | Universal spectral point: [Vrana–Zuiddam, Theorem 1.9](https://arxiv.org/html/2611.34664v1), recent preprint |
| Arbitrary crossing-weighted entropy/projector construction | No blanket spectral-point claim; projector order and even normalization can fail |

A single balanced cut illustrates the distinction: the upper functional is flattening rank, whereas partywise local filtering need not maximize the entropy up to that rank. Grouping all parties on each side changes the available filtering group.

## B2. What the complete singleton family reconstructs

Let E(T)⊂R^k be the compact set of singleton entropy vectors obtained from X_T. It is an entropy image of a moment polytope; it is not itself automatically a polytope or convex. The function θ↦E_θ(T) is its support function restricted to nonnegative directions.

**P B.1.** Knowing every θ in the simplex determines exactly

\[
 D(T)=\overline{\operatorname{conv}E(T)-\mathbb R_{\ge0}^k}
 =\{x:\theta\cdot x\le E_\theta(T)\text{ for every }\theta\ge0\}.
\]

The right side also uses arbitrary nonnegative θ by homogeneity. To prove the assertion, support functions are unchanged by convexification and subtraction of the positive cone. Conversely, separation of a point outside this closed convex downward set has a nonnegative normal: a negative component would make its support infinite along a downward ray. ∎

Thus one obtains the closed convex downward hull and its Pareto support, not the full entropy image, its lower boundary, or the underlying marginal-eigenvalue polytope. Strictly positive weights determine boundary weights by continuity. For a simple information-loss control, {(1,1)} and {(1,1),(0,0)} have the same positive support function but different convex hulls. This is a convex-geometric example, not an asserted pair of tensor entropy regions.

Entanglement polytopes constrain **possible filtered marginals**, which is operationally different from tomography of one state. [Walter et al.](https://arxiv.org/html/1208.0365) supply the three-qubit polytopes used below. [Bürgisser et al.](https://arxiv.org/abs/1804.04739) supply scaling/weak-membership algorithms; failure of an unconstrained numerical optimizer is not a certificate of polytope exclusion. No uncertified optimizer output is used as an exact spectral value here.

## B3. An exact stronger GHZ/W comparison

Write

\[
 |g_p\rangle=\sqrt p|000\rangle+\sqrt{1-p}|111\rangle,
 \qquad |w\rangle=(|100\rangle+|010\rangle+|001\rangle)/\sqrt3.
\]

**P B.2 — complete bipartite-spectral degeneracy.** At p=2/3, g_p and w have identical nonzero Schmidt weights (2/3,1/3) across **every** nontrivial bipartition. All their flattening ranks, all Rényi entropies, all one-cut pure-state LOCC points, and all regional entropy values agree. Nevertheless

\[
 F_{(1/3,1/3,1/3)}(g_{2/3})=2,
 \quad F_{(1/3,1/3,1/3)}(w)=2^{h_2(1/3)}=1.88988157484231\ldots.
\]

*Proof.* Every reduced single-qubit state has eigenvalues (2/3,1/3); purity equates complementary spectra. An invertible diagonal filter maps g_p to balanced GHZ, whose three marginals simultaneously attain the qubit entropy bound one. For the W orbit closure, let x_i be the smaller marginal eigenvalues. Its polytope has 0≤x_i≤1/2 and Σ_ix_i≤1, in addition to the marginal compatibility inequalities. Concavity of h_2 and monotonicity on [0,1/2] give

\[
 \tfrac13\sum_i h_2(x_i)\le h_2((\sum_i x_i)/3)\le h_2(1/3).
\]

The W representative attains x_i=1/3. This proves both values and the separation. ∎

The standard balanced GHZ/W comparison also follows, but is weaker because its actual entropies differ. The stronger example establishes information beyond **the full collection of bipartite spectra**, not only beyond rank. It does not reconstruct a spatial arrangement. It detects the joint attainability of marginal entropies under local filtering and asymptotic resource obstructions.

For example, conversion of n W tensors into m GHZ tensors with the stipulated subexponential currency overhead obeys m/n≤h_2(1/3), using this spectral point. All flattening ranks give only m/n≤1. This is a rigorous operational inequality, not a geometric interpretation or a claim that this inequality alone determines every conversion task.

## B4. Exact process lift and the scope of the weight hierarchy

**P B.3.** Consider the isometry

\[
 V_\psi:\mathbb C^2\longrightarrow\mathbb C^2_B\otimes(\mathbb C^2)^{\otimes3},
 \qquad V_\psi|x\rangle=|x\rangle_B\otimes|\psi\rangle_{ACD}.
\]

Use ψ=g_(2/3) or w. Its normalized Choi vector is Bell_RB⊗ψ_ACD, with **five separate parties**. These two Choi tensors have the same Schmidt spectrum across every bipartition, because a cut spectrum is the product of a Bell cut spectrum and a cut spectrum of ψ. Their uniform singleton functionals are

\[
 F_{\rm unif}(J_{V_g})=2,
 \qquad F_{\rm unif}(J_{V_w})=2^{2/5+(3/5)h_2(1/3)}.
\]

Define the complete raw operator-support hierarchy for this isometry as follows. For each output subset J, choose a Hilbert–Schmidt orthonormal operator basis {O_a} on J, extend by the identity outside J, and decompose V†O_aV into identity and traceless input components. Sum squared coefficient norms in each input support sector. This is the natural quadratic hierarchy underlying the WP9 unitary construction, but we do **not** impose its unitary total-weight normalization on an isometry.

*Proof of equality of all weights.* Write J=B^ε∪L, L⊂{A,C,D}. A product output basis element pulls back to A_B^ε times the scalar expectation Tr(ρ_L B_L). Completeness of the spectator basis gives

\[
 \sum_b|\operatorname{Tr}(\rho_L B_b)|^2=\operatorname{Tr}\rho_L^2.
\]

The input identity/traceless projection contributes a constant depending only on ε and the fixed input dimension. Every weight therefore depends on ψ only through the purities of its marginals. These coincide in B.2. This applies to every J, not just single outputs. The quantum functional factorization follows from padding of each product factor and the entropy optimization of B.2. ∎

The direct Pauli enumeration over all 15 nonempty output subsets gives maximum difference 1.33×10^−15. The transmission part is nontrivial, but the distinguishing entanglement is a prepared spectator resource. This is an exact counterexample to sufficiency of a quadratic support hierarchy for general isometric processes. It is **not** a found counterexample within fully exposed square unitaries with every input accessible. Extending it to that domain remains open.

The hierarchy's normalization needs an additional baseline correction. For an arbitrary isometry V:C^d→C^e and an HS-orthonormal basis of the **full output** algebra, completeness gives Σ_a||V†O_aV||²_HS=d². Multiplying by the WP9 unitary factor e/d gives ed, not e² unless d=e. Thus the WP10.0 statement that the same sum rule automatically extends to arbitrary dimension-changing isometries is too broad. Here d=2,e=16: the raw total is 4, with identity/traceless weights (1,3), and that factor would give 32 rather than 256. B.3 uses the explicitly defined raw hierarchy, so its equality is unaffected.

There cannot be a universal analogue of the WP9 Petz identity expressing this quantum functional solely in the complete cut Schmidt spectra: B.3 provides identical inputs to any such formula and unequal outputs. A new identity would have to retain joint filtering/process data. WP9's identity itself remains valid under its flat-Choi hypothesis and its stated support conventions.

## B5. Benchmark coverage and negative controls

The dataset stores the tensor array, every inequivalent cut spectrum, rank and entropy, and certified bounds on the uniform singleton functional. It includes GHZ, W, the matched GHZ, two Bell pairs, a four-qubit cluster, a five-cycle graph state, a product of overlapping shared-label hyperedges, a CCZ phase hypergraph state, AME(4,3), a random four-qubit vector, and CNOT/Toffoli/Haar unitary Choi tensors. The AME tensor is

\[
 \tfrac13\sum_{i,j\in\mathbb Z_3}|i,j,i+j,i+2j\rangle.
\]

Every two-party reduction is I_9/9, so it is also a four-leg qutrit perfect tensor and a calibration for an erasure-correcting encoding. The code verifies this directly.

| Family | Exact uniform F | Meaning / limitation |
|---|---:|---|
| GHZ3 and filtered GHZ3 | 2 | SLOCC-invariant, amplitude blind |
| W3 | 1.88988157484231 | Joint entropy constraint |
| Two Bell pairs, cluster4, graph5 | 2 | Singleton family does not distinguish these |
| Hyperedges {012},{123} | 2^(3/2) | Exact product certificate, varying local dimensions |
| AME(4,3) / perfect tensor | 3 | Maximal local entropies; also stronger cut property |
| CNOT, Toffoli, Haar Choi | 2 | All singleton marginals flat; singleton family misses scrambling differences |
| Random4 and CCZ phase tensor | Bound interval only | Fixed-state entropy lower bound; singleton rank upper bound |

For any nonzero tensor, 2^(Σθ_iS(ρ_i))≤F_θ(T)≤∏r_i(T)^{θ_i}. Numerics use exactly this interval when no analytic certificate is supplied. A hypergraph **state** made by phase gates and a shared-label **hypergraph tensor** are distinct objects.

Classical mixtures have no canonical pure tensor representative without a chosen purification. Therefore the data do not compare a mixed classical GHZ sharing channel and a coherent GHZ preparation by silently giving an environment to a free party. The original WP9 secret-sharing/CMI experiments remain the operational calibration for that distinction.

## B6. Standard quantum points and geometric prices

**P B.4.** For a padded shared label Δ_S(q), |S|≥2,

\[
 \log_q F_\theta(\Delta_S(q))=\sum_{i\in S}\theta_i.
\]

Each occupied marginal has rank at most q and every unoccupied party stays pure. The standard GHZ representative simultaneously saturates these bounds. For |S|=1 the exponent is **zero**, not θ_i: the label is a local vector. This exception is essential.

In particular p_ij=θ_i+θ_j. For any four distinct parties,

\[
 p_{12}+p_{34}=p_{13}+p_{24}=p_{14}+p_{23}.
\]

A Euclidean square violates this identity, although EG supplies a genuine geometric extension. The regular tetrahedron's normalized edge price is 1/W≈0.548 rather than the singleton symmetric value 1/2. The singleton family is thus insufficient.

There is a useful positive boundary case: **every Euclidean triangle** is realized on shared-label generators by

\[
 \theta_i=(l_{ij}+l_{ik}-l_{jk})/(l_{12}+l_{23}+l_{31}).
\]

These are nonnegative, sum to one, and give p_ij=l_ij/W with W=perimeter/2. The subsemiring values then follow by addition and multiplication. This does not prove that this particular point extends to a whole Euclidean plane with all its tensor evaluations preserved.

For an equilateral outer triangle plus its centroid, generator compatibility forces θ_centroid=0 because the outer shared label already has normalized price one. Outer wire prices force θ_outer=1/3, giving centroid-to-vertex price 1/3, whereas Euclidean normalization requires 2/(3√3). This decisive four-site test separates a genuine geometric fiber from singleton formulas.

Generalized laminar **upper** functionals overcome star metrics in tree-like cases; arbitrary Euclidean configurations need more of the spectrum. C proves exactly what is available. No arbitrary weighted entropy supremum is substituted for a spectral point.

![Multipartite separation](figures/multipartite_separation.png)
