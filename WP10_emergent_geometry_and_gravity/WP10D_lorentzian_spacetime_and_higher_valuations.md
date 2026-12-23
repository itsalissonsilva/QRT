# WP10D — Lorentzian spacetime and higher valuations

28 November 2026.

**Code:** `code/dynamics.py` (`route_I_II`, `species`).

**Results:** `dynamics.json`.

## D.1 Route I: ADM data from relational slices

**Lapse.** The local clock rate is measured operationally as the k = 0 frequency of a massive mode, ω = μ·n_x, relative to a standard μ. In the principal model n_x is a coupling (H = Σnh), and its effect on arrivals is only through the optical combination (WP10A, A.4). Clock and arrival data together separate n from the spatial metric.

**Shift.** Use a 1+1 moving medium, H = Σ[π²/2 + c²(∂φ)²/2 + uπ∂φ]. Forward and backward peak arrivals give the two null speeds v_R, v_L, from which the shift is β = (v_R − v_L)/2 and the lapse-times-speed is α = (v_R + v_L)/2.

| Quantity | Reconstructed | Hidden |
|---|---|---|
| v_R | 0.702 | c − u = 0.7 |
| v_L | 1.278 | c + u = 1.3 |
| shift \|β\| | 0.288 | 0.3 (sign = flow direction) |
| α | 0.990 | 1.0 |

The resulting acoustic metric is ds² = Ω²[−(α² − β²)dt² − 2βdt dx + dx²].

**Extrinsic curvature.** K_ab = (1/2n)(∂_t h_ab − L_βh_ab) needs time-dependent tomography: successive inverse-eikonal reconstructions of h, at a cadence slower than the arrival time across a patch, with lapse and shift as above. Its feasibility follows from WP10A, but it was not run. **Status: lapse and shift demonstrated; K_ab not computed.**

## D.2 Route II: causal order plus a clock or volume factor

The ordering of arrivals, i.e. which events can influence which, fixes the null cones.

- **1+1.** The two null speeds fix the conformal class exactly (D.1).
- **d+1.** For a distinguishing spacetime the causal order fixes the conformal metric (Hawking–King–McCarthy, Malament).

The remaining factor Ω (one function) is fixed by a clock (massive-mode frequency) or a volume standard. In the lattice, volume counting gives the lattice measure, which is not the proper volume of the reconstructed metric (WP10G, G.2). **Status: conformal class operational; Ω needs a clock, which is supplied by a massive mode.**

## D.3 Universality of the characteristic geometry

A single Lorentzian metric exists only if all species share their characteristic cones, without per-species rescaling. With couplings J and J^p the cones differ at O((p − 1)h) (WP10H, H.4). The principal model has one matter species. Adding a second species with a different coupling function produces a bimetric (multi-cone) structure. **Universality is not derived.**

The known mechanism in Lorentz-violating effective field theory (Chadha–Nielsen) is radiative convergence of speeds through interactions. It requires interacting species and was not tested in the Gaussian model.

## D.4 Four-dimensional V₂ and affine data

WP9 showed that V₂ (degree 2) needs double cuts plus affine data, which cut-split spectra do not supply. The tomographic metric does supply affine data: its Christoffel symbols were already used in the Gauss–Bonnet method (WP10A). The conditional route is therefore:

**V₂ from double walls, with affine interpolation fixed by the reconstructed connection.**

It was not computed in 4D. The curvature-scale error requirement becomes O(a⁴) there (WP10B).

## D.5 Euclidean vs Lorentzian Regge

The spectral Regge identity of WP9 and WP10B is **Euclidean**. It uses sections of spatial cut systems and real dihedral angles.

A Lorentzian Regge functional has boost deficits on timelike hinges, which are complex or hyperbolic angles. Its spectral counterpart would need timelike cuts, which are cuts of the causal order. No such construction is available.

The present results therefore concern spatial slices with a reconstructed lapse, not spacetime Regge calculus.

## D.6 Status

| Item | Status |
|---|---|
| Lapse and shift from relational data | Demonstrated (4% and 1%) |
| Conformal class from causal order | Demonstrated in 1+1 |
| Clock factor | Massive-mode frequency (definition) |
| K_ab | Not computed |
| Universality across species | Not derived |
| 4D V₂ | Conditional route identified |
| Lorentzian spectral Regge | Not available |
