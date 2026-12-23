# Directional services, genuine completion and nonlinear metric reconstruction

This proof document distinguishes an operational theorem on a declared quantum path, a conditional three-dimensional integral-geometric construction, and a weaker metric-based continuation of the conditional curvature theorem. None is a common relativistic physical realization. The mathematical inputs and exact reading scope are recorded in the [source ledger](../ledgers/directional_sources.md) and [baseline inventory](../ledgers/directional_baseline_inventory.md).

Labels: **D** proved statement or definition; **L** imported literature; **C** conditional theorem; **O** obstruction or limitation; **H** missing physical premise; **R** reproduced finite check. No historical-priority claim is made.

## DR1. An operational path theorem

**D — Task and access assumptions.** There are ordered laboratories \(0,\ldots,m\), with a quantum link only between \(k-1\) and \(k\). An attempted use of link \(k\) is a memoryless flagged qubit erasure channel of success probability \(p_k>0\), independently calibrated, and costs \(b_k>0\) units of the specified physical budget. All attempts, including failures, are charged. Two-way classical communication, local preparation and local processing, and reliable local quantum storage are available. There is initially no shared entanglement across these cuts. No uncharged quantum bypass, joint operation on distinct laboratories, conversion to another communication field, or borrowed entanglement is available. A reset service on physical hardware is a legitimate task; it is different from optimizing operations on an undisturbed entangled equilibrium state.

For a nonempty selected set \(S\), the target is the known pure state
\[
 |\mathrm{GHZ}_{q,S}\rangle
 =q^{-1/2}\sum_{j=0}^{q-1}\bigotimes_{v\in S}|j\rangle_v ,
\]
with unused laboratories discarded. The cost is the optimal asymptotic expected budget per output copy, with output error tending to zero. This is quantum shared-label preparation, not merely classical correlated randomness. A singleton is locally free.

**D,L — Theorem DR1.** Put \(a_k=b_k/p_k\), \(u_0=0\), \(u_j=\sum_{k\le j}a_k\). Under these assumptions,
\[
 C(S,q)=\bigl(u_{\max S}-u_{\min S}\bigr)\log_2q
       =\log_2q\sum_{\min S<k\le\max S}a_k.                 \tag{DR1}
\]
The ideal-link case is \(p_k=1\). The erasure-channel capacity input is the two-way assisted capacity \(p_k\), not the unassisted capacity.

**Proof.** Cut the path between \(k-1\) and \(k\). If the cut separates selected output parties, the target has \(n\log_2q\) ebits across this cut for \(n\) copies. All other links and local operations lie on one side or the other. A flagged erasure use can be simulated, conditioned on an independent success flag, using one Bell pair and teleportation on success and local discard/replacement on failure. Its expected entanglement-resource consumption is \(p_k\) Bell pairs. Adaptive choices do not change the conditional success probability of a newly requested memoryless use. Thus a protocol using \(N_k\) attempts in expectation must satisfy
\[
 p_k\mathbb E N_k\ge n\log_2q-o(n).
\]
One may express this converse using an asymptotically continuous entanglement monotone on the finite target spaces: the target is asymptotically maximally entangled across the cut, LOCC cannot increase the monotone on average, and the simulation consumes only the counted Bell resources. The vanishing-error correction is sublinear in \(n\). For an exact target the correction is absent. The conditional flag argument also covers integrable stopping times, by truncation followed by monotone convergence.

Multiply each inequality by \(b_k/p_k\) and sum over the intervening cuts. Crucially, each admitted link crosses exactly one such cut. There is no repeated charging of a single link use against several cut inequalities. This proves the lower bound.

For the upper bound, prepare \(\lceil n\log_2q\rceil\) successful Bell pairs across each intervening edge by heralded retries. Their expected budget is \(a_k\lceil n\log_2q\rceil\). At the first selected laboratory prepare a uniform coherent \(q^n\)-valued label. Keep its local register and send a carrier with the same computational-basis label along the path, using teleportation. At each subsequent selected laboratory, the isometry \(|j\rangle|0\rangle\mapsto|j\rangle|j\rangle\) deposits a local copy; at the final one the carrier is retained. The process prepares the known GHZ tensor coherently. It does not clone an unknown arbitrary state. After division by \(n\), ceiling overhead disappears. ∎

**D,O — Why the hypotheses matter.** A long-range primitive crossing several of these cuts invalidates this particular sum of cut bounds unless its capacity and charge are separately included. Classical storage of a measured label cannot substitute for coherent GHZ output. Free initial entanglement can lower the preparation cost. Unlikely postselection with discarded attempt counts defines another task. A correlated nonmemoryless channel requires another capacity analysis. The coordinate \(u_j\) is obtained from measured edge capabilities and the specified budget; it is not inferred to be spatial distance or arrival time.

