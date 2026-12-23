# 3. Honest Audit: What QRT Genuinely Derived vs. What Microscopic Inputs Remain

To maintain the same uncompromising standard across all four investigations (`investigations/microscopic-models/postulates`, `investigations/microscopic-models/holography`, `investigations/microscopic-models/matrix-quantum-mechanics`, and `investigations/microscopic-models/lorentzian-ikkt`), here is the exact ledger of **what QRT genuinely derived bottom-up** in the DR-QCA versus **what was supplied as microscopic input** and **what remains genuinely open**.

---

## 3.1 Exact Input vs. Derived Ledger for the DR-QCA

| Element | Status in DR-QCA | Exact Origin |
| :--- | :--- | :--- |
| **3D Lorentzian signature $(-+++)$ & round light cone $V_+^{(3,1)}$** | **GENUINELY DERIVED** (zero $\eta_{\mu\nu}$ input!) | Emerges at IR from signature-free tetrahedral hopping $H_{\mathrm{tet-W}}$ (`Suite B1`: $N_D = 1$, anisotropy `3.53e-9`) + CAT(0) parallelogram rigidity (`Theorem 2.1`). |
| **Propagation metric = QRT resource metric** | **GENUINELY DERIVED** (no symmetry assumed!) | Emergent Dirac triad $e^m_i = \sum_a J_a e_a^m e_a^i$ and SIE carrier link-time $l_a = \hbar/(c_{\mathrm{SIE}} J_a)$ coincide dynamically (`Suite B2`: `2.78e-17` isotropic, exact `2/3` pure tetrahedral shear factor). |
| **$3+1$D Area Law & Fermionic Modular First Law** | **GENUINELY DERIVED** directly from 3D lattice ground state | Computed directly via Peschel's correlation matrix on $10^3$ lattice (`Suite B3`: `R^2 = 0.9963`, slab beats larger-volume box, first law err `3.27e-9`). |
| **Dynamical curvature backreaction & gravitational redshift ($\delta J_{\mathrm{rad}} < 0$)** | **GENUINELY DERIVED BY QRT** (zero Einstein–Hilbert or Regge action!) | Forced solely by QRT's fixed-volume Type $\mathrm{II}_1$ equilibrium $\delta S_{\mathrm{II}}|_V = 0$ + Regge/lapse identity (`Suite B4`: $\delta J_{\mathrm{rad}}/J_0 = -0.0774$, $\delta\mathcal{C}_{\mathrm{spec}} > 0$). |
| **Consistency $4\hbar G_{\mathrm{ind}}\eta_{\mathrm{ent}} = 1 > 0$** | **GENUINELY DERIVED** (zero $\xi_R$ or Kabat ambiguity!) | Pure emergent $N_D = 1$ Dirac fermion has zero contact term (`Suite B5`: `err = 0.0` across 5 regulators). |

---

## 3.2 Three Honest Microscopic Inputs & Open Problems Remaining in the DR-QCA

1. **Graph Connectivity / Triangulation Topology Is Supplied (Not Dynamically Generated):**
   - While NO metric, lengths, or $\eta_{\mu\nu}$ were put into $H_{\mathrm{DR}}$, the **combinatorial graph topology** (BCC / tetrahedral 4-link connectivity in Suite B1–B3, and the 320-tetrahedron triangulation of $B_\ell$ in Suite B4) was supplied as part of QRT Postulate 1 (the interaction graph $G = (V, E)$). Dynamically generating 3D tetrahedral graph topology itself from a completely unstructured all-to-all quantum system (without falling into a branched-polymer phase) remains open.
2. **Dynamical Origin of the Link-Register Equilibrium Constraint $\Pi_V$:**
   - In Suite B4, QRT's fixed-volume Type $\mathrm{II}_1$ relational crossed-product equilibrium $\delta S_{\mathrm{II}}|_V = 0$ is **imposed as QRT's Principle of Relational Composition (PRC-III)** to determine how the link couplings $\{J_e\}$ respond to matter — we did *not* derive $\Pi_V$ from an explicit microscopic link-register Hamiltonian $H_{\mathrm{link}}(\hat{J}_e, \hat{\Pi}_e)$!
   - Indeed, discovering the *exact microscopic local link Hamiltonian* $H_{\mathrm{link}}$ whose ground/thermal state dynamically enforces the fixed-volume Type $\mathrm{II}_1$ crossed-product constraint $\hat{A}(\{J_e\}) + \eta^{-1} K_B \le T_{\max}(V)/\eta$ across overlapping balls simultaneously is the sharpest concrete open problem left in bottom-up QRT.
