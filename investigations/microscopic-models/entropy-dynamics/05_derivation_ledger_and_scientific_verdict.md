# Derivation Ledger, Same-System Compatibility Matrix, D1–D8 Grading, and Scientific Verdict

---

## 1. Explicit Derivation Ledger

Every result in this work package is classified strictly by its logical status:

| ID | Statement | Status | Source / Proof |
| :--- | :--- | :---: | :--- |
| **L1** | On a flat 3-ball $B_\ell$, $S_{\mathrm{Wald}} = \eta\int_{\partial B}(1+2\beta R^{(4)})\,\mathrm{d}A$ at fixed $W = \int_B(1+3\beta R^{(4)})\,\mathrm{d}V$ yields linearized metric Starobinsky $R+\beta R^2$ gravity with $m_s^2 = 1/(6\beta)$. | **Established Conditional Theorem** (literature + verified) | Bueno–Min–Speranza–Visser (2017, Eq. B6); `verify_beyond_einstein.py` N4 |
| **L2** | In $d$ dimensions, fixing $W_\alpha = \int_B(1+\alpha R^{(d)})\,\mathrm{d}V$ leaves an unmatched $O(\ell^{d-2})$ term overpowering the $O(\ell^d)$ gravitational response unless $\alpha = \frac{2(d-1)}{d-2}\beta$ ($3\beta$ in $d=4$); bare volume ($\alpha=0$) forces $\delta R^{(4)} = 0$. | **Proven Theorem + Verified Numerically** | Theorem D1; Suite S4 (`max_err = 4.44e-15`, halving ratio `4.020`) |
| **L3** | On the connected BCC Dirac lattice, the two-probe $(N(x), \Omega(x))$ inversion separates pure 4D Ricci $\beta_R = (c_N + c_\Omega)/3$ from normal Weyl $\gamma_C = 2c_N - c_\Omega$: **100%** of the universal $\ln L$ growth is Weyl $C_{abab}$ ($c_D = 1/20$, `0.59%` err at $L=256$ with $R^{(4)}=0$), while pure $\beta_R \to 0.01417\,a^2$ is UV-finite with zero log running. | **New Proven & Verified Microscopic Result** | Theorem A1; Suite S1 (dense vs FFT `4e-10`; $L=32..256$) |
| **L4** | Integrating out BCC fermions on the SK contour gives $\mathcal{D}^R(\omega,q) = -M\omega^2 + K + 4\kappa\hat{q}^2 + \Pi^R_{\mathrm{ferm}}(\omega,q)$ with exact $q=0$ decoupling $\Pi^R(\omega,0) \equiv 0$, static match to sea-energy Hessian (`rel_err = 2.22e-6`), and **emergent unitary pair-creation decay** $\Gamma_{\mathrm{SK}}(q) > 0$ for $\omega > c|q|$ at $\gamma_L = 0$ (spacelike suppression `1.90e-9`). | **New Proven & Verified Microscopic Result** | Theorem B1; Suite S2 |
| **L5** | For any global KMS state at $\beta_0$, $\chi_{ab}^R(\omega=0) = \beta_0 \mathcal{H}_{ab}^{\mathrm{stat}}$ identically. In the finite-trace cutoff algebra $\widehat{\mathcal{A}}_{B,V}$, the **dressed** Kubo susceptibility equals $F_{\mathrm{lift}}(X) = \sum_{j,l}|X_{jl}|^2/\max(p_j,p_l)$ identically (`err = 1.78e-15`), while the bare matter Kubo susceptibility equals $F_Q^{\mathrm{BKM}}(X) > F_{\mathrm{lift}}(X)$. | **Proven Theorem + Verified Numerically** | Theorems C1 & C2; Suite S3 |
| **L6** | Four exact obstructions prevent static regional entanglement entropy from fixing microscopic dynamics: (O1) modular $\neq$ physical flow, (O2) invisible kinetic normalization $Z(\mathbf{k})$, (O3) bare vs. dressed algebra mismatch, (O4) cut $S_{\mathrm{ent}}$ vs. bulk free energy $F$. | **Exact Obstruction Theorem** | Theorem C3 (`03_wpC_wpD_wpE_...md`) |
| **L7** | The 14.5% BCC mass discrepancy ($m_{\mathrm{link}} a = 1.527$ vs. $m_s(\beta_{\mathrm{sub}}) a = 1.748$) is a double obstruction: (i) varying $(K, M)$ sweeps $m_{\mathrm{link}} a$ by $99.5\times$ (down to $0.031 \ll 1$) while $\beta_{\mathrm{sub}}, \beta_R$ are identically constant; (ii) 74% of $\beta_{\mathrm{sub}}$ is finite Weyl $C_{abab}$, while pure $\beta_R = 0.01417$ predicts $m_{s,R} a = 3.430$ (+125%). | **Exact Obstruction + Verified Numerically** | Suite S5 (`04_wpF_wpG_wpH_...md`) |
| **L8** | Massive finite-$q$ link excitations decay in gapless Dirac matter ($\Gamma_{\mathrm{SK}} > 0$) and become strictly stable ($\Gamma_{\mathrm{SK}} = 0$, suppression `6.45e-128`) only below the pair-creation threshold $\omega_{\mathrm{pole}} < 2\bar{J} m_f$ (or at $q=0$ where $\Pi^R \equiv 0$). | **Verified Microscopic Stability Criterion** | Suite S6 (`04_wpF_wpG_wpH_...md`) |
| **L9** | A single microscopic non-gravitational model realizing diffeomorphism-invariant induced kinetic+entropy terms, common isotropic resource+propagation metric, and replica-consistent $W = \int_B(1+3\beta R^{(4)})\,\mathrm{d}V$ simultaneously. | **Open Conjecture / Research Frontier** | Not yet constructed |