**C — Genuine one-dimensional completion.** Let \(L=u_m-u_0>0\). The prefix bipartitions are nested and therefore pairwise noncrossing. The probability weights \(\theta_k=a_k/L\) and the imported noncrossing upper quantum functional give a genuine complex-tensor spectral point with
\[
 \log_2F(D_S(q))=\frac{\operatorname{span}(u_S)}{L}\log_2q .
\]
To check its generator values, the normalized shared-label tensor has flat Schmidt spectrum of entropy \(\log_2q\) on precisely the splitting cuts; the entropy lower bound equals the weighted rank upper bound. Hence the path task agrees with a genuine point on all shared-label generators. The genuine extension then fixes evaluations on their generated semiring; optimal operational costs on those other objects are not identified. In particular, no agreement on coherent direct sums follows from the generator task alone. The spectral point is supplied by a theorem, not by multiplying raw cut ranks.

**H — Continuum gate.** Subdividing a fixed interval into ever more edges with a fixed positive setup cost per edge sends DR1 to infinity. A finite continuum length requires a physical scaling law such as \(a_k=\int_{\text{edge }k}\alpha(s)\,ds+o(\text{mesh})\), with a controlled summed error. Neither memoryless links nor the word “directional” provides that scaling law.

## DR2. Contextual averages are a different task

**D,C — Theorem DR2.** Let an independently specified context \(\gamma\) be supplied with law \(\mu\). In each trial it physically selects a path service satisfying DR1, with measured coordinates \(u_\gamma(v)\). Require the conditional shared-label task in that selected service. Assume there is no cross-context borrowing, alternative channel access, or conversion of its tagged budget to a cheaper context, and that measurable conditional protocols attain the lower bound with integrable uniform error control. Then the optimum expected cost is
\[
 C_\mu(S,q)=\log_2q\int
 \left(\max_{v\in S}u_\gamma(v)-\min_{v\in S}u_\gamma(v)\right)d\mu(\gamma). \tag{DR2}
\]

**Proof.** Conditional on \(\gamma\), the cut converse of DR1 applies to every allowed protocol. Integrating this inequality gives the lower bound. Running a measurable conditional family of the matching protocols and using the assumed integrable error bound gives the upper bound. For finitely many contexts of positive mass, the required measurability and simultaneous accuracy follow directly; the continuous statement explicitly assumes the needed control. ∎

**O.** An externally announced random label alone does not enforce the theorem. If the target is the same GHZ state and every directional channel remains freely accessible, the experimenter can use a cheaper direction despite the announced label. Genuine physical isolation or a task-specific obligation must enforce the context. A physical operation that spans different path systems can also invalidate their separate cut converses. No unrestricted exchange of an infimum with an integral is asserted.

For Euclidean projection coordinates \(u_n(v)=n\cdot x_v\), three objectives differ:
\[
 \begin{array}{ll}
 \text{mandatory isotropic average:}&\displaystyle\int W_n(S)\,d\mu(n),\\
 \text{freely optimized direction:}&\displaystyle\inf_nW_n(S),\\
 \text{worst selected direction:}&\displaystyle\sup_nW_n(S).
 \end{array}
\]
For a pair at distance \(r>0\), these are \(r/2,0,r\) on the unit sphere in three dimensions. For a full-dimensional compact convex body, including a nondegenerate tetrahedron, the minimum width is strictly positive. The supremum is its diameter: every projection difference is bounded by the diameter, and a maximizing pair supplies a direction attaining it.

## DR3. Mean-width normalization and genuine extension

**L,D — Geometric lemma.** Use Steiner intrinsic volumes and Haar probability measure on the sphere. Kubota's projection formula yields
\[
 V_1(K)=\frac{d\kappa_d}{2\kappa_{d-1}}\,
        \mathbb E_{n\in S^{d-1}}W_n(K);
 \qquad d=3:\quad V_1(K)=2\mathbb E_nW_n(K).             \tag{DR3}
\]
The dimensional constant can be fixed on a ball: differentiating \(\kappa_d(R+t)^d\) gives \(V_1(B_R)=d\kappa_dR/\kappa_{d-1}\), whereas every width is \(2R\). This fixes the normalization after the imported projection formula.

**D — Segment.** For a segment of length \(r\), the component of uniform \(n\in S^2\) along its axis is uniform on \([-1,1]\). Thus \(\mathbb E W_n=r/2\), and \(V_1=r\).

