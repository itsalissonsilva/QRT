# QRT — Microscopic Origin of Geometric Entropy and Relational Dynamics

This dedicated work package (`investigations/microscopic-models/entropy-dynamics/`) investigates the central open question of Quantum Relational Theory (QRT):

> **Are the geometric structure of entropy and the dynamics of quantum relationships two manifestations of the same underlying physical mechanism?**

All prior workspace folders, manuscripts, archived results, and failed experiments are preserved untouched. Every analytical proof and numerical control below operates on a coherent microscopic specification (the connected BCC Wilson–Dirac matter–link system plus the finite-trace cutoff algebra control) and is verified reproducibly in [`code/verify_microscopic_entropy_dynamics.py`](code/verify_microscopic_entropy_dynamics.py) (**6/6 suites passing**, archived in [`data/verification_results_microscopic_entropy_dynamics.json`](data/verification_results_microscopic_entropy_dynamics.json)).

---

## Executive Summary of Principal Results

1. **WP-A (Exact Two-Probe Curvature Separation — Weyl $C_{abab}$ vs. Ricci $R^{(4)}$):**
   By introducing an exact two-parameter metric family $(N(x), \Omega(x))$ directly in the connected BCC Wilson–Dirac Hamiltonian across $L = 32, 64, 128, 256$ (cross-checked against dense $4\times 4$ diagonalization at $L = 16$ to `4e-10`), we algebraically separated the pure 4D Ricci scalar coefficient $\beta_R = (c_N + c_\Omega)/3$ from the normal Weyl coefficient $\gamma_C = 2c_N - c_\Omega$:
   - **100% of the universal $\ln L$ growth is Weyl curvature $C_{abab}$** (`delta_gamma_C = +0.010649` at $128\to 256$ vs. parameter-free continuum Dirac prediction $\frac{\ln 2}{80\pi\eta} = +0.010712$, **`0.59%` error**, measured at strictly $R^{(4)} = 0$!).
   - **Pure 4D Ricci $\beta_R$ has ZERO logarithmic running**, converging as $O(1/L^2)$ to a finite lattice/Wilson constant $\beta_R \simeq \mathbf{0.01417}\,a^2$ (predicting $m_{s,R} a \simeq \mathbf{3.430}$).

2. **WP-B (First-Principles Schwinger–Keldysh Polarization & Emergent Unitary Damping at $\gamma_L = 0$):**
   Integrating out the BCC Dirac sea on the SK contour yields $\mathcal{D}^R(\omega, q) = -M\omega^2 + K + 4\kappa\hat{q}^2 + \Pi^R_{\mathrm{ferm}}(\omega, q)$ with:
   - Exact $q = 0$ uniform scale decoupling $\Pi^R_{\mathrm{ferm}}(\omega, 0) \equiv 0$ (`err = 1.85e-16`);
   - Exact static agreement with the ground-state sea-energy Hessian (`rel_err = 2.22e-6`);
   - **Genuine emergent unitary pair-creation decay $\Gamma_{\mathrm{SK}}(q) > 0$ at $\gamma_L = 0$ (zero prescribed bath!)** for timelike frequencies $\omega > c|q|$ (`Gamma_SK = 5.72e-4`, lifetime `1749` at $L=32$, mode 2), with sharp causal suppression below the light cone (`spacelike/timelike = 1.90e-9`).

3. **WP-C (Exact Entropy–Dynamics Bridge & Four Exact Obstructions):**
   - Proved and verified the KMS static bridge $\chi_{ab}^R(0) = \beta_0 \mathcal{H}_{ab}^{\mathrm{stat}}$ AND the **Sharp-Cutoff Dressed-Kubo Theorem**: inside $\widehat{\mathcal{A}}_{B, V}$, the dressed Kubo susceptibility equals $F_{\mathrm{lift}}(X) = \sum_{j,l}|X_{jl}|^2/\max(p_j, p_l)$ identically (`err = 1.78e-15`), whereas the bare matter Kubo susceptibility equals $F_Q^{\mathrm{BKM}}(X) > F_{\mathrm{lift}}(X)$.
   - Identified **four exact obstructions** showing precisely what static entropy CANNOT determine: modular vs. physical time flow (O1), kinetic/inertia normalization $Z(\mathbf{k})$ (O2), bare vs. dressed algebra selection (O3), and cut entanglement entropy vs. bulk free energy (O4).

4. **WP-D (Generalized Volume $W$ Selection & $\alpha \neq 3\beta$ Scaling Obstruction):**
   Proved that holding $W_\alpha = \int_B(1 + \alpha R^{(d)})\,\mathrm{d}V$ fixed leaves an unmatched $O(\ell^{d-2})$ term overpowering the $O(\ell^d)$ Einstein/Starobinsky response unless $\alpha = \frac{2(d-1)}{d-2}\beta$ ($3\beta$ in $d = 4$, the exact Iyer–Wald Killing/symplectic Noether charge, error `4.44e-15`). Holding bare 3-volume ($\alpha = 0$, as fixed by lattice site count) leaves an $O(\ell^2)$ obstruction (`965×` larger at $\ell = 0.0625$) that freezes out the scalaron ($\delta R^{(4)} = 0$).

