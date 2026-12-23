# WP4: interim results (incomplete; the usage limit was reached)

**Date:** 27 Nov 2026. **Code:** `../experiment4/` (A, B and D folders; results in `*/results/*.json`).
The five planned WP4 reports (A–E) are **not yet written**. This note records what was completed so it can be picked up.

## Completed

### 1. Literature verification (precise statements, via subagents; sources in the session)

**Verified**
- **Borchers.** For U(t) with U(t)MU(−t) ⊂ M (t ≥ 0), any two of {positive generator, UΩ = Ω, modular covariance Δ^{it}U(s)Δ^{−it} = U(e^{−2πt}s) with JUJ = U(−s)} imply the third.
- **Araki–Zsido / Wiesbrock half-sided modular inclusion (HSMI) theorem.** (log Δ_N − log Δ_M)/2π is positive and, together with the modular groups, generates the affine group of the light ray.
- **Summers' Thm 5.1–5.3 (as restated there):** HSMI forces a type III_1 factor; pairs of inclusions give 2D Poincaré or PSL(2,R); modular intersections give SO↑(1,2).
- **BDFS Condition of Geometric Modular Action:** gives P₊ from modular conjugations on Minkowski wedges.
- **Connes–Rovelli:** identifying modular flow with physical time is a *postulate*.
- **CDP axioms:** causality = no-signalling from the future.
- **Coecke:** terminality ⇔ non-signalling, under the hypothesis that the empty diagram is unique.
- **Oreshkov–Costa–Brukner process matrices** and causal non-separability.
- **Hardy and Masanes–Müller:** composition of systems is assumed (local tomography / N = N_A N_B).

**Not verified:** Malament / Hawking–King–McCarthy, Kähler–Wiesbrock, the Page–Wootters 1983 text, and the bodies of Kissinger–Uijlen and Höhn–Smith–Lock (abstracts only).

**Consequence for A3.** Operational and categorical formulations *assume* subsystem composition and a temporal orientation (input/output plus discarding). These cannot be claimed as emergent.

### 2. B2: modular inclusions generate spacetime symmetries only under half-sidedness (`B/modular_inclusion.py`, `B/results/modular_lie_algebra*.json`)

- **[T] Finite-dimensional no-go.** Δ^{it}PΔ^{−it} = e^{−2πt}P with P Hermitian forces P = 0.
- **Controlled lattice scaling.** Quasi-free states on rings, with nested interval algebras sharing an endpoint:
  - *Non-discriminating facts* (hold for every pure quasi-free state, including a random one): vacuum invariance [p, C] = 0, and positivity of (log Δ_N − log Δ_M).
  - *Discriminating test:* closure of the two modular generators into the affine Lie algebra, [κ_M, κ_N] = s·2πi(κ_M − κ_N).

| State | Fitted coefficient | Residual |
|---|---|---|
| **chiral** lattice fermion (continuum-scaled band, L = 768) | **−0.9957** (exact −1) | 0.09 |
| Dirac (XX) | 0 | 1.00 |
| gapped | 0 | 1.00 |
| random Gaussian | 0 | 0.98–1.00 |

- **[N] Conclusion.** Relations between two algebras and a state reconstruct translation and dilation generators **only** when the chiral / lightlike (half-sided) condition holds. This is an additional physical principle (positive energy along a light ray), not a consequence of having algebras and a state.
- An earlier version that used projected and full-space Frobenius residuals was dominated by clipped UV modes and could not discriminate. It is documented in the script history and not used.

### 3. B1: locality from spectrum alone (negative) (`A/tps_from_spectrum.py`, `A/tps_binary_encoding.py`)

- Searching over all factorisations of a hidden 5-qubit Hamiltonian makes **every** spectrum nearly 1-local, *including random spectra* (non-local weight 0.3–0.5%). The chain graph is **not** recovered.
- **Mechanism (verified):** binary encoding. Sorted random spectra fit hierarchical 1-local Hamiltonians to 0.3% (field ratios 13–17), better than the physical chain does (1.3–2.4%).
- Spectrum-only subsystem emergence needs extra constraints (bounded local energy scales or dynamical locality) and large n, where 2ⁿ ≫ O(n²).

### 4. A4/B3: physical relations ≠ computational decomposition (`A/signalling_vs_decomposition.py`)

5-qubit unitaries; signalling = operational influence of input i on output j.

| Process | Signalling pairs | Light-cone pairs |
|---|---|---|
| brickwork | 11 | 11 |
| **SWAP network** | 4 (the reversal permutation) | 20 |
| **circuit followed by its inverse** | **0** | 20 |
| Haar unitary | 20 | – |

Signalling is always contained in the light cone, but the decomposition graph and the physical-relation graph differ.

### 5. B3/D3: relational clocks and universal time dilation (`D/relational_clocks.py`)

- The Page–Wootters conditional states equal Schrödinger evolution to 2·10⁻¹⁶.
- **Universal (redshift-type) coupling** H_C(1+κH_M): all three clock mechanisms run at the *same* rate, 1.099 against the predicted 1.10 for κE = 0.1.
- **Matter in an energy superposition** splits clock readings: visibility halves (the known gravitational-decoherence effect).
- **Mechanism-specific coupling** gives clock-dependent rates (1.0007 against 0.991) and no systematic dilation.
- **Conclusion:** universal, geometric time dilation holds *iff* matter couples through each clock's own Hamiltonian. That coupling form (an equivalence principle) must be **assumed**; it was not derived. The WP3B "lapse" from computational competition is *not* time dilation in this sense.

## Running or not done

- **Not yet read:** `B/coarse_order.py`, which tests whether the Myrheim–Meyer dimension of rewriting causal orders changes under decimation or late-time restriction. It was launched just before the usage limit and should write `B/results/coarse_order.json` when it completes.
- **Not started:**
  - C3: 4D extension of the spectral Regge identity. The planned check is that the alternating sum of second intrinsic volumes V₂ equals the 4D Regge action/2π (the inclusion–exclusion algebra is already worked out). The planned scope statement: only degree-2 valuations work, and they are not [EG] prices, so in 4D "spectral" reduces to ordinary Regge calculus with wire-price lengths.
  - The heat-kernel / Connes–Chamseddine comparison (in 2D, W = per/2 is the boundary heat coefficient).
  - The replica / conical-deficit bridge between the 3D spectral Regge functional and entropy (S = κ × hinge length).
  - WP3 corrigenda (the user's six points) and the five WP4 reports with the consolidated executive summary.
