# 2. QRT-Driven Curvature Backreaction, Microscopic Gravitational Redshift, and Fermionic Self-Consistency

## 2.1 Direct 3D Lattice Fermionic Area Law & Peschel Modular First Law (Suite B3)

Before coupling the matter fermions to geometry, we verify directly from the microscopic $10 \times 10 \times 10$ 3D lattice ground state of $H_{\mathrm{tet-W}}$ (4,000 fermionic modes, exact 3D FFT Dirac-sea projector $P(\vec{k}) = \frac{1}{2}(I_4 - \hat{H}_{\mathrm{tet-W}}(\vec{k}))$ with antiperiodic BCs) that its regional entanglement obeys a **strict $3+1$D Area Law** and **exact Peschel modular first law**:

- **Area Law vs. Volume Law (11 boxes mixing thin slabs and compact cubes):**
  - Linear regression of Peschel von Neumann entropy $S(B) = -\operatorname{Tr}[C_B\log C_B + (1 - C_B)\log(1 - C_B)]$ against the exact microscopic tetrahedral boundary cut-link count $A_{\mathrm{tet}}(\partial B)$ gives **`R^2 = 0.99629`** (vs. Volume Law `0.9684`).
  - **Same-Volume, Larger-Area Witness ($V = 8$):** `4x2x1` ($A_{\mathrm{tet}} = 64$, $S = 14.886$) strictly exceeds `2x2x2` ($A_{\mathrm{tet}} = 56$, $S = 13.653$).
  - **Smaller-Volume, Larger-Area Inversion Witness:** The thin slab `4x4x1` ($V = 16, A_{\mathrm{tet}} = 128$) has strictly **higher** entanglement entropy (`S = 29.538`) than the larger-volume box `3x3x2` ($V = 18, A_{\mathrm{tet}} = 112, S = 27.825$) — decisively proving $3+1$D Area Law directly from the microscopic lattice state!
- **Exact Peschel Modular First Law:** For an arbitrary random Hermitian perturbation $\delta C$ of the $2 \times 2 \times 2$ box correlator ($32 \times 32$), the numerical entropy derivative $\delta S_B = -0.133022906$ matches $\operatorname{Tr}(K_B\,\delta C) = -0.133022910$ (with $K_B = \log((1 - C_B)/C_B)$) to **`3.27e-9`**.

---

## 2.2 QRT-Driven Curvature Backreaction & Microscopic Gravitational Redshift — Zero Einstein–Hilbert Action! (Suite B4)

Now let **QRT itself** (not an Einstein–Hilbert action, not a Regge action, not 1-loop induced gravity!) determine how the microscopic link couplings $\{J_e\}$ respond when we excite positive Dirac matter energy inside a 3D tetrahedral ball $B_\ell$!

### Setup

- Take a 320-tetrahedron geodesic icosahedral 3-ball $B_\ell$ whose edge lengths are **literally** the QRT SIE inverse hopping couplings $l_e = c_0 / J_e$ ($c_0 = 1$, flat reference $J_{\mathrm{rad}} = J_0 = 1.0$, flat curvature error `7.54e-16`).
- Couple the ball's fermionic algebra $\mathcal{A}_{\mathrm{Dirac}}(B_\ell)$ to the reconstructed boundary area $\hat{A}(\{J_e\})$ via **QRT's fixed-volume Type $\mathrm{II}_1$ relational crossed product** (PRC-III / Theorem 3.1):
  $$\widehat{\mathcal{A}}_{B_\ell, V} = \Pi_V \big(\mathcal{A}_{\mathrm{Dirac}}(B_\ell) \rtimes_\sigma \mathbb{R}\big)\Pi_V, \qquad \Pi_V = \mathbf{1}_{\eta\hat{A}(\{J_e\}) + K_B^{\mathrm{Dirac}} \le T_{\max}(V_0)}.$$
- **Inject positive matter modular energy** $\delta\langle K_B^{\mathrm{Dirac}}\rangle = +1.0 > 0$ ($\eta = 1.0$) and solve **solely** QRT's equilibrium condition $\delta S_{\mathrm{II}}|_V = \delta\langle K_B\rangle + \eta\,\delta A(\{J_e\})|_V = 0$ along the fixed-volume surface $V(\{J_e\}) = V_0$ for the forced microscopic coupling backreaction $(\delta J_{\mathrm{rad}}, \delta J_{\mathrm{bdy}})$!

