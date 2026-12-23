# 2. Pillar I: Global CAT(0) Genuine Spectrality of $\mathbb{H}^3$ and the $\mathrm{CFT}_3$ Kinematic-Space Crofton Mechanism

## 2.1 Why $\mathbb{H}^3$ Is Uniquely Suited to Strassen's Asymptotic Spectrum

In [`01_spectral_selection_and_propagation_metric.md`](../QRT_postulate_gap_solutions/01_spectral_selection_and_propagation_metric.md) (Theorem 1.3), we proved the **Curvature–Spectrality Dichotomy**: on a smooth Riemannian manifold of sectional curvature $K$, the CAT(0) four-point defect of a geodesic square of radius $r$ is
$$\Delta_{\mathrm{CAT}(0)}(r) = \frac{4}{3} K r^4 + O(r^6).$$
Consequently, positively curved spaces ($K > 0$, such as de Sitter slices $S^3$) violate the necessary four-point CAT(0) condition of every genuine spectral point globally.

By contrast, a constant-time slice of vacuum $\mathrm{AdS}_4$ is **three-dimensional hyperbolic space $\mathbb{H}^3$** of constant negative curvature $K = -1/L_{\mathrm{AdS}}^2 < 0$. Because $\mathbb{H}^3$ is a complete, simply connected Cartan–Hadamard manifold ($K < 0$ everywhere), it is **globally CAT(0)**:
- Every quadruple of bulk points $(A, B, C, D) \in (\mathbb{H}^3)^4$ at *arbitrary* separation obeys $d(A,C)^2 + d(B,D)^2 \le d(A,B)^2 + d(B,C)^2 + d(C,D)^2 + d(D,A)^2$ strictly!
- In **Suite H1** (`verify_3plus1D_uv_realization.py`), testing 1,000 random quadruples in $\mathbb{H}^3$ up to $r = 3 L_{\mathrm{AdS}}$ gives `max_violation = -0.06762 < 0`.
- Thus, unlike de Sitter space, the unperturbed $\mathrm{AdS}_4$ spatial slice admits **global** CAT(0) spectral compatibility, while positive-energy bulk matter perturbations ($\delta R^{(3)} = 16\pi G_N \delta \rho > 0$) locally drive the curvature upward and are faithfully tracked by glued local simplex charts!

---

## 2.2 Solving QRT Section 5.3's Open Problem: The $\mathrm{CFT}_3$ Kinematic-Space Crofton Formula

In QRT Section 5.3 (pp. 14–15) and `WPX2` (Q1–Q2), the authors observed that Kubota's projection formula for the 3D intrinsic volume (mean width)
$$V_1(\mathrm{conv}\,S) = 2 \int_{S^2} W_{\mathbf{n}}(S)\,\frac{\mathrm{d}\Omega}{4\pi}$$
directly turns Regge curvature into an alternating sum of multipartite resource prices—**yet** concluded:
> *"a physical three-dimensional mechanism implementing the projections and a compulsory isotropic average is not known."*

**$\mathrm{AdS}_4 / \mathrm{CFT}_3$ supplies this exact physical mechanism microscopically.**

### Theorem H1 (Exact $\mathrm{CFT}_3$ Kinematic-Space Crofton Reconstruction in $\mathbb{H}^3$)

