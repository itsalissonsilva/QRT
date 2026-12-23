# 4. Pillar IV: $1/N$ Type $\mathrm{II}_1$ Crossed-Product Equilibrium and the Integrated 3D $\mathbb{H}^3$ Regge-Ball Realization

## 4.1 How $1/N$ Gravitational Dressing Produces QRT's Type $\mathrm{II}_1$ Relational Algebra

At strictly infinite $N$ ($G_N = 0$), the emergent $3+1$D bulk algebra $\mathcal{A}(D_\ell)$ is Type $\mathrm{III}_1$: its vacuum entanglement entropy diverges, and geometry is completely frozen. Turning on finite $1/N$ gravitational interactions in $\mathrm{AdS}_4/\mathrm{CFT}_3$ (Witten 2022; Chandrasekaran–Longo–Penington–Witten 2022; Jensen–Sorokhaibam–Srivastava 2023; Kudler-Flam–Leutheusser–Satishchandran 2023) accomplishes three things at once:

1. **Relational Dressing Generates the Crossed Product:** Because bulk diffeomorphisms are gauge redundancies in the microscopic $\mathrm{CFT}_3$, physical observables inside a causal diamond $D_\ell$ must be dressed to the boundary/horizon area constraint $\hat{T} = \eta \hat{A} + K_B$ (with $\eta = \frac{1}{4\hbar G_N} = \frac{F_{S^3}}{2\pi \hbar L_{\mathrm{AdS}}^2}$ fixed microscopically by ABJM!). By Takesaki duality, adjoining the modular-dressed area operator converts the Type $\mathrm{III}_1$ algebra $\mathcal{A}(D_\ell)$ into a **Type $\mathrm{II}_\infty$ semifinite algebra** $\mathcal{A}(D_\ell) \rtimes_\sigma \mathbb{R}$ carrying a canonical trace $\operatorname{Tr}_{\mathrm{II}}$ weighted by $e^{\eta A}$.
2. **Imposed Upper-Cutoff Projection Yields a Finite-Trace Algebra with Maximum-Entropy Vacuum:** Note (*Audit Correction 2026-12-01*): at fixed volume in $\mathbb{H}^3$ or $\mathbb{R}^3$, a round geodesic ball **minimizes** boundary area rather than maximizing it, so fixed volume alone does not supply an upper area cutoff. Along spherical positive-curvature deformations at fixed volume (as in Suite H5 and JSS 2023), $\delta A|_V < 0$ is bounded above by the reference ball area $A_{\mathrm{ref}}(V_0)$, motivating the imposed upper cutoff $\Pi_V = \mathbf{1}_{\eta\hat{A} + K_B \le T_{\max}(V_0)}$ (which yields a Type $\mathrm{II}_1$ algebra in continuum Type $\mathrm{III}_1$ QFT, and a finite-trace Type I matrix-fiber model in Suite H5's finite-dimensional numerics):
   $$\widehat{\mathcal{A}}_{B_\ell, V} = \Pi_V \big(\mathcal{A}(D_\ell) \rtimes_\sigma \mathbb{R}\big) \Pi_V.$$
3. **Complete Evasion of Theorem 6.3 & Exact Linearized $\mathrm{AdS}_4$ Einstein Equation:** By Theorem 3.1 of [`03_principle_of_relational_composition.md`](../QRT_postulate_gap_solutions/03_principle_of_relational_composition.md):
   - The unperturbed $\mathrm{AdS}_4$ vacuum corresponds to the unique **maximum-entropy tracial state** $\hat{\rho}_{\max} = e^{-T_{\max}} \Pi_V \in \widehat{\mathcal{A}}_{B_\ell, V}$.
   - For **every** first-order bulk perturbation at fixed 3-volume $V$, the Type $\mathrm{II}_1$ generalized entropy is identically stationary:
     $$\delta S_{\mathrm{II}}\big|_V = \delta\langle K_B \rangle + \eta\,\delta\langle A \rangle\big|_V = \delta\langle K_B \rangle - 2\pi\eta\,\delta\mathcal{C}_{\mathrm{spec}}^{\mathbb{H}^3}\big[w_B^{\mathbb{H}^3}\big] = 0.$$
   - Substituting Theorem H2's exact $\mathrm{AdS}_4$ Gauss–Codazzi identity $\delta R^{(3)} = 2(\delta G_{uu} + \Lambda\,\delta g_{uu})$ and $\delta\langle K_B\rangle = \frac{2\pi}{\hbar}\int_{B_\ell} w_B^{\mathbb{H}^3}\delta\langle T_{uu}\rangle\,\mathrm{d}V_{\mathbb{H}^3}$ yields, for every small ball $B_\ell$ and unit timelike normal $u^\mu$:
     $$\int_{B_\ell} w_B^{\mathbb{H}^3}(r) \left[ \delta G_{uu} + \Lambda\,\delta g_{uu} - \frac{2\pi}{\hbar\eta}\,\delta\langle T_{uu}\rangle \right] \mathrm{d}V_{\mathbb{H}^3} = o(\ell^4).$$
   - Dividing by the positive mass $\int_{B_\ell} w_B^{\mathbb{H}^3}\,\mathrm{d}V_{\mathbb{H}^3} = \frac{4\pi\ell^4}{15}(1 + O(\ell^2/L^2))$ and using the microscopic ABJM identity $\eta = \frac{1}{4\hbar G_N}$ gives the **exact linearized $\mathrm{AdS}_4$ Einstein equation**:
     $$\delta G_{\mu\nu} + \Lambda\,\delta g_{\mu\nu} = 8\pi G_N\,\delta\langle T_{\mu\nu}\rangle \qquad \left(\Lambda = -\frac{3}{L_{\mathrm{AdS}}^2}\right),$$
     together with **strict second-order stability** $\Delta S_{\mathrm{II}}|_V = -S_{\mathrm{rel}}(\rho_M \| \sigma_M) \le 0$ (the holographic Hollands–Wald / Lashkari–Van Raamsdonk positive canonical-energy inequality!).

---

## 4.2 Integrated 3D Hyperbolic Simplicial Regge-Ball + Type $\mathrm{II}_1$ Model (Suite H5)

To demonstrate that **discrete 3D hyperbolic simplicial geometry** (as in a hyperbolic Random Tensor Network discretization of $\mathbb{H}^3$), **finite-curvature fixed-volume weighted Regge curvature**, and **exact Type $\mathrm{II}_1$ relational crossed-product equilibrium** all work together quantitatively at **finite $\mathrm{AdS}_4$ curvature** ($\ell/L_{\mathrm{AdS}} = 0.8$), Suite H5 constructs a geodesic icosahedral triangulation of $B_\ell \subset \mathbb{H}^3$ at three mesh levels ($k = 0, 1, 2 \implies 20, 80, 320$ exact constant-curvature hyperbolic tetrahedra):

- **Exact hyperbolic tetrahedra:** Every tetrahedron $O$–$A$–$B$–$C$ has exact hyperbolic Gram matrix $M_{ab} = -\cosh d_{\mathbb{H}^3}(x_a, x_b)$, exact hyperbolic dihedral angles from $M^{-1}$, exact boundary face areas via Gauss–Bonnet $a_f = \pi - (\alpha + \beta + \gamma)$, and exact hyperbolic 3-volume integrated in Klein-ball coordinates $\mathrm{d}V_{\mathbb{H}^3} = \mathrm{d}^3 x / (1 - |x|^2)^2$.
- **Exact hyperbolic edge weight:** Integrating the exact $\mathbb{H}^3$ lapse $w_B^{\mathbb{H}^3}(s) = \frac{\cosh\ell - \cosh s}{\sinh\ell}$ along each radial hinge edge from $0$ to $\ell$ gives the closed-form weight $\int_0^\ell w_B^{\mathbb{H}^3}(s)\,\mathrm{d}s = \ell \coth\ell - 1$.
- **Fixed hyperbolic volume deformation:** Deforming radial edge length $r$ and conical angle scale $\lambda(r)$ along the exact fixed hyperbolic 3-volume curve $V_{\mathbb{H}^3}(r, \lambda(r)) = V_0$ produces nonzero interior deficit angles $\epsilon_v$, nonzero $\delta\mathcal{C}_{\mathrm{spec}}^{\mathbb{H}^3}[w_B^{\mathbb{H}^3}]$, and negative $\delta A|_V$.

### Numerical Results (Suite H5, $\ell / L_{\mathrm{AdS}} = 0.8$)

| Subdivision Level | Hyperbolic Tetrahedra $N_{\mathrm{tet}}$ | Unperturbed $\mathbb{H}^3$ $\mathcal{C}_{\mathrm{spec}}$ Error | Ratio $-\delta A|_V / \big(2\pi\,\delta\mathcal{C}_{\mathrm{spec}}^{\mathbb{H}^3}[w_B^{\mathbb{H}^3}]\big)$ |
| :---: | :---: | :---: | :---: |
| $k = 0$ | 20 | `2.89e-16` | `0.90128` |
| $k = 1$ | 80 | `1.36e-15` | `0.97105` |
| $k = 2$ | 320 | `4.86e-15` | `0.99246` |

- **Coupled Type $\mathrm{II}_1$ relational crossed product** ($\eta = 0.5$, 2-qubit bulk matter algebra coupled to the 320-tetrahedron $\mathbb{H}^3$ ball at $\ell/L = 0.8$):
  - $\delta\langle K_M\rangle = +5.41064275$,
  - $\eta\,\delta A|_V = -5.41064275$,
  - **First-order equilibrium residual:** `0.0` (exact to machine precision),
  - **Second-order stability:** $\Delta S_{\mathrm{II}} = -6.554 \times 10^{-4} < 0$.

This simultaneously realizes **all four QRT pillars** in a concrete, finite-curvature $3+1$D hyperbolic model directly matching the holographic $\mathrm{AdS}_4/\mathrm{CFT}_3$ architecture.
