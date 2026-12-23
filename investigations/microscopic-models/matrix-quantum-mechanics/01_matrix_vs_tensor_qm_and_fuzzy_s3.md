# 1. Matrix QM vs. Colored Tensor QM and Exact $0 \to 3+1$D Emergence of Fuzzy $S^3_N$

## 1.1 Why Matrix QM (Not Melonic Colored Tensor QM) for $3+1$D QRT

Two families of background-free $0+1$D quantum mechanics exist in quantum gravity:

1. **Colored / Melonic Tensor Quantum Mechanics (Gurau–Witten / Klebanov–Tarnopolsky $O(N)^3$ SYK-like models):**
   - Hamiltonian: $H = g \sum \psi_{a_1 a_2 a_3}\psi_{a_1 b_2 b_3}\psi_{c_1 b_2 c_3}\psi_{c_1 a_2 c_3}$.
   - Advantage: exact large-$N$ melonic Schwinger–Dyson solvability.
   - **Fatal mismatch for $3+1$D QRT:** Its IR dynamics has emergent $0+1$D $\mathrm{SL}(2,\mathbb{R})$ reparameterization symmetry, dual to **$1+1$D Jackiw–Teitelboim ($\mathrm{AdS}_2$) gravity**, not $3+1$D spacetime. Meanwhile, higher-rank Euclidean colored tensor models (rank $D=4$ random tensors) generically exhibit a **branched-polymer phase** (Hausdorff dimension $d_H = 2$, spectral dimension $d_s = 4/3$) rather than a smooth 3D spatial manifold.
2. **$0+1$D Gauged $SU(N)$ Yang–Mills Matrix Quantum Mechanics (BFSS / BMN / Ramgoolam $S^3_N$ / Steinacker IKKT):**
   - Starts purely from $N \times N$ Hermitian matrices $(X^a, \Pi^a)$ ($a = 1, \dots, 4$) and a transverse matrix field $(\Phi, \Pi_\Phi)$ with **zero background spatial manifold** and **zero boundary QFT**:
     $$H = \operatorname{Tr}\!\left(\frac{1}{2}\sum_{a=1}^4 (\Pi^a)^2 - \frac{g^2}{4}\sum_{a<b}[X^a, X^b]^2 + V_{\mathrm{Myers}}(X) + \frac{1}{2}\Pi_\Phi^2 - \frac{g^2}{2}\sum_{a=1}^4 [X^a, \Phi]^2 + H_{\mathrm{HS}}\right),$$
     subject to the exact $0+1$D $SU(N)$ Gauss-law constraint $G = i\sum_a [X^a, \Pi^a] + i[\Phi, \Pi_\Phi] = 0$.
   - Crucially, the Yang–Mills double commutator $-\operatorname{Tr}([X^a, \Phi]^2)$ **dynamically generates a $3$D spatial Laplacian** and a **finite emergent speed of light $c_{\mathrm{eff}}$** directly from $0+1$D matrices!

---

## 1.2 Exact Schwinger-Boson Construction of Fuzzy $S^3_N$ (Zero Spatial Coordinates)

Following Castelino–Lee–Taylor (1998) and Ramgoolam (2001), we construct the fuzzy 3-sphere $S^3_N$ purely algebraically using four bosonic oscillators $(a_1, a_2, b_1, b_2)$ carrying $\operatorname{Spin}(4) \cong SU(2)_L \times SU(2)_R$:
- Define the two irreducible chiral subspaces of total occupation $2m + 1$:
  $$V_+ = \big\{N_a = m+1, \, N_b = m\big\} \cong \left(\frac{m+1}{2}, \frac{m}{2}\right), \qquad V_- = \big\{N_a = m, \, N_b = m+1\big\} \cong \left(\frac{m}{2}, \frac{m+1}{2}\right),$$
  with $\dim V_+ = \dim V_- = (m+1)(m+2)$ and total matrix dimension $N = 2(m+1)(m+2)$ (for $m = 2$, $N = 24$).
