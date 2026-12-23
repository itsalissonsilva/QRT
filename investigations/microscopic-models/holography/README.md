# Top-Down 3+1D Comparison for Quantum Relational Theory: Holographic $\mathrm{AdS}_4 / \mathrm{CFT}_3$ (ABJM Theory)

This folder examines a UV-complete, unitary microscopic quantum theory as a top-down benchmark for **Quantum Relational Theory (QRT)** in an emergent $3+1$-dimensional bulk spacetime: **holographic $\mathrm{AdS}_4 / \mathrm{CFT}_3$** — concretely, the $2+1$-dimensional $\mathcal{N}=6$ ABJM Chern–Simons–matter theory $U(N)_k \times U(N)_{-k}$ in the Type IIA regime ($N = 10^{15}, k = 10^4, \lambda = 10^{11} \gg 1, N/k^5 = 10^{-5} \ll 1$). As detailed in [`05_honest_verification_and_open_sub_ads_frontier.md`](05_honest_verification_and_open_sub_ads_frontier.md), boundary-anchored hyperbolic geometry, fixed-volume Regge convergence, and leading large-$N$ dictionary identities are verified, while sub-AdS interior diamond modular localization, an admissible bulk conversion protocol, and $\mathbb{CP}^3$ KK decoupling remain open.

Rather than modifying any prior workspace folders, this investigation stands alongside [`investigations/microscopic-models/postulates/`](../postulates/README.md) and audits both where all four pillars are **rigorously realized** and where the **sub-AdS bulk-locality frontier** remains active research.

---

## Why Other 3+1D UV Candidates Fail vs. Why $\mathrm{AdS}_4/\mathrm{CFT}_3$ Succeeds

| 3+1D Microscopic Candidate | Pillar I: Genuine Spectral Metric | Pillar II: 3+1D Relativistic Modular Localization | Pillar III: Fixed-Volume Weighted Curvature | Pillar IV: Type $\mathrm{II}_1$ Area Equilibrium + $\eta = 1/(4\hbar G)$ | Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **3+1D Lattice QFT (fixed lattice)** | Only in IR (cubic anisotropy breaks CAT(0) at UV) | Yes (IR continuum limit) | **No** (rigid flat background) | **No** (UV-divergent area law, no backreaction) | Fails III & IV |
| **3+1D Spin Foams / LQG / CDT** | Simplicial quantum tetrahedra | **Open** (no proved continuum $\mathcal{P}_+^\uparrow(3,1)$ / BW) | Yes (Regge limit) | Edge-mode area center, no proved continuum equilibrium | Fails II |
| **Sakharov Induced Gravity** | Effective only | Yes (free/CFT matter) | Effective only | **Not UV-complete** ($R^2 / C^2$ Ostrogradsky ghosts) | Fails UV-completeness |
| **Holographic $\mathrm{AdS}_4/\mathrm{CFT}_3$ (ABJM)** | **Boundary-anchored:** globally CAT(0) $\mathbb{H}^3$ + exact $\mathrm{CFT}_3$ Crofton $V_1$ (*admissible bulk conversion protocol still open*) | **Boundary-anchored:** $\mathfrak{so}(3,2) \to \mathfrak{iso}(3,1)$ algebra + BW (*interior sub-AdS diamond modular operator still open*) | **Yes:** exact $\mathbb{H}^3$ lapse $w_B^{\mathbb{H}^3}$ + fixed-volume Regge convergence (`0.901 -> 0.992`) | **Dictionary-level:** large-$N$ ABJM dictionary aligns $G$ via $F_{S^3}$; Type $\mathrm{II}_1$ crossed product (*interior diamond & $\mathbb{CP}^3$ KK decoupling open*) | **Strongest top-down comparison** (see [`05_honest_verification_and_open_sub_ads_frontier.md`](05_honest_verification_and_open_sub_ads_frontier.md)) |

---

## Five Key Mathematical Results Established & Verified

