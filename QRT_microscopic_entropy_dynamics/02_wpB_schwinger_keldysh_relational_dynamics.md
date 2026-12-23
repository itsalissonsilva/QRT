# WP-B — First-Principles Schwinger–Keldysh Relational Dynamics of Quantum Links

## 1. Microscopic Model and Schwinger–Keldysh Effective Action

Starting directly from the connected BCC matter–link Hamiltonian without assuming generalized-entropy equilibrium or any prescribed bath damping ($\gamma_L = 0$):
$$H = \sum_e J_e O_e + \sum_e \left[\frac{\Pi_e^2}{2M} + \frac{K}{2}(J_e - 1)^2\right] + \frac{\kappa}{2}\sum_{e\sim e'}(J_e - J_{e'})^2.$$
Because the matter sector $H_{\mathrm{ferm}}(\{J_e\}) = \sum_e J_e O_e$ is quadratic in the four-component Wilson–Dirac fermion operators, integrating out the fermions on the closed-time Schwinger–Keldysh (SK) contour $(J_+, J_-)$ with classical/quantum Keldysh variables $J_c = \frac{1}{2}(J_+ + J_-)$, $J_q = J_+ - J_-$ yields the **exact one-loop SK influence functional**:
$$\Gamma_{\mathrm{SK}}[J_c, J_q] = S_{\mathrm{link}}[J_+] - S_{\mathrm{link}}[J_-] - i\operatorname{Tr}\ln\!\big(i\partial_t - H_{\mathrm{ferm}}[J]\big)_{\mathrm{SK}}.$$
Expanding to quadratic order in $\delta J_e(t) = J_e(t) - \bar{J}$ around the exact homogeneous Dirac-sea equilibrium $\bar{J} = 1 - f_{\mathrm{sea}} / K$ (where $f_{\mathrm{sea}} = -\frac{1}{2}\bar{E}_{\mathrm{sea}} = -1.577023$ per bond gives $\bar{J} = 1.1577023$ at $K = 10$):
$$\Gamma_{\mathrm{SK}}^{(2)}[\delta J_c, \delta J_q] = \int\frac{\mathrm{d}\omega}{2\pi}\sum_{\mathbf{q}} \left[\delta J_q(-\omega,-\mathbf{q})\,\mathcal{D}^R(\omega,\mathbf{q})\,\delta J_c(\omega,\mathbf{q}) + \frac{i}{2}\,\delta J_q(-\omega,-\mathbf{q})\,\Sigma^K(\omega,\mathbf{q})\,\delta J_q(\omega,\mathbf{q})\right].$$

### Exact Dynamical Operator Separating Bare vs. Matter-Induced Pieces
For an axial wave $\delta J_e(t) = \delta J_q(t)\cos(q(x+1))$ (common across all four BCC bond orientations):
$$\boxed{\mathcal{D}^R(\omega, q) = \underbrace{-M\omega^2 + K + 4\kappa\hat{q}^2}_{\text{bare classical link dynamics}} + \underbrace{\Pi^R_{\mathrm{ferm}}(\omega, q)}_{\text{quantum matter induced}}, \qquad \hat{q} = 2\sin(q/2).}$$
Here $\Pi^R_{\mathrm{ferm}}(\omega, q)$ is the exact retarded bond–bond correlation function of the occupied half-filled Dirac sea:
$$\Pi^R_{\mathrm{ferm}}(\omega, q) = -\frac{i}{\hbar}\int_0^\infty \mathrm{d}t\,e^{i(\omega + i0^+)t}\langle [O_q(t), O_{-q}(0)]\rangle_{\mathrm{sea}} = \frac{2}{N_{\mathrm{bonds}}}\sum_{\mathbf{k}} \left|\langle u_+(\mathbf{k}+\mathbf{q}) | V_q(\mathbf{k}) | u_-(\mathbf{k})\rangle\right|^2 \left(\frac{1}{\omega + i0^+ - \Delta E_{\mathbf{k}, q}} - \frac{1}{\omega + i0^+ + \Delta E_{\mathbf{k}, q}}\right),$$
with interband transition energy $\Delta E_{\mathbf{k}, q} = \bar{J}\big(E(\mathbf{k}+\mathbf{q}) + E(\mathbf{k})\big)$ and Keldysh noise kernel fixed at $T = 0$ by the exact zero-temperature fluctuation–dissipation theorem:
$$\Sigma^K(\omega, q) = 2\,\operatorname{sgn}(\omega)\,\operatorname{Im}\Pi^R_{\mathrm{ferm}}(\omega, q).$$

---

## 2. Exact Structural Properties & Emergent Unitary Dissipation ($\gamma_L = 0$)

### Theorem B1 (Exact Uniform Decoupling, Static Energy Hessian, and Causal Pair-Creation Damping)
For the connected BCC Wilson–Dirac sea coupled to dynamical links with **zero external bath ($\gamma_L = 0$)**:
1. **Exact $q = 0$ Scale Decoupling:** At $q = 0$, $V_{q=0}(\mathbf{k}) = h_0(\mathbf{k})$ commutes with the occupied projector $P_-(\mathbf{k})$, so $\langle u_+(\mathbf{k}) | V_0(\mathbf{k}) | u_-(\mathbf{k})\rangle \equiv 0$ identically. Hence
   $$\Pi^R_{\mathrm{ferm}}(\omega, q = 0) \equiv 0 \qquad \forall \omega \in \mathbb{C}.$$
   *Physical consequence:* The quantum fermion sea generates **zero mass** and **zero damping** for a uniform clock/link rescaling $\delta J(t)$; the uniform mode gap $\omega_0 = \sqrt{K/M}$ is 100% set by the bare link Hamiltonian and remains strictly undamped!