**D — Planar triangle.** Write \(z\) for the normal component of \(n\). Its in-plane component has length \(\sqrt{1-z^2}\), whose mean is \(\pi/4\). The angular mean planar width of a convex polygon of perimeter \(P\) is \(P/\pi\), as follows by integrating the projections of its edges around the boundary. The azimuth and \(z\) are independent. Hence \(2\mathbb E W_n=2(\pi/4)(P/\pi)=P/2\).

**D — Tetrahedron.** The normal cone around an edge of length \(\ell_e\) has planar opening \(\pi-\theta_e\), where \(\theta_e\) is the interior dihedral angle. Its contribution to the quadratic term of the parallel-body volume is \(\ell_e(\pi-\theta_e)t^2/2\). Steiner normalization makes that coefficient \(\pi V_1\), giving
\[
 V_1(T)=\frac{1}{2\pi}\sum_e\ell_e(\pi-\theta_e).
                                                               \tag{DR4}
\]
For a unit regular tetrahedron this is \(3(\pi-\arccos(1/3))/\pi\). This is a whole-solid mean width, not a sum of singleton arm prices. No entropy enters these formulas.

**C,L — Conditional completion theorem.** Suppose the contexts and their capabilities are physically shown to satisfy DR2, \(u_n(v)=n\cdot x_v\) in one common Euclidean three-space, and isotropic Haar weighting in a fixed physical frame. A single length conversion of two units per mean projected unit gives
\[
 H(D_S(q))=V_1(\operatorname{conv}x_S)\log_2q
                                                               \tag{DR5}
\]
for every nonempty finite \(S\). The Euclidean existence theorem of EG, Theorem 1.1, supplies a compatible family of genuine spectral points realizing these generator values. For a region \(U\) of positive diameter, set \(c_U=V_1(\operatorname{conv}x_U)>0\). Its normalized restriction has
\[
 e_{UV}=\log_2F_V(D_U(2))=\frac{c_U}{c_V},
 \qquad F_U(T)=F_V(\iota_{UV}T)^{1/e_{UV}},
 \qquad c_U=c_Ve_{UV}.                                      \tag{DR6}
\]
Compatibility follows by selecting one family from that existence theorem. Zero-diameter configurations are quotiented/grouped and have zero price; division by \(c_U=0\) is not allowed.

This conclusion supplies nonempty genuine generator fibers and consistent evaluations on the generated semiring. It does not prove uniqueness on all tensors or operational optimality of the chosen extension. Independently chosen local points with the same generator values need not have full normalized agreement on arbitrary overlap tensors. Matching wires, matching all labels, full spectral descent and physical operational equivalence are distinct conditions.

**O.** The completion step uses the Euclidean existence theorem on the complete generator prescription. It does not average spectral points and does not apply a noncrossing theorem to the union of cuts from different directions. The stronger EG conclusion that a whole Euclidean flat forces the shared-label formula has a whole-flat premise; finite Euclidean pair data alone do not have it.

## DR4. Two exact negative controls

**D,O — Nonquadratic geometry.** Let four labels have coordinates \(00,10,01,11\), use the two scalar contexts \(u_x=x,u_y=y\) with equal probabilities and conversion two. Pair distances are the \(L^1\) square metric: sides one, diagonals two. With \(00\) as base point, the Gram matrix inferred from squared distances is
\[
 G=\begin{pmatrix}1&-1&2\\-1&1&2\\2&2&4\end{pmatrix},
 \quad \det G=-16,\quad (1,1,-1)G(1,1,-1)^T=-4.             \tag{DR7}
\]
It cannot be a Euclidean simplex metric in any dimension. Equivalently the \(L^1\) parallelogram test is \(8\ne4\). Scalar directional measurements and positive averaging therefore do not by themselves select quadratic geometry. The example concerns a mathematical data prescription, not another proposed physical model.

**D,O — Raw averages are not genuine points.** Across the vertical and horizontal cuts of these four labels, a horizontal Bell tensor has ranks \((2,1)\) and a vertical one \((1,2)\). Their geometric-mean values are each \(\sqrt2\); on their simultaneous direct sum the value is \(3\), not \(2\sqrt2\). Thus exponentiating averaged log ranks fails additivity. This is an explicit algebraic check of why the separate extension step is essential. DR7 already rules out Euclidean reconstruction; no broader global-spectrum no-go is needed here.

## DR5. The physical projection and access gap

