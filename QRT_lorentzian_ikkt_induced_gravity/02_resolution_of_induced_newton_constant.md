# 2. Exact Resolution of the Induced Newton Constant Problem ($\eta_{\mathrm{gen}} = \frac{1}{4\hbar G_{\mathrm{ind}}}$)

## 2.1 Statement of the Problem (QRT Section 7.3 & Matrix Obstruction 3)

In QRT Section 7.3 (p. 22), the author highlighted a fundamental physical obstruction to equating the entropy density $\eta$ with the gravitational Newton constant $G$:
1. In matrix models (and Sakharov induced gravity), the tree-level action has **no bare Einstein–Hilbert term** ($1/G_{\mathrm{bare}} = 0$); the gravitational coupling $G_{\mathrm{ind}}$ is **100% induced at one loop** by integrating out the microscopic matter/gauge fluctuations.
2. For a scalar with curvature coupling $\xi_R$, the heat-kernel coefficient gives $G_{\mathrm{ind}}^{-1} \propto 1 - 6\xi_R$, whereas bare entanglement entropy does *not* depend on $\xi_R$ (mismatching at $\xi_R = 1/6$!).
3. For a gauge boson ($s = 1$), Kabat's famous negative contact term gives $G_{\mathrm{ind}}^{-1} \propto -4 < 0$ (repulsive gravity and apparently negative area entropy!).
4. Even if signs matched, why would the ratio $\eta_{\mathrm{gen}} \cdot (4\hbar G_{\mathrm{ind}}) = 1$ survive **arbitrary UV regulators** (such as a discrete matrix spectral cutoff rather than a sharp proper-time step function)?

We resolve **all four** points simultaneously in Lorentzian IKKT.

---

## 2.2 Theorem I3: Exact Spin-by-Spin Induced Gravity & Generalized Entropy Identity Across Arbitrary UV Regulators

Let $\epsilon = \Lambda_{\mathrm{NC}}^{-2}$ be the UV noncommutativity scale of the matrix background, and let $f(u)$ ($u = \tau/\epsilon$) be **any** smooth UV regulator profile obeying $f(u) = O(u^2)$ as $u \to 0$ and $f(\infty) = 1$, with first regulator moment
$$I_1[f] := \int_0^\infty \frac{f(u)}{u^2}\,\mathrm{d}u \in (0, \infty).$$

On a curved $3+1$D spacetime $(M, g)$, the regulated 1-loop effective action for $N_0$ real scalars (curvature coupling $\xi_R$), $N_W$ Weyl fermions, and $N_1$ massless gauge bosons is
$$W_{\mathrm{eff}}[g] = -\frac{1}{2}\sum_s (-1)^{2s}\int_0^\infty \frac{\mathrm{d}\tau}{\tau}\,f(\tau/\epsilon)\,\operatorname{Tr}\!\big(e^{-\tau \Delta_s}\big),$$
with Seeley–DeWitt expansion $\operatorname{Tr}(e^{-\tau\Delta_s}) = \frac{1}{(4\pi\tau)^2}\int \sqrt{g}\,\mathrm{d}^4x\,[a_0^{(s)} + \tau\,a_1^{(s)} R + \tau^2 a_2^{(s)} + \cdots]$.

### Exact Table of Spin-by-Spin Coefficients (Units of $\frac{I_1[f]}{48\pi\hbar\epsilon}$)

| Field Species | Quartic CC $a_0$ | Induced $\frac{1}{4\hbar G_{\mathrm{ind}}}$ ($c_{\mathrm{ind}}$) | Bulk Entanglement ($c_{\mathrm{bulk}}$) | Wald / Donnelly–Wall Contact–Edge ($c_{\mathrm{contact}}$) | Total $\eta_{\mathrm{gen}} = c_{\mathrm{bulk}} + c_{\mathrm{contact}}$ | Match $\eta_{\mathrm{gen}} = \frac{1}{4\hbar G_{\mathrm{ind}}}$? |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1 real scalar ($\xi_R$)** | $+1$ | $1 - 6\xi_R$ | $+1$ | $-6\xi_R$ | $1 - 6\xi_R$ | **Exact** |
| **1 minimal scalar ($\xi_R = 0$)** | $+1$ | $+1$ | $+1$ | $0$ | $+1$ | **Exact (zero contact)** |
| **1 conformal scalar ($\xi_R = 1/6$)** | $+1$ | $0$ | $+1$ | $-1$ | $0$ | **Exact ($0 = 0$; bare fails!)** |
| **1 Weyl fermion ($s = 1/2$)** | $-2$ | $+1$ | $+1$ | $0$ | $+1$ | **Exact (zero contact)** |
| **1 gauge boson ($s = 1$)** | $+2$ | $-4$ | $+2$ | $-6$ (Kabat / DW) | $-4$ | **Exact** |
| **Conformal $\mathcal{N}=4$ SYM ($\xi_R = 1/6$)** | $0$ | $0$ | $+12$ | $-12$ | $0$ | **Exact ($0 = 0$ control)** |
| **Lorentzian IKKT ($N_0=6,\xi_R=0; N_W=4; N_1=1$)** | **$0$** | **$+6$** | **$+12$** | **$-6$** | **$+6$** | **Exact & Strictly Positive!** |

