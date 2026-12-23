# 1. Dropping Equilibrium ($\delta S_{\mathrm{II}}|_V \neq 0$): Relaxational Gravity, Gravitational Hysteresis, and Arrow of Time

## 1.1 Exact Non-Equilibrium Field Equation in QRT

Recall QRT's central relational response identity (Theorem 7.1, eq. 48) and our exact Type $\mathrm{II}_1$ crossed-product identity (Theorem 3.1):
$$\left.\delta S_{\mathrm{II}}\right|_V \;=\; -\delta S_{\mathrm{rel}}^{\mathrm{II}}(\hat{\rho}\,\|\,\hat{\rho}_{\max}) \;=\; \delta\langle K_B\rangle \;-\; 2\pi\eta\,\delta\mathcal{C}_{\mathrm{spec}}[w_B].$$
When the system sits in the maximum-entropy tracial state $\hat{\rho}_{\max}$, the left-hand side vanishes ($\delta S_{\mathrm{II}}|_V = 0$), forcing the linearized Einstein equation $\delta G_{\mu\nu} = 8\pi G\,\delta\langle T_{\mu\nu}\rangle$.

**Now drop equilibrium:** let $\hat{\rho} \neq \hat{\rho}_{\max}$ be a time-evolving, non-stationary state of the quantum relational system (for instance, our DR-QCA responding at finite speed to a rapidly varying matter distribution!). Parameterizing the local non-equilibrium entropy production per unit ball volume by the **relational entropy-production tensor** $\Sigma_{\mu\nu}$ via $\delta S_{\mathrm{II}}|_V = \int_{B_\ell} w_B(r)\,\Sigma_{uu}\,\mathrm{d}V + o(\ell^4)$, QRT's exact ball identity immediately yields the **non-equilibrium gravitational field equation**:
$$\delta G_{\mu\nu} \;+\; \frac{1}{\eta}\,\Sigma_{\mu\nu} \;=\; 8\pi G\,\delta\langle T_{\mu\nu}\rangle,$$
where $\Sigma_{\mu\nu} \neq 0$ measures the exact departure from tracial equilibrium.

---

## 1.2 Onsager Gradient-Flow Dynamics of Microscopic DR-QCA Link Couplings $J_e(t)$

Instead of jumping instantaneously to equilibrium when matter energy $m(t) := \delta\langle K_B(t)\rangle$ changes, the microscopic hopping couplings $\{J_e(t)\}$ of the DR-QCA relax toward maximum relational entropy $S_{\mathrm{II}}|_V$ with a finite microscopic **relational relaxation time** $\tau_{\mathrm{rel}} > 0$.

Define the geometric curvature response $q(t) := 2\pi\eta\,\delta\mathcal{C}_{\mathrm{spec}}[w_B](t) = -\eta\,\delta A(\{J_e(t)\})|_V$. Expanding the Type $\mathrm{II}_1$ entropy around instantaneous equilibrium $q = m$ gives $S_{\mathrm{II}}(q; m) = T_{\max} - \frac{1}{2\chi_S}(q - m)^2$. Imposing the **Onsager maximum-entropy gradient flow** $\dot{q} = \Gamma\,\frac{\partial S_{\mathrm{II}}}{\partial q}$ with $\tau_{\mathrm{rel}} := \chi_S / \Gamma$ gives the **exact relaxational curvature equation**:
$$\tau_{\mathrm{rel}}\,\frac{\mathrm{d}}{\mathrm{d}t}\Big(2\pi\eta\,\delta\mathcal{C}_{\mathrm{spec}}[w_B]\Big) \;+\; 2\pi\eta\,\delta\mathcal{C}_{\mathrm{spec}}[w_B] \;=\; \delta\langle K_B(t)\rangle,$$
whose covariant continuum form is **viscous/relaxational modified gravity** (generalizing Eling–Guedens–Jacobson 2006):
$$\Big(1 + \tau_{\mathrm{rel}}\,u^\alpha\nabla_\alpha\Big)\,\delta G_{\mu\nu} \;=\; 8\pi G\,\delta\langle T_{\mu\nu}\rangle \qquad \left(\Sigma_{\mu\nu} = \eta\,\tau_{\mathrm{rel}}\,u^\alpha\nabla_\alpha \delta G_{\mu\nu}\right).$$

