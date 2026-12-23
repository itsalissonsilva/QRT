# Compatible regional spectral atlases: proofs

28 November 2026. Assumption tags Q/P/D/G/U have the meanings in [resource proofs](resource_proofs.md). These are correction and gluing results, not physical continuum-existence claims.

## F.1 — Bounded normalization and its repair

For a fixed finite party set V, a normalized spectral point F and shared labels D_S(q), local restrictions give 1 <= D_S(q) <= D_V(q)=q. Therefore 0 <= log_2 F(D_S(2)) <=1. At a fixed finite physical scale lambda_V, every binary pair price is at most lambda_V. It cannot equal the distances on an unbounded Euclidean space at that same scale. In addition, a fixed finite party set cannot itself index every distinct point of a positive-dimensional section. Neither obstruction invalidates a theorem about invariant length metrics abstractly.

Q: tensor-restriction semiring and normalization. P: interpreting lambda times log price as distance. G: unbounded Euclidean target only in the contradicted identification. D/U: none. QED.

## F.2 — Normalized restriction respects the actual constructors

Let U subset V have at least two parties, iota pad by trivial factors, F_V a genuine point, and e=log_2 F_V(D_U(2))>0. Set G(T)=F_V(iota T). Then F_U=G^(1/e) is a genuine point on the U semiring. For W subset U subset V with positive scales, these normalized restrictions compose.

Q: full finite-party tensor semirings and local restriction. D: F_V is a genuine point. P: using these embeddings as physical transport. G/U: none for the mathematical statement.

First, G(D_U(q))=q^e. Multiplicativity in q and monotonicity compare q^n with the adjacent powers of 2; taking nth roots proves the assertion. Padding preserves products and restriction, but it does not preserve block sum: iota(1+_U1)=D_U(2), whereas iota(1)+_Viota(1)=D_V(2). A cut isolating an unused party distinguishes their ranks.

For nonzero A,B on U, expand (A+_UB)^(tensor n) into n+1 type blocks. Its jth type block is locally equivalent to D_U(binomial(n,j)) tensor A^(tensor j) tensor B^(tensor(n-j)). Under G its value is binomial(n,j)^e G(A)^j G(B)^(n-j). Each block is a restriction of the full tensor. Conversely the full padded tensor is an ordinary sum of these blocks and is a local restriction of their V-party direct sum. Thus G(A+_UB)^n lies between their maximum and (n+1) times their maximum. Taking the 1/(ne) power, the polynomial factors disappear. The corresponding 1/e powers of the blocks are the terms of (G(A)^(1/e)+G(B)^(1/e))^n; its sum differs from its maximum by at most n+1. This proves additivity of F_U. Zero is separate and causes no difficulty. Product, order and unit follow directly.

If e=0, rank bounds 1<=T<=D_U(R(T)) instead give G(T)=1 for every nonzero T; no positive normalization exists. For nested W subset U the inner exponent is e_W/e_U, so composing restrictions has exponent 1/e_W. QED. This proof recovers the normalization argument inspected in the Euclidean-spectrum paper §2.2; it is not a new general extension theorem.

## F.3 — Directed gluing, scale cocycles and metric completion

Let I be a set of physical sites with a directed cover by finite sets U (every finite collection of sites is contained in some U). For each U of positive diameter choose a genuine F_U and lambda_U>0. Assume for every U subset V,

    F_U(T)=F_V(iota T)^(1/e_UV),
    lambda_U=lambda_V e_UV,
    e_UV=log_2 F_V(D_U(2))>0.

Assume the finite wire distances d_U(i,j)=lambda_U log_2 F_U(D_ij(2)), d_U(i,i)=0, are metrics. Then all nonzero finitely supported placed tensors have a well-defined physical price H(T)=lambda_U log_2 F_U(T); d_U glue to a metric d on I. Its completion is unique up to its canonical isometry. Moreover an unbounded d requires unbounded regional scales along any cofinal family.

Q: finite spectral systems; P: physical placement/transport/calibration; D: displayed compatibility and finite metric tests; G: none; U: existence of such a physically selected directed system. No manifold is assumed or concluded.

Proof. Move two candidate evaluations to a common finite upper region. The restriction and scale laws make both equal to its evaluation. The same argument applies to three sites and transfers the triangle inequality and positivity to d. The ordinary Cauchy completion of a metric space gives the completion. By F.1, lambda_U >= diam(U,d); bounded cofinal scales would bound all pairs. Nested consistency yields e_UW=e_UV e_VW directly by applying the restriction equation to D_U(2). QED.

An analogous overlap transport system must satisfy a cocycle. If positive transition ratios e_UV are given on a connected graph of charts, scales lambda_U=lambda_V e_UV exist exactly when the product around every cycle is 1 (with inverse ratios on reversed edges). Necessity telescopes. For sufficiency fix one scale and transport along a path; the cycle condition makes the answer path-independent. Scales are unique up to one common positive multiplier. Matching generator prices is insufficient for matching full overlap spectral points; all tensor evaluations are required by the theorem's premise.