5. **WP-F (Complete Resolution of the 14.5% BCC Mass Discrepancy):**
   Resolved negatively as a **double structural obstruction**: (i) sweeping external bare $(K, M)$ changes $m_{\mathrm{link}} a = \sqrt{K/M}/(4\bar{J}(K))$ by **$99.55\times$** (down to the continuum regime $m_{\mathrm{link}} a = 0.0307 \ll 1$) while $\beta_{\mathrm{sub}}$ and $\beta_R$ remain identically constant (`0.0%` change); (ii) **74.0%** of $\beta_{\mathrm{sub}} = 0.05453$ was finite Weyl $C_{abab}$, while pure $\beta_R = 0.01417$ predicts $m_{s,R} a = 3.430$ (+125%, not +14.5%). The link excitation is a weakly dressed bare lattice oscillator (fermion frequency shift $< 10^{-4}$), NOT a Starobinsky scalaron.

6. **WP-E, WP-G & WP-H (Emergent Equilibrium, Beyond-Starobinsky & Stability Threshold):**
   - Equilibrium $\delta S_{\mathrm{gen}}|_W = 0$ emerges dynamically only when entropy and dynamics descend from a single replica-consistent diffeomorphism-invariant generating functional $Z[g]$.
   - Gapless matter inevitably generates nonlocal Weyl $\ln(-\Box/\mu^2)$ terms rather than pure local $R + \beta R^2$.
   - Massive finite-$q$ link modes decay in gapless matter and become strictly stable ($\Gamma_{\mathrm{SK}}$ suppressed by `6.45e-128`) only below a fermion mass gap $\omega_{\mathrm{pole}} < 2\bar{J}m_f$ or at $q = 0$ ($\Pi^R(\omega, 0) \equiv 0$).

---

## Acceptance Grading Summary (D1–D8)

- **Achieved:** **D1** (Microscopic entropy), **D2** (Microscopic SK dynamics), **D3** (Exact bridge + exact obstructions).
- **Partially Achieved:** **D7** (Causal unitary SK evolution for lattice links, not yet covariant metric).
- **Obstructed (Precisely Characterized):** **D4** (Same reconstructed geometry), **D5** (Emergent generalized-entropy equilibrium), **D6** (Entropy-predicted gravitational mode mass in bare-link BCC).
- **Exploratory Only:** **D8** (Stability threshold & vacuum self-tuning; no cosmological gravity claims).

---

## Navigation Index

- [`01_wpA_microscopic_geometric_entropy.md`](01_wpA_microscopic_geometric_entropy.md) — **WP-A:** Exact $(N, \Omega)$ two-probe separation of $R^{(4)}$ vs. Weyl $C_{abab}$ (Suite S1).
- [`02_wpB_schwinger_keldysh_relational_dynamics.md`](02_wpB_schwinger_keldysh_relational_dynamics.md) — **WP-B:** Exact SK polarization $\Pi^R_{\mathrm{ferm}}(\omega, q)$ and emergent unitary decay at $\gamma_L = 0$ (Suite S2).
- [`03_wpC_wpD_wpE_bridge_volume_and_equilibrium.md`](03_wpC_wpD_wpE_bridge_volume_and_equilibrium.md) — **WP-C, WP-D, WP-E:** KMS & Sharp-Cutoff Dressed-Kubo theorems, Four Obstructions, $\alpha = 3\beta$ Iyer–Wald selection, and emergent equilibrium (Suites S3–S4).
- [`04_wpF_wpG_wpH_mass_discrepancy_and_beyond.md`](04_wpF_wpG_wpH_mass_discrepancy_and_beyond.md) — **WP-F, WP-G, WP-H:** Resolution of the 14.5% BCC discrepancy, beyond-Starobinsky generalization, and dark-matter/dark-energy stability analysis (Suites S5–S6).
- [`05_derivation_ledger_and_scientific_verdict.md`](05_derivation_ledger_and_scientific_verdict.md) — Complete Derivation Ledger, Same-System Compatibility Matrix, D1–D8 Grading, Scientific Verdict, and Proposed Foundational Reformulation of QRT.
- [`code/verify_microscopic_entropy_dynamics.py`](code/verify_microscopic_entropy_dynamics.py) — Deterministic, reproducible verification suite (**6/6 suites passing**).
- [`data/verification_results_microscopic_entropy_dynamics.json`](data/verification_results_microscopic_entropy_dynamics.json) — Machine-readable verified results.

## Reproducibility

```bash
python investigations/microscopic-models/entropy-dynamics/code/verify_microscopic_entropy_dynamics.py
```
