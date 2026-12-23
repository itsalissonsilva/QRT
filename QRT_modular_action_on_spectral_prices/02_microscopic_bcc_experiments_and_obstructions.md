# Microscopic 3+1D BCC Lattice Experiments and Quantitative Obstructions (Suites MS1–MS5)

> **Source script:** [verify_modular_spectral_lorentz.py](file:///c:/Users/Lenovo/Downloads/qc-oai/QRT_modular_action_on_spectral_prices/code/verify_modular_spectral_lorentz.py)  
> **Archived data:** [verification_results_modular_spectral_lorentz.json](file:///c:/Users/Lenovo/Downloads/qc-oai/QRT_modular_action_on_spectral_prices/data/verification_results_modular_spectral_lorentz.json)  
> **Overall status:** **5/5 suites passed** (`runtime_seconds = 2.9s`, deterministic single-threaded BLAS via `threadpool_limits(limits=1)`).

This document reports all numerical measurements from Suites MS1 through MS5 directly from the archived JSON output, detailing the exact methodology, numerical subtleties (including IEEE-754 float64 modular eigenvalue saturation), and honest physical boundaries.

---

## 1. Suite MS1: Unentangled Modular No-Go vs. Fixed-Site Entanglement Scrambling

**Setup:** Four-qubit Hilbert space $\mathcal{H} = (\mathbb{C}^2)^{\otimes 4}$ initialized in a pure Bell pair $(|00\rangle + |11\rangle)/\sqrt{2}$ on sites $(0, 1)$ tensored with $|01\rangle$ on $(2, 3)$, so the initial pairwise mutual informations are $I(0:1) = 2\ln 2 = 1.386294$ and $I(0:2) = 0$, with single-site entropy $S(\rho_0) = \ln 2 = 0.693147$. We evolve under $U(s) = e^{-is K_B}$ for:
- **Unentangled reference ($g = 0$):** $K_B = \sum_{i=0}^3 h_i Z_i$ ($h = [0.7, 1.3, 1.9, 2.5]$), corresponding to $\sigma_B = \bigotimes_i \sigma_i$.
- **Entangling reference ($g = 1$):** $K_B = \sum_{i=0}^3 h_i Z_i + \sum_{i=0}^2 (X_i X_{i+1} + Y_i Y_{i+1})$.

### Measured Results (`passed: true`)

| Modular parameter $s$ | $g=0$: $I(0:1)$ | $g=0$: $I(0:2)$ | $g=0$: $S(\rho_0)$ | $g=1$: $I(0:1)$ | $g=1$: $I(0:2)$ (leaked) | $g=1$: $S(\rho_0)$ |
|---:|---:|---:|---:|---:|---:|---:|
| `0.00` | `1.386294` | `2.22e-16` | `0.693147` | `1.386294` | `-1.78e-15` | `0.693147` |
| `0.25` | `1.386294` | `2.22e-16` | `0.693147` | `0.991717` | `0.136416` | `0.693060` |
| `0.50` | `1.386294` | `2.22e-16` | `0.693147` | `0.459133` | `0.167322` | `0.685577` |
| `0.75` | `1.386294` | `2.22e-16` | `0.693147` | `0.136730` | `0.103971` | `0.668980` |
| `1.00` | `1.386294` | `2.22e-16` | `0.693147` | `0.223564` | `0.267155` | `0.690753` |

- **Summary diagnostics:**
  - Unentangled ($g=0$): $\max|\Delta I(0:1)| = 5.77 \times 10^{-15}$, $\max I(0:2) = 2.22 \times 10^{-16}$. Confirms **Theorem M-O1** to machine precision: no spatial entanglement $\implies$ zero action on every spectral/entanglement price.
  - Entangling ($g=1$): $\max|\Delta I(0:1)| = 1.249564$, $\max I(0:2) = 0.267155$. Confirms **Theorem M-1 (Part 1)**: generic entangling $K_B$ breaks bare fixed-site tensor factorizations and leaks pairwise entanglement onto other sites unless lifted to a covariant regional algebra net $\alpha_s(\mathcal{A}(R)) = \mathcal{A}(\phi_s(R))$.

---

## 2. Suite MS2: Exact 3+1D Connected BCC Half-Space Modular Flow — Null Eigen-Prices and Bell-Pair Invariant

**Methodology (Zero Continuum Boost Assumptions):**
We take the exact 3+1D connected BCC Wilson–Dirac Hamiltonian from `test_bcc_starobinsky.block_h(L=128, ky=0, kz=0, J=1)` ($4L \times 4L = 512 \times 512$ matrix), compute its exact half-filled ground-state correlation matrix $C_{\mathrm{full}} = V_{\mathrm{occ}} V_{\mathrm{occ}}^\dagger$, restrict to the half-torus wedge $W = \{0, 1, \dots, 63\}$ ($256 \times 256$ matrix $C_W$), and diagonalize $C_W$ numerically to form the **exact Peschel single-particle modular Hamiltonian**:
$$h_W^{\mathrm{BCC}} = \log\!\left(\frac{\mathbb{I} - C_W}{C_W}\right), \qquad U_W(s) = e^{-is h_W^{\mathrm{BCC}}}.$$
No continuum Bisognano–Wichmann lapse $2\pi x$ or conformal $\sin(2\pi x/L)$ is ever put in by hand.

**Eliminating Float64 Eigenvalue Clipping & Jensen Bias:**
In IEEE-754 float64, correlation eigenvalues $\nu$ corresponding to modular energies $|\varepsilon_{\mathrm{mod}}| \approx 2\pi x_0 |k| \gtrsim 32$ saturate against $0$ or $1$ (`1e-14`), capping $|\varepsilon_{\mathrm{mod}}| \le 32.2$. Because the dimensionless modular energy of a Gaussian packet scales as $x_0 / \sigma$, choosing zero carrier momentum ($k_0 = 0$) with scale-invariant (boost-covariant) packet aspect ratios $x_j / \sigma_j \approx 2.0\text{–}2.2$ keeps the clipped weight ($|\varepsilon_{\mathrm{mod}}| > 28$) below $1\%$:
- Single chiral probes ($\alpha_x = \pm 1$): $x_0 = 10.0$, $\sigma = 4.9$ $\implies$ `clipped_eigenvalue_weight_gt_28 = 0.00959` (`0.96%`).
- Two-packet bipartite chiral Bell pair: $(x_1, \sigma_1) = (7.0, 3.2)$ and $(x_2, \sigma_2) = (17.5, 7.8)$ (Gram–Schmidt orthogonalized so the two modes carry exactly 1 ebit = $\ln 2$ of bipartite entanglement) $\implies$ `clipped_eigenvalue_weight_bell_gt_28 = 0.00682` (`0.68%`).

Using the exact Jensen-free multiplicative chord eigen-price of **Theorem M-3**,
$$C_\pm^{\mathrm{geom}}(s) = \exp\!\left\langle \ln\!\left(\frac{L}{\pi}\tan\frac{\pi x}{L}\right) \right\rangle_s, \qquad \Delta_\pm^{\mathrm{chord}}(s) = C_\pm^{\mathrm{geom}}(x_2(s)) - C_\pm^{\mathrm{geom}}(x_1(s)),$$
we obtain:

### Measured Trajectory (`passed: true`)

| $s$ | $C_+^{\mathrm{geom}}(s)/C_+^{\mathrm{geom}}(0)$ | $e^{+2\pi s}$ | $C_-^{\mathrm{geom}}(s)/C_-^{\mathrm{geom}}(0)$ | $e^{-2\pi s}$ | Single $C_+ C_-$ | Bell $\Delta_+ / \Delta_+(0)$ | Bell $\Delta_- / \Delta_-(0)$ | Bell $\Delta_+ \Delta_-$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `-0.10` | `0.53951` | `0.53349` | `1.86379` | `1.87446` | `1.00553` | `0.53404` | `1.87416` | `1.00088` |
| `-0.05` | `0.73380` | `0.73040` | `1.36457` | `1.36911` | `1.00132` | `0.73071` | `1.36884` | `1.00022` |
| `0.00` | `1.00000` | `1.00000` | `1.00000` | `1.00000` | `1.00000` | `1.00000` | `1.00000` | `1.00000` |
| `+0.05` | `1.36457` | `1.36911` | `0.73380` | `0.73040` | `1.00132` | `1.36884` | `0.73071` | `1.00022` |
| `+0.10` | `1.86379` | `1.87446` | `0.53951` | `0.53349` | `1.00553` | `1.87415` | `0.53404` | `1.00088` |

- **Key quantitative verifications:**
  - **Single-probe reciprocal scaling error:** `1.13%` max across $s \in [-0.10, +0.10]$; **null-product invariance** $C_+ C_-$ holds to **`0.55%`**.
  - **Bipartite chiral Bell-pair separation scaling error:** **`0.104%`** max (`1.87415` vs `1.87446` at $s = +0.10$, i.e., **0.016%** on the expanding branch!).
  - **Bell-pair null-product invariant $\Delta_+^{\mathrm{chord}}\Delta_-^{\mathrm{chord}}$:** conserved to **`0.088%`** (`1.000876` at $s = \pm 0.10$).
  - **Bipartite entanglement preservation:** mode inner product $|\langle \psi_1(s) | \psi_2(s) \rangle| \le 5.89 \times 10^{-16}$ across all $s$, confirming exact conservation of the internal 1-ebit ($\ln 2$) Bell-pair entanglement along the co-moving modular flow (**Theorem M-1, Part 2**).

---

## 3. Suite MS3: 3+1D BCC Transverse-Momentum Lorentz Boost & Rindler Hyperbola

**Methodology:**
On the exact same $L = 128$ connected BCC lattice, we turn on nonzero transverse momentum along the bifurcation plane: $k_y = 2\pi \cdot 2 / 128 = 0.098175$, $k_z = 0$ (which acts as an effective 1+1D mass $m_\perp = c_{\mathrm{ir}} k_y = 0.39270$ with $c_{\mathrm{ir}} = 4.0$). Because $H_{\mathrm{BCC}}$ is translation-invariant along $(y, z)$, the exact numerical Peschel modular matrix $h_W^{\mathrm{BCC}}(k_y, 0)$ commutes identically with transverse translations ($[K_W^{\mathrm{BCC}}, P_\perp] = 0$, preserving $k_y$ exactly).

We prepare a positive-energy Bloch wavepacket at $(k_x = 0, k_y, k_z = 0)$ localized at $x_0 = 8.0$ with $\sigma = 4.0$ (`clipped_weight = 0.0108`, `E_initial = 0.386323`), and evolve under $e^{-is h_W^{\mathrm{BCC}}(k_y, 0)}$. Because $h_W \approx +(2\pi / c_{\mathrm{ir}}) x H$ and $[x, P_x] = +i$, Heisenberg evolution gives $\mathrm{d}\langle P_x\rangle/\mathrm{d}s = i\langle [h_W, P_x]\rangle = -(2\pi/c_{\mathrm{ir}})\langle H\rangle$, predicting the exact relativistic boost trajectory:
$$E(s) = E(0)\cosh(2\pi s), \qquad k_x(s) = -\frac{E(0)}{c_{\mathrm{ir}}}\sinh(2\pi s), \qquad E(s)^2 - c_{\mathrm{ir}}^2 k_x(s)^2 = \mathrm{const}, \qquad x(s) \approx x_0 \cosh(2\pi s).$$

### Measured Trajectory (`passed: true`)

| $s$ | $E_{\mathrm{meas}}(s)$ | $E(0)\cosh(2\pi s)$ | $k_{x,\mathrm{meas}}(s)$ | $-\frac{E(0)}{c_{\mathrm{ir}}}\sinh(2\pi s)$ | $E^2 - c_{\mathrm{ir}}^2 k_x^2$ | Mass-shell rel err | $x_{\mathrm{meas}}(s)$ | $x_0\cosh(2\pi s)$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `-0.08` | `0.43267` | `0.43616` | `+0.04929` | `+0.05062` | `0.14834` | `0.609%` | `8.707` | `9.032` |
| `-0.04` | `0.39781` | `0.39859` | `+0.02403` | `+0.02453` | `0.14901` | `0.155%` | `8.220` | `8.254` |
| `0.00` | `0.38632` | `0.38632` | `0.00000` | `0.00000` | `0.14925` | `3.16e-15` | `8.020` | `8.000` |
| `+0.04` | `0.39782` | `0.39859` | `-0.02403` | `-0.02453` | `0.14901` | `0.154%` | `8.220` | `8.254` |
| `+0.08` | `0.43267` | `0.43616` | `-0.04929` | `-0.05062` | `0.14834` | `0.608%` | `8.707` | `9.032` |

- **Summary errors:**
  - **Lorentzian mass-shell invariant $E(s)^2 - c_{\mathrm{ir}}^2 k_x(s)^2$:** conserved to **`0.609%`** across $s \in [-0.08, +0.08]$.
  - **Energy boost $E(0)\cosh(2\pi s)$:** max relative error **`0.801%`**.
  - **Longitudinal momentum boost $-(E(0)/c_{\mathrm{ir}})\sinh(2\pi s)$:** max absolute error **`0.00133`**.
  - **Rindler hyperbola $x(s) \approx x_0\cosh(2\pi s)$:** max relative error **`3.594%`** (with the measured centroid systematically slightly below flat-space $x_0\cosh(2\pi s)$ because the finite-torus modular lapse $\frac{L}{2\pi}\sin(2\pi x/L) < x$ softens the acceleration away from the cut).

---

## 4. Suite MS4: Algebraic & Multi-Wedge Finsler Uniqueness of Lorentzian Signature (`passed: true`)

Direct numerical verification of **Theorem M-2**:

| Verification Check | Theoretical Prediction | Measured Numerical Value |
|---|---|---|
| Single-wedge $B_x(s)$ invariant symmetric-tensor dimension | `4` ($\{G_{+-}, G_{yy}, G_{yz}, G_{zz}\}$) | **`4`** |
| Three orthogonal wedge boosts $\{B_x, B_y, B_z\}$ invariant dimension | `1` ($\mathbb{R}\cdot\operatorname{diag}(-1,+1,+1,+1)$) | **`1`** |
| Unique invariant tensor vs. Minkowski $\eta = \operatorname{diag}(-1,+1,+1,+1)$ | `0` | **`1.09e-15`** |
| Minkowski boost invariance error $\max_i \|B_i^T \eta B_i - \eta\|_F$ | `0` | **`3.16e-16`** |
| Euclidean metric $I_4$ boost violation $\|B_x^T I_4 B_x - I_4\|_F$ ($\chi = 0.8$) | $> 0$ ($4.0328$) | **`4.032795`** |
| Finsler $F_p(v)$ ($p=1.0$) invariance error under $B_x$ / $B_y$ | `0` / `0` | **`2.04e-16` / `0.0`** |
| Finsler $F_p(v)$ ($p=1.5$) invariance error under $B_x$ / $B_y$ | `0` / $> 0$ | **`2.17e-16` / `4.20%`** |
| Finsler $F_p(v)$ ($p=2.0$) invariance error under $B_x$ / $B_y$ | `0` / $> 0$ | **`2.21e-16` / `7.00%`** |

Evaluated on $v_{\mathrm{probe}} = (0.2, 2.0, 0.8, 0.4)$ inside the spacelike wedge domain $x^2 > t^2$ (both $v_{\mathrm{probe}}$ and $B_y(0.8)v_{\mathrm{probe}}$ satisfy $x^2 > t^2$). Non-quadratic Finsler $p$-deformations survive a single wedge boost identically (`~2e-16`), but are **strictly ruled out** once a second orthogonal wedge boost $B_y$ is imposed (`4.20%` at $p=1.5$, `7.00%` at $p=2.0$ vs. exact `0.0` at $p=1.0$).

---

## 5. Suite MS5: Quantitative Obstructions — UV Lattice Cutoff and Massive Chiral Breakdown (`passed: true`)

On the $L = 96$ connected BCC half-space Peschel modular operator at $s = 0.08$ ($e^{+2\pi s} = 1.65310$, $e^{-2\pi s} = 0.60492$), we compare the clean IR massless baseline against two controlled breakdowns:
1. **UV near-cut obstruction (M-O3):** moving the probe to $x_0 = 2.0, \sigma = 0.9$ (within two lattice spacings of the cut $x=0$).
2. **Massive non-conformal chiral mixing (M-O4):** adding bare Dirac mass $m_f \beta$ with $m_f \in \{0.0, 0.35, 1.20\}$ (dimensionless ratio $m_f x_0 / c_{\mathrm{ir}} \in \{0.0, 0.70, 2.40\}$).

### Measured Breakdown Table

| Regime ($L=96, s=0.08$) | $x_0$ | $\sigma$ | $m_f$ | $C_+^{\mathrm{chord}}$ ratio (vs `1.6531`) | $C_-^{\mathrm{chord}}$ ratio (vs `0.6049`) | Rel. err $R$ | Rel. err $L$ | $|C_+ C_- - 1|$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **IR massless baseline** | `8.0` | `3.5` | `0.00` | `1.6232` | `0.6185` | `1.81%` | `2.25%` | `0.40%` |
| **UV near-cut (M-O3)** | `2.0` | `0.9` | `0.00` | `1.5305` | `0.7269` | `7.42%` | **`20.17%`** | **`11.25%`** |
| **Moderate mass (M-O4)** | `8.0` | `3.5` | `0.35` | `1.5778` | `0.6425` | `4.56%` | `6.22%` | `1.38%` |
| **Heavy mass (M-O4)** | `8.0` | `3.5` | `1.20` | `1.1187` | `0.8081` | **`32.33%`** | **`33.59%`** | **`9.60%`** |

**Physical interpretation:**
- Near the discrete lattice cut ($x_0 = 2a$), the contracting left-mover $C_-(s)$ collides with the discrete horizon boundary and Wilson momentum dispersion, jumping the $L$-scaling error from `2.25%` to **`20.17%`** and breaking the null-product invariant by **`11.25%`**.
- Adding bare mass $m_f$ monotonically breaks massless chiral null scaling (`1.81% -> 4.56% -> 32.33%` on $R$; `2.25% -> 6.22% -> 33.59%` on $L$) as the Compton wavelength $\xi = c_{\mathrm{ir}}/m_f$ shrinks below $x_0$ (at $m_f = 1.20$, $\xi = 3.33a < x_0 = 8.0a$).

---

## 6. Reproducibility

Run the entire deterministic verification suite (completes in ~3 seconds, modifies nothing outside `QRT_modular_action_on_spectral_prices/data/`):

```powershell
python QRT_modular_action_on_spectral_prices/code/verify_modular_spectral_lorentz.py
```
