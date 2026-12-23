# 3. 4D Wald Higher-Curvature Entropy $\implies$ Exact Metric Starobinsky $f(R) = R + \beta R^2$ Gravity & Phase Diagram

## 3.1 Audit-Corrected Derivation: 4D Wald Entropy at Fixed Generalized Volume $W$ (Suite N4)

> **Audit Correction (2026-12-01):** Our initial version applied the spatial Laplacian to $G_{00}^{(1)} = \frac{1}{2} R^{(3)}$ and reported $m_s = 1/\sqrt{\beta} = 2.5$. As caught by the independent audit, in actual 4D metric $f(R) = R + \beta R^2$ gravity ($\beta = 2\alpha/\eta$, signature $-+++$), the linearized field equation is
> $$G_{\mu\nu}^{(1)} + 2\beta(\eta_{\mu\nu}\Box - \partial_\mu\partial_\nu) R^{(4)} = 8\pi G\, T_{\mu\nu}, \qquad (6\beta\Box - 1) R^{(4)} = 8\pi G\, T,$$
> whose static $(00)$ component involves the **4D Ricci scalar** $R^{(4)} = R^{(3)} + 2\nabla^2\Phi$ (NOT $R^{(3)}$ alone!) and whose exact scalaron mass is **$m_s = 1/\sqrt{6\beta}$** (`1.02062` at $\beta = 0.16$, not `2.5`!). In particular, a pure static lapse perturbation ($\Phi \neq 0, R^{(3)} = 0$) has $G_{00}^{(1)} = 0$ yet $\nabla^2 R^{(4)} = 2\nabla^4\Phi \neq 0$. Below we replace the flawed 3D ansatz with the **exact 4D Wald entropy at fixed generalized volume $W$** (Bueno–Cano–Minardi–Svesko 2017, `arXiv:1612.04374`).

### Theorem N4 (Exact 4D Wald Ball Identity $\implies$ Metric Starobinsky $R + \beta R^2$ Gravity)

For $f(R) = R + \beta R^2$ ($\beta = 2\alpha/\eta$, signature $-+++$), the 4D Wald entropy of a small ball boundary $\partial B_\ell$ is
$$S_{\mathrm{Wald}}(\partial B_\ell) = \eta \int_{\partial B_\ell} f'(R^{(4)})\,\mathrm{d}A = \eta \int_{\partial B_\ell} \big(1 + 2\beta R^{(4)}\big)\,\mathrm{d}A.$$
Following Bueno–Min–Speranza–Visser (2017, `arXiv:1612.04374`, Appendix B, Eq. B6), in $d = 4$ spacetime dimensions the **generalized volume** on a flat reference ball is
$$W = \int_{B_\ell} \big(1 + 3\beta R^{(4)}\big)\,\mathrm{d}V.$$
Because the boundary sphere $\partial B_\ell$ has mean curvature $H = \frac{\mathrm{d}A}{\mathrm{d}V} = \frac{2}{\ell}$, holding $W$ fixed subtracts $\frac{2}{\ell}\,\delta W = \frac{2}{\ell}\delta V + \frac{6\beta}{\ell}\int_{B_\ell}\delta R^{(4)}\,\mathrm{d}V$, which supplies the **exact** factor $\frac{6\beta}{\ell} = 2\beta\cdot\frac{3}{\ell}$ required by Green's second identity ($\Delta w_B = -3/\ell$) on $B_\ell$ with $w_B(r) = \frac{\ell^2 - r^2}{2\ell}$:
$$\left.\delta S_{\mathrm{Wald}}\right|_W = \eta\,\delta A\big|_V + 2\beta\eta\left(\int_{\partial B_\ell} \delta R^{(4)}\,\mathrm{d}A - \frac{3}{\ell}\int_{B_\ell} \delta R^{(4)}\,\mathrm{d}V\right) = \eta \int_{B_\ell} w_B \Big(-\delta G_{00}^{(1)} + 2\beta\,\nabla^2 \delta R^{(4)}\Big)\,\mathrm{d}V.$$
Equilibrium $\delta S_{\mathrm{gen}}|_W = \delta\langle K_B\rangle + \delta S_{\mathrm{Wald}}|_W = 0$ for all small balls and timelike frames therefore yields the **exact static $(00)$ component of linearized 4D metric Starobinsky $R + \beta R^2$ gravity**:
$$G_{00}^{(1)} - 2\beta\,\nabla^2 R^{(4)} = 8\pi G\, T_{00}, \qquad \text{covariant trace: } (6\beta\Box - 1) R^{(4)} = 8\pi G\, T, \qquad m_s = \frac{1}{\sqrt{6\beta}}.$$

