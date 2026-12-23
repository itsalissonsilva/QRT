# WP10B — Local spectral Regge geometry

28 November 2026.

**Code:** `code/s3_walls.py`, `code/regge3d.py`, and `regge2d` in `code/tomography2d.py`.

**Results:** `s3_walls.json`, `regge3d.json`, `tomography2d.json` (key `regge`), `regge2d.json`.

## B.1 The global-wall obstruction on S³ (verified, no fitted repair)

**Setup.**
- Points on the unit S³ have a convex hull in ℝ⁴, which is a triangulation by flat tetrahedra with χ = 0.
- Regge/2π is computed from chordal lengths.
- The global arrival walls use sources at every vertex with a_c(x) = geodesic distance, the counting measure on sources and levels, and a single wire constant κ fixed by pairs only: chord over mean |Δa|.
- The cut-section theorem gives ∫χ(K_C)dμ.

| n | Regge/2π | Walls | κ |
|---|---|---|---|
| 120 | 8.955 | 11.296 | 1.994 |
| 250 | 9.129 | 11.587 | 2.003 |
| 500 | 9.246 | 11.865 | 2.006 |
| continuum | 3π = 9.425 | 4π = 12.566 | 2 |

The ratio walls/Regge is 1.261, 1.269 and 1.283, tending to 4/3.

**Interpretation.** With the correct metric calibration (κ → 2 in 3D, fixed by pairs), the global wall measure yields the **total mean curvature of a sphere of radius π**, i.e. 4πR, not the Regge curvature 3πR.

The reason is structural. A global wall measure on a closed manifold realises the mean widths of geodesic balls of the ambient metric as seen from all sources. The alternating sum then counts sections of a single global cut system, and that is a different valuation from Σℓε.

No geometry-dependent normalisation was introduced. **The obstruction stands: global walls do not give Regge curvature on curved closed manifolds.**

## B.2 Local operational cut systems

The repair is not a renormalisation. It changes the cut system: each simplex σ receives its *own* local cut measure μ_σ, realised by the pair-arrival edge lengths of its vertices.

The local valuation is P(σ) = V₁(σ; ℓ_op), the first intrinsic volume of the flat simplex with operational edge lengths. By WP9 Theorem 6.1, the alternating sum Σ(−1)^{dim σ}P(σ) over the complex equals (1/2π)Σ_e ℓ_e(2π − πχ(lk e) − Σθ) for any family of local realisations.

**Overlap compatibility.** Adjacent simplices share edges, and an edge's length is a property of the pair (u, v), symmetrised over the two source directions. Shared edges therefore carry identical lengths in every simplex that contains them. This is exactly the compatibility condition of a piecewise-flat (Regge) metric, so no further gluing condition is needed.

Deficit angles are **outputs**: they are computed from operational lengths and never constrain the measures.

## B.3 Interior deficits from operational data

**3D S³ stereographic patch** (`regge3d.json`):
- Kuhn mesh;
- matter lattice with m = e^{3σ}, J = e^{σ};
- local windows around each vertex;
- source-specific offsets 2a(e) − a(2e).

| Mesh | δ/h | Interior Σℓε (op / exact-length) | Mean interior deficit (op / exact) | Edge error median / max |
|---|---|---|---|---|
| 5³, h = 0.2 | 1/10 | 4.682 / 4.948 (−5%) | 0.0378 / 0.0433 | 5.7% / 15.7% |
| 6³, h = 0.16 | 1/10 | 5.327 / 5.583 (−5%) | 0.0233 / 0.0292 | 5.8% / 14.7% |
| 5³, h = 0.2 | 1/16 | 4.265 / 4.948 (−14%) | 0.0369 / 0.0433 | 1.9% / 12.4% |

**2D interior deficit totals** (Regge Σε, operational / exact-length):

| Calibration | Operational | Exact-length |
|---|---|---|
| sphere | 3.507 | 3.453 |
| hyperbolic | −1.292 | −1.349 |
| cone | 1.320 | 1.248 |
| bump | 0.302 | 0.277 |
| flat | 0.000 | 0.000 |

**Result.** Physical pair-arrival data recover **nonzero interior deficits** with the correct sign and the correct magnitude to 2–15%, without using known deficits. This is the first operational realisation, in this programme, of the Regge identity with interior curvature.

## B.4 The curvature-scale error problem

**Scaling of the error.** In 3D, ℓε ∼ a·a² = O(a³) per edge. A length error δℓ produces δε ∼ δℓ/a, so the error per edge in ℓε is ∼ δℓ, which must be o(a³). Equivalently, the relative length error must be o(a²). In 4D the requirement becomes O(a⁴).

**What the data show.**
- Median length errors are 2–6%, at a² ≈ 0.04.
- They do not decrease consistently with δ: the maximum error is dominated by diagonal edges and lattice anisotropy.
- Refining δ (row 3) improves the median but worsens the interior total.

**Partial cancellation.** Dihedral angles are scale-invariant, so locally *uniform* relative length errors cancel exactly in every deficit. Only the non-uniform, direction-dependent part of the error contributes. This explains why totals are better than individual deficits. Clean convergence would require the direction-dependent arrival bias, which comes from lattice dispersion anisotropy, to vanish faster than a².

**Status: not solved.** The obvious remedy is to take lengths from the inverse-eikonal metric (WP10A), which is offset-free and carries only a uniform dispersive scale. It is identified but not yet run in 3D.

## B.5 Origin of the simplicial complex

The complex K is not derived from the dynamics. It is chosen as a Kuhn subdivision of the lattice chart.

**What is justified:** any complex whose vertices are interfaces and whose edges are short pairs (arrival ≤ a few h) gives the same continuum limit, because the Regge action of a triangulation converges to (1/2)∫R dV under fat refinement (Cheeger–Müller–Schrader). Fatness is checkable from operational lengths.

**What is not justified:** a canonical choice. Delaunay-type complexes built from the operational distance are a natural candidate but were not implemented.

## B.6 Status

| Item | Status |
|---|---|
| Global-wall obstruction on S³ | Verified, unrepaired (4πR vs 3πR) |
| Local operational cut systems with overlap compatibility | Constructed |
| Nonzero interior deficits from physical data | Recovered (2D totals within 2–10%; 3D within 5–14%) |
| Convergence at the curvature scale | Not achieved (error not o(a²)) |
| Derivation of K | Not achieved (chosen; fatness checkable) |