1. **Global CAT(0) Genuine Spectrality & Physical 3D Mechanism for Kubota's Formula (Suite H1):**
   - Because constant-time slices of $\mathrm{AdS}_4$ are hyperbolic 3-space $\mathbb{H}^3$ ($K = -1/L_{\mathrm{AdS}}^2 < 0$), Theorem 1.3's CAT(0) obstruction is **strictly negative everywhere** (`max_violation = -0.0676` across 1,000 random quadruples up to $r = 3 L_{\mathrm{AdS}}$): $\mathbb{H}^3$ is globally CAT(0).
   - The unique $SO_0(3,1)$-invariant **$\mathrm{CFT}_3$ Kinematic-Space Crofton Measure** $d\mu_{\mathrm{kin}} = \frac{1}{2\pi}\cosh^2\rho\,d\rho\,d\Omega_2$ over boundary-disk RT minimal surfaces $H(N) \subset \mathbb{H}^3$ provides the **compulsory 3D isotropic projection mechanism** sought in QRT Section 5.3 (eq. 24), reproducing exact geodesic lengths $d_{\mathbb{H}^3}(X_0, X_1)$ (`err = 8.88e-16`), geodesic balls (`err = 0.0`), and bulk tetrahedra $\Phi_{\mathrm{kin}}(T) = V_1^{\mathrm{ext}}(T) - \mathrm{Vol}_{\mathbb{H}^3}(T)/(\pi L^2)$ (`err = 1.80e-5`), reducing identically to Euclidean $V_1(\mathrm{conv}\,S)$ as $\ell/L_{\mathrm{AdS}} \to 0$.
2. **Exact Finite-Curvature Hyperbolic Lapse Theorem & Smooth $\mathrm{AdS}_4$ Matter-Ball Equilibrium (Suite H2):**
   - On a geodesic ball $B_\ell \subset \mathbb{H}^3$ of *arbitrary* finite radius $\ell/L$, the unique solution of QRT's adjoint problem $DR_h^* w = \chi h$, $w|_{\partial B_\ell}=0$, $\partial_\nu w|_{\partial B_\ell} = -1$ is
     $$w_B^{\mathbb{H}^3}(r) = L \, \frac{\cosh(\ell/L) - \cosh(r/L)}{\sinh(\ell/L)}, \qquad \chi = \frac{2}{L}\coth\!\left(\frac{\ell}{L}\right) = H(\partial B_\ell),$$
     matching the exact $\mathrm{AdS}_4$ conformal diamond modular lapse of Jacobson–Visser (2019).
   - Combined with the exact Gauss–Codazzi identity $\delta R^{(3)} = 2(\delta G_{uu} + \Lambda\,\delta g_{uu})$, an explicit non-uniform $\mathrm{AdS}_4$ bulk matter-ball perturbation at finite $\ell/L = 1.2$ satisfies $\delta A|_V = -2\pi\delta\mathcal{C}_{\mathrm{spec}}^{\mathbb{H}^3}[w_B^{\mathbb{H}^3}]$ (`err = 1.33e-15`) and $\delta S_{\mathrm{gen}}|_V = \delta\langle K_B\rangle - 2\pi\eta\,\delta\mathcal{C}_{\mathrm{spec}}^{\mathbb{H}^3}[w_B^{\mathbb{H}^3}] = 0$ (`err = 7.11e-15`).
3. **Exact $\mathfrak{so}(3,2)$ Modular Closure & Sub-AdS $\mathfrak{iso}(3,1)$ Contraction (Suite H3):**
   - Boundary $\mathrm{CFT}_3$ disk modular generators close exactly onto the 10-dimensional $\mathrm{AdS}_4$ isometry algebra $\mathfrak{so}(3,2)$ (`err = 0.0`), and under the Inönü–Wigner sub-AdS contraction ($L_{\mathrm{AdS}} \to \infty$) contract smoothly to the 10-dimensional $3+1$D Poincaré algebra $\mathfrak{iso}(3,1)$ with exact Bisognano–Wichmann boost dilations (`err = 0.0`).