**H.** A path is a collection of actual ordered laboratories. A projection of three-dimensional sites identifies many spatially distinct laboratories. The replacement of the latter by the former is a physical operation or access assumption that DR1 does not provide. In particular, two distinct sites can have the same projection. The formula then assigns zero directional Bell cost. That can describe a budget that deliberately excludes transverse resources or a supplied bus making the sites one laboratory. It has not been derived for independently localized field laboratories.

**D,O — Precise zero-width statement.** For a fixed distinct pair, exact validity for every direction is incompatible with strictly positive cost at a perpendicular direction. Perpendicular directions have Haar measure zero, so this alone does not contradict an almost-everywhere averaged task.

A stronger conditional statement requires a stronger physical premise. Suppose the same two laboratories have a uniform positive reliable Bell-cost lower bound \(b>0\), in the same directional currency, for all contexts. Let the proposed unscaled directional price be \(r|\cos\theta|\). The set on which it is strictly less than \(b\) has Haar probability
\[
 \mu\{n:r|\cos\theta|<b\}=\min(b/r,1).                    \tag{DR8}
\]
Thus exact agreement almost everywhere fails under that premise. The proof is the uniform distribution of \(\cos\theta\). No such uniform cost floor is derived here from locality alone. A lower bound on elapsed time or energy cannot silently be substituted for a bound in a different charged currency.

**H.** In a supplied Minkowski background, calibrated clocks and wavefront probes can measure \(u_n=t-n\cdot x/c\). This supplies a geometric observation, not a quantum communication channel of cost equal to its projected difference. Equal-phase wavefronts are transversely extended. Their existence provides neither free coherent redistribution on a transverse plane nor a no-cost supply of Bell pairs. A split inclusion or vacuum correlations do not establish either capability.

Likewise, a genuinely rotation-invariant preparation of apparatus orientations could supply Haar weighting, but the transformation group, invariant state, actual rotation operations and orientation-independent currency must be physical parts of the apparatus. Choosing them to force DR3 is not a derivation. Even an independently measured isotropic distribution leaves the linear projection law and quadratic metric to establish. A common field realization must additionally control finite localization, cutoffs, backreaction, cross-direction routing, and the preparation instruments defining the finite tensor parties. These are the missing links to actual relativistic modular localization.

## DR6. A precise weaker spectral metric principle

**D,C — Theorem DR6 (nonlinear reconstruction).** Consider a \(C^1\) physical parameter family \(t\) on a fixed finite three-dimensional simplicial manifold with boundary. On each tetrahedral chart \(U\), suppose:

1. An independently selected genuine tensor point \(F_{U,t}\) and a physically calibrated \(c_{U,t}>0\) give pair prices
   \(\ell_{ij}(t)=c_{U,t}\log_2F_{U,t}(D_{ij}(2))\).
   These lengths are \(C^1\) and use one common physical unit.
2. Each tetrahedral squared-distance Gram matrix is positive definite. Shared physical faces are identified isometrically with matching calibrated edge lengths. When full spectral overlap descent is asserted, the independently verified normalized restrictions obey DR6's power and scale law; metric agreement alone is sufficient for the geometric conclusion.
3. Interior edge links are circles and boundary edge links intervals. The allowed variations stay within this nondegenerate combinatorial stratum.

Then the pair data determine a piecewise Euclidean metric, positive tetrahedral volumes, face areas and dihedral angles, all \(C^1\) in \(t\). Define these nonlinear functions of the pair data without replacing the actual selected \(F_{U,t}\). The resulting geometric valuation satisfies
\[
 2\pi\left(\sum_{\sigma^3}V_1(\sigma^3)
          -\sum_{\sigma^2}V_1(\sigma^2)
          +\sum_{\sigma^1}\ell_\sigma\right)
 =\sum_{e\ {\rm int}}\ell_e\epsilon_e
  +\sum_{e\subset\partial K}\ell_e\psi_e,                 \tag{DR9}
\]
with \(\epsilon_e=2\pi-\sum_{\sigma\supset e}\theta_{e\sigma}\) and
\(\psi_e=\pi-\sum_{\sigma\supset e}\theta_{e\sigma}\).

**Proof.** Cholesky factorization of
\(G_{ij}=(\ell_{0i}^2+\ell_{0j}^2-\ell_{ij}^2)/2\)
gives the Euclidean tetrahedron uniquely up to isometry. Its volume is \(\sqrt{\det G}/6\); face Gram matrices give their areas, and barycentric normal vectors give its dihedrals. Positive definiteness makes these operations smooth locally. Isometric face gluing defines the intrinsic piecewise Euclidean metric; it does not require a common ambient flat embedding. For each edge let \(t_e\) and \(f_e\) count incident tetrahedra and faces. Formula DR4, the triangle formula and \(V_1(e)=\ell_e\) make its coefficient in the left side
\(\ell_e[2\pi-\pi(f_e-t_e)-\sum\theta]\).
The link graph has \(f_e\) vertices and \(t_e\) edges. Its Euler characteristic is zero for an interior circle and one for a boundary interval, proving DR9. ∎