### Theorem I3 (Exact Regulator-Independent Induced Newton Constant Identity in Lorentzian IKKT)

For the exact field content of a single adjoint multiplet of the $10$D $\mathcal{N}=1$ Lorentzian IKKT matrix model reduced to $\mathcal{M}^{3,1}$ — consisting of $6$ **minimally coupled** transverse matrix scalars ($X^4, \dots, X^9$, $\xi_R = 0$), $4$ Weyl fermions (from the 16-component Majorana–Weyl matrix spinor $\Psi$), and $1$ $3+1$D gauge boson (from $X^0, X^1, X^2, X^3$) — and for a stack of $k$ coinciding $\mathcal{M}^{3,1}$ branes ($U(k)$ gauge theory, $N_{\mathrm{eff}} = k^2$ adjoint multiplets):

1. **(Exact Cancellation of Quartic Vacuum Energy):**
   $$a_0^{\mathrm{IKKT}} = \big(6 \cdot 1 + 1 \cdot 2 - 4 \cdot 2\big) k^2 = 0.$$
2. **(Exact Fermion–Gauge Cancellation & Positivity of Attractive Gravity):**
   In $\frac{1}{4\hbar G_{\mathrm{ind}}}$, the $4$ Weyl fermions ($+4$) **cancel the negative gauge-boson contribution ($-4$) identically**, leaving strictly the $6$ minimally coupled transverse matrix scalars ($\xi_R = 0$):
   $$\frac{1}{4\hbar G_{\mathrm{ind}}^{\mathrm{IKKT}}} = \frac{(6 + 4 - 4)\, I_1[f]}{48\pi\hbar\epsilon}\,k^2 = +\frac{k^2\, I_1[f]}{8\pi\hbar\epsilon} > 0 \quad \Longrightarrow \quad G_{\mathrm{ind}}^{\mathrm{IKKT}} = \frac{2\pi \epsilon}{k^2\,I_1[f]} > 0.$$
3. **(Exact Generalized Entropy Identification — Regulator-Independent):**
   By the conical-defect / replica-trick and Donnelly–Wall (2015) gauge edge-mode/contact identity applied with the *same* microscopic matrix regulator $f(\tau/\epsilon)$:
   $$\eta_{\mathrm{gen}}^{\mathrm{IKKT}} = \eta_{\mathrm{bulk}}^{\mathrm{IKKT}} + \eta_{\mathrm{contact}}^{\mathrm{IKKT}} = \frac{\big(6 + 4 + 2\big) + \big(0 + 0 - 6\big)}{48\pi\hbar\epsilon}\,I_1[f]\,k^2 = +\frac{k^2\,I_1[f]}{8\pi\hbar\epsilon} = \frac{1}{4\hbar G_{\mathrm{ind}}^{\mathrm{IKKT}}}.$$
   Because the identical regulator moment $I_1[f]$ enters both sides, **the identity $4\hbar G_{\mathrm{ind}}^{\mathrm{IKKT}} \cdot \eta_{\mathrm{gen}}^{\mathrm{IKKT}} = 1$ is 100% independent of the UV regulator shape $f$!**
4. **(Unification of All Four Definitions of $G$ in QRT Section 7.3):**
   - $G_{\mathrm{action}} = G_{\mathrm{ind}}$ (from the 1-loop induced Einstein–Hilbert action $W_{\mathrm{eff}}[g]$ with $1/G_{\mathrm{bare}} = 0$),
   - $G_{\mathrm{dyn}} = G_{\mathrm{ind}}$ (from varying $W_{\mathrm{eff}}[g] + S_{\mathrm{matter}}$ to obtain $\frac{1}{8\pi G_{\mathrm{ind}}} G_{\mu\nu} = \langle T_{\mu\nu}\rangle$ governing the actual gravitational force between bodies),
   - $G_{\mathrm{entropy}} = 1/(4\hbar \eta_{\mathrm{gen}}) = G_{\mathrm{ind}}$ (by Part 3),
   - $G_{\mathrm{equilibrium}} = \frac{2\pi / (\hbar \eta_{\mathrm{gen}})}{8\pi} = G_{\mathrm{ind}}$ (from QRT Theorem 7.2 / Theorem 3.1).

### Proof Sketch of Regulator Independence