Represent $\mathbb{H}^3$ (setting $L_{\mathrm{AdS}} = 1$) as the upper hyperboloid $\{X \in \mathbb{R}^{3,1} : X \cdot X = -1, \, X^0 > 0\}$ with signature $(-,+,+,+)$. Every circular disk $D \subset \partial\mathrm{AdS}_4$ defines a Ryu–Takayanagi (RT) minimal surface $H_D \subset \mathbb{H}^3$, which is an oriented totally geodesic 2-plane uniquely parameterized by its unit spacelike normal $N \in \mathrm{dS}_3 = \{N \in \mathbb{R}^{3,1} : N \cdot N = +1\}$:
$$H(N) = \{ X \in \mathbb{H}^3 : X \cdot N = 0 \}, \qquad N = (\sinh\rho, \, \cosh\rho\,\hat{u}), \quad \rho \in \mathbb{R}, \; \hat{u} \in S^2.$$
Equip $\mathrm{dS}_3$ (the **kinematic space** of $\mathrm{CFT}_3$ disk entanglement cuts, Czech–Lamprou–McCandlish–Sully 2015) with the **unique $SO_0(3,1)$-invariant (conformal-invariant!) Crofton measure** induced by the second variation of $\mathrm{CFT}_3$ entanglement entropy:
$$\mathrm{d}\mu_{\mathrm{kin}}(N) := \frac{1}{2\pi} \cosh^2\rho \, \mathrm{d}\rho \, \mathrm{d}\Omega_2(\hat{u}).$$
Define the **microscopic kinematic cut-price** of any finite bulk subset $S \subset \mathbb{H}^3$ to be the Crofton measure of $\mathrm{CFT}_3$ RT entanglement cuts separating $S$:
$$\Phi_{\mathrm{kin}}(S) := \int_{\mathrm{dS}_3} \mathbf{1}\big\{H(N) \text{ splits } S\big\} \, \mathrm{d}\mu_{\mathrm{kin}}(N) = \int_{\mathrm{dS}_3} \mathbf{1}\big\{H(N) \cap \mathrm{conv}_{\mathbb{H}^3}(S) \neq \emptyset\big\} \, \mathrm{d}\mu_{\mathrm{kin}}(N).$$
Then **exact to all orders in $L_{\mathrm{AdS}}$**:
1. **(Pair Prices = Exact Bulk Geodesic Lengths):** For any two bulk points $X_0, X_1 \in \mathbb{H}^3$,
   $$\Phi_{\mathrm{kin}}(\{X_0, X_1\}) = d_{\mathbb{H}^3}(X_0, X_1).$$
2. **(Triangle Prices = Exact Half-Perimeters):** For any geodesic triangle $f \subset \mathbb{H}^3$,
   $$\Phi_{\mathrm{kin}}(f) = \frac{1}{2}\big(l_{01} + l_{12} + l_{20}\big).$$
3. **(Polytope & Ball Prices = Exact Hyperbolic Intrinsic Volume):** For any compact geodesic convex body $P \subset \mathbb{H}^3$ (and in particular any bulk tetrahedron $T$ with edges $l_e$ and interior dihedral angles $\theta_e$),
   $$\Phi_{\mathrm{kin}}(P) = \frac{1}{2\pi} \int_{\partial P} H_{\mathrm{mean}} \, \mathrm{d}A - \frac{1}{\pi L_{\mathrm{AdS}}^2} \mathrm{Vol}_{\mathbb{H}^3}(P) = \underbrace{\frac{1}{2\pi} \sum_{e \subset T} l_e(\pi - \theta_e)}_{V_1^{\mathrm{ext}}(T)} - \frac{1}{\pi L_{\mathrm{AdS}}^2}\mathrm{Vol}_{\mathbb{H}^3}(T).$$
4. **(Sub-AdS Limit = Exact Euclidean Kubota Intrinsic Volume $V_1$):** For any bulk subset $S$ of diameter $\ell \ll L_{\mathrm{AdS}}$, $\mathrm{Vol}_{\mathbb{H}^3}(\mathrm{conv}\,S) / L_{\mathrm{AdS}}^2 = O(\ell^3 / L_{\mathrm{AdS}}^2)$, so
   $$\Phi_{\mathrm{kin}}(S) = V_1(\mathrm{conv}\,S) \Big(1 + O\!\big(\ell^2 / L_{\mathrm{AdS}}^2\big)\Big).$$

### Proof of Part (1) (Exact Cancellation of Logarithmic Terms)