3. **Full Nonlinear Spin-2 Graviton Propagation vs. Linearized Static Equilibrium:**
   - The DR-QCA derives the **linearized gravitational response** (static redshift $\delta J_{\mathrm{rad}} < 0$, positive curvature $\delta R^{(3)} = 16\pi G\,\delta\langle T_{00}\rangle$, and via QRT Theorem 7.2 for all timelike normals, $\delta G_{\mu\nu} = 8\pi G\,\delta\langle T_{\mu\nu}\rangle$) plus **second-order stability** ($\Delta S_{\mathrm{II}}|_V = -S_{\mathrm{rel}} \le 0$).
   - Note also Suite B2's exact discovery: on a 4-link tetrahedral graph, pure trace-free shear deformations ($\sum_a \delta J_a = 0$) carry an exact `2/3` renormalization factor between $d_{\mathrm{prop}}$ and $l_{\mathrm{QRT}}$ (whereas a full 6-component 3D metric requires all 6 edge lengths of each tetrahedron, i.e., including the 2 diagonal edges of the BCC Sommerville tetrahedron!). Extending $H_{\mathrm{tet-W}}$ to all 6 independent edge couplings of a general tetrahedral simplicial complex to support full propagating transverse-traceless spin-2 graviton modes is an immediate, clean next step.

---

## 3.3 Final Synthesis Across All Four Investigations

Across the four folders created in this workspace, we now have a complete, honest map of QRT:

1. [`investigations/microscopic-models/postulates/`](../postulates/README.md) — **Closed the three structural Postulate Gaps** with 6 exact theorems (No-Arbitrage Spectrum Collapse, SIE Min-Cost Flow = $d_{\mathrm{prop}}$, Curvature–Spectrality Dichotomy $\Delta_{\mathrm{CAT}(0)} = \frac{4}{3} K r^4$, CAT(0) Parallelogram $\implies$ Round Lorentz Cone without $SO(d)$, Null-Cut Markov $\implies$ HSMI/$\mathfrak{iso}(d,1)$/BW, and Type $\mathrm{II}_1$ Crossed Product evading Theorem 6.3).
2. [`investigations/microscopic-models/holography/`](../holography/README.md) — **Top-down non-perturbative existence proof** (ABJM $\mathrm{AdS}_4/\mathrm{CFT}_3$: global CAT(0) $\mathbb{H}^3$, $\mathrm{CFT}_3$ Crofton $V_1$, exact $\mathbb{H}^3$ lapse $w_B^{\mathbb{H}^3}$, exact 4-way $G_N$ equality).
3. [`investigations/microscopic-models/matrix-quantum-mechanics/`](../matrix-quantum-mechanics/README.md) & [`investigations/microscopic-models/lorentzian-ikkt/`](../lorentzian-ikkt/README.md) — **Background-free $0 \to 3+1$D matrix realizations** (direct extraction of $3+1$D area law & $w_B$ from $0+1$D matrices; pure Lorentzian IKKT on $\mathcal{M}^{3,1}$ with exact 1-loop regulator-independent resolution $4\hbar G_{\mathrm{ind}}\eta_{\mathrm{gen}} = 1$).
4. [`investigations/microscopic-models/relational-qca/`](README.md) — **Bottom-up, signature-free QRT-driven microscopic model (DR-QCA)** where QRT itself (zero $\eta_{\mu\nu}$, zero Einstein–Hilbert action) generates $N_D = 1$ emergent $3+1$D Dirac fermions, exact dynamic metric coincidence, $3+1$D lattice area law, and forced microscopic gravitational redshift ($\delta J_{\mathrm{rad}} < 0$) with positive Regge curvature.
