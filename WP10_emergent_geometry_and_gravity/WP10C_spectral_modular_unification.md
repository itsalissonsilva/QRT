# WP10C — Spectral–modular unification

28 November 2026.

**Code:** `code/modular.py`.

**Results:** `code/results/modular.json`, `code/results/modular.log`.

## C.1 Relative modular operator and the Petz family

**Definition.** On Hilbert–Schmidt operators supported on supp ρ, Δ_{σ|ρ}X = σXρ⁻¹, i.e. Δ = L_σR_{ρ⁻¹}. Powers are taken on supports (WP10.0 item 10).

**Proposition C.1.** Q_α(ρ‖σ) = Tr ρ^ασ^{1−α} = ⟨ρ^{1/2}, Δ^{1−α}ρ^{1/2}⟩_HS = ∫λ^{1−α}dμ_{ρ,σ}(λ), where μ_{ρ,σ} = Σ_{ij} r_j|⟨f_i|e_j⟩|²δ_{s_i/r_j}.

*Proof.* The operators |f_i⟩⟨e_j| are eigenvectors of Δ with eigenvalue s_i/r_j, and ρ^{1/2} has coefficients r_j^{1/2}⟨f_i|e_j⟩ in that basis.

*Numerical check.* Three evaluations agree to 6.8×10⁻¹⁴ for random 4×4 states at α ∈ {−0.5, 0.3, 0.7, 1.4, 1.9, 2.6}:
- direct trace;
- the spectral measure;
- brute-force Δ = σ ⊗ ρ^{−T} on the Hilbert–Schmidt space.

**What the Petz family fixes.** Exactly the scalar spectral measure of Δ in the vector ρ^{1/2}, i.e. its pushforward onto log-eigenvalues. Equivalently, it fixes the moment generating function of the modular "energy" log Δ in the state ρ^{1/2}.

**What it does not fix: Δ itself.** Counterexample:
- A: r = (½, ½), s = (¼, ¾), in dimension 2;
- B: r = (¼, ¼, ½), s = (⅛, ⅛, ¾), in dimension 3.

Both have the measure ½δ_{1/2} + ½δ_{3/2}, so Q_α^A = Q_α^B for every α. But spec Δ_A = {½, 3/2} and spec Δ_B = {¼, ½, 3/2, 3}.

The WP9 influence family (Petz across a directed Choi cut) is therefore a statement about one scalar modular measure. It can serve as a **scalar** spectral–modular reconstruction principle, not as a reconstruction of modular generators.

## C.2 Retained obstructions

The following obstructions from earlier work packages are retained and not contradicted here:
- no bounded modular generator for type III local algebras;
- no state-preserving conditional expectation onto local subalgebras in the cases studied;
- the erasure expectation is not vacuum-preserving.

Common standardness and half-sided modular inclusions for operationally selected regions are **not established**. The lattice models are type I; half-chains bounded by an operational cut are used only as approximate local regions.

## C.3 Modular versus spectral propagation

**Setup.** A chain H = Σπ²/(2m_x) + ΣJ(φ_x − φ_{x+1})²/2 with Dirichlet walls (N = 100) and the half-chain A = {x > 49}.

**Modular side.** The exact Gaussian modular Hamiltonian is computed from K_π = X^{1/2}O diag(ε/ν)OᵀX^{1/2}. Entanglement energies reach ε ≈ 500, so the computation needs 320-digit arithmetic: double precision saturates at ε ≈ 37, and 200 digits left 1–4 modes at the floor. The modular inverse-temperature profile is β(x) = m_xK_π(x, x).

**Spectral side.** The operational optical coordinate s(x) is built from arrival-time increments of one-sided pulses:
- absorbing end zones (measurement protocol only);
- exclusion of source near-fields;
- per increment, the least-dispersed pulse.

The total optical length matches the hidden one to within 0.2%. For example, in the matched chain it is 147.16 against 147.39.

**Prediction.** The BCFT form for an interval adjacent to a wall, written in the operational coordinate:

β_pred = 2U[cos(πx_b/U) − cos(πℓ/U)]/sin(πℓ/U),

where U is the total optical length, ℓ = U − s_c, and x_b is the optical distance to the far wall. Only the 2π normalisation is calibrated (Bisognano–Wichmann). **No Poincaré generator is inserted:** the "boost" is reconstructed from arrivals.

**Cases.**
1. Homogeneous (v = 1.5).
2. Impedance-matched inhomogeneous (mJ = 1, v = 1 + ½tanh((x − x_c − 12)/4)). This is a conformally coupled scalar on ds² = −v²dt² + dx², conformal to flat in the optical coordinate.
3. Impedance-mismatched (m = 1, J = v²). It has the same characteristic speeds and arrival times as case 2, but is not conformally coupled.

**Results** (320 digits; no mode at the precision floor; 200 digits gave identical β):