### Verified Physical Prediction (Suite B4)

| Quantity | Value Forced Purely by QRT Equilibrium | Physical Meaning |
| :--- | :---: | :--- |
| Injected positive matter $\delta\langle K_B\rangle$ | `+1.00000` | Positive fermionic energy density $\delta\langle T_{00}\rangle > 0$ inside $B_\ell$ |
| Forced radial coupling change $\delta J_{\mathrm{rad}} / J_0$ | **`-0.07741 < 0`** | **Microscopic gravitational redshift / Shapiro delay:** radial hopping weakens, slowing Weyl/Dirac wavepackets ($c_{\mathrm{eff}} = 4 J$)! |
| Forced boundary coupling change $\delta J_{\mathrm{bdy}} / J_0$ | `+0.04055 > 0` | Boundary links tighten at fixed 3-volume, shrinking $\partial B_\ell$ |
| Forced fixed-volume area change $\delta A|_V$ | `-1.00000` | Exact compensation $\eta\,\delta A|_V = -\delta\langle K_B\rangle$ |
| Forced Regge curvature $\delta\mathcal{C}_{\mathrm{spec}}[w_B]$ | **`+0.16031 > 0`** | Positive spatial curvature $\delta R^{(3)} = 16\pi G\,\delta\langle T_{00}\rangle > 0$ |
| Discrete-to-continuum ratio $-\delta A|_V / (2\pi\delta\mathcal{C}_{\mathrm{spec}})$ | **`0.99282`** | Matches QRT Theorem 5.3 ($\to 1.0$ under refinement) |
| Type $\mathrm{II}_1$ equilibrium residual | **`0.0`** | Exact first-order stationarity $\delta S_{\mathrm{II}}|_V = 0$ |
| Second-order stability $\Delta S_{\mathrm{II}}|_V$ | **`-6.60e-4 < 0`** | Strict vacuum maximum entropy ($\Delta S_{\mathrm{II}} = -S_{\mathrm{rel}} < 0$) |

**Notice what happened:** Zero Einstein–Hilbert action was written down, yet QRT's own relational equilibrium **forced positive matter to weaken radial hopping couplings ($\delta J_{\mathrm{rad}} < 0$)**, curving the ball positively and slowing down emergent light/fermions traversing the ball!

---

## 2.3 Pure-Dirac Self-Consistency of $G_{\mathrm{QRT}} = G_{\mathrm{ind}}$ (Suite B5)

Finally, suppose one also integrates out the $N_D = 1$ emergent massless $3+1$D Dirac fermion ($N_W = 2$ Weyl fermions) of the DR-QCA at one loop to check whether QRT's equilibrium coupling $\eta = 1/(4\hbar G_{\mathrm{QRT}})$ is consistent with Sakharov induced gravity $G_{\mathrm{ind}}$!

Because the emergent IR matter content of $H_{\mathrm{tet-W}}$ is **purely fermionic** ($N_0 = 0$ scalars, $N_1 = 0$ gauge bosons):
- **ZERO** scalar $\xi_R$ curvature-coupling ambiguity,
- **ZERO** Kabat negative gauge-boson contact term,
- **ZERO** contact-term discrepancy ($c_{\mathrm{contact}} = 0$ identically!),
- **STRICTLY POSITIVE** attractive gravity:
  $$\frac{1}{4\hbar G_{\mathrm{ind}}^{\mathrm{Dirac}}} = \eta_{\mathrm{bare\ ent}}^{\mathrm{Dirac}} = \frac{2 N_D}{48\pi\hbar\epsilon}\,I_1[f] = +\frac{I_1[f]}{24\pi\hbar\epsilon} > 0!$$

In **Suite B5**, across all 5 UV regulators (sharp, Pauli–Villars, Gaussian, rational, lattice spectral), `4 hbar G_ind * eta_ent = 1.0` with **`max_ratio_error = 0.0`**.