### Suite N4 Numerical Verification ($\beta = 0.16$, exact $m_s = 1/\sqrt{6\beta} = 1.0206207$)

From [`data/verification_results_beyond_einstein.json`](data/verification_results_beyond_einstein.json):
- **General curved spatial + lapse perturbation** ($\delta R^{(3)} \neq 0$, $\Phi \neq 0$): Green identity error **`2.27e-13`**, Einstein-only residual **`127.73`** (fails!), exact 4D Starobinsky residual **`8.53e-14`**.
- **Auditor's pure static lapse perturbation** ($\delta R^{(3)} = 0 \implies G_{00}^{(1)} = 0$, $\eta\,\delta A|_V = 0$, $\Phi(r) \neq 0 \implies R^{(4)} = 2\nabla^2\Phi \neq 0$): Einstein-only residual **`127.03`** (fails!), exact 4D Starobinsky residual **`7.11e-14`**.
- *Honest scope note:* Suite N4 verifies the exact 4D Wald–Green equilibrium equivalence to metric $R + \beta R^2$; deriving $\beta > 0$ dynamically from microscopic conditional mutual information in a lattice or QFT model remains an open step.

---

## 3.2 Unified Four-Axis Phase Diagram of Quantum Relational Gravity (Suite N5)

Dropping QRT's equilibrium assumptions does not destroy gravity — it reveals a **4-dimensional phase space of quantum relational gravitational theories** parameterized by $(\tau_{\mathrm{rel}}, \, \Delta_{\mathrm{irrev}}, \, \epsilon^2 F_Q^{\mathrm{II}}, \, \alpha/\eta)$:

> **Audit Note (2026-12-01):** Below we also update the phase-diagram summary to remove the retracted "dark curvature" claim (N2) and to state accurately that N3 establishes the finite-trace cutoff entropy Hessian $F_{\mathrm{lift}}(X)$ (with gravitational canonical-energy interpretation still open) and N5 collects four separate benchmark regimes rather than one unified microscopic model with jointly varied controls.

```
                         4D Wald Higher-Curvature (beta = 2 alpha/eta > 0)
                         --> 4th-order metric R + beta R^2 Starobinsky eq.,
                             scalaron mass m_s = 1/sqrt(6 beta)
                                          ^
                                          |
  Resource Irreversibility                |          Onsager Relaxation (tau_rel > 0)
  (Loewner-incomparable h_1, h_2)         |          --> Viscous/retarded response,
  --> Non-Riemannian Finsler     [ EINSTEIN-HILBERT ]    hysteresis (open bath),
      cone & bimetric lengths  <---   (0, 0, 0, 0)  ---> UV spike softening
                                          |
                                          v
                         Finite Perturbations (eps^2 F_lift > 0)
                         --> Exact sharp-cutoff entropy Hessian
                             F_lift(X) = sum |X_jl|^2 / max(p_j, p_l)
                             (finite-trace Type I model; grav. obs. open)
```

**Key Takeaway:**
- **Einstein–Hilbert gravity** corresponds to the reversible, Markovian, first-order, instantaneous-equilibrium corner $(0, 0, 0, 0)$.
- Relaxing each equilibrium assumption identifies a concrete, testable mathematical generalization (open-bath relaxational hysteresis, Finsler norms for Loewner-incomparable spectra, sharp-cutoff entropy Hessian $F_{\mathrm{lift}}$, and 4D Wald $R + \beta R^2$ gravity with $W = \int_B(1+3\beta R^{(4)})\,\mathrm{d}V$), while deriving all four mechanisms inside a single microscopic quantum theory remains an open frontier.
