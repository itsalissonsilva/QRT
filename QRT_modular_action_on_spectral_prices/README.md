# QRT — Modular Action on Spectral Resource Prices and Emergent Lorentzian Geometry

> **Work package:** `QRT_modular_action_on_spectral_prices/`  
> **Scope & preservation:** Dedicated foundational work package investigating how the statistical modular flow $\alpha_s(A) = e^{is K_B} A e^{-is K_B}$ acts directly on spectral resource prices $C_F(\alpha_s^*(T))$, why reciprocal null eigen-price scaling uniquely forces Lorentzian signature $(-, +, +, +)$, and where exact microscopic obstructions arise. All prior workspace folders, manuscripts, experiments, and audit reports are preserved completely untouched.

---

## 1. Core Research Question

In Quantum Relational Theory (QRT), two structures arise from the same quantum relational system:
1. **Spectral resource geometry:** $C_F(T) = \log_2 F(T) \longrightarrow \ell_{ij} \longrightarrow h_{ij}$ organizes spatial relationships into a Riemannian slice geometry, but is purely static and Euclidean.
2. **Intrinsic modular theory:** $K_B = -\log \sigma_B$ generates an intrinsic one-parameter transformation group $\alpha_s(A) = e^{is K_B} A e^{-is K_B}$ from the statistical state $\sigma_B$, without postulating a background metric.

Rather than constructing both geometries separately and equating them post hoc, this work package investigates the **direct action of modular transformations on spectral resource prices**,
$$s \longmapsto C_F\!\left(\alpha_s^*(T)\right),$$
both analytically (four theorems + four obstructions) and microscopically on the exact numerical half-space Peschel modular operator $K_W^{\mathrm{BCC}} = \log((1 - C_W)/C_W)$ of the 3+1D connected BCC Wilson–Dirac ground state.

---

## 2. Package Contents

