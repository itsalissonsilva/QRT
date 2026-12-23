# 1. The Signature-Free Dynamical Relational QCA (DR-QCA) and Emergent $3+1$D Metric Coincidence

## 1.1 Purely Pre-Geometric Microscopic Specification (Zero $\eta_{\mu\nu}$, Zero Gravity Action)

We build a microscopic quantum relational system $\mathfrak{Q}_{\mathrm{DR}}$ directly on a 3D tetrahedral/BCC interaction graph $G = (V, E)$ with **no coordinates, no Minkowski metric $\eta_{\mu\nu}$, no $\mathfrak{so}(4,2)$, no boundary CFT, and no Einstein–Hilbert action**:

- **Vertex matter degrees of freedom:** At each vertex $x \in V$, a 4-component local fermionic spinor $\psi_x$ carrying local Hermitian operators $\alpha_i = \tau_x \otimes \sigma_i$ ($i = 1, 2, 3$) and $\beta = \tau_z \otimes I_2$.
- **Dynamical link registers:** Each edge $e = (x, x + \vec{e}_a) \in E$ (labeled by the 4 tetrahedral link orientations $\vec{e}_1 = (1,1,1)$, $\vec{e}_2 = (1,-1,-1)$, $\vec{e}_3 = (-1,1,-1)$, $\vec{e}_4 = (-1,-1,1)$) carries a **quantum link register** $\mathcal{H}_e^{\mathrm{link}}$ with positive coupling operator $\hat{J}_e > 0$ modulating the local hopping strength across link $e$.
- **Local, strictly positive-definite-Hilbert-space Hamiltonian (purely on the 4 tetrahedral links):**
  $$H_{\mathrm{DR}} = \sum_{x \in V} \sum_{a=1}^4 \hat{J}_{x, x+e_a} \left[ \frac{i}{2}\psi_x^\dagger (\vec{e}_a \cdot \vec{\alpha})\psi_{x+e_a} - \frac{r_W}{2}\psi_x^\dagger \beta \psi_{x+e_a} + \text{h.c.} + r_W \psi_x^\dagger \beta \psi_x \right].$$

---

## 1.2 Why the Pure-Tetrahedral Wilson Term Yields Exactly One ($N_D = 1$) Isotropic $3+1$D Dirac Fermion (Suite B1)

A crucial lattice subtlety discovered directly by our numerical audit:
- A naive 2-component tetrahedral hopping Hamiltonian $H_{\mathrm{naive}}(\vec{k}) = -J\sum_{a=1}^4 \sin(\vec{k}\cdot\vec{e}_a)(\vec{e}_a\cdot\vec{\sigma})$ suffers from **1D nodal lines** along $k_x = k_y = \pi/2$ (where all four $\sin(\vec{k}\cdot\vec{e}_a)$ coincide and $\sum_{a=1}^4 \vec{e}_a = 0$).
- Promoting to the 4-component local tetrahedral Wilson–Dirac Hamiltonian $H_{\mathrm{DR}}$ (using **only the same 4 tetrahedral links!**) gives momentum-space Hamiltonian:
  $$H_{\mathrm{tet-W}}(\vec{k}) = \vec{d}(\vec{k})\cdot\vec{\alpha} + m(\vec{k})\,\beta, \qquad \vec{d}(\vec{k}) = -J\sum_{a=1}^4 \sin(\vec{k}\cdot\vec{e}_a)\,\vec{e}_a, \qquad m(\vec{k}) = r_W J \sum_{a=1}^4 \big(1 - \cos(\vec{k}\cdot\vec{e}_a)\big).$$

### Theorem B1 (Exact Single-Dirac-Cone Emergence on Tetrahedral Links)