- Using $\sigma^a = (-i\tau^1, -i\tau^2, -i\tau^3, I_2)$, define the four $N \times N$ Hermitian matrices:
  $$X^a = \frac{R}{\sqrt{2(m+1)(m+2)}} \begin{pmatrix} 0 & A^a \\ (A^a)^\dagger & 0 \end{pmatrix}, \qquad A^a := a^\dagger \sigma^a b : V_- \to V_+.$$

### Exact Algebraic Identities (Theorem M1)

1. **Exact 3-Sphere Radius Identity:** By the Pauli completeness relation $\sum_{a=1}^4 \sigma^a_{\alpha\beta}\bar{\sigma}^a_{\gamma\delta} = 2\delta_{\alpha\delta}\delta_{\beta\gamma}$,
   $$\sum_{a=1}^4 A^a (A^a)^\dagger = 2 N_a (N_b + 2)\big|_{V_+} = 2(m+1)(m+2) I_{V_+} \implies \sum_{a=1}^4 (X^a)^2 = R^2 I_N.$$
2. **Exact Elimination of Extra $S^2$-Fiber Modes (Achieving True Scale-Separated 3+1D!):**
   On $\operatorname{End}(V_+)$, the full matrix space decomposes into $SU(2)_L \times SU(2)_R$ irreps $(j_L, j_R)$. The $j_L \neq j_R$ modes are internal $S^2$-fiber higher-spin modes (the matrix analogue of ABJM's KK tower). However, unlike ABJM, these modes are **cleanly distinguished by a purely $0+1$D algebraic Casimir operator** built solely from $J^{ab} \propto i[X^a, X^b]$:
   $$\mathcal{D}_{LR}(\Phi) := \big(\operatorname{ad}\vec{L}^2 - \operatorname{ad}\vec{R}^2\big)\Phi = \big[j_L(j_L + 1) - j_R(j_R + 1)\big]\Phi.$$
   Adding the $SU(N)$-invariant trace penalty $H_{\mathrm{HS}} = \frac{M_{\mathrm{HS}}^2}{2}\operatorname{Tr}(\Phi\,\mathcal{D}_{LR}^2\Phi)$ gaps out every $j_L \neq j_R$ mode at scale $M_{\mathrm{HS}}$.

   > **Audit Correction (2026-12-01):** On the full space $\operatorname{End}(V_+ \oplus V_-)$, the four blocks $\operatorname{End}(V_+)$, $\operatorname{Hom}(V_-, V_+)$, $\operatorname{Hom}(V_+, V_-)$, and $\operatorname{End}(V_-)$ contain $35 + 56 + 56 + 35 = 182$ modes in $\ker(\mathcal{D}_{LR})$ at $m = 2$ — i.e., **two degenerate chiral copies** of the 91-mode scalar tower ($\ell = 0, \dots, 2m+1$). Note that the ordinary chirality grading $\Phi = \gamma_5 \Phi \gamma_5$ (with $\gamma_5 = \operatorname{diag}(+I_{V_+}, -I_{V_-})$) deletes both off-diagonal blocks and retains only $35 + 35 = 70$ even modes! Instead, the exact $\mathbb{Z}_2$ **oscillator-swap parity involution**
   > $$P_{\mathrm{LR}} = \begin{pmatrix} 0 & U_{\mathrm{swap}} \\ U_{\mathrm{swap}}^\dagger & 0 \end{pmatrix}, \qquad U_{\mathrm{swap}}|n_a, n_b\rangle_- = |n_b, n_a\rangle_+ \quad (a_\alpha \leftrightarrow b_\alpha, \; P_{\mathrm{LR}}^2 = I),$$
   > commutes with $\Box_{SO(4)} = \operatorname{ad}\vec{L}^2 + \operatorname{ad}\vec{R}^2$ (verified numerically to `1.53e-14`) and $\mathcal{D}_{LR}^2$, locks $M_{--} = U_{\mathrm{swap}}^\dagger M_{++} U_{\mathrm{swap}}$ and $M_{-+} = U_{\mathrm{swap}}^\dagger M_{+-} U_{\mathrm{swap}}$, and projects $\ker(\mathcal{D}_{LR})$ (`182` modes) onto **strictly `91` modes** (`35` even + `56` odd) with exact $\Box_{SO(4)}$ eigenvalues $\frac{1}{2}\ell(\ell+2) \in \{0, 1.5, 4.0, 7.5, 12.0, 17.5\}$ and exact degeneracies $(\ell+1)^2 \in \{1, 4, 9, 16, 25, 36\}$. (Note that $P_{\mathrm{LR}}$ is an $O(4)$ reflection swapping $SU(2)_L \leftrightarrow SU(2)_R$, while the full $SO(4)$-covariant single-tower subspace is spanned by symmetric polynomials in $X^1, \dots, X^4$.)
3. **Exact $3+1$D Relativistic Dispersion Relation from $0+1$D Matrices:**
   - Under the bare double-commutator Laplacian $\Box_X(\Phi) = \sum_{a=1}^4 [X^a, [X^a, \Phi]]$, all even scalar harmonics ($\ell = 0, 2, \dots, 2m$) have exact eigenvalues $\frac{R^2}{2(m+1)(m+2)}\ell(\ell+2)$ (while bare $\Box_X$ gives odd chiral-flipped harmonics like $X^1$ Ramgoolam's exact chiral mass shift $+2R^2$).
   - Under the exact $SO(4)$ Casimir matrix Laplacian $\Box_{SO(4)}(\Phi) := \operatorname{ad}\vec{L}^2(\Phi) + \operatorname{ad}\vec{R}^2(\Phi)$ (constructed purely from $[X^a, X^b]$!), **every** scalar harmonic — both even ($\ell = 0, 2, \dots, 2m$) and odd ($\ell = 1, 3, \dots, 2m+1$) — has the **exact continuum $S^3$ Laplace–Beltrami eigenvalue** $\frac{1}{2}\ell(\ell + 2)$!
   - With conformal mass term $m_0^2 = c_{\mathrm{eff}}^2 / R^2$, the $0+1$D matrix Hamiltonian $H_{\mathrm{fluct}}[\Phi] = \frac{1}{2}\operatorname{Tr}(\Pi_\Phi^2 + \frac{c_{\mathrm{eff}}^2}{R^2}\Phi(2\Box_{SO(4)} + 1)\Phi)$ yields the **exact $3+1$D relativistic dispersion relation**:
     $$\omega_\ell = \frac{c_{\mathrm{eff}}}{R}\sqrt{\ell(\ell + 2) + 1} = \frac{c_{\mathrm{eff}}}{R}(\ell + 1) \xrightarrow{\text{local } \ell \gg 1} c_{\mathrm{eff}}\,\|\vec{k}\|_2,$$
     automatically UV-complete and UV-finite with exact cutoff $\ell_{\max} = 2m + 1$!

### Numerical Verification (Suite M1, $m = 2, N = 24$)

From [`data/verification_results_matrix_qm.json`](data/verification_results_matrix_qm.json):
- Radius identity error $\|\sum_a (X^a)^2 - R^2 I_{24}\|$: `1.90e-15`.
- $\mathfrak{so}(4) = \mathfrak{su}(2)_L \oplus \mathfrak{su}(2)_R$ commutator error: `2.18e-15`.
- Total scalar harmonics ($j_L = j_R$, $\ell = 0, \dots, 5$): `35` even + `56` odd = `91` = $\sum_{\ell=0}^5 (\ell+1)^2$.
- Bare $\Box_X$ even spectrum error vs. $\frac{1}{24}\ell(\ell+2)$: `1.20e-14`.
- Casimir matrix Laplacian $\Box_{SO(4)}$ error vs. $\frac{1}{2}\ell(\ell+2)$: **`2.84e-14` (even)** and **`7.46e-14` (odd)**.
