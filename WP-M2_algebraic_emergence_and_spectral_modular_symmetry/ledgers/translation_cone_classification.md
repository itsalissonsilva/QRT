# Translation-cone classification and exclusion ledger

28 November 2026. A cone is **proper** here if closed, convex, pointed and generating in its finite-dimensional ambient real space. Homogeneity refers to transitivity on the interior. Self-duality always refers to a specified positive inner product. Cone strict convexity excludes boundary segments between nonproportional nonzero boundary vectors; it does not exclude the two-dimensional orthant.

| Candidate | Construction / rank | Homogeneity / self-duality | Why it matters | Evidence and excluded inference |
|---|---|---|---|---|
| Ray | \(\mathbb R_+\), rank one | Both | One positive parameter, no spatial direction | Elementary; a nontrivial HSM translation alone gives no higher-dimensional spacetime |
| Orthant | \(\mathbb R_+^d\), rank d | Positive diagonal scalings are transitive; Euclidean self-dual | Independent positive modular directions | D.3 complete proof; for d>=3 not Lorentz. d=2 **is** a 1+1 Lorentz cone after a linear change |
| Real PSD matrices | \(\operatorname{Sym}_r^+(\mathbb R)\), rank r | Congruence-homogeneous; trace self-dual | A quantum/algebraic positivity structure with excessive rank | Proof appendix; r>=3 violates strict convexity and is not Lorentz |
| Complex / quaternionic Hermitian PSD | \(\operatorname{Herm}_r^+(\mathbb C),\operatorname{Herm}_r^+(\mathbb H)\) | Homogeneous, self-dual in the trace pairing | Further symmetric alternatives | Standard Jordan classification; classification dependency not re-proved. Rank-two members are spin/Lorentz cases, rank>=3 has frame faces |
| Exceptional Jordan cone | Squares of \(\operatorname{Herm}_3(\mathbb O)\), dimension 27, rank three | Symmetric | Homogeneity+self-duality do not select associative matrix quantum theory or relativity | Imported classification context only; no claimed physical translation realization |
| Lorentz / spin cone | \(t\ge\sqrt{h(x,x)}\), dimension n+1, rank two | Homogeneous, self-dual after compatible units | Target cone, before selecting physical spacetime | D.4 rank-two proof; n>=2 gives strict convexity and irreducibility |
| Product of proper cones | \(C_1\times C_2\) | Homogeneous/self-dual if factors are | Spectator or independent direction sectors | Product construction; generally has flat faces, except low-dimensional cases such as two rays |
| Sparse PSD cone | \(\begin{psmallmatrix}a&0&x\\0&b&y\\x&y&c\end{psmallmatrix}\succeq0\) | Explicit triangular transitivity; not self-dual in specified trace pairing | Homogeneity does not select a physical self-dual pairing | Proof appendix gives a dual point outside the cone. No stronger all-pairings claim is needed |
| Norm/Finsler cone | \(t\ge\|x\|_4\), n>=2 | Proper and strictly convex; generally not homogeneous | A sharp cone can be nonquadratic | Proof appendix shows no Lorentz isomorphism; strict convexity alone insufficient |
| Degenerate cone | Half-space or cone in a proper subspace | Fails pointedness or generation | Positivity on selected generators may omit dimensions | D.2 detects lineality and span exactly |

The standard finite-dimensional symmetric-cone list is included as imported classification context, supported by the primary-source entries in [cone_sources.md](cone_sources.md). Only the rank-two calculation and the explicit controls are needed for the proved D statements. No conclusion depends on a claimed new classification.

## What each proposed selection assumption accomplishes

| Assumption | Logical role | Status in general QRT | Caution |
|---|---|---|---|
| Strongly commuting translation groups | Joint spectral measure and abelian parameter group | U outside a proved realization | Dense-domain commutators alone are inadequate |
| Vector-group quotient and correct topology | Eliminates periods and image-topology ambiguity | U | Faithfulness alone does not imply closed image |
| Joint spectral support spans dual | Makes positivity cone pointed | Checkable D/Q once spectrum known | Does not prove reachability |
| Pointed momentum cone | Makes positivity cone generating | U/checkable | Still no Lorentz form |
| Physically meaningful self-duality | Relates parameters to momenta using additional pairing | U | A Hilbert-space natural cone is not a translation cone |
| Homogeneity | Uniformity under available cone maps | U | Matrix cones survive |
| Jordan rank two | Selects spin/Lorentz cone via D.4 | U | Substantial algebraic selection, not a consequence of Strassen theory |
| Cone strict convexity within symmetric class | Excludes rank>=3; rank-one separately excluded by dimension | U | Outside that class, nonquadratic norm cones survive |
| Isotropic resource norm and clock base, D.5 | Selects quadratic reachability cone | U until same-system resource/operation evidence | Isotropy cannot be inferred from a known Lorentz group and then advertised as deriving it |
| Physical implementation of cone automorphisms | Promotes mathematical cone symmetry to available transformations | U | Cone automorphism group is larger than a selected physical subgroup |
| Independently identified event torsor/stabilizer | Supplies manifold/event interpretation | U | Group and cone alone do not select physical regions |

These are sufficient tests or exact characterizations within their explicitly stated domains. Failure of one example without an assumption does not establish that assumption's logical necessity for all emergence mechanisms.

## Negative-control map

| Mandatory control | Result in D/E |
|---|---|
| 14: several inclusions without cross-relations | D.3 independent affine factors |
| 15: no finite-dimensional Lie closure | D.1 nonclosed image already warns against identifying topology; general modular non-Lie closure remains covered by B |
| 21: common symmetries nonrelativistic | D.6 rotations-only subgroup; finite resource result C can leave compact/trivial group |
| 24: internal/spacetime indistinguishability | E.5 kernel and quotient/lift distinction |
| 25: non-Lorentz positive translations | D.3 orthant |
| 26: non-Lorentz homogeneous self-dual cones | D.4 rank>=3 matrix control |
| 27: inequivalent homogeneous spaces | E.2 same faithful group, dimensions three and five |
| 28: relations only modulo internal transformations | E.5 noncentral cocycle |
| 29: geometric action without represented group | E.5 splitting/continuity requirements |
| 38–40: supplied continuum/Poincaré/wedges | D.5 and E.1/E.3 mark every continuum/symmetry premise; none counted as physical derivation |
| 41: area or curvature without metric | No area/curvature claim follows from a cone or abstract quotient |
| 42: combining unrelated systems | HSM product control and finite resource control are kept separate from an alleged common relativistic realization |