By $SO_0(3,1)$ invariance, place $X_0 = (1, 0, 0, 0)$ and $X_1 = (\cosh l, \sinh l, 0, 0)$. Then $X_0 \cdot N = -\sinh\rho$ and $X_1 \cdot N = -\cosh l \sinh\rho + \sinh l \cosh\rho \cos\theta$. The oriented condition $X_0 \cdot N < 0 < X_1 \cdot N$ holds iff $\cos\theta > 0$ and $0 < \rho < \operatorname{arctanh}(\tanh l \cos\theta)$. Integrating $\cosh^2\rho$ over $\rho$ gives $F(\rho_{\max}) = \frac{1}{2}(\rho_{\max} + \sinh\rho_{\max}\cosh\rho_{\max})$. Putting $t = \cos\theta \in [0, 1]$ and $a = \tanh l$:
$$\int_0^1 \frac{1}{2}\left(\operatorname{arctanh}(a t) + \frac{a t}{1 - a^2 t^2}\right)\mathrm{d}t = \frac{1}{2}\left[\operatorname{arctanh}(a) + \frac{\ln(1-a^2)}{2a}\right] - \frac{\ln(1-a^2)}{4a} = \frac{1}{2}\operatorname{arctanh}(a) = \frac{l}{2}.$$
Multiplying by $2\pi$ (azimuthal $\phi$), by $2$ (both orientations $N$ and $-N$), and dividing by $2\pi$ yields $\Phi_{\mathrm{kin}}(\{X_0, X_1\}) = l = d_{\mathbb{H}^3}(X_0, X_1)$ identically. Part (2) follows immediately because every plane hitting a convex geodesic triangle intersects exactly two of its three edges. Part (3) is Santalo's hyperbolic Crofton–Gauss–Bonnet formula (*Integral Geometry*, Ch. 17.4), checked analytically on a geodesic ball $B_r$:
$$\Phi_{\mathrm{kin}}(B_r) = \frac{4\pi}{2\pi}\int_{-r}^r \cosh^2\rho\,\mathrm{d}\rho = 2(r + \sinh r\cosh r) = 4\sinh r\cosh r - 2(\sinh r\cosh r - r) = \frac{1}{2\pi}\int_{\partial B_r} H\,\mathrm{d}A - \frac{1}{\pi}\mathrm{Vol}_{\mathbb{H}^3}(B_r). \quad \square$$

---

## 2.3 Connection to Bit Threads, Random Tensor Networks, and Genuine Spectrality

Why is $\Phi_{\mathrm{kin}}$ a **physical quantum resource cost** rather than a purely geometric integral?
1. Each RT surface $H(N)$ is an actual **bipartite entanglement cut** of the microscopic $\mathrm{CFT}_3$ vacuum $|0\rangle_{\mathrm{ABJM}}$, whose entanglement capacity is $\frac{\mathrm{Area}(H(N))}{4\hbar G_N}$ (distillable ebits / Freedman–Headrick bit threads!).
2. The measure $\mathrm{d}\mu_{\mathrm{kin}}(N)$ is **compulsorily fixed** by the microscopic $\mathrm{CFT}_3$ conformal symmetry $SO_0(3,1)$ acting on the vacuum (via the Crofton form $\omega_{\mathrm{Crofton}} = \frac{\partial^2 S_{\mathrm{CFT}}}{\partial R_1 \partial R_2}$ of differential entropy / hole-ography).
3. In the discrete **3D Hyperbolic Random Tensor Network (RTN)** representation of $\mathrm{AdS}_4/\mathrm{CFT}_3$ (Hayden–Nezami–Qi–Thomas–Walter–Yang 2016), each bulk simplex $\sigma$ has bond dimensions $\chi_f = e^{\eta a_f}$ encoding the microscopic $\mathrm{CFT}_3$ entanglement across faces, and Theorem 1.2's SIE/max-flow–min-cut duality guarantees that asymptotic shared-label conversion costs reproduce the exact bulk geodesic metric $d_{\mathbb{H}^3}$.
4. On every local sub-AdS simplex ($\ell \ll L_{\mathrm{AdS}}$), the resulting Euclidean $V_1(\mathrm{conv}\,S)$ prices are **guaranteed to admit a genuine asymptotic spectral point** in $\mathrm{Sp}(\mathcal{S})$ by OpenAI (2026, Thm. 1.1)!

### Numerical Verification (Suite H1)

From [`data/verification_results_3plus1D.json`](data/verification_results_3plus1D.json):
- **Global CAT(0) across 1,000 random $\mathbb{H}^3$ quadruples ($r \le 3L$):** `max_violation = -0.06762` (strictly CAT(0)).
- **Geodesic segments ($l = 0.2, 0.75, 1.5, 2.5$):** exact Crofton integral error $\le$ `8.88e-16`.
- **Geodesic balls ($r = 0.1, 0.5, 1.0, 1.8$):** exact match to $V_1^{\mathrm{ext}} - \mathrm{Vol}/\pi$ with error $\le$ `3.55e-15`.
- **Regular hyperbolic tetrahedron ($r = 0.6$, $l_e = 0.99775$, $\theta_e = 1.18373$ rad):**
  - Analytic formula $V_1^{\mathrm{ext}}(T) - \mathrm{Vol}_{\mathbb{H}^3}(T)/\pi = 1.8367382$,
  - Direct 2D numerical $\mathrm{CFT}_3$ Crofton integral over $\mathrm{dS}_3$: `1.8367203` (`abs_error = 1.80e-5`, limited solely by angular quadrature resolution across the tetrahedron's sharp edges).