Because $\vec{\alpha}$ and $\beta$ anticommute, $\omega^2(\vec{k}) = \|\vec{d}(\vec{k})\|_2^2 + m(\vec{k})^2$. Since $1 - \cos(\vec{k}\cdot\vec{e}_a) \ge 0$ for every $a \in \{1, 2, 3, 4\}$:
1. $\omega(\vec{k}) = 0 \iff \vec{k}\cdot\vec{e}_a \in 2\pi\mathbb{Z}$ for all $a = 1, 2, 3, 4 \iff k_x, k_y, k_z \in \pi\mathbb{Z}$ with $k_x + k_y + k_z \in 2\pi\mathbb{Z}$, which is **identically the BCC reciprocal lattice** ($\vec{b}_1 = (0,\pi,\pi), \vec{b}_2 = (\pi,0,\pi), \vec{b}_3 = (\pi,\pi,0)$).
2. Therefore, the **entire fundamental BCC Brillouin zone** contains **EXACTLY ONE ($N_D = 1$) isolated massless $3+1$D Dirac fermion** (1 left-handed + 1 right-handed Weyl cone, $\sum\chi = 0$, **zero nodal lines**, **zero doublers**) at $\vec{k} = 0$!
3. Because $\sum_{a=1}^4 e_a^i e_a^j = 4\,\delta^{ij}$ and $m(\vec{k}) = O(k^2)$, the low-energy dispersion is **strictly isotropic**:
   $$H_{\mathrm{tet-W}}(\vec{k}) = -4 J\,(\vec{k}\cdot\vec{\alpha}) + O(k^2) \implies \omega(\vec{k}) = 4 J\,\|\vec{k}\|_2\big(1 + O(k^2)\big),$$
   generating a **round $3+1$D Lorentz cone $V_+^{(3,1)}$** with emergent speed of light $c_{\mathrm{eff}} = 4 J$ and **zero $\eta_{\mu\nu}$ put in by hand**!

### Suite B1 Numerical Verification

From [`data/verification_results_bottom_up.json`](data/verification_results_bottom_up.json):
- Exhaustive $32^3$ Brillouin-zone scan: $\omega(0) = 0.0$, minimum gap away from $k = 0$ is `0.7813 > 0` (**zero nodal lines, zero doublers**), $N_D = 1$.
- Principal speeds at $k = 0$: `[4.0, 4.0, 4.0]`.
- Round light-cone isotropy across 100 random spatial directions $\hat{n} \in S^2$:
  - $|k| = 10^{-2}$: max anisotropy `3.53e-5`
  - $|k| = 10^{-3}$: max anisotropy `3.53e-7`
  - $|k| = 10^{-4}$: max anisotropy **`3.53e-9`** ($O(k^2)$ quadratic convergence to exact $SO(3)$ isotropy!).

---

## 1.3 Dynamic Coincidence of Emergent Dirac Propagation Metric & QRT SIE Resource Metric (Suite B2)

Now let the dynamical link couplings $J_e$ vary **arbitrarily in space** (curved, inhomogeneous, or anisotropic backgrounds — no symmetry assumed!):

1. **QRT Resource Metric (Theorem 1.2):** By Small Incremental Entangling (SIE) / QSL min-cost flow duality, the asymptotic carrier link-time cost to prepare a Bell pair $D_{uv}(2)$ across link $e = (u, v)$ is inversely proportional to the local coupling:
   $$l_e(J_e) = \frac{\hbar}{c_{\mathrm{SIE}} J_e} \propto \frac{1}{J_e}.$$
2. **Emergent Relativistic Propagation Metric:** Expanding $H_{\mathrm{tet-W}}$ at low momentum for inhomogeneous/anisotropic link couplings $J_a(x)$ yields the emergent spatial triad
   $$e^m_i(x) = \sum_{a=1}^4 J_a(x)\,e_a^m e_a^i, \qquad g_{\mathrm{prop}}^{ij}(x) = \big(e(x)\,e(x)^T\big)^{ij}, \qquad g^{\mathrm{prop}}_{ij}(x) = \big(e(x)^{-2}\big)_{ij}.$$
3. **Exact Dynamic Coincidence:**
   - **Arbitrary inhomogeneous curved background** $J_a(x) = J(x)$: $e^m_i(x) = 4 J(x) \delta^m_i \implies d_{\mathrm{prop}}(e_b) = \frac{\sqrt{3}}{4 J(x)} = l_b(J(x))$ **identically to all orders** (Suite B2 error: **`2.78e-17`** across $J \in [0.4, 5.7]$)!
   - **Arbitrary anisotropic 3-axis stretch** $a = (1.25, 0.88, 1.07)$: exact metric agreement (**`1.55e-17`**).
   - **Pure tetrahedral 4-link shear deformation** $J_a = J_0(1 + \delta_a)$ with $\sum_{a=1}^4 \delta_a = 0$: because $(e_b \cdot e_a)^2 = 9$ for $a = b$ and $1$ for $a \neq b$, we discover an exact renormalization factor:
     $$\frac{\delta d_{\mathrm{prop}}(e_b)}{d_0} = -\frac{2}{3}\delta_b = +\frac{2}{3}\frac{\delta l_{\mathrm{QRT}}(e_b)}{l_0}$$
     (verified to `10^{-10}` across all 4 links in Suite B2 — an exact microscopic shear factor arising from tetrahedral over-completeness, whereas the conformal volume mode has exact factor `1.0`!).
