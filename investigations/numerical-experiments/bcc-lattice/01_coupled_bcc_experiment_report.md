# Decisive Coupled BCC Lattice Falsification Experiment (E1–E4)

## 1. Microscopic Coupled Hamiltonian with Dynamical Links ($[H, \hat{J}_e] \neq 0$)

To address the audit's core criticisms of our earlier BCC model (`investigations/microscopic-models/relational-qca/`) — namely that (i) the $10^3$ Cartesian torus split into 4 disconnected 250-site components, and (ii) $[H, \hat{J}_e] = 0$ froze all link couplings — we construct **ONE single connected 3D BCC lattice**:
$$V_{\mathrm{BCC}}(L) := \big\{(x, y, z) \in \{0, \dots, L-1\}^3 \;:\; x \equiv y \equiv z \pmod 2\big\},$$
with $|V| = L^3/4$ vertices and $|E| = 4|V| = L^3$ undirected tetrahedral body-diagonal edges $e = (r, r + e_a)$, $e_a \in \{(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)\}$. Explicit BFS verification confirms **1 connected component** and uniform vertex degree **8** for both $L = 10$ ($250$ sites, $1{,}000$ edges) and $L = 32$ ($8{,}192$ sites, $32{,}768$ edges).

On every undirected edge $e = (u, v)$ in direction $e_a$, we endow the link strength $J_e$ with a canonical conjugate momentum $\Pi_e$ ($[\hat{J}_e, \hat{\Pi}_{e'}] = i\hbar\delta_{ee'}$) and couple it linearly to the local Hermitian tetrahedral Wilson–Dirac bond operator $\hat{O}_e^{\mathrm{fermion}}$ ($r_W = 0.5$):
$$H_{\mathrm{coupled}} = \sum_{e \in E_{\mathrm{BCC}}} \left[\frac{\hat{\Pi}_e^2}{2 M_L} + \frac{K_L}{2}(\hat{J}_e - J_0)^2 + \hat{J}_e\,\hat{O}_e^{\mathrm{fermion}}\right],$$
$$\hat{O}_e^{\mathrm{fermion}} := \psi_u^\dagger T_a \psi_v + \psi_v^\dagger T_a^\dagger \psi_u + \frac{r_W}{2}\big(\psi_u^\dagger \beta \psi_u + \psi_v^\dagger \beta \psi_v\big), \qquad T_a := -\frac{i}{2}(\vec{\alpha}\cdot e_a) - \frac{r_W}{2}\beta.$$
Direct numerical verification on random inhomogeneous link fields $\{J_e\}$ confirms exact Hermiticity (`err = 1.41e-17`) and the exact bond-sum identity $\sum_e J_e \langle\psi|\hat{O}_e^{\mathrm{fermion}}|\psi\rangle = \langle\psi|H_{\mathrm{fermion}}(\{J_e\})|\psi\rangle$ (`err = 1.73e-17`).

With $[\hat{J}_e, \hat{\Pi}_{e'}] = i\hbar\delta_{ee'}$, the exact commutator is $[H_{\mathrm{coupled}}, \hat{J}_e] = -\frac{i\hbar}{M_L}\hat{\Pi}_e \neq 0$, yielding the semiclassical Ehrenfest equations of motion ($\dot{J}_e = \frac{1}{i\hbar}[\hat{J}_e, H] = +\Pi_e/M_L$) with optional open-bath damping $\gamma_L \ge 0$ on all $32{,}768$ classical link variables coupled to the quantum fermion wavefunction:
$$i\dot{\psi} = H_{\mathrm{fermion}}(\{J_e(t)\})\psi, \qquad M_L \ddot{J}_e + \gamma_L \dot{J}_e + K_L(J_e - J_0) = -N_{\mathrm{src}}\,\langle\hat{O}_e^{\mathrm{fermion}}(t)\rangle.$$
Because any positive-energy Dirac excitation above the Dirac sea has $\sum_e J_0\,\langle\hat{O}_e^{\mathrm{fermion}}\rangle = E_{\mathrm{matter}} > 0$, the **aggregate** initial link acceleration is guaranteed negative ($\sum_e \delta J_e < 0$), even though individual edges in a localized wavepacket can have $\langle\hat{O}_e\rangle < 0$ and locally strengthen (on the initial E2(a) packet, `10,352` of `32,768` edges have $\langle\hat{O}_e\rangle < -10^{-10}$ while the sum is strictly positive `+2.05306`).

---

## 2. Detailed Experimental Results (`data/coupled_bcc_experiment_results.json`)

### E1: Single-Component Connected BCC Area Law & Deterministic Peschel First Law (`L=10`)

- **Connectivity (BFS):** `250` sites, `1,000` edges, **`1` connected component**, degree `8..8`, Hermiticity error `0.0`.
- **Zero-mode lifting (audit fix):** Antiperiodic boundary condition along $x$ shifts $k_x$ by $\pi/L$, removing the 4 exact $k=0$ zero modes of periodic $L=10$ and opening a clean spectral gap `1.23994` around $E = 0$ (`500` strictly negative modes, `500` strictly positive modes). This makes the half-filled ground state and modular slope **100% deterministic across BLAS thread counts**.
- **12 shapes tested** (cubes `2x2x2`..`5x5x5`, thin sheets `1x6x6`, `1x8x8`, slabs `2x4x4`..`3x5x6`, rods `2x2x8`, `3x3x8`):
  - **Cut-link area fit:** $R^2_{\mathrm{area}} = \mathbf{0.99388}$ (slope `0.2459` nats per cut link).
  - **Site-volume fit:** $R^2_{\mathrm{vol}} = \mathbf{0.91380}$ (area law beats volume by `+0.080`).
- **Exact Peschel first law** ($\delta S_A = \delta\langle K_A\rangle$ on `box_4x4x4`): $\delta S/\epsilon = +0.0762335$, $\delta\langle K_A\rangle/\epsilon = +0.0762338$, relative error **`4.09e-6`**.

---

### E2: Live Coupled Matter–Link Backreaction & Prescribed-Oscillator Hysteresis (`L=32`, 32,768 Links)

#### Part (a): Self-Consistent Coupled Ehrenfest Quench ($|\psi(t)\rangle$ and all $32{,}768$ links evolved jointly for $T = 1.68$, `dt = 0.012`)

| Regime | $E_{\mathrm{initial}}$ | $E_{\mathrm{final}}$ | Bath Dissipation $\int \gamma_L \sum \dot{J}_e^2\,\mathrm{d}t$ | Energy Balance Error | Final $\sum_e \delta J_e$ | Final $\min_e \delta J_e$ | Turning Points |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Unitary closed ($\gamma_L = 0$)** | `82.122245` | `82.122244` | `0.0` | **`1.19e-6`** | `-1.738` (mean `-8.632`) | `-0.0279` (peak `-0.1420`) | **`3` (oscillates!)** |
| **Overdamped bath ($\gamma_L = 12$)** | `82.122245` | `81.128515` | `0.993511` | **`2.19e-4`** | **`-6.18039`** | **`-0.03873`** | **`0` (monotonic)** |

#### Part (b): Prescribed-Profile Driven-Cycle Spectroscopy ($M_L = 0.05, K_L = 10, \gamma_L = 10 \implies \tau_{\mathrm{rel}} = 1.0$)

| Drive Frequency $\omega$ | $\operatorname{Re}\chi_{\mathrm{meas}}$ | $\operatorname{Im}\chi_{\mathrm{meas}}$ | Error vs. 2nd-Order Pole | Error vs. 1st-Order Onsager Pole | Hysteresis Loop Area $\oint (-\delta J\cdot O)\,\mathrm{d}A$ | Bath Dissipation per Cycle | Identity Error |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0.5` (overdamped) | `0.080057` | `+0.040082` | `3.68e-5` | **`0.112%`** | **`-2.18164`** | `+2.18155` | `8.97e-5` |
| `1.0` (overdamped) | `0.049995` | `+0.050251` | `5.83e-5` | **`0.355%`** | **`-2.73511`** | `+2.73500` | `1.12e-4` |
| `2.0` (overdamped) | `0.019755` | `+0.040319` | `4.31e-5` | **`0.900%`** | **`-2.19453`** | `+2.19436` | `1.73e-4` |
| `2.0` (**unitary $\gamma_L = 0$ control**) | `0.125001` | `+9.3e-8` | `8.47e-6` | **`25.00%` (FAILS Onsager)** | **`-5.07e-6` (ZERO!)** | `0.0` | `5.07e-6` |

- **Honest Scope Note:** E2(a) genuinely co-evolves matter and links via semiclassical Ehrenfest dynamics. By contrast, E2(b) holds the spatial bond profile fixed and drives independent damped oscillators; its measured pole and work–dissipation identity verify the imposed oscillator/bath dynamics rather than an *emergent* collective damping rate derived from unitary matter–link coupling (which remains open). Closed unitary links ($\gamma_L = 0$) conserve energy, oscillate inertially, and show zero steady-state hysteresis.

---

### E3: Direct Propagated 3D Fermion Travel-Time Delay Across Four Field Preparations (`L=32`)

Using the **exact same positive-energy 3D Dirac probe wavepacket** (`r_0 = (7, 16, 16)`, `k_0 = (3*pi/16, 0, 0)`, $\sigma = 2.6$) and **exact same detector criterion** (unwrapped circular centroid crossing $x = 25.0$), we measure arrival times across four distinct preparations on the `L=32` connected BCC graph (matching [`research-history/audits/bcc_quench_snapshot_control.py`](../../../research-history/audits/bcc_quench_snapshot_control.py) to 6 decimals!):

| Field Preparation Traversed by Probe | Arrival Time $t_{\mathrm{arr}}$ | Delay $\Delta t$ from Flat | Fractional Delay | Probe Norm Error |
| :--- | :---: | :---: | :---: | :---: |
| **1. Uniform flat lattice ($J_e \equiv 1$)** | **`7.490464`** | `0` | `0%` | `7.65e-8` |
| **2. Actual damped E2(a) quench, LIVE co-evolving** (source + 32,768 links + probe evolve jointly, `dt = 0.012`) | **`7.494914`** | **`+0.004451`** | **`+0.0594%`** | `5.98e-9` |
| **3. Actual damped E2(a) final snapshot held frozen** ($\sum\delta J_e = -6.180$, $\min\delta J_e = -0.0387$) | **`7.511304`** | **`+0.020841`** | **`+0.2782%`** | `7.67e-8` |
| **4. Separate static 6-packet 15%-well benchmark** (fixed source relaxed to $\min\delta J_e = -0.150$, held frozen) | **`7.753080`** | **`+0.262616`** | **`+3.5060%`** | `7.89e-8` |

*(For Preparation 4, the tube-averaged optical eikonal estimate gives `+0.25658`, ratio `1.0235`.)*

- **Honest Physical Verdict:** Rows 2 and 3 establish a reproducible **semiclassical matter-induced fermion propagation delay** even when the source wavefunction and all `32,768` links continue to co-evolve live (`+0.0594%`, converging cleanly under step halving). The delay amplitude depends directly on source preparation (Rows 2–4 have different source histories, profiles, and amplitudes). Interpreting this delay as a **gravitational Shapiro delay** remains open: doing so requires an independently defined spacetime metric, a massless/long-range ($1/r$) link action rather than ultralocal $K_L(J_e - J_0)^2/2$, and a quantitative relation to a gravitational field equation.

---

### E4: Direction-Dependent Anisotropy & Falsification of Naive Additive Shortest-Path Cost (`L=32`)

On the **exact same uniform connected $L=32$ BCC graph** ($J_e \equiv 1.0$), we compare exact BFS additive shortest-path hop costs (calibrated to one body-diagonal Dirac hop $\tau_{\mathrm{hop}} = \sqrt{3}/(4J_0)$) against the Dirac dispersion and two-mode interference crests:

| Direction | Two-Mode Interference Crest $v_{\mathrm{meas}}$ | Exact $[E(k_1)-E(0)]/|k_1|$ | Wavevector $|k_1|$ | BFS Hops (Target) | Calibrated Graph Cost $d_{\mathrm{graph}}$ | Ratio $d_{\mathrm{graph}} / t_{\mathrm{Dirac}}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Body-diagonal $(1,1,1)$** | **`3.83751668`** | `3.83751671` | `0.34009` | `8` to `(8,8,8)` | `3.4641` | **`0.9594`** (IR: `1.0000`) |
| **Crystal axis $(2,0,0)$** | **`3.97916365`** | `3.97916366` | `0.19635` | `14` to `(14,0,0)` | `6.0622` | **`1.7230`** (IR: **`1.7321`**) |

- **Clarification (audit note):** The 8-digit numerical agreement above measures exact non-dispersive two-mode interference crests ($m=0,1$, supported across the torus) at distinct finite-lattice wavevectors $|k_1| = 0.19635$ (axial) vs. `0.34009` (diagonal). Separately, evaluating the analytic Bloch group velocity $\partial_k E_+(k)$ at **matched** $|k| = 0.05$ confirms IR Dirac isotropy $v_{\mathrm{axial}}/v_{\mathrm{diag}} = \mathbf{1.00167}$ ($c \to 4 J_0$).
- **BFS additive shortest-path anisotropy:** **`1.7320508075688772`** = **$\sqrt{3}$ exact**, persisting at arbitrarily large axial distances!
- **Verdict — FALSIFIED:** Naive additive shortest-path hop cost (`Theorem 1.2` applied to single-edge zigzag hops) remains **genuinely falsified** as an isotropic metric matching the emergent IR Dirac cone on a fixed BCC crystal. Restoring common-metric coincidence requires either (a) a coherent/continuum entanglement-transport protocol using wave-like superpositions rather than localized edge-by-edge hops, or (b) a statistically isotropic (amorphous/random or dynamically triangulated) microscopic graph rather than a fixed crystal lattice.
