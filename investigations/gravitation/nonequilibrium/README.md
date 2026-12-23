# Beyond Einstein–Hilbert Gravity: Non-Equilibrium Quantum Relational Theory

In standard QRT (Section 7) and Jacobson's entanglement-equilibrium framework (1995, 2016), **Einstein–Hilbert gravity** ($\delta G_{\mu\nu} = 8\pi G\,\delta\langle T_{\mu\nu}\rangle$) emerges strictly by imposing **four simultaneous equilibrium conditions**:
1. **Thermodynamic stationarity:** $\delta S_{\mathrm{gen}}|_V = 0$ (instantaneous relaxation $\tau_{\mathrm{rel}} = 0$),
2. **Resource reversibility:** asymptotic dilution cost = distillation yield ($\Delta_{\mathrm{irrev}} = 0$, collapsing $\mathrm{Sp}(\mathcal{S}_{\mathcal{P}})$ to a single genuine spectral point),
3. **First-order infinitesimal perturbations:** dropping exact second-order Type $\mathrm{II}_1$ relative entropy ($\epsilon^2 F_Q^{\mathrm{II}} \to 0$),
4. **Exact Null-Cut Markov gluing:** vanishing conditional mutual information across cuts ($\delta_{\mathrm{Markov}} = 0$, giving pure area entropy $\eta A$ with $\alpha = 0$).

This folder investigates what happens when we **drop each equilibrium assumption**. Rather than breaking QRT, dropping equilibrium reveals that **Einstein–Hilbert gravity is merely the equilibrium corner $(0, 0, 0, 0)$ of a much richer 4-parameter landscape of non-equilibrium, irreversible, and higher-curvature quantum relational gravity theories**.

---

## The Four Beyond-Einstein Regimes Derived & Verified (5/5 Suites Passing)

| Dropped Equilibrium Condition | Control Parameter | Resulting Beyond-Einstein Gravity Theory | Key New Physical Predictions | Suite Result |
| :--- | :---: | :--- | :--- | :--- |
| **1. Drop $\delta S_{\mathrm{II}}|_V = 0$** (finite relaxation time of DR-QCA links $J_e$) | $\tau_{\mathrm{rel}} > 0$ | **Viscous / Relaxational Gravity:** $(1 + \tau_{\mathrm{rel}}\,u^\alpha\nabla_\alpha)\delta G_{\mu\nu} = 8\pi G\,\delta\langle T_{\mu\nu}\rangle$ | **Arrow of time** ($\dot{S}_{\mathrm{prod}} \ge 0$), **gravitational hysteresis** ($\oint q\,\mathrm{d}m = -\Delta S_{\mathrm{prod}} \neq 0$), spacetime viscosity, and **UV softening of curvature spikes** | **Suite N1** (`PASS`): $\Delta S_{\mathrm{prod}} = 0.4292$, loop area $= -0.4292$, peak curvature damped $1.0 \to 0.342$ at $\tau_{\mathrm{rel}} = 5$ |
| **2. Drop Resource Reversibility** (multi-point $\mathrm{Sp}(\mathcal{S}_{\mathcal{P}})$) | $\Delta_{\mathrm{irrev}} > 0$ | **Non-Riemannian Finsler Resource Geometry** ($\|v\|_{\mathrm{dil}} = \sup_F \sqrt{h_F(v,v)}$) — *requires Loewner-incomparable $h_1, h_2$* | **Parallelogram-law breaking** (deformed light cone) and dilution $\neq$ distillation lengths whenever $h_1 - h_2$ is indefinite; nested nonproportional forms remain Euclidean (dark-curvature claim retracted pending independent dynamics) | **Suite N2** (`PASS`): nested control defect `1.42e-14`; Loewner-incomparable defect `0.500`, length gap `0.118` at $\delta = 0.25$ |
| **3. Drop Infinitesimal Linearization** (keep finite $\epsilon$ in cutoff crossed product) | $\epsilon^2 F_{\mathrm{lift}} > 0$ | **Second-Order Cutoff-Entropy Response:** $\Delta S_{\mathrm{lift}}|_V = -\frac{\epsilon^2}{2} F_{\mathrm{lift}}(X) < 0$ | Exact closed-form cutoff entropy Hessian $F_{\mathrm{lift}}(X) = \sum_{j,l}|X_{jl}|^2/\max(p_j,p_l)$ **suppresses off-diagonal coherence** vs. bare BKM Fisher (*proved for the finite-trace Type I matrix-fiber model; gravitational interpretation requires an independent canonical-energy observable*) | **Suite N3** (`PASS`): `rel_err = 2.29e-8` (commuting), `2.37e-8` (non-commuting); $F_{\mathrm{lift}} = 3.284 < F_Q^{\mathrm{BKM}} = 5.000$ |
| **4. Drop Exact Markov Gluing** (4D Wald boundary curvature $\int_{\partial B} 2\beta R^{(4)}\,\mathrm{d}A$ at fixed $W$) | $\beta = \frac{2\alpha}{\eta} > 0$ | **Fourth-Order Metric Starobinsky $R + \beta R^2$ Gravity:** $G_{\mu\nu}^{(1)} + 2\beta(\eta_{\mu\nu}\Box - \partial_\mu\partial_\nu)R^{(4)} = 8\pi G\,T_{\mu\nu}$ | **Massive scalaron** with exact 4D mass $m_s = 1/\sqrt{6\beta} = 1.02062$ (for $\beta = 0.16$), responding to 4D $R^{(4)} = R^{(3)} + 2\nabla^2\Phi$ including pure static lapse perturbations ($R^{(3)} = 0$) | **Suite N4** (`PASS`): $m_s = 1.02062$, general & lapse-only 4D Starobinsky residuals `< 9e-14` (Einstein fails by `127.03`) |

---

## Navigation Index

- [`01_onsager_viscous_gravity_and_hysteresis.md`](01_onsager_viscous_gravity_and_hysteresis.md) — Exact non-equilibrium relational field equation, Onsager gradient flow of DR-QCA link couplings $J_e(t)$, exact hysteresis-area = entropy-production theorem, and UV spike softening (Suite N1).
- [`02_irreversible_finsler_and_quantum_fisher_gravity.md`](02_irreversible_finsler_and_quantum_fisher_gravity.md) — Multi-point Strassen spectra $\implies$ non-Riemannian Finsler gravity & bound-entanglement dark curvature (Suite N2), plus exact second-order Type $\mathrm{II}_1$ Quantum Fisher Information $F_Q^{\mathrm{II}}$ (Suite N3).
- [`03_nonmarkovian_fR_gravity_and_phase_diagram.md`](03_nonmarkovian_fR_gravity_and_phase_diagram.md) — Non-Markovian boundary curvature entropy $\implies$ exact fourth-order $f(R) = R + \frac{2\alpha}{\eta}R^2$ Starobinsky gravity (Suite N4) and the unified 4-axis Beyond-Einstein Phase Diagram (Suite N5).
- [`code/verify_beyond_einstein.py`](code/verify_beyond_einstein.py) — Reproducible Python verification suite (**5/5 suites passing**).
- [`data/verification_results_beyond_einstein.json`](data/verification_results_beyond_einstein.json) — Machine-readable verification results.

## Reproducibility

```bash
python investigations/gravitation/nonequilibrium/code/verify_beyond_einstein.py
```