---

## 2. Same-System Compatibility Matrix (Connected BCC Wilson–Dirac + Dynamical Links)

All entries below are evaluated on **one single physical system** (the connected BCC Wilson–Dirac lattice with $r_W = 0.5$ and dynamical link Hamiltonian $H = \sum_e J_e O_e + \sum_e[\Pi_e^2/(2M) + \frac{K}{2}(J_e-1)^2] + \frac{\kappa}{2}\sum_{e\sim e'}(J_e - J_{e'})^2$):

| Property | Statistical / Entropy Side | Geometric Side | Dynamical Side | Same-System Compatible? |
| :--- | :--- | :--- | :--- | :---: |
| **1. Flat IR Light Cone** | Area-law cut entropy $S_0 = 2\eta L^2$, $\eta = 0.25747$ | Isotropic IR Dirac cone ($c = 4\bar{J}$, `0.17%` axial/diag diff at $ka=0.05$) | Propagated wavepackets + live matter-induced delay (`+0.0594%`) | **Partial** — additive shortest-path hop cost **falsified** ($\sqrt{3}$ excess) |
| **2. Curvature Invariants** | $\gamma_C(L)$ carries **100%** of Dirac $\ln L$ ($c_D = 1/20$); pure $\beta_R = 0.01417\,a^2$ is UV-finite (Wilson-dominated) | Two-probe $(N, \Omega)$ cleanly separates $R^{(4)}$ vs. $C_{abab}$ at $K_{ij} = R_\Sigma = 0$ | $\Pi^R_{\mathrm{ferm}}(\omega, q)$ driven by bulk sea energy, not cut entropy | **No** — single-probe $\beta_{\mathrm{sub}}$ mixed 74% Weyl + 26% lattice Ricci |
| **3. Scalar Gap / Mass** | Pure $\beta_R$ predicts $m_{s,R} a = 3.430$; single-probe $\beta_{\mathrm{sub}}$ predicts $1.748$ (both independent of $K, M$) | Prescribed lapse $R^{(4)} = 2\hat{q}^2\delta J/\bar{J}$ | Bare link oscillator $m_{\mathrm{link}} a = \sqrt{K/M}/(4\bar{J})$ sweeps `0.031`–`3.054` | **No (Exact Obstruction)** — bare $(K, M)$ decouple pole from entropy |
| **4. Dissipation / Relaxation** | Equilibrium cut entropy is static; KMS static bridge applies only at $\omega = 0$ | Causal light cone $\omega = c|q|$ | Unitary SK $\operatorname{Im}\Pi^R < 0$ for $\omega > c|q|$ gives $\Gamma_{\mathrm{SK}} > 0$ at $\gamma_L = 0$; $q=0$ undamped | **Yes (Causal Match)** — SK dissipation respects emergent Dirac light cone |
| **5. Fixed-Volume Constraint** | Starobinsky equilibrium requires $W = \int_B(1 + 3\beta R^{(4)})\,\mathrm{d}V$ | Iyer–Wald Killing charge in continuum $f(R)$ | Lattice site / fermion number conservation fixes bare volume $\alpha = 0$ | **No (Exact Obstruction)** — $\alpha = 0$ leaves $O(\ell^2)$ unmatched term forcing $\delta R^{(4)} = 0$ |
| **6. Equilibrium Condition** | $\delta S_{\mathrm{gen}}|_W = 0$ | Weighted Einstein / Starobinsky eq. | Free-energy stationarity $\partial E_{\mathrm{tot}}/\partial J_e = 0$ | **No** — requires replica-consistent covariant generating functional $Z[g]$ |

