# WPM2D — Translation cones and Lorentzian symmetry

28 November 2026. **Result:** several positive modular translations can reconstruct an abelian transformation group and a positivity cone, but neither need be the translation geometry of relativity. A tensor product of independent half-sided modular systems gives an explicit orthant obstruction. Two precise Lorentz-cone selection criteria are available; their substantial extra physical inputs are not derived here.

All new propositions below are proved in [cone_and_space_proofs.md](proofs/cone_and_space_proofs.md). Assumption tags are **Q** general mathematical quantum structure, **P** independently specified physical input, **D** previously derived relational structure, **G** geometric input, **U** unresolved physical hypothesis. A mathematical assumption receives P only when a particular implementation has independently established it; otherwise its proposed physical application is U. No historical novelty claim is made.

## D1. A translation group is an output that needs checks

Let selected inclusions yield positive one-parameter groups \(U_j(a)=e^{iaP_j}\), with signs fixed as in WPM2B. To combine them, require the **unitary groups** to commute for every pair of real parameters. Commutation of unbounded generators on an arbitrary dense domain is insufficient.

**Proposition D.1 — parameter group and topology.** Strongly commuting one-parameter groups define a strongly continuous representation \(U:\mathbb R^m\to\mathcal U(\mathcal H)\). Its kernel \(K\) is closed. The effective parameter group is \(\mathbb R^m/K\), with its quotient topology. This is a vector group precisely when the closed subgroup K has no lattice component after its vector subspace is removed. To identify it with the image in the strong operator topology also requires a topological embedding. Faithfulness alone does not supply that property: \(U(t)=\operatorname{diag}(e^{it},e^{i\sqrt2t})\) is faithful with positive bounded generator and nonclosed image in a two-torus.

**Assumptions:** Q strong continuity and spectral calculus; D the individual groups if obtained from inclusions; U strong commutation, vector-group quotient, and physical agreement of topologies. G none. The bounded example is a topology control, not an exact HSM realization. Controls 14, 15, 25 are relevant.

Consequently the number of selected inclusions is only an upper bound on translation dimension. Repeated or linearly dependent generators contribute no new direction. Neither the Lie rank of another symmetry group nor a spatial embedding dimension automatically equals this dimension.

## D2. Positivity, momentum and reachability are distinct

For a verified vector parameter group V, let E be its joint spectral measure on \(V^*\), with support S, and define

\[
K_{\rm mom}=\overline{\operatorname{cone}(S)}\subset V^*,
\qquad C_{\rm pos}=\{v\in V:P(v)\ge0\}.
\]

**Proposition D.2 — the positivity cone.**

\[
C_{\rm pos}=K_{\rm mom}^{\vee}
=\{v:p(v)\ge0\text{ for all }p\in S\}.
\]

It is closed and convex. Its lineality is \((\operatorname{span}S)^\perp\), so it is pointed iff S spans \(V^*\). It is generating iff \(K_{\rm mom}\) is pointed. These assertions use finite-dimensional V and the actual joint spectral support, not only selected energy expectations. If a unitary normalizes translations through L, then L preserves \(C_{\rm pos}\). If an antiunitary does so with the convention \(A U(v)A^{-1}=U(Lv)\), then L sends \(C_{\rm pos}\) to \(-C_{\rm pos}\). Antiunitarity changes the sign of i.

**Assumptions:** Q joint spectral theorem; D a reconstructed V and its representation; U spanning/pointed spectral support if physically asserted. G none. Self-duality is not inferred: V and \(V^*\) are different spaces until a physical pairing identification is supplied.

Now let \(A_{\rm reach}\subset V\) record independently implementable directed displacements, with globally compatible composition. Additivity and closure alone do not imply a cone: \(\{0\}\cup[1,\infty)\) is a closed additive semigroup. Arbitrary positive rescaling or a proved continuum subdivision law is an additional requirement. With that requirement, \(\overline{A_{\rm reach}}\) is a convex cone. Positivity of generators does **not** prove

\[
C_{\rm reach}=C_{\rm pos}.
\]