4. **Microscopic Identification of All Four Definitions of $G_N$ in ABJM (Suite H4):**
   - Using exact supersymmetric localization of ABJM ($U(N)_k \times U(N)_{-k}$), $F_{S^3} = \frac{\pi\sqrt{2}}{3} k^{1/2} N^{3/2}$, all four definitions of $G_N$ (entropy density $\eta$, equilibrium balance, bulk Einstein–Hilbert action, and dynamical graviton exchange via $c_T$) agree identically (`max_rel_diff = 1.13e-16`), answering QRT Section 7.3's coupling-identification problem, with a clean parametric sub-AdS hierarchy $L_{\mathrm{Pl}} \ll \ell_{\mathrm{gap}} \ll \ell \ll L_{\mathrm{AdS}}$.
5. **Integrated 3D $\mathbb{H}^3$ Simplicial Regge Ball (Finite $\ell/L = 0.8$) + Type $\mathrm{II}_1$ Crossed Product (Suite H5):**
   - A triangulated hyperbolic 3-ball at finite curvature $\ell/L = 0.8$ (20, 80, 320 hyperbolic tetrahedra) exhibits exact zero reference deficit (`err < 4.9e-15`), quadratic fixed-volume convergence $-\delta A|_V/(2\pi\delta\mathcal{C}_{\mathrm{spec}}^{\mathbb{H}^3}[w_B^{\mathbb{H}^3}]) = 0.9013 \to 0.9711 \to 0.9925$, exact Type $\mathrm{II}_1$ crossed-product first-order equilibrium (`residual = 0.0`), and strict second-order stability ($\Delta S_{\mathrm{II}} = -6.55 \times 10^{-4} < 0$).

---

## Navigation Index

- [`01_uv_complete_microscopic_architecture.md`](01_uv_complete_microscopic_architecture.md) — The ABJM $\mathrm{AdS}_4/\mathrm{CFT}_3$ UV-complete microscopic system, scale hierarchy, and exact unification of all four definitions of $G_N$.
- [`02_pillar1_hyperbolic_crofton_spectral_geometry.md`](02_pillar1_hyperbolic_crofton_spectral_geometry.md) — Pillar I: global CAT(0) spectrality of $\mathbb{H}^3$ and exact $\mathrm{CFT}_3$ Kinematic-Space Crofton derivation of Kubota's $V_1$.
- [`03_pillar2_and_3_ads4_modular_and_curvature.md`](03_pillar2_and_3_ads4_modular_and_curvature.md) — Pillars II & III: $\mathfrak{so}(3,2) \to \mathfrak{iso}(3,1)$ modular localization, exact $\mathbb{H}^3$ adjoint lapse $w_B^{\mathbb{H}^3}$, exact Gauss–Codazzi identity, and smooth $\mathrm{AdS}_4$ matter-ball equilibrium.
- [`04_pillar4_type_II1_crossed_product_equilibrium.md`](04_pillar4_type_II1_crossed_product_equilibrium.md) — Pillar IV: $1/N$ Witten–CPW–JSS Type $\mathrm{II}_1$ relational crossed product, derivation of $\delta G_{\mu\nu} + \Lambda \delta g_{\mu\nu} = 8\pi G_N \delta\langle T_{\mu\nu}\rangle$, and the integrated 3D $\mathbb{H}^3$ Regge-ball model.
- [`05_honest_verification_and_open_sub_ads_frontier.md`](05_honest_verification_and_open_sub_ads_frontier.md) — Strict integrity audit: exact separation between boundary-anchored theorems (non-perturbatively grounded) and sub-AdS interior locality (active bootstrap frontier), plus remaining open problems.
- [`code/verify_3plus1D_uv_realization.py`](code/verify_3plus1D_uv_realization.py) — Reproducible verification suite (**5/5 suites passing**).
- [`data/verification_results_3plus1D.json`](data/verification_results_3plus1D.json) — Machine-readable verification outputs.

## Reproducibility

```bash
python investigations/microscopic-models/holography/code/verify_3plus1D_uv_realization.py
```
