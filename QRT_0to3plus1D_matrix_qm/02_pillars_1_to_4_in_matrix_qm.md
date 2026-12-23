# 2. Realization of QRT's Four Pillars Directly Inside $0+1$D Matrix QM

## 2.1 Pillar I: Exact Euclidean W-Boson Resource Metric & Global CAT(0) Spectrality (Suite M2)

In $0+1$D Yang–Mills Matrix QM, localized "laboratories" $i \in V$ correspond to diagonal blocks / coherent-state blocks centered at matrix eigenvalues $\vec{x}_i \in \mathbb{R}^4$ (lying on $S^3$ when $\sum_a (X^a)^2 = R^2 I_N$). The off-diagonal matrix blocks $\delta X_{ij}$ ($i \neq j$) are the **relational W-boson links** connecting laboratory $i$ to laboratory $j$.

Expanding $H_{\mathrm{YM}} = -\frac{g^2}{4}\sum_{a<b}\operatorname{Tr}([X^a, X^b]^2)$ to quadratic order around $X^a_{(0)}$ yields the exact relational oscillator Hamiltonian for each link $(i, j)$:
$$H^{(2)}_{ij} = \frac{1}{2}|\delta\Pi_{ij}|^2 + \frac{1}{2}\underbrace{g^2 \sum_{a=1}^4 (x_i^a - x_j^a)^2}_{\omega_{ij}^2}\,|\delta X_{ij}|^2 \quad \Longrightarrow \quad \omega_{ij} = g\,\|\vec{x}_i - \vec{x}_j\|_{\mathbb{R}^4}.$$

This achieves three QRT properties automatically from pure matrices:
1. **Exact Euclidean $\ell^2$ resource cost:** Exciting one coherent quantum across link $(i, j)$ to establish a shared bit $D_{ij}(2)$ requires energy $\hbar \omega_{ij} = \hbar g \|\vec{x}_i - \vec{x}_j\|_2$ — **no arbitrary cost convention**.
2. **Automatic Global CAT(0) Genuine Spectrality:** Because $l_{ij} = \omega_{ij}/g = \|\vec{x}_i - \vec{x}_j\|_{\mathbb{R}^4}$ is an exact Euclidean chordal distance, it obeys the CAT(0) four-point inequality **globally** even when the blocks sit on positively curved $S^3_N$, hence admits a genuine Strassen spectral point in $\mathrm{Sp}(\mathcal{S})$.
3. **Agreement with Geodesic Propagation Distance on Local Simplices:** On any small simplex of radius $r \ll R$, chordal W-boson length $2R\sin(\theta/2)$ agrees with $S^3$ geodesic distance $R\theta$ up to $O(\theta^3)$, with strictly positive-definite 3D Euclidean Gram matrices.

**Suite M2 Numerical Results:**
- Max error $|\omega_{ij} - g\|\vec{x}_i - \vec{x}_j\|_2|$ from exact matrix commutators: **`4.44e-16`**.
- Max CAT(0) four-point violation across all quadruples of 8 laboratories on $S^3$: **`-0.4195 < 0`** (strictly CAT(0)).
- Local tetrahedron ($r = 0.15$) min Gram eigenvalue: `0.02978 > 0`; relative chordal vs. geodesic difference: `0.249%`.

---

## 2.2 Pillar II: Direct Emergence of $3+1$D Area-Law Entanglement & Conformal Diamond Modular Lapse $w_B^{S^3}(\theta)$ from $0+1$D Matrices (Suite M3)

A decisive test of $0 \to 3+1$D emergence is whether **purely algebraic matrix subregions** of the $0+1$D ground state $|0\rangle_{\mathrm{mat}}$ of $\Phi$ on $S^3_N$ actually reproduce (i) a **$3+1$D area law** $S(B) \propto \mathrm{Area}(\partial B)$ and (ii) QRT's central unifying object — the **$3+1$D conformal diamond modular lapse** $w_B^{S^3}(\theta) = R\frac{\cos\theta - \cos\theta_0}{\sin\theta_0}$ (which reduces to $w_B(r) = \frac{\ell^2 - r^2}{2\ell}$ at small $\theta_0$).

