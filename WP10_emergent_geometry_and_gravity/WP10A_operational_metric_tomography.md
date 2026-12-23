# WP10A — Operational metric tomography

28 November 2026.

**Code:** `code/tomography2d.py`.

**Results:** `code/results/tomography2d.json`, `code/results/regge2d.json`, and the cache files `tomo_cache_*.npz`.

## A.1 Microscopic model and observable

The calibration model is a quantum harmonic lattice:

H = Σ_x π_x²/(2m_x) + Σ_⟨xy⟩ J_xy(φ_x − φ_y)²/(2δ²).

The commutator kernel [φ_x(t), π_c(0)] = iG_xc(t) obeys the classical lattice wave equation m_x G̈ = (lattice Laplacian)G. The Gaussian (α = 2, quadratic) spectral influence of c on x is therefore a function of |G_xc(t)| alone, and the classical simulation is an exact statement about the quantum influence.

A hidden metric g = e^{2σ}δ is encoded by m = e^{2σ} with unit links. In 2D the Laplace–Beltrami operator is conformally covariant; in 3D the encoding is m = e^{3σ}, J = e^{σ}. The reconstruction receives two things only:
1. **Arrival maps** a_c(x): the time of peak |G_xc|, refined by sub-step parabolic interpolation, from 8 sources outside the analysis region.
2. **The lattice adjacency**, used as a chart.

An absorbing layer outside the source ring removes wall echoes. This is a measurement-protocol choice and does not alter the medium inside the probed region.

## A.2 Arrival functions: what is robust and what is not

| Arrival notion | Definition | Dependence | Lattice value (NN harmonic) |
|---|---|---|---|
| support | first t with G_xc(t) ≠ 0 | none | t = 0⁺ for Hamiltonian lattices (exponential tails); graph distance for circuits |
| threshold (η) | first t with \|G\| ≥ η | log η (Lieb–Robinson) | front plus O(log η) |
| peak | argmax_t \|G_xc(t)\| | pulse width (regulator), dispersion | v_peak = v_char(1 − O(k²)) |
| group | dω/dk at the pulse wavenumber | spectral content | cos(k/2)·v_char (1D) |
| front | high-frequency signal edge | none | max group velocity |
| characteristic | principal symbol of the field equation | none | v_char = √(J/m)·δ |

**What WP10 uses.** Peak arrivals with sub-step refinement. The inverse eikonal uses only gradients ∇a_c, so any source-dependent offset (threshold, η, onset delay) cancels exactly. The measured invariance under a constant shift of every map is 0 to machine precision (`offset_invariance` = 0).

**What survives.** Dispersion leaves a **uniform** scale factor of 1.010–1.037 across all calibrations (`uniform_scale`). It is unidentifiable without a length or clock standard (A.4). After removing it, the median metric error is 0.04–1.9%.

## A.3 Inverse eikonal problem

**Equation.** G^{ab}(x) p_a p_b = 1 with p = ∇a_c(x), solved by least squares over sources at each point.

**Proposition A.1 (local identifiability).** In dimension d, G(x) is determined uniquely at x iff the rank-one forms {p_c ⊗ p_c} span Sym²(ℝ^d)*:
- d(d+1)/2 forms are needed;
- in 2D, any three pairwise non-parallel gradient directions suffice;
- in 3D, six forms not lying on a common quadric cone suffice.

**Stability.** Let A_c = vec(p_c ⊗ p_c). Then ‖δG‖ ≤ κ(A)·2‖δp‖/‖p‖·‖G‖, where κ(A) is the condition number. The least-squares residual measures the departure from a quadratic speed function.

**Covariance.** Arrival maps are scalars, so their gradients are covectors and the reconstructed G^{ab} transforms as a contravariant 2-tensor under any change of chart. The lattice chart is a convenience, not an input.

**Source dependence and the Finsler test.** G is independent of the source set iff the local Hamiltonian is quadratic in p (Riemannian optical structure). Otherwise both the residual and the variation across source subsets are nonzero.

| Control (`finsler_control`) | Median residual | Smallest singular value | Verdict |
|---|---|---|---|
| p = 2 (Euclidean distance) | 2.8×10⁻⁵ | 1.41 | Riemannian |
| p = 4 (smooth Finsler norm) | 0.071 | 0.98 | flagged by residual |
| p = 1 (support arrival of an NN circuit, graph distance) | 7×10⁻¹⁵ | 3×10⁻¹⁴ | flagged by rank deficiency |

