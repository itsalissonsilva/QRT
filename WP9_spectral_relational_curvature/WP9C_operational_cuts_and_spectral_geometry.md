# WP9C — Operational cuts and spectral geometry

28 November 2026. Manuscript §5. Code: `code/cuts_geometry.py`, `code/lattice_walls.py`.

## C1. Cut representation of the mean width (verified)

With oriented hyperplanes H_{u,s}, ds × dν(u), and normalisation c_D = 1/E|u_1| (π/2 in 2D, 2 in 3D):

- ∫ δ_C(x,y) dμ = |x−y|;
- ∫ h_C(S) dμ = W(S), with W(segment) = length;
- the EG convention W(S) = √(2π) E max_s⟨g,s⟩ agrees.

Monte Carlo (4e5 hyperplanes) reproduces W for:

| Configuration | Error |
|---|---|
| Triangle | ≤ 1e-6 |
| Quadrilateral | 1e-4 |
| Triangle + interior site | 4e-5 |
| Collinear sites | 2e-3 (MC) |
| Regular tetrahedron (1.82452) | 2e-5 |
| Irregular 3D configuration | 1e-4 |

**Note.** For three sites, P(S) = ½ Σ d holds for *every* cut measure. Multipartite tests therefore need at least four sites.

## C2–C3. Operational analogue: arrival walls

**Construction.**

- **Cut family:** W_{c,t} = {x : a_c(x) ≤ t}.
- **Arrival times:** a_c(x) is the arrival time of spectral influence from source c (any member of the family; threshold η).
- **Measure:** the counting measure on (c, t). This is canonical, since interfaces and steps are discrete.

**Resulting valuations.**

  d(x,y) = Σ_c |a_c(x) − a_c(y)|,  P(S) = Σ_c range_S(a_c).

This is a measured wall space and an ℓ₁ cut metric.

**Properties of the wall measure.**

| Property | Holds? | Reason |
|---|---|---|
| Positivity, symmetry | yes | by construction |
| Finite | yes | finite systems |
| Triangle inequality | yes | cut metric |
| Consistent across changing site collections | yes | one global measure on walls; restriction is just evaluation |
| Representation covariance | yes | arrival times are invariant under relabelling |
| Stability | inherits the threshold and discreteness of arrival times |
| Separation of distinct interfaces | needs injectivity of the arrival profiles |

**Theorem 5.2 (far field; proved).**

- If arrivals are asymptotically a Euclidean norm (isotropic propagation) and sources fill an influence ball uniformly, then d → κ_D|x−y|/v and P → κ_D W(S)/v. This is the EG mean-width law, with pairs and multipartite prices from one measure.
- For a general norm, the limits are the zonoid norm and the mean width of the Gauss-map image of the cone measure. These are Euclidean iff that image is isotropic.
- Isotropy is a property of the dynamics, detected rather than imported. Translation and homogeneity enter through uniform source density; far field is an explicit hypothesis.

## C4. Underdetermination: verified, and resolved

**Verification.**

| Measure | d(i,j) | P(V) |
|---|---|---|
| A: singleton cuts, weight ½ | 1 | 2 |
| B: balanced cuts, weight ½ | 1 | 3/2 |
| Euclidean regular tetrahedron | 1 | 1.82452 (singleton weight 0.32452, balanced weight 0.17548) |

**Resolution (Prop. 5.1, proved).** The valuations P(T) of all subsets determine the cut measure, by Möbius inversion of M − P(T) = Σ_{A⊇T} ν(A). Numerical recovery error: 2e-15.

Multipartite valuations (influence-ball widths) therefore select the cut structure that pairwise distances leave free. The operational walls supply these all-subset valuations by construction. This is the sense in which multipartite data resolve the underdetermination: the data determine *the* measure, not a Euclidean one.

## C5. Interior-site freeness (Prop. 5.3, proved)

**Statement.** P(S ∪ {z}) = P(S) iff, for every source c, a_c(z) ∈ [min_S a_c, max_S a_c] (arrival betweenness). In the Euclidean far field, this holds iff z ∈ conv S.

**Operational meaning.** An interface is interior when no source reaches it strictly first or strictly last relative to S.

**Checks.** The centroid of a triangle adds exactly 0 for sources outside radius 2, and betweenness holds for 100% of such sources. Sources adjacent to the triangle can reach the centroid first, so freeness is a **far-field property**.

## Quantum calibration (2D Clifford, 48×48 torus, 20 steps)

| Dynamics | Front ratio (diagonal/axis) | Square diagonal/side (Euclidean 1.414) | Gram matrix | Prediction error for W(S) |
|---|---|---|---|---|
| Random gates | 0.89 | 1.37 | PSD (Euclidean) | 3.3% |
| One fixed gate | 0.79 | 1.59 | strongly negative eigenvalue (non-Euclidean) | 11.3% |

- Continuum isotropic calibration: prediction error ≤ 0.2% at R = 100.
- All-to-all control (128 sites): only 18% of positive spectral weight in 3D, and negative-eigenvalue mass 12%. The construction assigns no low-dimensional geometry.
- Caveat: random 4-point subsets of the all-to-all system pass the multipartite check (0.8%). Four-point tests alone do not discriminate; global dimension does.