**C — Continuum and first-variation clause.** Suppose a refinement family of these physical metrics converges to a smooth metric \(h(t)\), satisfying the controlled geometric approximation hypotheses needed for
\[
 Q_a(t)=\sum_{e\ {\rm int}}\epsilon_e(t)\,\mathcal H^1|_e
 \ \rightharpoonup\ \tfrac12R(h(t))\,dV_{h(t)}.
\]
Require separately convergence of first variations on the actual parameter family, including the weights, transported regions, area and volume, and boundary errors. Define
\[
 \mathcal S_{\rm rec,a}[w]=\frac1{2\pi}\int w\,dQ_a,
 \qquad \mathcal S_{\rm rec}[w]=\frac1{4\pi}\int wR\,dV.
\]
At a flat three-ball of radius \(\ell\), with
\(w=(\ell^2-r^2)/(2\ell)\), the limiting identity is
\[
 dA-\frac2\ell dV=-2\pi\,d\mathcal S_{\rm rec}[w].        \tag{DR10}
\]

**Proof.** The exact discrete geometric identity has already been proved. The asserted convergence and variation hypotheses identify its weighted limiting curvature with the displayed scalar-curvature integral. For a metric variation \(\gamma\), integration by parts uses
\(DR^*w=\nabla^2w-h\Delta w-w\operatorname{Ric}=2h/\ell\),
\(w|_{\partial B}=0\), \(\partial_\nu w=-1\), and \(H_{\partial B}=2/\ell\).
Consequently \(\frac12\int_Bw\,DR(\gamma)=\frac2\ell dV-dA\), also for independent normal boundary displacement. At the flat reference, terms from varying \(w\) and \(dV\) multiply \(R=0\). This proves DR10. The proof uses the geometric metric functional and nowhere uses a full-label evaluation. ∎

**O,C — Exact scope of the weakening.** DR9's tetrahedral and face \(V_1\) values are computed from the pair metric. They are not asserted equal to the actual measured \(c_U\log_2F_U(D_S(2))\). That extra all-subset condition is needed for a direct alternating valuation of operational multipartite prices, and remains absent here. The reconstructed functional is not itself a spectral homomorphism, an entropy, or a quantum observable. Existence of another Euclidean point on the same finite distances does not change the selected physical service. Full physical capability must be established before calling the input lengths operational.

This is a precise alternative spectral metric reconstruction principle in the mathematical sense of YT1. It is conditional on the physical pair-price premises, and no independently realized three-dimensional common system is supplied. Value convergence alone is insufficient: \(a\sin(t/a^2)\to0\) uniformly while its derivative at zero diverges. Curvature convergence requires mesh/shape control; the first-variation gate is additional. The shrinking-ball gravitational application retains its combined \(o(\ell^4)\) error requirement, the common relativistic stress response and independent entropy/area/equilibrium hypotheses.

**C — Consequence for the conditional framework.** If the same actual region, reference, perturbations and reconstructed \(h\) also satisfy the physical modular first law, an independently established geometric entropy area response, and generalized-entropy stationarity at fixed volume, replacing the strong spectral valuation by \(\mathcal S_{\rm rec}\) leaves the algebraic weighted equilibrium implication intact. This is a weakening of the antecedent used to supply curvature, not a realization of the other antecedents. It does not retrospectively promote WP-X beyond its recorded verdict.

## DR7. Verification scope

**R.** The new [standalone program](../code/directional_geometry_checks.py) passes 24 distinct named mathematical checks: 15 path cut/route/span comparisons, four exact algebraic counterexample checks, four deterministic spherical normalization comparisons, and one independent regular-tetrahedron consistency check. The spherical quadrature checks are numerical controls, not rigorous error certificates; DR3–DR4 provide the analytical normalization proofs.

The separate [baseline inspection](../data/directional_baseline_inspection.json) reads every WP-X data JSON and every saved numerical array, confirms 784 archived successful named checks, validates all 32 recorded geometries and selected full-state invariants, and checks the frozen specification and relevant saved source hashes. These are inspected archived results, not 784 new WPX2 experiments. No old program or module is executed.
