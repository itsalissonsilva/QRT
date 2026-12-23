# Bottom-Up QRT-Driven Microscopic Model: The Signature-Free Dynamical Relational QCA (DR-QCA)

In [`QRT_3plus1D_UV_complete_realization/`](../QRT_3plus1D_UV_complete_realization/README.md) (ABJM) and [`QRT_lorentzian_ikkt_induced_gravity/`](../QRT_lorentzian_ikkt_induced_gravity/README.md) (Lorentzian IKKT), the UV theory already carried built-in holographic duality or Lorentzian $\eta_{AB}$ + 1-loop induced gravity — raising the legitimate question of whether **QRT itself** was doing the heavy lifting.

This folder takes the opposite, **strictly bottom-up** approach: we construct a **100% signature-free, pre-geometric microscopic quantum system** — the **Dynamical Relational Quantum Cellular Automaton / Tetrahedral Fermionic Hopping Network (DR-QCA)** — with:
- **ZERO** Lorentzian signature $\eta_{\mu\nu}$ put in,
- **ZERO** $\mathfrak{so}(4,2)$ or boundary $\mathrm{CFT}_3$ put in,
- **ZERO** Einstein–Hilbert action or Regge action put in,
- **ZERO** 1-loop induced gravity assumed as input.

Instead, **QRT's own machinery** (SIE resource lengths $l_e = \hbar/(c_{\mathrm{SIE}} J_e)$, CAT(0) local simplices, emergent round light cone, Peschel modular Hamiltonian, and fixed-volume Type $\mathrm{II}_1$ relational equilibrium) does the heavy lifting — and produces a **concrete microscopic gravitational prediction**: injecting positive fermionic matter energy $\delta\langle T_{00}\rangle > 0$ into a ball forces the **microscopic radial hopping couplings $J_{\mathrm{rad}}$ to weaken** ($\delta J_{\mathrm{rad}} / J_0 < 0$), physically slowing down local Weyl/Dirac wavepackets (**microscopic gravitational redshift / Shapiro delay**)!

---

## Core Results Verified (5/5 Suites Passing)

| Suite | What QRT Derived Bottom-Up (Zero Crutches) | Verified Quantitative Result |
| :--- | :--- | :--- |
| **Suite B1** | Signature-free tetrahedral Wilson–Dirac hopping on ONLY the 4 tetrahedral links $\vec{e}_1, \dots, \vec{e}_4$ $\implies$ **exact single ($N_D = 1$) isolated, strictly isotropic $3+1$D massless Dirac fermion** & round light cone | `n_dirac = 1` (`n_weyl = 2`, $\sum\chi = 0$), min gap away from $k=0$ on $32^3$ BZ = `0.7813`, principal speeds `[4.0, 4.0, 4.0]`, max anisotropy across 100 random directions at $|k|=10^{-4}$: **`3.53e-9`**. |
| **Suite B2** | Dynamic coincidence of emergent Dirac propagation metric $g^{\mathrm{prop}}_{ij}(\{J_a\})$ & QRT SIE resource metric $l_a = \hbar/(c_{\mathrm{SIE}} J_a)$ under arbitrary inhomogeneous & anisotropic $J_a$ | Isotropic curved metric error **`2.78e-17`**; anisotropic 3-axis error **`1.55e-17`**; exact pure tetrahedral shear renormalization ratio `2/3` (`0.6666667`). |
| **Suite B3** | Direct $10 \times 10 \times 10$ 3D lattice fermionic entanglement Area Law & exact Peschel first law $\delta S_B = \operatorname{Tr}(K_B \delta C)$ | Tetrahedral cut-link Area Law **`R^2 = 0.99629`** (vs Volume Law `0.9684`); same-$V$ larger-$A$ witness (`S(4x2x1)=14.89 > S(2x2x2)=13.65`); **smaller-$V$ larger-$A$ witness** (`S(4x4x1, V=16)=29.54 > S(3x3x2, V=18)=27.82`); Peschel first-law error **`3.27e-9`**. |
| **Suite B4** | **QRT-Driven Curvature Backreaction & Microscopic Gravitational Redshift** on a 320-tetrahedron ball (ZERO Einstein–Hilbert action!) | Injecting $\delta\langle K_B\rangle = +1.0$ forces **radial hopping redshift** $\delta J_{\mathrm{rad}}/J_0 = \mathbf{-0.07741 < 0}$, positive Regge curvature $\delta\mathcal{C}_{\mathrm{spec}}[w_B] = +0.1603$ ($-\delta A|_V/(2\pi\delta\mathcal{C}_{\mathrm{spec}}) = 0.9928$), exact Type $\mathrm{II}_1$ residual **`0.0`**, and strict second-order stability $\Delta S_{\mathrm{II}} = -6.60 \times 10^{-4} < 0$. |
| **Suite B5** | Pure emergent Dirac fermion self-consistency $4\hbar G_{\mathrm{ind}}\eta_{\mathrm{ent}} = 1$ (zero scalar $\xi_R$ ambiguity, zero Kabat gauge sign!) | For $N_D = 1$ ($N_W = 2$), bare entanglement area density equals $\frac{1}{4\hbar G_{\mathrm{ind}}} > 0$ with **zero contact term** across all 5 UV regulators (**`max_ratio_err = 0.0`**). |

---

## Navigation Index

- [`01_microscopic_dr_qca_and_emergent_light_cone.md`](01_microscopic_dr_qca_and_emergent_light_cone.md) — Exact microscopic DR-QCA Hamiltonian on 4 tetrahedral links, elimination of BCC nodal lines via the local tetrahedral Wilson term ($N_D = 1$), and exact dynamic coincidence of propagation and QRT resource metrics (Suites B1 & B2).
- [`02_qrt_driven_gravity_backreaction_and_redshift.md`](02_qrt_driven_gravity_backreaction_and_redshift.md) — Direct 3D lattice fermionic Area Law & Peschel first law (Suite B3), QRT-driven curvature backreaction & microscopic gravitational redshift with zero Einstein action (Suite B4), and pure-Dirac self-consistency (Suite B5).
- [`03_honest_audit_of_what_is_input_vs_derived.md`](03_honest_audit_of_what_is_input_vs_derived.md) — Strict ledger of what QRT genuinely derived vs. what microscopic inputs remain (fixed tetrahedral topology, local hopping form, and dynamical origin of the Type $\mathrm{II}_1$ equilibrium on link registers).
- [`code/verify_bottom_up_qrt.py`](code/verify_bottom_up_qrt.py) — Reproducible Python verification suite (**5/5 suites passing**).
- [`data/verification_results_bottom_up.json`](data/verification_results_bottom_up.json) — Machine-readable verification outputs.

## Reproducibility

```bash
python QRT_bottom_up_relational_qca/code/verify_bottom_up_qrt.py
```