In the p = 1 case the gradients take only the four values (±1, ±1), so a one-parameter family of quadratic forms fits exactly.

**Caveat.** The lattice calibrations have residuals of 0.002–0.03. The Finsler signal (0.07) is separated from them by a factor of 2–30, not by orders of magnitude. A residual criterion needs a calibrated threshold.

**Overlaps.** Reconstructions in overlapping windows use the same chart, so the transition maps are identities. Their agreement on overlaps is a direct consistency test, at the level of the per-point error.

## A.4 Speed–metric degeneracy

Static arrival data determine only the **optical** inverse metric v²h^{−1}, equivalently the covariant optical metric h/v². (Corrected in WP11: an earlier version wrote v^{−2}h^{−1}.)
- a change of local clock rate (lapse) and a conformal change of the spatial metric that leave h/v² fixed are indistinguishable;
- a uniform scale needs a standard of length or time.

The anisotropic control (y-couplings 1.6×) is recovered as G^{yy}/G^{xx} = 1.607, against a true 1.6, with G^{xy} = 10⁻¹⁵. This is an anisotropic but Riemannian optical metric. Separating h from v needs extra data: a clock (local oscillation frequency of a massive mode, WP10D) or a volume standard.

## A.5 Curvature by three independent methods

- **Method A — Brioschi (polynomial prior).** Fit E, F, G of the reconstructed metric with total-degree polynomials of degree 4–8 (a smoothness prior with no geometric input), then apply the Brioschi formula, which involves second derivatives.
- **Method B — local Regge.** Edge lengths come from operational pair arrivals between mesh vertices, using source-specific offsets 2a(h) − a(2h). Deficits at interior vertices follow. No metric reconstruction is involved.
- **Method C — Gauss–Bonnet.** ∫_D K dA = 2π − ∮k_g ds on coordinate circles, using only the reconstructed metric and its first derivatives (Christoffel symbols). On exact metrics the method has a 1–4% smoothing error.

| Calibration | Truth | A: Brioschi | B: Regge Σε op / exact-length | C: Gauss–Bonnet tomography / truth |
|---|---|---|---|---|
| flat | K = 0 | −0.022 | 0.000 / 0.000 | −0.008 / 0 (ρ = 0.3) |
| round sphere | K = 1 | 0.72–0.89 | 3.507 / 3.453 | 1.056 / 1.038; 2.583 / 2.513 |
| hyperbolic | K = −1 | −1.007 | −1.292 / −1.349 | −0.299 / −0.289; −0.851 / −0.838 |
| smoothed cone | ∫K = 2π·0.2 | fails (0.06) | 1.320 / 1.248 | 1.274 / 1.223 (ρ = 0.3); 1.426 / 1.244 (ρ = 0.5) |
| Gaussian bump | nonconstant, sign-changing | fails | 0.302 / 0.277 | 1.276 / 1.387; 0.745 / 0.651 |
| anisotropic | 0 | −0.012 | (isotropic run) | 0.000 / 0 |

**Notes on the table.**
- The pointwise reference "K·e^{2σ}h²" in `regge2d.json` mis-samples concentrated curvature. For the cone it gives 2.02, while the true total in the region is 1.244, matched by the exact-length Regge (1.248). The comparison column therefore uses exact-length Regge.
- Per-vertex Regge deficits correlate only weakly with the pointwise reference (correlation −0.08 to 0.88). Totals are robust; local deficits are not. This is the curvature-scale error problem of WP10B.

**Assessment.**
- Method C (first derivatives) is the most robust for totals, within 2–6% in the smooth cases.
- Method A works only when curvature varies slowly on the scale of the prior.
- Method B gives correct totals and signs and needs no metric reconstruction.
- The three methods use disjoint information: second derivatives of a fitted metric, pair arrivals with offset removal, and first derivatives along a loop. Their agreement on sphere, hyperbolic and cone is a genuine cross-check.

**Not implemented:** the Riccati route (∇_n B + B² + R_n = 0, wavefront shape operator) and small-ball volume. Both need wavefront second derivatives at the noise level that defeated Method A, so they were deprioritised.

## A.6 Recovery, emergence and dynamics

Every calibration here is a **prescribed medium**: the couplings are fixed by hand.

- **Achieved:** operational **recovery of a hidden geometry** (optical metric and curvature) from relational influence data, with controls that correctly flag anisotropy, non-Riemannian (Finsler) propagation and support-only (graph) light cones.
- **Not achieved here:** emergence or dynamical response. Recovery is a statement about the measurement, not about gravity.