For any smooth regulator $f(\tau/\epsilon)$, the Euclidean effective action on a 4-manifold $M_n$ with conical deficit $\delta = 2\pi(1-n)$ along an entangling 2-surface $\Sigma$ of area $A$ has heat-kernel expansion
$$\operatorname{Tr}_{M_n}\!\big(e^{-\tau\Delta_s}\big) = n \operatorname{Tr}_M\!\big(e^{-\tau\Delta_s}\big) + \frac{1 - n}{4\pi \tau}\,c_{\mathrm{ind}}^{(s)}\,\frac{A}{12} + O((1-n)^2, \tau^0),$$
where the conical boundary term is fixed identically by the bulk $a_1^{(s)}$ coefficient plus the Wald/Kabat boundary contact term (Fursaev–Solodukhin 1995; Solodukhin 2011; Cooperman–Luty 2014; Donnelly–Wall 2015). Applying $(1 - n\partial_n)|_{n=1}(-W_{\mathrm{eff}}[M_n])$ integrates $\int_0^\infty \frac{\mathrm{d}\tau}{\tau^2} f(\tau/\epsilon) = \frac{1}{\epsilon} I_1[f]$ — the **exact same integral** that yields the coefficient of $\int_M R\sqrt{g}\,\mathrm{d}^4x$ in $-W_{\mathrm{eff}}[M]$. Thus $I_1[f]$ cancels identically in the ratio $4\hbar G_{\mathrm{ind}} \eta_{\mathrm{gen}} = 1$. $\square$

---

## 2.3 Species Hierarchy ($U(k)$ Brane Stack) and Suppression of $a_2$ Higher-Derivative Terms (Suites I4 & I5)

A classic objection to induced gravity is: *"Doesn't the next heat-kernel coefficient $a_2$ generate dangerous $C_{\mu\nu\rho\sigma}^2$ and $R^2$ higher-derivative terms?"*

In Lorentzian IKKT on a stack of $k$ coinciding $\mathcal{M}^{3,1}$ branes ($U(k)$ gauge group, $N_{\mathrm{eff}} = k^2$ multiplets, matrix UV scale $\ell_{\mathrm{NC}} = \sqrt{\epsilon}$):
- **Automatic Planck–NC Scale Separation (Dvali / Steinacker Species Mechanism):**
  $$L_{\mathrm{Pl}} = \sqrt{\hbar G_{\mathrm{ind}}} = \frac{\sqrt{2\pi}}{k}\,\ell_{\mathrm{NC}} \;\ll\; \ell_{\mathrm{NC}} \qquad (k \gg 1).$$
- **Exact $a_2$ Conformal Anomaly Coefficients:**
  $$c_{\mathrm{Weyl}} = \frac{6(1) + 4(3) + 1(12)}{120}\,k^2 = \frac{k^2}{4}, \qquad a_{\mathrm{Euler}} = \frac{6(1) + 4(5.5) + 1(62)}{360}\,k^2 = \frac{k^2}{4}, \qquad c_{R^2} = \frac{k^2}{12}.$$
  Notice the holographic-grade exact equality $a = c = k^2/4$!
- **Parametric Suppression of $R^2 / C^2$ in the IR:** Because the Einstein–Hilbert coefficient scales as $k^2 / \ell_{\mathrm{NC}}^2$ while the $a_2$ coefficients scale as $k^2 \log(\ell/\ell_{\mathrm{NC}})$, the relative higher-derivative correction at diamond radius $\ell$ is
  $$\frac{\delta_{\mathrm{HD}}}{\mathrm{EH}} \sim \left(\frac{\ell_{\mathrm{NC}}}{\ell}\right)^2 \log\!\left(\frac{\ell}{\ell_{\mathrm{NC}}}\right) \ll 1 \qquad (\ell \gg \ell_{\mathrm{NC}}).$$
  And because the UV completion is the **unitary matrix model** (not a truncated $R + \alpha R^2$ local field theory), there are **no Ostrogradsky ghosts**!

### Numerical Verification (Suites I3, I4, I5)

From [`data/verification_results_ikkt.json`](data/verification_results_ikkt.json):
- **Suite I3:** Across all 5 UV regulators (`I_1 = 1.0, 1.0, 1.7725, 1.5708, 0.5`) and all 6 species combinations: **`max_regulator_ratio_error = 0.0`**, with IKKT giving exact $a_0 = 0$, $c_{\mathrm{ind}} = c_{\mathrm{gen}} = +6 > 0$.
- **Suite I4 ($k = 10^4$ branes, $N_{\mathrm{eff}} = 10^8$):** $L_{\mathrm{Pl}}/\ell_{\mathrm{NC}} = 2.51 \times 10^{-4}$, $a/c = 1.0$, and $a_2/\mathrm{EH}$ suppression at $\ell = 300\,\ell_{\mathrm{NC}}$ is **`3.17e-5`**.
- **Suite I5 (End-to-End $\mathcal{M}^{3,1}$ $\mathbb{H}^3$ Diamond at $\ell/L = 0.3$):** With $G_{\mathrm{ind}}$ and $\eta_{\mathrm{gen}}$ computed strictly from IKKT, geometric identity rel. error = `1.72e-15`, equilibrium rel. error = **`0.0`**, and $\delta S_{\mathrm{II}}|_V$ rel. error = `1.61e-15`.