---

## 1.3 Theorem N1: Exact Gravitational Hysteresis–Entropy Production Identity

Along any closed matter-pulse cycle $m(t)$ ($m(-\infty) = m(+\infty) = 0$) driving the non-equilibrium Onsager flow $\tau_{\mathrm{rel}}\dot{q} + q = m(t)$:
1. **(Strict Second Law of Relational Gravity):** The instantaneous relational entropy production rate is strictly nonnegative at every instant:
   $$\dot{S}_{\mathrm{prod}}(t) := \frac{1}{\chi_S\tau_{\mathrm{rel}}}\big(m(t) - q(t)\big)^2 = \frac{\tau_{\mathrm{rel}}}{\chi_S}\dot{q}(t)^2 \;\ge\; 0.$$
2. **(Exact Hysteresis Area = Minus Entropy Produced):** The area enclosed by the curvature-vs.-matter hysteresis loop in the $(m, q)$ plane equals **identically** minus the total irreversible entropy produced (setting $\chi_S = 1$):
   $$\oint q\,\mathrm{d}m \;=\; -\oint m\,\mathrm{d}q \;=\; -\int_{-\infty}^{\infty} (q + \tau_{\mathrm{rel}}\dot{q})\dot{q}\,\mathrm{d}t \;=\; -\tau_{\mathrm{rel}}\int_{-\infty}^{\infty} \dot{q}^2\,\mathrm{d}t \;=\; -\Delta S_{\mathrm{prod}} \;\le\; 0.$$
   In Einstein–Hilbert gravity ($\tau_{\mathrm{rel}} = 0$), the loop collapses to a straight line ($\oint q\,\mathrm{d}m = 0$) and dynamics is strictly time-reversal symmetric. For any $\tau_{\mathrm{rel}} > 0$, spacetime itself exhibits **irreversible hysteresis** and a **gravitational arrow of time**!
3. **(UV Spike Softening):** In Fourier space, $q(\omega) = \frac{1}{1 - i\omega\tau_{\mathrm{rel}}} m(\omega)$: high-frequency matter spikes ($\omega \tau_{\mathrm{rel}} \gg 1$) are low-pass damped by $1/(\omega\tau_{\mathrm{rel}})$, preventing instantaneous collapse of the microscopic DR-QCA link couplings $J_{\mathrm{rad}} \to 0$!

### Suite N1 Numerical Verification (320-Tetrahedron DR-QCA Ball, Gaussian Pulse $A_0 = 1, \sigma_t = 1$)

From [`data/verification_results_beyond_einstein.json`](data/verification_results_beyond_einstein.json):

| Regime ($\tau_{\mathrm{rel}}$) | Total Entropy Produced $\Delta S_{\mathrm{prod}}$ | Hysteresis Loop Area $\oint q\,\mathrm{d}m$ | Peak Time Lag $t_{\mathrm{peak}} - t_0$ | Peak Curvature $q_{\mathrm{peak}}$ | Peak Radial Redshift $\delta J_{\mathrm{rad}}/J_0$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Einstein equilibrium ($\tau_{\mathrm{rel}} = 0$)** | `0.0` | `-6.94e-12` ($\approx 0$) | `0.0` | `1.0000` | `-0.0774` |
| **Weak non-eq ($\tau_{\mathrm{rel}} = 0.05$)** | `+0.0442` | `-0.0442` | `+0.050` | `0.9988` | `-0.0773` |
| **Moderate non-eq ($\tau_{\mathrm{rel}} = 1.0$)** | **`+0.4292`** | **`-0.4292`** | **`+0.695`** | `0.7841` | `-0.0607` |
| **Strong UV damping ($\tau_{\mathrm{rel}} = 5.0$)** | `+0.2512` | `-0.2528` | **`+1.465`** | **`0.3423`** | **`-0.0265`** |

Note the exact verification $\Delta S_{\mathrm{prod}} = -\oint q\,\mathrm{d}m$ (`+0.4292` vs `-0.4292`), strict positivity $\min_t \dot{S}_{\mathrm{prod}} \ge 0$, and $66\%$ UV softening of the curvature spike at $\tau_{\mathrm{rel}} = 5.0$.