That equality is a physical bridge between state stability and controllable signaling. Its proof is still missing in the general programme. In ordinary QFT the spectrum condition constrains momentum while causal propagation additionally uses localization and dynamics; one cannot exchange these roles by changing notation.

## D3. Exact modular orthant obstruction

**Proposition D.3 — independent HSM systems need not give a Lorentz cone.** Take d nontrivial common-standard half-sided modular pairs \((N_j\subset M_j,\Omega_j)\), in the same sign convention, and tensor their representations. Use anchors

\[
A_0=\overline\otimes_j M_j,
\qquad A_j=N_j\overline\otimes_{k\ne j}M_k.
\]

The anchors have a common cyclic separating product vector. Each \(A_j\subset A_0\) is half-sided; its positive translation acts only on factor j. The translation groups strongly commute. Their joint spectral support is \([0,\infty)^d\), hence \(C_{\rm pos}=\mathbb R_+^d\). For \(d\ge3\) this cone is not linearly isomorphic to a Lorentz cone: its boundary has noncollinear flat faces, unlike a Lorentz cone.

**Assumptions:** Q tensor product standard-pair construction; D nontrivial HSM pairs, using the imported theorem in B; P independent composition only if physically implemented; U a common physical resource and access interpretation. G none in the algebraic statement. This is a sufficient counterexample class, not a proof that every omission of a cross-relation fails.

The relative commutant of an individual \(A_j\subset A_0\) contains identity factors on all the other components; its product vector is generally not cyclic for that relative commutant. Thus these individual inclusions are **common-standard pairs**, not claimed to be standard inclusions in the stronger relative-commutant sense. The all-factor inclusion \(\overline\otimes N_j\subset\overline\otimes M_j\) is standard if all original inclusions are standard. This distinction does not weaken the obstruction to deriving Lorentz cross-relations from multiple HSM directions alone.

## D4. Cone alternatives and a rank-two route

The [classification ledger](ledgers/translation_cone_classification.md) distinguishes orthants, matrix cones, products, Lorentz cones, non-Euclidean norm cones, and an explicit homogeneous sparse-matrix cone. Homogeneity and self-duality are insufficient: \(\operatorname{Sym}_r^+(\mathbb R)\), \(r\ge3\), is self-dual under \(\operatorname{tr}(XY)\), and congruences act transitively on positive definite matrices. Its rank-deficient boundary contains flat faces.

Koecher–Vinberg and the finite-dimensional Euclidean Jordan classification give a useful **imported classification route**, not a physical derivation. The primary verification boundary is recorded in [cone_sources.md](ledgers/cone_sources.md): original cone construction passages and a primary Jordan-cone construction were inspected, but the complete historical classification proofs have not been reverified in this package. No achieved gate depends on claiming otherwise.

**Proposition D.4 — rank-two Jordan calculation.** Suppose the positive cone has independently been identified as the square cone of a finite-dimensional Euclidean Jordan algebra with rank-two spectral decomposition and canonical trace. Then, writing \(x=te+u\) with \(\operatorname{tr}u=0\), one has

\[
u^2=h(u,u)e,\qquad
(te+u)\circ(se+v)=(ts+h(u,v))e+tv+su,
\]

for a positive inner product h, and the square cone is

\[
\{te+u:t\ge\sqrt{h(u,u)}\}.
\]

This is a Lorentz cone. In an EJA of rank at least three, distinct frame idempotents \(c_1,c_2\) give a noncollinear boundary segment, excluding cone strict convexity. Rank one gives a ray. Thus, **within the imported symmetric-cone/Jordan correspondence**, strict convexity in dimension at least three singles out rank two. The two-dimensional orthant is itself isomorphic to the 1+1 Lorentz cone and must not be counted as a higher-dimensional counterexample.

**Assumptions:** Q finite-dimensional Jordan spectral structure; U its physical reconstruction from the translation cone, homogeneity, a physical self-dualizing pairing, and strict convexity/rank-two selection. G no manifold is assumed, but rank and boundary geometry encode substantial target information. This criterion does not explain why observable-algebra natural cones, which are usually infinite-dimensional and not cones of translations, should satisfy it.

## D5. A resource-calibrated isotropy criterion