**Completion of prices.** If placed tensors additionally obey the operational wire-transport estimate

    |H(T;x)-H(T;y)| <= sum_i d(x_i,y_i) log_2(dim leg_i),

then every fixed nonzero tensor price extends uniquely and continuously to completed placements. This is a Lipschitz extension by Cauchy sequences. At a finite limit support with positive full-label price, its normalized exponentials remain a spectral point because the defining equations/inequalities pass to the limit. The transport estimate can be derived from two-way wire-assisted local contraction where those placements and operations are actually available; it is not a consequence of an arbitrary numerical metric gluing alone.

## F.4 — A separate length criterion

If the metric completion X in F.3 has approximate midpoints, namely for every x,y and epsilon>0 there exists z with d(x,z),d(z,y) <= d(x,y)/2+epsilon, then X is a length space. This additional condition supplies neither local Euclidean topology nor finite dimension.

Proof. Fix endpoints and a total length tolerance eta>0. At dyadic refinement level n, choose midpoints with per-edge excess at most eta/2^(2n+3). The maximal edge length at level n is at most 2^(-n)(d(x,y)+eta), by summing the geometric series in the recursion. The sum of edge lengths over the entire level is at most d(x,y)+eta. Adjacent dyadic values therefore define a uniformly Lipschitz map on dyadic parameters, with a finite bound d(x,y)+eta. Completeness extends it continuously to [0,1]. Distances across arbitrary finite partitions are limits of dyadic subchains, so its length is at most d(x,y)+eta. Let eta tend to zero. QED.

Q: metric completion; D/P: measured approximate midpoint availability; G: no manifold, but a length-space regularity condition; U: whether resource services supply it. Snowflake distances fail this test; completion alone is insufficient.

## F.5 — Euclidean-invariant length rigidity survives

Let d be a finite metric on R^n, n>=1, invariant under translations and rotations, inducing the Euclidean topology, and equal to its intrinsic length distance. Then d(x,y)=kappa|x-y| for one kappa>0.

Proof. Write d(x,y)=f(|x-y|). Topological compatibility gives continuity of f and makes every metric-continuous path Euclidean-continuous. Any path from 0 to r e_1 crosses the sphere of radius s for 0<s<r. Its length is at least f(s); taking the infimum gives f(r)>=f(s). Now partition a path by its first crossings of the spheres with radii j r/m. Successive crossings are at Euclidean distance at least r/m, so their d-distances are at least f(r/m). Every such path has length at least m f(r/m), whence f(r)>=m f(r/m). The triangle inequality on the straight subdivision gives the reverse inequality. Thus f(r)=m f(r/m). Rational scaling and continuity give f(r)=r f(1). Positivity gives kappa>0. QED.

Q: metric structure; G: R^n, Euclidean symmetry and usual topology; P/D: independent atlas distances with those symmetries and length property; U: their physical realization. This is conditional calibration after symmetry, not Lorentz reconstruction. A finite atlas implements it only via varying lambda_U, not one bounded full-party normalization on the whole section.

## F.6 — Curved local atlases and smooth conformal calibration

Suppose a smooth manifold and smooth local Riemannian tensors h_alpha on an open cover are already supplied, and their coordinate pullbacks agree on overlaps. They define one smooth Riemannian tensor and its intrinsic length metric on each connected component. This follows by defining h pointwise in any chart, using overlap equality for independence and chart smoothness for regularity. It does not imply a single global spectral point for all distances on a curved manifold. Local finite spectral feasibility may be retained chart by chart.

Given a smooth Lorentzian representative g_0 and spacelike sections Sigma_alpha with independently determined h_alpha=f_alpha^2 g_0|Sigma_alpha, a smooth metric in [g_0] realizing them exists iff the positive functions f_alpha are restrictions of one smooth positive ambient f. This is the exact extension criterion. Overlap agreement alone is only necessary. If the sections form a smooth foliation chart (s,x), the function f(s,x) must be jointly smooth, not merely smooth for each s. Covering foliation charts with jointly smooth factors agreeing on overlaps is a useful sufficient condition. Uniqueness holds on the union of sections; off it there is freedom. For a single section, normal derivatives remain unconstrained and alter extrinsic geometry.

Counterexample: sections t=constant in Minkowski space and f_t(x)=1+|t|. Every section metric is smooth and no two sections intersect, so overlap compatibility is vacuous, yet the unique factor on their union is nonsmooth. No smooth ambient metric realizes the data. Q: differential geometry; G: manifold, foliation, conformal class; P: independent spatial calibration; U: physical joint regularity. QED.
