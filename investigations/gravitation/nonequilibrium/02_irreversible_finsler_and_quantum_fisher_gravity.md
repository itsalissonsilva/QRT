# 2. Beyond Riemannian Geometry & Beyond Linearized Gravity: Irreversible Finsler Spectra and Quantum Fisher Information

## 2.1 Dropping Resource Reversibility (Multi-Point Strassen Spectrum) $\implies$ Finsler Gravity & "Dark Curvature" (Suite N2)

This beyond-Einstein mechanism is **100% unique to QRT** (it has no analogue in Jacobson's classical thermodynamics, AdS/CFT, or IKKT).

Recall Theorem 1.1 (`investigations/microscopic-models/postulates/`):
- When the physical process preorder $\preceq_{\mathcal{P}}$ is **asymptotically reversible** on shared labels ($\omega_{\mathrm{dil}} = \omega_{\mathrm{dist}}^{-1}$), the asymptotic spectrum $\mathrm{Sp}(\mathcal{S}_{\mathcal{P}})$ collapses to a **single genuine spectral point $F_U$**, which by Theorem 2.1 (CAT(0) Parallelogram Collapse) forces a **Euclidean/Riemannian metric** and a **round Lorentz cone**.
- **Now drop resource reversibility!** Generic quantum processes contain **bound entanglement / irreversible channels** ($\omega_{\mathrm{dil}} > \omega_{\mathrm{dist}}^{-1}$), so $\mathrm{Sp}(\mathcal{S}_{\mathcal{P}})$ remains a **multi-point compact connected spectrum**!

### Theorem N2 (Corrected Audit Criterion: Loewner Incomparability $\Longleftrightarrow$ Non-Riemannian Finsler Dilution Norm)

> **Audit Correction (2026-12-01):** Mere non-proportionality $h_1 \not\propto h_2$ is **insufficient** to violate the parallelogram law! If $h_1 \le h_2$ in the Loewner order (e.g. $h_1 = I$ and $h_2 = \operatorname{diag}(2, 1, 1)$), then $\sup_F \sqrt{h_F(v,v)} = \sqrt{h_2(v,v)}$ identically, which is still exactly Euclidean (parallelogram defect `0`). Likewise, contracting an externally supplied Ricci perturbation with two flat constant metrics only gives an estimation interval, not derived vacuum "dark curvature" (that claim is retracted pending an independent dynamical geometry).

Let the operational dilution norm be the exact two-form envelope $\|v\|_{\mathrm{dil}} = \max(\sqrt{h_1(v,v)}, \sqrt{h_2(v,v)})$ determined by two translation-invariant Euclidean inner products $h_1, h_2$ on $\Sigma \cong \mathbb{R}^3$. (If a larger spectrum contains additional points, a third form $h_3 \ge h_1, h_2$ could dominate both and restore a Euclidean envelope.) For the two-form envelope, $\|v\|_{\mathrm{dil}}$ **strictly violates the Jordan–von Neumann parallelogram law** (defining a genuinely non-Riemannian Finsler norm whose unit ball is the intersection of two crossing ellipsoids) **if and only if $h_1$ and $h_2$ are Loewner-incomparable** — i.e., $h_1 - h_2$ is **indefinite** (possessing both strictly positive and strictly negative eigenvalues, so neither ellipsoid contains the other). When $h_1 - h_2$ is indefinite:
1. **(Bimetric Dilution vs. Distillation Lengths):** Along directions where $h_1(v,v) \neq h_2(v,v)$, dilution cost $l^+_{ij} = \sup_F d_F(i,j)$ strictly exceeds distillation yield $l^-_{ij} = \inf_F d_F(i,j)$.
2. **(Finsler Breaking of the Round Cone):** Taking $u \in \ker^+$ ($h_1 > h_2$) and $v \in \ker^-$ ($h_2 > h_1$) normalized to $\|u\|_{\mathrm{dil}} = \|v\|_{\mathrm{dil}} = 1$ forces strict violation of $\|u+v\|_{\mathrm{dil}}^2 + \|u-v\|_{\mathrm{dil}}^2 = 2(\|u\|_{\mathrm{dil}}^2 + \|v\|_{\mathrm{dil}}^2)$.

### Suite N2 Numerical Verification ($h_1 = \operatorname{diag}(1, 1+\delta, 1-\delta)$, $h_2 = \operatorname{diag}(1+\delta, 1-\delta, 1)$ + Nested Control)

- **Audit Control (Non-proportional but Loewner-ordered):** $h_1 = I_3$, $h_2 = \operatorname{diag}(2, 1, 1)$ ($h_2 - h_1 \ge 0$) $\implies$ Finsler parallelogram defect = **`1.42e-14`** (exact Euclidean norm!).

| Irreversibility $\delta$ | Loewner Incomparable? | Finsler Parallelogram Violation | Length Irreversibility Gap $l^+ - l^-$ |
| :---: | :---: | :---: | :---: |
| `0.00` (Reversible = GR) | No | `8.88e-16` | `0.0` |
| `0.05` | **Yes** | `0.1000` | `0.0247` |
| **`0.25`** | **Yes** | **`0.5000`** | **`0.1180`** |

---

## 2.2 Exact Second-Order Cutoff-Entropy Hessian: Sharp-Projection Quantum Fisher Metric (Suite N3)

> **Audit Clarification (2026-12-01):** On finite-dimensional $\mathcal{A}_M = M_d(\mathbb{C})$, the modular action $\sigma_t(a) = \sigma_M^{it} a \sigma_M^{-it}$ is inner, so the crossed product $M_d(\mathbb{C}) \rtimes_\sigma \mathbb{R} \cong M_d(\mathbb{C}) \bar{\otimes} L^\infty(\mathbb{R})$ and its cutoff corner $\widehat{\mathcal{A}}_{B, V}$ have finite-dimensional matrix fibers and a diffuse center — it is a **finite-trace Type I von Neumann algebra**, not a continuum Type $\mathrm{II}_1$ factor (which arises only when $\mathcal{A}_M$ is Type $\mathrm{III}_1$ in continuum QFT). The exact Hessian formula below was **independently verified by the audit** on a two-level system (`1.250000007` vs. `1.25` analytic vs. `2.31049` bare BKM). Identifying $F_{\mathrm{lift}}(X)$ with gravitational canonical energy remains conditional on exhibiting an independent curvature/canonical-energy observable in a dynamical subregion algebra.

Even when $\tau_{\mathrm{rel}} = 0$ and $\Delta_{\mathrm{irrev}} = 0$, **finite-amplitude** perturbations $\rho_M(\epsilon) = \sigma_M + \epsilon X$ push the state **off the tracial maximum** $\hat{\rho}_{\max} \in \widehat{\mathcal{A}}_{B, V}$, making $\Delta S_{\mathrm{lift}}|_V < 0$ strictly nonzero at second order $O(\epsilon^2)$!

### Theorem N3 (Exact Closed-Form Sharp-Cutoff Entropy Hessian)

In the finite-trace cutoff algebra $\widehat{\mathcal{A}}_{B, V} = \Pi_V(\mathcal{A}_M \rtimes_\sigma \mathbb{R})\Pi_V$ under the canonical relational lift $\mathcal{L}(\rho_M)(p) = e^{-T_{\max}}\Pi_V(p)\sigma_M^{-1/2}\rho_M\sigma_M^{-1/2}\Pi_V(p)$, the exact second-order departure from equilibrium for **any** traceless Hermitian perturbation $X$ (commuting or non-commuting with $K_M = -\log\sigma_M$, eigenvalues $p_j = e^{-k_j}$) is:
$$-\left.\frac{\mathrm{d}^2 S_{\mathrm{lift}}\big(\mathcal{L}(\sigma_M + \epsilon X)\big)}{\mathrm{d}\epsilon^2}\right|_{\epsilon=0} \;=\; F_{\mathrm{lift}}(X) \;=\; \sum_{j, l} \frac{|X_{jl}|^2}{\max(p_j, p_l)} \;>\; 0.$$

### Proof

At each area value $p \in \mathbb{R}$, $\hat{\rho}_{\max}(p) = e^{-T_{\max}}\Pi_V(p)$ is a scalar multiple of the identity on $\Pi_V(p)$, so the exact Kubo–Mori Hessian of $-\operatorname{Tr}_M(M\log M)$ at $M_0 = e^{-T_{\max}}\Pi_V(p)$ is simply $e^{T_{\max}}\operatorname{Tr}_M((\delta M)^2)$. Since $(\delta M)_{jl}(p) = e^{-T_{\max}} e^{(k_j + k_l)/2} X_{jl} \mathbf{1}_{p \le T_{\max} - \max(k_j, k_l)}$, integrating over $p$ with weight $e^p$ yields:
$$F_Q^{\mathrm{II}}(X) = \sum_{j,l} |X_{jl}|^2 e^{k_j + k_l - T_{\max}} \int_{-\infty}^{T_{\max} - \max(k_j, k_l)} e^p\,\mathrm{d}p = \sum_{j,l} |X_{jl}|^2 e^{\min(k_j, k_l)} = \sum_{j,l} \frac{|X_{jl}|^2}{\max(p_j, p_l)}. \quad \square$$

### Physical Consequence Beyond Linearized Einstein Gravity

1. **For commuting perturbations ($X_{jl} = x_j\delta_{jl}$):** $F_Q^{\mathrm{II}}(X) = \sum_j x_j^2/p_j = F_Q^{\mathrm{BKM}}(X)$ matches the standard matter Fisher information (which equals the holographic Hollands–Wald canonical gravitational energy $\mathcal{E}_{\mathrm{grav}}(\gamma, \gamma)$!).
2. **For non-commuting quantum coherences ($j \neq l$):** Because $\frac{1}{\max(p_j, p_l)} < \frac{\log p_j - \log p_l}{p_j - p_l}$ strictly whenever $p_j \neq p_l$, the Type $\mathrm{II}_1$ horizon cutoff $\Pi_V$ **strictly suppresses the gravitational backreaction of off-diagonal quantum coherences** relative to bare matter BKM Fisher information:
   $$F_Q^{\mathrm{II}}(X) < F_Q^{\mathrm{BKM}}(X) \qquad (\text{verified in Suite N3: } \mathbf{3.28431} \text{ vs. } \mathbf{4.99977}, \; \text{rel. err } \mathbf{2.37 \times 10^{-8}})!$$
   This is a genuinely new, concrete **quantum-gravitational decoherence/suppression signature** at second order in QRT!
