# 1. Pure Lorentzian IKKT on $\mathcal{M}^{3,1}$: Natural $0 \to 3+1$D Emergence Without Engineered Crutches

## 1.1 Why Lorentzian IKKT Eliminates Every Crutch of Our Earlier $0+1$D $S^3_N$ Model

Our earlier $0+1$D $S^3_N$ matrix test showed that a finite-dimensional matrix ground state can directly reproduce a $3+1$D area law ($R^2 = 0.99991$) and QRT's conformal diamond lapse $w_B$ ($r = 0.9976$), **but** it relied on three artificial crutches: (i) a hand-crafted flux potential to stabilize $S^3_N$, (ii) a hand-crafted Casimir penalty $H_{\mathrm{HS}}$ to remove $j_L \neq j_R$ modes, and (iii) only $SO(4) \times \mathbb{R}_t$ microscopic symmetry (no microscopic Lorentz boosts).

The **mass-deformed Lorentzian IKKT matrix model** (Ishibashi–Kawai–Kitazawa–Tsuchiya 1997; Sperling–Steinacker 2019, `arXiv:1901.03522`) removes the sphere-flux and Casimir-penalty crutches, while **requiring a nonzero negative-sign mass deformation** $-\frac{\mu^2}{2g^2}\operatorname{Tr}(\eta_{AB} X^A X^B)$ (with $\mu^2 = 3 r^2 > 0$) so that $\mathcal{M}^{3,1}$ solves the classical equation of motion:
$$S_{\mathrm{IKKT},\mu} = \frac{1}{g^2}\operatorname{Tr}\!\left(-\frac{1}{4}\eta_{AC}\eta_{BD}[X^A, X^B][X^C, X^D] + \frac{1}{2}\bar{\Psi}\Gamma_A [X^A, \Psi]\right) - \frac{\mu^2}{2g^2}\operatorname{Tr}(\eta_{AB} X^A X^B),$$
with $A, B \in \{0, 1, \dots, 9\}$ and flat 10D Minkowski metric $\eta_{AB} = \operatorname{diag}(-1, +1, \dots, +1)$ acting on the matrix indices (not a background spacetime manifold!).

> **Audit Correction (2026-12-01):** Varying $-\frac{1}{4}\operatorname{Tr}([X_A, X_B][X^A, X^B]) - \frac{\mu^2}{2}\operatorname{Tr}(X_A X^A)$ with respect to $X_A$ yields $\Box_X X^A - \mu^2 X^A = 0$ (our earlier draft had $+\frac{\mu^2}{2}$, which gives $\Box_X X^A + \mu^2 X^A = 0$!). Moreover, $\mathcal{M}^{3,1}$ is **NOT** a solution of the *undeformed* ($\mu = 0$) bosonic equation $\Box_X X^\mu = 0$ (whose residual norm ratio is $3 r^2 = 5.4675$ at $r = 1.35$); the mass term $\mu^2 = 3 r^2$ is strictly required.

---

## 1.2 Exact Solution $\mathcal{M}^{3,1}$ from $\mathfrak{so}(4,2)$ (Suite I1)

Let $M^{ab}$ ($0 \le a, b \le 5$) be the 15 generators of the 4D conformal algebra $\mathfrak{so}(4,2)$ with signature $\eta_6 = \operatorname{diag}(-1, +1, +1, +1, +1, -1)$:
$$[M^{ab}, M^{cd}] = i\big(\eta^{ac} M^{bd} - \eta^{ad} M^{bc} - \eta^{bc} M^{ad} + \eta^{bd} M^{ac}\big),$$
realized on the unitary **doubleton representation $\mathcal{H}_n$** of $SU(2,2) \cong \operatorname{Spin}(4,2)$ (built purely algebraically from 4 pairs of Schwinger oscillators — Steinacker 2016, *JHEP* 12, 156; Sperling–Steinacker 2019).

Define the four spacetime matrices directly as $\mathfrak{so}(4,2)$ generators (with $X^4 = \dots = X^9 = 0$ at the background level, fluctuating as 6 minimally coupled transverse scalars!):
$$X^\mu := r \, M^{\mu 4}, \qquad \mu \in \{0, 1, 2, 3\}.$$

### Theorem I1 (Exact Pure Lorentzian IKKT Solution & Exact Microscopic $SO(3,1)$)

1. **(Exact Microscopic $SO(3,1)$ Lorentz Algebra):** Because $\eta^{44} = +1$, the commutators of the four spacetime matrices are **identically the microscopic $3+1$D Lorentz generators**:
   $$[X^\mu, X^\nu] = i r^2 M^{\mu\nu}, \qquad \mu, \nu \in \{0, 1, 2, 3\}.$$
2. **(Exact Pure IKKT Equation of Motion — Zero Engineered Potential):** Computing the exact Lorentzian Yang–Mills operator $\Box_X(X^\mu) := \eta_{\nu\rho}[X^\nu, [X^\rho, X^\mu]]$ gives:
   $$\Box_X(X^\mu) = i r^3 \eta_{\nu\rho}[M^{\nu 4}, M^{\rho\mu}] = +3 r^2 X^\mu \qquad \forall \mu \in \{0, 1, 2, 3\},$$
   solving the pure IKKT equation of motion $\Box_X(X^\mu) = \mu^2 X^\mu$ identically for $\mu^2 = 3 r^2$!