| Case | Sites compared (β < 130) | Rel. dev., operational coordinate: median / max | Near cut, first 7 sites (op) | Exact optical coordinate (diagnostic): median / max | K_π off-diagonal weight |
|---|---|---|---|---|---|
| homogeneous | 41 | 0.9% / 4.3% | 0.8–0.9% | 1.6% / 5.4% | 3.1% |
| matched (mJ = 1) | 23 | 8.0% / 12.8% | **0.8–0.9%** | 10.0% / 15.1% | 11.3% |
| mismatched (m = 1) | 24 | 7.1% / 10.6% | **2.6–4.7%** | 9.8% / 14.5% | 17.3% |

**1. Near the cut: agreement.** In the homogeneous zone next to the cut, the modular inverse temperature equals 2π × (operationally measured optical distance), in the BCFT form, to better than 1% for both the homogeneous and the matched chain. No Poincaré generator was inserted, and nothing was fitted beyond the BW 2π.

**2. Impedance discrimination.** The mismatched chain has the same characteristic speeds, so the same hidden optical metric. Yet its modular and operational data disagree by 2.6–4.7% right at the cut. Two effects combine:
- reflections at the interface distort the arrival-based coordinate;
- they alter the vacuum, which the exact-coordinate diagnostic sees as a 0.5–0.9% deviation, against 0.0–0.3% for the matched chain.

Modular data thus distinguish media that arrival-time tomography cannot (WP10E, E.3: impedance class).

**3. Beyond a sharp inhomogeneity: failure.** Past the transition (4-site width, speed contrast 3), β deviates by up to 13–15% for *both* matched and mismatched chains, and K_π loses locality (11–17% off-diagonal weight, against 3%).
- The deviation persists with the exact optical coordinate, so it is not an arrival-protocol artefact.
- It is identical at 200 and 320 digits, so it is not numerical.
- Diagnosis: see C.3a.

## C.3a Diagnosing the deviation

**Hypothesis 1: cutoff (frequency-band) mismatch. Rejected.**

In the forward geometry, lattice modes with 1 < ω ≤ 3 exist only in the fast region, which lies inside A. They never reach the cut. Reversing the profile, with the cut on the fast side (`modular_reversed.py`), removes such modes.

| Reversed case | Op. coordinate: median / max | Exact coordinate: median / max | Deviation onset | K_π off-diagonal |
|---|---|---|---|---|
| matched | 1.2% / 6.4% | 2.4% / 12.4% | at the transition | 7.0% |
| mismatched | 1.6% / 4.8% | 1.4% / 11.3% | at the transition | 12.5% |

The deviation persists at the transition with the cut on either side, so cutoff mismatch is not the cause.

In the reversed geometry the operational coordinate happens to agree better than the exact one. Protocol bias partly compensates the modular deviation there. This is a coincidence, not an improvement.

**Hypothesis 2: sharp-gradient lattice non-conformality.** Tested with a smooth profile (width 10 sites, `modular_smooth.py`):

| Smooth matched case | Op. coordinate: median / max | Exact coordinate: median / max | K_π off-diagonal |
|---|---|---|---|
| width 10, compared over 15 sites (v rises 0.52 → 0.77, +48%) | **0.6% / 2.3%** | 0.6% / 3.5% | 1.5% |

The deviation is controlled by the gradient scale: ≤ 2.3% for a smooth profile, against 13–15% once the speed changes over ≲ 4 sites. Locality of K is restored as well (1.5% off-diagonal, against 11%).

**Diagnosis.** BW in the optical coordinate is a continuum statement for slowly varying media. The lattice discretisation, uniform in x rather than in u, is not conformally covariant at gradients on the lattice scale.

**Caveat.** The smooth case was compared only up to the middle of its transition, where β reaches the 130 limit set by the precision budget. The test supports the diagnosis but does not prove it.

## C.4 Local modular holonomy and a nonmodular route

**Holonomy.** Comparing local modular holonomy (the composition of modular flows of nested or overlapping regions around a loop) with metric holonomy needs regions in two or more dimensions with nontrivial curvature. It was **not computed**. The 1D chain has no holonomy, and 2D Gaussian modular Hamiltonians for curved regions at the required precision exceeded the available budget.

**Nonmodular Lorentzian route.** Forward and backward arrival asymmetry in a moving medium gives the shift and the lapse-times-speed, and hence the conformal class (WP10D). It uses no modular data.

## C.5 Status

| Item | Status |
|---|---|
| Relative modular operator; the Petz family = one scalar spectral measure | proved, verified |
| The Petz family determines Δ | **no** (counterexample) |
| Modular temperature = 2π × operational optical distance (BCFT form) | **yes**: near the cut (< 1%) and in slowly varying matched media (≤ 2.3%); no inserted generator |
| Modular data see more than arrivals (impedance) | yes, near the cut (2.6–4.7% vs 0.8–0.9%) |
| Sharp inhomogeneities | BW fails (13–15%); diagnosed as lattice non-conformality at lattice-scale gradients |
| Common standardness / HSMI for operational regions | not established; obstructions retained |
| Modular vs metric holonomy | not computed |
| Nonmodular Lorentzian route | lapse and shift from arrival asymmetry (WP10D) |

**Verdict.** Modular and spectral reconstructions are compatible where the medium is conformally coupled and slowly varying. There they agree on a *single* optical geometry, with the modular side carrying extra (impedance) information.