| File | Purpose |
|---|---|
| [01_theory_modular_action_on_spectral_prices.md](file:///c:/Users/Lenovo/Downloads/qc-oai/QRT_modular_action_on_spectral_prices/01_theory_modular_action_on_spectral_prices.md) | Rigorous statements and proofs of **Theorem M-O1** (unentangled no-go), **Theorem M-1** (fixed-site scrambling vs. algebraic net covariance), **Theorem M-2** (algebraic & multi-wedge Finsler uniqueness of 3+1D Lorentzian signature $(-,+,+,+)$), **Theorem M-3** (exact finite-torus conformal chord eigen-price), and Obstructions **M-O1–M-O4**. |
| [02_microscopic_bcc_experiments_and_obstructions.md](file:///c:/Users/Lenovo/Downloads/qc-oai/QRT_modular_action_on_spectral_prices/02_microscopic_bcc_experiments_and_obstructions.md) | Complete numerical tables and methodology for **Suites MS1–MS5**, including exact 3+1D BCC Peschel modular flow of single chiral probes, bipartite chiral Bell pairs, transverse-momentum Lorentz boosts, algebraic/Finsler uniqueness, and UV/massive breakdowns. |
| [code/verify_modular_spectral_lorentz.py](file:///c:/Users/Lenovo/Downloads/qc-oai/QRT_modular_action_on_spectral_prices/code/verify_modular_spectral_lorentz.py) | Self-contained, deterministic (`threadpool_limits(limits=1)`) verification script running all 5 suites (**5/5 PASS in 2.9s**). |
| [data/verification_results_modular_spectral_lorentz.json](file:///c:/Users/Lenovo/Downloads/qc-oai/QRT_modular_action_on_spectral_prices/data/verification_results_modular_spectral_lorentz.json) | Archived exact JSON numerical outputs for Suites MS1–MS5. |

---

## 3. Summary of Verified Results (5/5 Passing)

| Suite | Result | Key Quantitative Verification |
|---|---|---|
| **MS1** (Theorem M-O1 & M-1) | **PASS** | Unentangled $g=0$: $\max|\Delta I_{01}| = 5.77 \times 10^{-15}$ (zero action). Entangling $g=1$: $I_{01}$ drops $1.386 \to 0.137$ and leaks $0.267$ onto $(0,2)$, proving bare fixed-site tensor products scramble without net covariance. |
| **MS2** (3+1D BCC Null Eigen-Prices & Bell Pair) | **PASS** | Raw numerical $L=128$ BCC Peschel $K_W^{\mathrm{BCC}}$ reproduces $C_\pm^{\mathrm{geom}}(s) = e^{\pm 2\pi s} C_\pm^{\mathrm{geom}}(0)$ to **`1.13%`** (single probe, $C_+ C_-$ invariant to **`0.55%`**) and bipartite chiral Bell-pair chord separation to **`0.104%`** ($\Delta_+ \Delta_-$ invariant to **`0.088%`**, mode orthonormality / 1-ebit entanglement preserved to **`5.89e-16`**). |
| **MS3** (3+1D BCC Transverse-Momentum Boost) | **PASS** | At $k_y = 2\pi\cdot 2/128$, exact numerical $K_W^{\mathrm{BCC}}(k_y, 0)$ boosts a positive-energy wavepacket with $E(s) = E(0)\cosh(2\pi s)$ (**`0.80%`** err), $k_x(s) = -(E(0)/c_{\mathrm{ir}})\sinh(2\pi s)$ (**`0.00133`** abs err), Lorentzian mass-shell $E^2 - c_{\mathrm{ir}}^2 k_x^2 = c_{\mathrm{ir}}^2 k_y^2$ conserved to **`0.61%`**, and Rindler hyperbola $x(s) \approx x_0\cosh(2\pi s)$ (**`3.59%`** err). |
| **MS4** (Theorem M-2 Lorentzian Uniqueness) | **PASS** | Single wedge $B_x$ gives 4D invariant bilinear space $-\kappa_0 \Delta C_+ \Delta C_- + h_\perp$ (Euclidean $I_4$ fails with norm `4.033`). Three orthogonal wedges $(B_x, B_y, B_z)$ uniquely select the **1D** space $\mathbb{R}\cdot\operatorname{diag}(-1,+1,+1,+1)$ to **`1.09e-15`** and exclude non-quadratic Finsler $p \neq 1$ norms (`4.20%` err at $p=1.5$, `7.00%` at $p=2.0$ vs. `0.0` at $p=1.0$). |
| **MS5** (Honest Obstructions M-O3 & M-O4) | **PASS** | Quantifies exact breakdown on $L=96$ BCC ($s=0.08$): IR massless error `1.81%`/`2.25%` jumps to **`20.17%`** ($11.25\%$ product error) near the discrete cut ($x_0 = 2a$) and to **`32.33%`/`33.59%`** at bare mass $m_f = 1.20$. |

---

## 4. Honest Scientific Verdict

- **What is now solidly established:**
  1. **Spatial entanglement in $\sigma_B$ is strictly required** for modular flow to transform resource prices (Theorem M-O1), and **regional net covariance** $\alpha_s(\mathcal{A}(R)) = \mathcal{A}(\phi_s(R))$ is strictly required to prevent fixed-site SLOCC scrambling while preserving internal bipartite entanglement (Theorem M-1).
  2. **Reciprocal modular eigen-price scaling** $C_\pm(s) = e^{\pm 2\pi s} C_\pm(0)$ with transverse invariance **uniquely forces Lorentzian signature $(-, +, +, +)$**—excluding Euclidean geometry at the single-wedge level and excluding non-quadratic Finsler deformations under multi-wedge boosts (Theorem M-2).
  3. **On a concrete 3+1D microscopic lattice (connected BCC Wilson–Dirac)**, the raw numerical Peschel modular operator $K_W^{\mathrm{BCC}}$ *without any continuum boost input* empirically generates these exact reciprocal conformal chord scalings (`0.104%` on Bell pairs), Lorentzian mass-shell conservation (`0.61%`), and Rindler hyperbolic boosts (`0.80%` on energy), while breaking down cleanly in the UV ($x_0 \sim a$) and heavy-mass ($m_f x_0 / c_{\mathrm{ir}} \gtrsim 1$) regimes.

- **What remains open (strictly honest boundary):**
  1. **Operational Strassen-to-chord identification:** In MS2–MS3, the chord eigen-price $C^{\mathrm{chord}}(x)$ is evaluated on the BCC lattice coordinate $x$ (which coincides with spatial distance on the uniform lattice), rather than extracted purely operationally from an asymptotic Strassen preorder $\preceq_{\mathcal{P}}$ on an unlabeled Hilbert space.
  2. **Origin of the relativistic IR vacuum & interacting/curved extension:** The BCC Hamiltonian already has an emergent isotropic IR Dirac cone ($c_{\mathrm{ir}} = 4J$), which gives rise to the geometric IR modular operator $K_W^{\mathrm{BCC}}$. Deriving that IR relativistic vacuum from purely relational, non-geometric dynamics—and extending the modular action on resource prices to interacting (non-Gaussian) and dynamically curved ($\mathcal{O}(R)$ backreacting) geometries—remains open.

---

## 5. Reproducibility

```powershell
python QRT_modular_action_on_spectral_prices/code/verify_modular_spectral_lorentz.py
```
