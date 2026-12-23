# WP-S2E — Local spectral geometry and curvature

28 November 2026. Genuine spectral points can realize each local Euclidean simplex. Gluing the whole points is stronger than matching their geometric generator values. No spectral connection or intrinsic curvature-from-inconsistency theorem is established.

## E1. The padding problem must be repaired first

Let U⊊V, |U|≥2. Padding ι adds a one-dimensional factor at unused sites. It preserves tensor products and restrictions, but

\[
 \iota(1\oplus_U1)=D_U(2),\qquad
 \iota(1)\oplus_V\iota(1)=D_V(2).
\]

These need not be equivalent; a flattening separating an unused party from the rest has ranks one and two. Consequently the ordinary contravariant spectrum functor for **unital semiring inclusions** does not apply to site padding. This is separate from C.2's legitimate inclusion A_V⊂S_V at one fixed party set.

**P E.1 — normalized restriction.** For F∈Δ(S_V), set e_U(F)=log_2F(D_U(2)). If e_U>0, define

\[
 \operatorname{res}^V_U(F)(T)=F(\iota T)^{1/e_U}.
\]

This is a spectral point on U. For e_U=0, F(ιT)=1 for every nonzero T on U, and no normalization into a nontrivial spectral point is available.

*Proof of additivity.* Expand (A⊕_U B)^{⊗n} by type j. The j block has value F(ιA)^j F(ιB)^(n−j) binom(n,j)^{e_U}. Every block restricts from the whole tensor. Conversely, the whole tensor is an ordinary sum of n+1 such embedded blocks and restricts from their ambient direct sum, so its value lies between their maximum and (n+1) times that maximum. Taking 1/(ne_U) powers and comparing with the binomial expansion proves F(ι(A⊕_UB))^{1/e_U}=F(ιA)^{1/e_U}+F(ιB)^{1/e_U}. Multiplication and monotonicity are immediate. If e_U=0, use 1≤T≤Δ_U(R(T)) and C.1. ∎

This is the normalization argument in EG §2.2, supplied here to prevent an incorrect sheaf construction. On nested subsets with positive scales the maps compose: the second exponent is e_W/e_U, so the total is 1/e_W. They are continuous on their positive-scale domains. This yields a partial contravariant system, not automatically a sheaf or vector bundle.

For geometric fibers e_U=W(U)/W(V). In unnormalized physical prices compatibility is

\[
 W(V)\log_2 F_V(\iota T)=W(U)\log_2 F_U(T).
\]

Using F_V(ιT)=F_U(T) without the exponent would generally be wrong.

## E2. Four distinct compatibility levels

For a simplicial complex with Euclidean charts, require shared edge lengths to agree. This ensures agreement of wire prices. If every shared face is intrinsically Euclidean, the same metric fixes V_1 of each of its vertex subsets, so shared-label prices agree as well. Consequently polynomial expressions of those resources agree when evaluated in the **same overlap semiring with the correct scale**.

It does not follow that arbitrary resource tensors on the overlap have the same evaluations. Two points in the same generator fiber may differ outside its generated subsemiring; whether that happens in a particular geometric fiber remains open. Nor does agreement of local prices imply agreement on all operational conversion predictions if the local admissible transformations differ.

The exact hierarchy is: wires; all shared labels; full overlap semiring; operational equivalence/transformations. A simplicial metric solves the first two. It does not prove the last two.

## E3. Local-to-global existence as a compact feasibility problem

At a fixed large ambient party set, impose each local evaluation constraint as a closed condition on its compact spectral space, with prescribed nonzero normalization constants. A global solution exists iff this family has the finite intersection property. On a directed refinement system, compact spaces with compatible surjective bonding maps would give an inverse-limit existence theorem. Here surjectivity after prescribing **all new geometric prices** is not established. Pairwise consistency alone is weaker than the finite intersection property.