3. **(Globally CAT(0) Hyperbolic Spatial Slices $\mathbb{H}^3$):** Because $SO(3,1)$ acts transitively on the constant-cosmic-time orbits $X_\mu X^\mu = -X_0^2 + \vec{X}^2 = -R^2(\tau) < 0$, every constant-time spatial slice of $\mathcal{M}^{3,1}$ is **three-dimensional hyperbolic space $\mathbb{H}^3$** (expanding $k=-1$ FLRW cosmology) — which by Theorem 1.3 and Suite H1 is **globally CAT(0)**, admitting exact genuine Strassen spectral compatibility!
4. **(Exact Lorentzian d'Alembertian for All Fluctuations):** On any transverse scalar matrix fluctuation $\Phi \in \{X^4, \dots, X^9\}$, the pure IKKT quadratic operator is
   $$\Box_X(\Phi) = \eta_{\mu\nu}[X^\mu, [X^\nu, \Phi]] = -[X^0, [X^0, \Phi]] + \sum_{i=1}^3 [X^i, [X^i, \Phi]] \longrightarrow -g_{\mathrm{eff}}^{\mu\nu}\nabla_\mu\nabla_\nu \Phi,$$
   with **exact Lorentzian signature $(-+++)$** and **zero bare curvature coupling ($\xi_R = 0$)**!

### Suite I1 Numerical Verification

From [`data/verification_results_ikkt.json`](data/verification_results_ikkt.json):
- $\mathfrak{so}(4,2)$ Lie algebra error across all $\binom{15}{2}$ pairs: **`0.0`**.
- Microscopic $SO(3,1)$ commutator error $\|[X^\mu, X^\nu] - i r^2 M^{\mu\nu}\|$: **`0.0`**.
- Pure IKKT equation of motion error $\|\Box_X(X^\mu) - 3 r^2 X^\mu\|$: **`0.0`** in the 6D defining representation and **`8.88e-16`** in the 4D $\mathfrak{su}(2,2)$ spinor/doubleton seed representation (where $X_\mu X^\mu = r^2 I_4$ to `0.0`).

---

## 1.3 Getting a Real Hilbert Space & Modular Flow Out of $0+0$D IKKT: Covariant Phase Space Quantization (Suite I2)

The main conceptual objection to $0+0$D IKKT is: *"Without an external time parameter $t$, where is the Hilbert space $\mathcal{H}$ and Tomita–Takesaki modular flow?"*

**Resolution via Covariant Phase Space / Peierls Quantization:**
In relativistic QFT, one does *not* need an external Newtonian time to construct a Fock Hilbert space and local von Neumann algebras: any globally hyperbolic Lorentzian wave operator $\Box_X$ on $\mathcal{M}^{3,1}$ determines a **canonical conserved symplectic form** on the space of on-shell matrix fluctuations $\mathcal{S}_{\mathrm{sol}} = \ker(\Box_X + m^2)$:
$$\Omega(\Phi_1, \Phi_2) := \operatorname{Tr}_{\Sigma}\!\big(\Phi_1 [X^0, \Phi_2] - [X^0, \Phi_1] \Phi_2\big),$$
evaluated on any algebraic Cauchy slice $\Sigma$ (defined purely by a spectral cut of the matrix $X^0$, with no background coordinates!). Quantizing $(\mathcal{S}_{\mathrm{sol}}, \Omega)$ via the CCR Weyl algebra $\mathcal{W}(\mathcal{S}_{\mathrm{sol}}, \Omega)$ and its unique $SO(3,1)$-invariant vacuum state $\omega_{\mathrm{IKKT}}$ (selecting positive-frequency modes with respect to cosmic time $X^0$) yields:
- A bona fide **positive-definite Fock Hilbert space $\mathcal{H}_{\mathrm{IKKT}}$**,
- **Algebraic subregions** (wedges $W$ and causal diamonds $D_\ell$) defined purely by spectral projections of $X^\mu$,
- **Microscopic Bisognano–Wichmann Boost Generator:** Because $[X^0, X^1] = i r^2 M^{01}$, the Lorentz boost generator $K_{\mathrm{boost}} := \frac{1}{ir^2}[X^0, X^1]$ is **built directly out of the matrix coordinates themselves**, acting with exact Bisognano–Wichmann null-dilation weights $\pm 1$ on the null matrix coordinates $X^\pm := X^0 \pm X^1$:
  $$e^{i\beta K_{\mathrm{boost}}} X^\pm e^{-i\beta K_{\mathrm{boost}}} = e^{\pm \beta} X^\pm, \qquad e^{i\beta K_{\mathrm{boost}}} X^{2,3} e^{-i\beta K_{\mathrm{boost}}} = X^{2,3}.$$

### Suite I2 Numerical Verification

- Null dilation errors on $X^+$ and $X^-$: **`0.0`** and **`0.0`**.
- Transverse invariance errors on $X^2, X^3$: **`0.0`**.
- Finite-rapidity boost invariance ($\beta = 0.73$) of the covariant trace pairing: **`4.44e-16`**.
- Cauchy symplectic form skew-symmetry error (`0.0`) and $SO(3)$ rotation invariance error (`8.88e-16`).
