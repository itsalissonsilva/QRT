# 3. Direct Audit: $0+1$D Matrix QM vs. ABJM — Where Matrix QM Wins and Where Exact Obstructions Remain

## 3.1 Where $0+1$D Matrix QM Is Cleaner Than ABJM

| Feature | ABJM ($\mathrm{AdS}_4/\mathrm{CFT}_3$) | $0+1$D Matrix QM ($S^3_N$) |
| :--- | :--- | :--- |
| **Background spacetime** | Requires fixed $2+1$D boundary $\mathbb{R} \times S^2$ | **None** — literal $0 \to 3+1$D emergence matching QRT Postulate 1 |
| **Scale separation (pure 3+1D)** | **Fails** at $\ell \ll L_{\mathrm{AdS}}$ (10D/11D KK tower on $S^7/\mathbb{Z}_k$ or $\mathbb{CP}^3$) | **Succeeds** algebraically via Casimir penalty $\mathcal{D}_{LR}^2 = (\operatorname{ad}\vec{L}^2 - \operatorname{ad}\vec{R}^2)^2$ (Suite M1) |
| **Cosmological constant $\Lambda$** | Strictly locked to $\Lambda < 0$ | **Not locked to $\Lambda < 0$** (works on $S^3_N$ with $K > 0$, or $\mathbb{H}^3_N$ with $K < 0$) |
| **Why Theorem 6.3 is evaded** | External $1/N$ holographic dressing to boundary ADM charge | **Native** $SU(N)$ Gauss-law constraint $G_{RR}^{\mathrm{bulk}} + Q_{\mathrm{edge}} = 0$ creates a nontrivial boundary center $\mathcal{Z}(\mathcal{A}_R)$ automatically (Suite M5) |
| **Direct microscopic test of $w_B$** | Requires solving strongly coupled $\mathrm{CFT}_3$ at $N \to \infty$ | **Directly computable** at finite $N$ (Suite M3: $R^2 = 0.99991$ area law, $r = 0.9976$ match to $w_B^{S^3}$) |

---

## 3.2 Three Genuine Open Obstructions Where $0+1$D Matrix QM Still Trails ABJM

To maintain complete scientific honesty, we must NOT claim that $0+1$D Matrix QM already matches ABJM on every pillar. Three sharp mathematical obstructions remain open in $0+1$D Matrix QM:

### Obstruction 1: Exact Nonlinear $3+1$D Lorentz Invariance & Noncommutative UV/IR Mixing (Pillar II)
- In Suite M1 and Suite M3, **quadratic (free)** matrix fluctuations $\Phi$ around $S^3_N$ acquire the **exact $3+1$D relativistic dispersion** $\omega_\ell = \frac{c_{\mathrm{eff}}}{R}(\ell + 1)$, the **exact $3+1$D area law**, and the **exact $3+1$D conformal diamond lapse $w_B^{S^3}(\theta)$**.
- **However**, the *full interacting* $0+1$D Matrix QM Hamiltonian has exact microscopic symmetry $SO(4) \times \mathbb{R}_t$ (spatial rotations + single global time), **not** exact microscopic $SO_0(3,1)$ Lorentz boosts!
- In generic non-supersymmetric matrix models, integrating out high-momentum nonplanar matrix loops induces **noncommutative UV/IR mixing**, which can deform the dispersion relation differently for different species (breaking universal $3+1$D Lorentz invariance!).
- **Known cure:** Promoting the $0+1$D model to a **maximally supersymmetric Lorentzian matrix model** (such as the Lorentzian **IKKT / Steinacker $10$D SYM matrix model**, where $X^0, X^1, X^2, X^3$ enter with exact microscopic $SO(3,1)$ symmetry on a covariant quantum space and UV/IR mixing cancels between bosons and fermions!). Doing the exact same Suite M1–M5 simulation in Lorentzian IKKT (which has an indefinite metric and requires matrix path-integral / Schwinger–Keldysh methods rather than a positive-definite $0+1$D Hamiltonian) is the direct next step.

### Obstruction 2: Tree-Level Matrix Action Is Yang–Mills, Not Einstein–Hilbert (Pillar III)
- Suite M4 proves that matrix deformations $X^a \to X^a + \delta X^a$ genuinely curve the emergent 3D geometry at fixed volume.
- **However**, the *classical* $0+1$D Yang–Mills action $\int dt\,\operatorname{Tr}(\frac{1}{2}\dot{X}^2 + \frac{g^2}{4}[X^a, X^b]^2)$ is **not** the Einstein–Hilbert action $\frac{1}{16\pi G}\int R\sqrt{-g}\,d^4x$.
- In matrix gravity (Steinacker 2010–2024), the Einstein–Hilbert term arises at **one loop** (quantum induced gravity from the trace log of matrix matter fields), or in QRT's framework via **entanglement equilibrium** (Theorem 3.1 + QRT Theorem 7.2). Proving that the full nonlinear 1-loop induced gravitational equations of $S^3_N$/IKKT match Einstein's equations without unwanted higher-derivative ghosts remains open.

### Obstruction 3: Microscopic Equality $G_{\mathrm{ind}} = G_{\mathrm{edge}} = G_{\mathrm{dyn}}$ Remains Unproved (Pillar IV)
- In ABJM, exact supersymmetric localization + Ward identities proved $G_{\mathrm{action}} = G_{\mathrm{entropy}} = G_{\mathrm{dyn}} = G_{\mathrm{eq}}$ to `1.13e-16` (Suite H4).
- In $0+1$D Matrix QM, there are two separate microscopic constants:
  1. The **entropic area density** $\eta_{\mathrm{edge}}$ (determined by the $SU(N)$ Gauss-law edge-mode entropy $S_{\mathrm{edge}}$ + UV matter entanglement slope $\alpha_{\mathrm{UV}} = 2.629$ from Suite M3), and
  2. The **dynamical 1-loop induced Newton constant** $G_{\mathrm{ind}}$ (determined by the heat-kernel coefficient of the matrix matter spectrum, which depends on the curvature couplings $\xi_R$ as QRT Section 7.3 warns!).
- Proving $\eta_{\mathrm{edge}} = 1/(4\hbar G_{\mathrm{ind}})$ in a single $0+1$D (or Lorentzian IKKT) matrix model requires computing both the 1-loop induced graviton propagator *and* the full $SU(N)$ target-space entanglement entropy (including gauge edge modes) in the **same** supersymmetric matrix model.

---

## 3.3 Strategic Conclusion: Complementary Roles

- **ABJM ($\mathrm{AdS}_4/\mathrm{CFT}_3$)** is stronger on **Pillar II (exact non-perturbative $\mathfrak{so}(3,2)$)** and **Pillar IV (exact proof that all 4 definitions of $G_N$ coincide)**, at the cost of a fixed $2+1$D boundary, $\Lambda < 0$, and no scale separation (10D/11D KK tower).
- **$0+1$D Yang–Mills Matrix QM ($S^3_N$)** is far cleaner on **QRT Postulate 1 (literal $0 \to 3+1$D with zero background space)**, **scale separation (pure 3+1D via $\mathcal{D}_{LR}^2$)**, **$\Lambda$-flexibility**, **direct Euclidean W-boson resource metric**, and **native $SU(N)$ Gauss-law evasion of Theorem 6.3**, while leaving **interacting Lorentz invariance (Lorentzian IKKT)** and **$G_{\mathrm{ind}} = G_{\mathrm{edge}}$** as the precise remaining open targets.