For Euclidean configurations, EG supplies at least one globally compatible family. It does not say that any independently selected members of the finite geometric fibers glue. Across a curved complex there need not even be a single global intrinsic wire metric satisfying the EG four-point inequality. One may keep local charts without claiming a global spectral space.

## E4. Spectral generators can encode curvature, conditionally

Suppose, independently of a geometric embedding, a process supplies F_σ and a calibrated scale W_σ on each simplex, and its measured shared-label data satisfy the geometric fiber condition. Read

\[
 l_{ij}=W_\sigma\log_2F_\sigma(D_{ij}(2)).
\]

If these lengths agree on overlaps and each simplex Gram matrix is positive definite, they determine the Euclidean simplex metric. Angles and deficit angles follow by Gram inversion. With H_τ=W_σ log_2F_σ(D_τ(2)) for faces τ, the three-dimensional identity is

\[
 2\pi\left(\sum_{\sigma^3}H_{\sigma^3}-\sum_{\sigma^2}H_{\sigma^2}+\sum_eH_e\right)
 =\sum_{e\in\mathrm{int}}l_e\epsilon_e+\sum_{e\in\partial}l_e\psi_e.
\]

This is a correct implication from **independently supplied spectral evaluations and scale** to intrinsic Regge geometry, conditional on the geometric fiber. It becomes circular if the F_σ values are defined by first calculating all V_1 from supplied lengths. The present edge-star experiments use precisely that supplied-geometry route for validation, and therefore do not pass the stronger emergence gate.

The experiment glues regular tetrahedra around one common edge. Five give deficit 0.1283882205; six give −1.1025711969. A five-tetrahedron variant with local edge dihedral 2π/5 is flat. Every simplex admits genuine local points by EG; their generator prices agree on faces, and the alternating V_1/Regge identity including boundary terms passes. Full overlap compatibility is **not** numerically claimed.

![Curvature signs](figures/local_curvature.png)

## E5. Why no spectral holonomy has yet been defined

A spectral fiber has no specified linear action, connection, or parallel transport. Subtracting points does not provide one. If external transport is represented by reversible local linear maps, every ordinary spectral point is invariant under each map. The entire evaluation profile therefore sees a trivial action, even when the product of underlying matrices around a loop is nonidentity. Recovering its matrix holonomy requires frame/intervention information discarded by the restriction quotient.

One can supply Euclidean simplex frames, face isometries and an oriented transport convention, and obtain the usual Regge rotation around a hinge. That is metric parallel transport from the reconstructed metric, not a newly derived connection on Δ_p. Modular Berry transport likewise needs modular eigenvectors, subspaces and a choice of zero-mode gauge, not only scalar spectral prices. WP2's Bargmann phase is extra coherent overlap information of this kind.

## E6. Failure of extension is not a curvature scalar

Three controls separate the mechanisms:

1. A flat one-dimensional circle of circumference four has four equally spaced intrinsic sites with sides one and diagonals two. The four-point inequality fails (8>4), although intrinsic Riemann curvature in one dimension is zero. A global obstruction can therefore come from topology/geodesic identification.
2. The crossing Hamming-square wall assignment is already impossible on four abstract sites. It has no supplied smooth manifold whose curvature could be identified with the violation.
3. Arbitrary inconsistent assignments such as pricing D_S(4) differently from D_S(2)^2 fail tensor equivalence even on a flat segment. This is algebraic inconsistency, not curvature.

Positive, zero and negative edge stars all have locally feasible Euclidean generator systems. Local nonemptiness does not distinguish these signs. There is consequently no established universal map “extension defect → Regge deficit”, and the listed controls exclude that identification without additional hypotheses. Global-wall obstructions from WP9/WP10 are also not interchangeable with absence of every global genuine spectral extension.

**Outcome:** local generator realization and a corrected restriction formalism; no derived transport, full curved descent theorem, or independent local spectral measurement. Gate 6 remains open in its physical form.