The following gives a precise location where genuine resource geometry *could* contribute before a Lorentz group is supplied.

**Proposition D.5 — isotropic reachability base.** Suppose:

1. D: a finite-dimensional translation vector space V has been reconstructed;
2. P/U: a clock functional \(\tau\), a reference direction e with \(\tau(e)=1\), and a proper closed generating reachability cone C have been independently selected, with \(e\in\operatorname{int}C\) and \(\tau\in\operatorname{int}C^\vee\);
3. P/U: resource measurements on \(E=\ker\tau\) give a positive quadratic norm h, with genuine compatible resource evaluations and physical scales already certified;
4. P/U: a common operational–resource symmetry group acts linearly on V, fixes e and \(\tau\), preserves C and h, and acts transitively on the h-unit sphere of E.

Then for a constant \(c>0\),

\[
C=\{te+x:t\ge0,\ h(x,x)\le c^2t^2\},
\qquad g=-c^2\tau^2+h.
\]

The proof uses the invariant radial function of the compact base \(\{x:e+x\in C\}\); it assumes no boosts or Lorentz algebra. It does, however, require an independently obtained Euclidean resource norm, a clock split, exact transitive isotropy, and a relationship of the resource symmetry to **reachability**. Those are strong U hypotheses in the present programme. A generic genuine spectral fiber supplies none of them automatically. This is a conditional mathematical test, **not** an achieved general F3 emergence mechanism.

If these premises were obtained physically, resource isotropy would select a quadratic cone before full relativistic symmetry was known. The actual symmetry group could still be only rotations or another subgroup. The full mathematical automorphism group of the resulting cone is conformal Lorentz, but maximal mathematical automorphisms need not be physically implementable.

**Proposition D.6 — metric versus physical group.** In dimension at least three, any invertible linear map preserving a Lorentz cone preserves its quadratic form up to a positive scalar. An independently preserved volume calibration fixes that scalar to one. To conclude that the actual connected group contains all proper orthochronous Lorentz transformations, it suffices additionally that it contains the full spatial rotation stabilizer and acts transitively on the future unit hyperboloid. Neither added property follows from cone preservation. The proof uses group action and quadratic forms, not unbounded formal commutators.

**Assumptions:** D the cone from D.4 or D.5; P/U a physical volume/clock calibration, rotations and transitivity; G the now-derived Lorentz comparison form. The last hypotheses are sufficient; necessity is not claimed. Control 25 is excluded by D.4/D.5 only within their stated scope; controls 21, 24, 27–29 remain unless separately addressed.

## D6. Interaction with the main resource result

WPM2C supplies a substantive restriction in a finite fixed-party realization: requiring every modular unitary to preserve the ordinary bipartite resource theory can force a product reference. This excludes correlated modular flows but does not select a Lorentz cone; the surviving group may be compact or trivial. Allowing the party decomposition and free operations to be transported by definition removes that obstruction but can make covariance tautological. The route through D.5 must therefore measure common reachability/resource covariance independently and must retain a nontrivial action across different inclusion directions.

The earlier WP12A and WP12D information-loss results remain relevant: an ordinary spectral profile need not reconstruct a symplectic form, a clock, shape, relative frames, or conjugate dynamical data. Likewise WP10C/WP11E's optical/BW comparisons calibrate already supplied one-dimensional structures; they do not provide the missing translation cone or Lorentz group.

## D7. Gate assessment

| Gate | Finding |
|---|---|
| 6: translations and a positive cone | Conditional algebraic construction, exact cone formula and counterexamples; no general independently selected physical reachability cone |
| 7: relativistic symmetry | Not passed physically; D.4–D.6 identify sufficient tests with explicit unproved selection premises |
| 8: spacetime | Deferred to E; neither cone nor group alone selects physical events |
| Spatial dimension | Not selected; higher-dimensional orthant obstruction is genuine, higher-dimensional common relativistic realization absent |

No conclusion here changes the positive but conditional WP-M reconstruction theorems. The gain is an explicit separation of the spectral positivity cone, operational reachability, Lorentz cone selection, and implementation of the Lorentz group.
