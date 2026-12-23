# WP10 — Research log

28 November 2026. Entries are in chronological order. Every number is reproducible from `code/`.

## 1. WP9 audit

Ten corrections were written up in `WP10_0_WP9_audit_and_corrections.md`:
- output-set monotonicity;
- the range of the Petz bound;
- the unitary-only weight sum rule;
- ε²|log ε| scaling of von Neumann entropy;
- wall spaces with unreachable classes;
- the counting measure as a prescription;
- quantitative far-field control;
- LP realisations as existence results only;
- the cut-averaged log-rank as a non-spectral functional;
- support conventions.

## 2. Global walls on S³ (`s3_walls.py`)

**Setup.** Convex-hull triangulations with n = 120, 250 and 500. The wire constant κ comes from pairs only.

**Results.** κ = 1.994, 2.003 and 2.006, tending to 2. Walls give 11.30, 11.59 and 11.87, tending to 4π; Regge/2π gives 8.96, 9.13 and 9.25, tending to 3π.

**Decision.** No repair by normalisation. The obstruction is recorded as a result.

## 3. 3D local Regge (`regge3d.py`)

**Setup.** S³ stereographic patch with the Laplace–Beltrami lattice encoding (m = e^{3σ}, J = e^{σ}) and a Kuhn mesh.

**Results.** Interior Σℓε from operational pair arrivals is 4.68 against 4.95 for exact lengths (5³ mesh) and 5.33 against 5.58 (6³). At finer δ the median length error improved to 1.9%, but the interior total got worse (4.26).

**Diagnosis.** Direction-dependent offset bias. This is the curvature-scale error problem.

## 4. 2D tomography (`tomography2d.py`)

**First run: failed.** Metric errors were of order 10⁵, the positive-definite fraction was 0.4–0.98, and the Brioschi curvature exploded.

**Causes.**
1. Peak times were quantised to dt, which gave about 20% gradient noise at δ.
2. Boundary reflections.
3. Too little time T for far sources.

**Fixes.**
- sub-step parabolic peak refinement;
- an absorbing layer outside the source ring;
- a larger box;
- T set by the slowest path;
- Gaussian smoothing of the maps (σ = 3 cells);
- vectorised least squares with a pseudo-inverse.

**Second run.** Metric median error 0.04–1.9% after the uniform dispersive scale (1.010–1.037). Brioschi with a polynomial prior works for smooth curvature (hyperbolic −1.007) and fails for the cone and the bump.

**Additions.**
- Method C (Gauss–Bonnet, first derivatives only), validated on exact metrics to 1–4%;
- the anisotropic control (1.607 against 1.6);
- the Finsler / graph-distance control.

**Third run: final.** GB totals within 2–6% in the smooth cases. The Regge totals were rerun with sub-step peaks.

## 5. Modular (`modular.py`)

**Petz–modular identity.** Verified to 6.8×10⁻¹⁴. The non-uniqueness counterexample uses dimensions 2 and 3.

**Precision.** The double-precision modular Hamiltonian failed (K_π off-diagonal weight 0.93) because entanglement energies saturate at about 37. With mpmath, β agreed with 2π(x + ½) near the cut.

**Arrival protocol, in five iterations.**
1. A plain delta source: wall-echo ties corrupted the peak times.
2. One-sided pulses: no change, for the same reason.
3. Absorbing end zones: echoes removed.
4. Exclusion of the sponge and source near-field.
5. A per-increment choice of the least-dispersed pulse.

The operational optical length now matches the hidden one to within 0.2%.

**200-digit run.** Near-cut agreement to about 1%, but deviations of up to 15% beyond the inhomogeneity. These persisted with the exact optical coordinate. **Diagnosis:** 1–4 modes hit the 200-digit precision floor (ε_max = 437.5 in every case). **Rerun at 320 digits** (see §9).

## 6. Induced action (`induced_action.py`)

**Method.** Exact z-modulated mode sums in three sectors.

**Correction.** The first lapse run had a mass term μ²/n that was not linear in n. After fixing it, e₂(0) = 0 exactly and e₂ ≤ 0, as Theorem E.1 predicts.

**Normalisations.** The G identifications were rederived: G_TT = 1/(32πa₂^TT) and G_conf = −1/(8πa₂^conf).

**Regulators.** An improved regulator (J₂ = −1/12) was added. The signs are stable; the magnitudes change by 5–20%.

## 7. Dynamics (`dynamics.py`)

- **BO lapse Hessian.** Eigenvalues lie in [−0.120, −4×10⁻⁸]. The response is contact.
- **Point-source kernels.** A first attempt extrapolated a₄ and gave spurious lattice-scale instabilities; this was replaced by the quadratic kernel within the fitted range. Tuned conformal: 1.320 against 1.247.
- **Moving medium.** Shift 0.288 against 0.3; lapse times speed 0.990 against 1.

## 8. Replica (`replica.py`)

Area coefficients for s₁, s₂ and s₃. Invariance under canonical rescaling holds to 4×10⁻¹⁴.

## 9. Final modular run (320 digits) and diagnosis

**Precision ruled out.** At 320 digits no mode reaches the precision floor, and β is identical to the 200-digit run.

**Results.**
- Near-cut agreement: 0.8–0.9% for the homogeneous and matched chains; 2.6–4.7% for the mismatched chain.
- Beyond a sharp transition (4 sites, contrast 3): 13–15% deviation for both matched and mismatched chains, with loss of K_π locality.

**Diagnostic 1 — reversed profile (cut on the fast side).** The deviation persists at the transition, so cutoff mismatch is rejected.

**Diagnostic 2 — smooth profile (width 10).** Deviation ≤ 2.3% with locality restored (1.5%), so the failure is a lattice-scale-gradient effect (WP10C §C.3a).