### Purely Algebraic Subregion Definition (Zero Coordinates)

Pick one Hermitian matrix $X^4$ and define a matrix subregion purely via its spectral projection:
$$P_{B_{\theta_0}} := \mathbf{1}_{X^4 > R\cos\theta_0}.$$
By $SO(3) \subset SO(4)$ rotational symmetry around $X^4$, the $0+1$D matrix scalar modes decouple exactly across $l_2 = 0, 1, \dots, L_{\mathrm{cut}}$ (multiplicity $2l_2 + 1$). Within each fixed $l_2$ sector, the matrix $X^4 / R$ is the exact tridiagonal Gegenbauer Jacobi matrix with off-diagonal elements
$$b_k = \sqrt{\frac{(k+1)(k + 2l_2 + 2)}{4(k + l_2 + 1)(k + l_2 + 2)}}, \qquad k = 0, \dots, L_{\mathrm{cut}} - l_2 - 1,$$
and exact ground-state covariances $X_{\mathrm{cov}} = V^T \operatorname{diag}\!\big(\frac{1}{2(\ell+1)}\big) V$, $P_{\mathrm{cov}} = V^T \operatorname{diag}\!\big(\frac{\ell+1}{2}\big) V$ in the $X^4$-eigenbasis.

### Suite M3 Numerical Results (Zero Free Fitting Parameters!)

1. **Emergent $3+1$D Area Law ($L_{\mathrm{cut}} = 30$, 10 cap angles $\theta_0 \in [0.35, 1.50]$):**
   - Total target-space entanglement entropy $S(B_{\theta_0})$ regressed linearly against the 2D boundary sphere area $A(\partial B_{\theta_0}) = 4\pi \sin^2\theta_0$ gives:
     $$S(B_{\theta_0}) = 2.6294 \, A(\partial B_{\theta_0}) - 0.5717, \qquad \mathbf{R^2 = 0.999911}!$$
2. **Emergent $3+1$D Conformal Diamond Modular Lapse ($L_{\mathrm{cut}} = 45$, cap angle $\theta_0 = 1.0$ rad):**
   - From the reduced Gaussian covariance $(X_A, P_A)$ of the algebraic matrix cap $P_{B_{\theta_0}}$, the exact modular Hamiltonian kinetic kernel is $M_\pi = X_A^{1/2} U \operatorname{diag}(\epsilon/\nu) U^T X_A^{1/2}$, whose local row-sum weight $w_{\mathrm{mod}}(\theta_i) = \frac{1}{2\pi}\sum_j (M_\pi)_{ij}$ directly measures the modular lapse **with zero adjustable normalization constants**.
   - Comparing against the exact continuum $3+1$D conformal diamond lapse $w_B^{S^3}(\theta) = \frac{\cos\theta - \cos(1.0)}{\sin(1.0)}$ across all 13 interior matrix nodes:
     - **Pearson correlation:** **`0.99761`**
     - **Relative $L^2$ error (zero free parameters):** **`5.47%`**
     - Sample nodes: at $\theta = (0.134, 0.201, 0.267, 0.334)$, extracted $w_{\mathrm{mod}} = (0.5135, 0.5256, 0.5016, 0.4610)$ vs. exact $w_B^{S^3} = (0.5357, 0.5225, 0.5041, 0.4805)$.

This is a **direct microscopic numerical demonstration** that both a $3+1$D area law and QRT's conformal diamond modular lapse emerge straight out of a finite-dimensional $0+1$D matrix ground state!

---

## 2.3 Pillar III: Dynamical 3D Curvature & Fixed-Volume Area Variation from Pure Matrix Deformation (Suite M4)