2. **Exact Static Susceptibility = Sea-Energy Hessian:** At $\omega = 0$,
   $$\Pi^R_{\mathrm{ferm}}(0, q) = -\frac{4}{N_{\mathrm{bonds}}}\sum_{\mathbf{k}}\frac{|\langle u_+(\mathbf{k}+\mathbf{q})|V_q(\mathbf{k})|u_-(\mathbf{k})\rangle|^2}{\Delta E_{\mathbf{k}, q}} = \frac{2}{\bar{J}^2}\frac{\partial^2 (E_{\mathrm{sea}}/N_{\mathrm{bonds}})}{\partial\epsilon^2} < 0.$$
   Matter exerts a strictly *softening* (negative) static stiffness at every $q \neq 0$.
3. **Emergent Unitary Dissipation (Zero Prescribed Bath!) Inside the Light Cone:**
   By the exact Fermi Golden Rule spectral density
   $$\operatorname{Im}\Pi^R_{\mathrm{ferm}}(\omega, q) = -\frac{2\pi}{N_{\mathrm{bonds}}}\sum_{\mathbf{k}} \left|\langle u_+(\mathbf{k}+\mathbf{q})|V_q(\mathbf{k})|u_-(\mathbf{k})\rangle\right|^2 \delta\big(\omega - \Delta E_{\mathbf{k}, q}\big) \qquad (\omega > 0),$$
   in the thermodynamic limit ($L \to \infty$):
   - For **spacelike** frequencies $0 < \omega < c|q|$ (below the massless Dirac pair-creation threshold $\min_{\mathbf{k}}\Delta E_{\mathbf{k}, q} = c|q|$): **$\operatorname{Im}\Pi^R_{\mathrm{ferm}}(\omega, q) = 0$ identically** (zero dissipation, purely dispersive!).
   - For **timelike** frequencies $\omega > c|q|$ (including every finite-$q$ excitation of a massive link pole $\omega_{\mathrm{pole}}(q) = \sqrt{(K + 4\kappa\hat{q}^2)/M} > c|q|$): **$\operatorname{Im}\Pi^R_{\mathrm{ferm}}(\omega, q) < 0$ strictly**, giving an **emergent microscopic decay rate** by radiating Dirac fermion–antifermion pairs even at $\gamma_L = 0$:
     $$\Gamma_{\mathrm{SK}}(q) = -\frac{\operatorname{Im}\Pi^R_{\mathrm{ferm}}(\omega_{\mathrm{pole}}, q)}{2 M \omega_{\mathrm{pole}}(q)} > 0.$$

---

## 3. Numerical Verification (Suite S2)

From [`data/verification_results_microscopic_entropy_dynamics.json`](data/verification_results_microscopic_entropy_dynamics.json) (`suite_s2_wpB_schwinger_keldysh_dynamics`, $K=10, M=0.2, \kappa = 1.07222, \gamma_L = 0$):

| Observable / Test | Measured Value | Independent Control / Expected | Verdict |
| :--- | :---: | :---: | :--- |
| **Uniform scale decoupling** $\max_\omega|\Pi^R(\omega, q=0)|$ | **`1.85e-16`** | `0.0` exact | Exact |
| **Static SK vs. direct sea-energy Hessian** ($L=16$, mode 2) | $\Pi^R(0,q) = \mathbf{-0.01004164}$ | $\frac{2}{\bar{J}^2}\partial_\epsilon^2(E_{\mathrm{sea}}/N_b) = \mathbf{-0.01004166}$ | **`rel_err = 2.22e-6`** |
| **Spacelike spectral density** ($L=32$, mode 2, $\omega = 0.909 < c q = 1.819$) | $\operatorname{Im}\Pi^R_{\mathrm{FGR}} = \mathbf{-3.18\times 10^{-12}}$ | `0` (below light cone) | Ratio `1.90e-9` |
| **Timelike pole spectral density** ($\omega_{\mathrm{bare}} = 7.298 > c q = 1.819$) | $\operatorname{Im}\Pi^R_{\mathrm{FGR}} = \mathbf{-1.67\times 10^{-3}}$ | $< 0$ (pair-creation open!) | **Unitary damping!** |
| **Emergent unitary decay rate ($\gamma_L = 0$)** | $\Gamma_{\mathrm{SK}}(q) = \mathbf{5.72\times 10^{-4}}$ | Lifetime $\tau = \mathbf{1749}$ lattice time units | Derived from unitary sea! |
| **Matter-induced pole frequency shift** | $\omega_{\mathrm{bare}} = 7.29827 \to \omega_{\mathrm{dressed}} = 7.29843$ | Fractional shift `+2.2e-5` | Weakly dressed bare oscillator |

### Key Physical Lessons for WP-B
1. **No prescribed bath is needed to get finite-$q$ damping in the thermodynamic limit:** Integrating out the gapless Dirac sea produces a genuine causal memory kernel whose imaginary part vanishes below the light cone ($\omega < c|q|$) and opens a finite pair-creation decay width $\Gamma_{\mathrm{SK}}(q) > 0$ above it.
2. **At $K=10, M=0.2$, the link mode is overwhelmingly bare, not matter-induced:** The fermion polarization shifts the pole frequency by only `0.002%` (`+2.2e-5`), confirming quantitatively that the dynamical mode is a weakly dressed bare lattice oscillator rather than a collective matter-generated gravitational mode.