---

## 3. Acceptance Level Classification (D1–D8, Strict Grading)

| Level | Criterion | Grade | Justification |
| :---: | :--- | :---: | :--- |
| **D1** | Microscopic entropy with calculable geometric dependence | **ACHIEVED** | Connected BCC Dirac vacuum yields $\eta = 0.25747$, exact two-probe separation of Weyl $C_{abab}$ ($c_D = 1/20$, `0.59%` err) and finite pure-Ricci $\beta_R = 0.01417\,a^2$ (Suite S1). |
| **D2** | Independent microscopic relational dynamics & collective modes | **ACHIEVED** | First-principles SK polarization $\Pi^R_{\mathrm{ferm}}(\omega, q)$ derived and verified on the same BCC system, including exact $q=0$ decoupling, static sea-energy match (`2.22e-6`), and emergent unitary decay $\Gamma_{\mathrm{SK}}(q) > 0$ at $\gamma_L = 0$ (Suite S2). |
| **D3** | Explicit statistical–dynamical bridge (or exact obstruction) | **ACHIEVED (Bridge + Obstructions)** | Proved exact KMS static bridge $\chi^R(0) = \beta_0\mathcal{H}^{\mathrm{stat}}$ and exact Sharp-Cutoff Dressed-Kubo Theorem $\chi^R_{\mathrm{dressed}}(0) = F_{\mathrm{lift}}(X)$ (`err = 1.78e-15`, Suite S3), alongside Four Exact Obstructions (Theorem C3) identifying precisely what is NOT shared (kinetic normalization, modular vs. physical flow, cut vs. bulk). |
| **D4** | Statistical & dynamical coefficients describe the same independently reconstructed geometry | **OBSTRUCTED (Not Achieved)** | Additive hop cost fails isotropy ($\sqrt{3}$); single-probe lapse mixes Weyl and Ricci; bare $(K, M)$ decouple dynamical gap from entropy (Suites S1, S5). |
| **D5** | Underlying dynamics explain generalized-entropy stationarity | **OBSTRUCTED (Criterion Identified)** | Bare lattice dynamics minimizes bulk energy at fixed site count ($\alpha = 0$), not $S_{\mathrm{gen}}|_W$ ($\alpha = 3\beta$, Suite S4). Proved exact Equivalence Criterion: requires one replica-consistent diffeomorphism-invariant generating functional $Z[g]$. |
| **D6** | Beyond-Einstein gravitational mode quantitatively predicted from entropy and verified dynamically | **OBSTRUCTED (Resolved Negatively in BCC)** | The 14.5% BCC gap mismatch is resolved as a double obstruction (bare $(K, M)$ scaling + 74% Weyl contamination of $\beta_{\mathrm{sub}}$; Suite S5). |
| **D7** | Physical nonequilibrium evolution equations for departures from equilibrium | **PARTIALLY ACHIEVED** | Derived exact causal SK integro-differential link equation with unitary pair-creation damping ($\gamma_L = 0$) in the BCC model (Suite S2), though not yet for a diffeomorphism-invariant emergent metric. |
| **D8** | Cosmological implications traceable to microscopic dynamics | **EXPLORATORY ONLY** | Established concrete microscopic stability criterion ($\omega_{\mathrm{pole}} < 2\bar{J}m_f$ or $q=0$ symmetry protection) and equilibrium Dirac-sea vacuum self-tuning (Suite S6); no cosmological gravity claims made. |