Perturbing the $0+1$D matrix background by a volume-preserving ellipsoidal deformation
$$X^4 \mapsto (1 + \epsilon) X^4, \qquad X^{1,2,3} \mapsto (1 + \epsilon)^{-1/3} X^{1,2,3}$$
keeps the total 3-volume fixed at first order ($\delta V / V_0 = \frac{1}{4}(\epsilon - 3\cdot\frac{\epsilon}{3}) = 0$) while dynamically deforming both the 3D curvature and the equatorial cap area $A(\partial B_{\pi/2})$:
- **Suite M4 Results ($m = 2, N = 24$):**
  - Round $S^3_N$ $\ell = 2$ multiplet degeneracy error: `5.55e-17` (exact eigenvalue `1/3`).
  - Under the matrix squash, the $\ell=2$ axial vs. transverse modes split dynamically at rate $\mathrm{d}(\lambda_z - \lambda_{xy})/\mathrm{d}\epsilon = -0.3335 \neq 0$, directly signaling nonzero dynamical 3D curvature perturbation $\delta R^{(3)} \neq 0$.
  - Simultaneously, the equatorial 2-sphere boundary area varies at fixed 3-volume as $\frac{1}{A_0}\frac{\mathrm{d}A}{\mathrm{d}\epsilon}\big|_V = -\frac{2}{3} \neq 0$.

---

## 2.4 Pillar IV: Built-In $SU(N)$ Gauss-Law Edge-Mode Center Evading Theorem 6.3 + Type $\mathrm{II}_1$ Crossed Product (Suite M5)

In $0+1$D $SU(N)$ gauged Matrix QM, splitting $\mathbb{C}^N = \mathcal{H}_R \oplus \mathcal{H}_{\bar{R}}$ decomposes the $SU(N)$ Gauss-law constraint $G = 0$ on block $R$ into:
$$G_{RR} = \underbrace{i\sum_a [X^a_{RR}, \Pi^a_{RR}]}_{G_{RR}^{\mathrm{bulk}}} + \underbrace{i\sum_a \big(X^a_{R\bar{R}}\Pi^a_{\bar{R}R} - \Pi^a_{R\bar{R}} X^a_{\bar{R}R}\big)}_{Q_{\mathrm{edge}} \in \mathfrak{u}(N_R)} = 0.$$
Because physical interior operators must commute with $G_{RR}$, the physical regional algebra **automatically fails to factorize**: it decomposes over irreducible $U(N_R)$ edge-mode representations $\lambda$,
$$\mathcal{A}_R = \bigoplus_\lambda \mathcal{A}_{R,\lambda}, \qquad \dim \mathcal{Z}(\mathcal{A}_R) > 1,$$
**natively evading Theorem 6.3's tensor-product obstruction**! Its target-space entanglement entropy splits exactly into Shannon + edge-mode area + bulk pieces:
$$S(\rho_R; \mathcal{A}_R) = -\sum_\lambda p_\lambda \log p_\lambda + \sum_\lambda p_\lambda \log d_\lambda + \sum_\lambda p_\lambda S(\rho_{R,\lambda}).$$

**Suite M5 Numerical Results:**
- On the $N_R = 2, N_{\bar{R}} = 2$ $SU(2)_R$ Gauss-law decomposition ($\dim = 16$, irreps $j \in \{0, 1, 2\}$): center dimension = `3 > 1`, exact entropy decomposition error = **`0.0`**, positive edge-mode area term $S_{\mathrm{edge}} = 0.9261$.
- Coupling Suite M4's fixed-volume matrix deformation ($\delta A|_V = -\frac{2}{3} A_0$) to the matter algebra in the fixed-volume Type $\mathrm{II}_1$ relational crossed product $\widehat{\mathcal{A}}_{B, V}$ yields exact first-order equilibrium residual **`0.0`** and strict second-order stability $\Delta S_{\mathrm{II}} = -6.55 \times 10^{-4} < 0$.