---

## 4. Concise Scientific Verdict & Proposed Reformulation of QRT's Foundational Principles

### Scientific Verdict
**Are the geometric structure of entropy and the dynamics of quantum relationships two manifestations of the same physical mechanism?**

**Answer established by this investigation:**
- **Not automatically—and NOT in a semiclassical lattice model with independent bare link parameters $(K, M, \kappa)$.** In the connected BCC matter–link system, we proved quantitatively that the entropy and dynamics are **decoupled at the level of finite coefficients and pole masses** (Suites S1, S4, S5): the link gap is a bare classical lattice oscillator ($m_{\mathrm{link}} a$ varies $99.5\times$ with $(K, M)$ while entropy is invariant), bare site conservation fixes $\alpha = 0$ rather than Iyer–Wald's $\alpha = 3\beta$, and 100% of the universal $\ln L$ entropy response of gapless fermions is **Weyl curvature $C_{abab}$**, not Starobinsky $R^{(4)}$.
- **They DO share a common microscopic root when—and ONLY when—both descend from a single diffeomorphism-invariant, replica-consistent quantum generating functional $Z[g]$ (and its real-time Schwinger–Keldysh continuation $\Gamma_{\mathrm{SK}}[g_+, g_-]$):**
  1. In that regime, the **universal continuum curvature anomalies** ($c_D, a_D$) entering the entanglement entropy and the SK polarization $\Pi^R_{\mathrm{ferm}}$ are literally two derivatives of the **same** one-loop effective action;
  2. At static equilibrium, $\chi^R(0) = \beta_0\mathcal{H}^{\mathrm{stat}}$ (and $\chi^R_{\mathrm{dressed}}(0) = F_{\mathrm{lift}}$ on the cutoff algebra $\widehat{\mathcal{A}}_{B,V}$) links statistical curvature to dynamical stiffness;
  3. Diffeomorphism invariance locks kinetic normalization to spatial stiffness ($Z = b/c^2$) and selects the Iyer–Wald generalized volume $W = \int_B(1 + 3\beta R^{(4)})\,\mathrm{d}V$, making $\delta S_{\mathrm{gen}}|_W = 0$ equivalent to the equations of motion of $\Gamma_{\mathrm{SK}}$.

### Proposed Reformulation of QRT's Foundational Principles (Post-Investigation)
Rather than postulating (i) an area/Wald entropy functional, (ii) a generalized-volume constraint, and (iii) generalized-entropy equilibrium as independent axioms, our results motivate reformulating QRT around **three genuinely microscopic, dynamical principles**:

1. **Principle I (Coherent Relational Generating Functional):** A physical relational system is specified by a single real-time Schwinger–Keldysh generating functional $\Gamma_{\mathrm{SK}}[\lambda_+, \lambda_-]$ (and its Euclidean replica continuation $Z_n[\lambda]$) over dynamical relational variables $\lambda^a$ with **no external bare geometric parameters** $(K, M)$ independent of the quantum matter/relational degrees of freedom.
2. **Principle II (Emergent Isotropy & Covariant Symplectic Charge):** Intrinsic resource geometry and causal propagation coincide in the IR **only** when the microscopic relational architecture is statistically isotropic (ruling out edge-by-edge routing on fixed crystals) and diffeomorphism-invariant in the continuum limit—which automatically fixes both kinetic normalizations and the Iyer–Wald generalized volume $W$ ($\alpha = \frac{2(d-1)}{d-2}\beta$) as the canonical symplectic Noether charge.
3. **Principle III (Equilibrium Gravity as the IR Stationary-Phase Regime of SK Dynamics):** Einstein–Hilbert ($R$), Starobinsky ($R + \beta R^2$), and nonlocal Weyl-anomaly ($\ln(-\Box/\mu^2)$) gravitational equations are **not** postulated equilibria, but the static/long-wavelength stationary-phase equations of $\Gamma_{\mathrm{SK}}$, while departures from equilibrium are governed by causal SK memory kernels (unitary pair-creation damping for timelike modes $\omega > c|q|$ and slow relational memory as $q \to 0$).
