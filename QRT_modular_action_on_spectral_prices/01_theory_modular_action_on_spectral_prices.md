# Theoretical Analysis: Modular Action on Spectral Resource Prices and Emergent Lorentzian Geometry

> **Work package:** `QRT_modular_action_on_spectral_prices/`  
> **Central question:** Rather than constructing spectral geometry ($C_F(T) = \log_2 F(T)$) and modular geometry ($K_B = -\log\sigma_B$, $\alpha_s(A) = e^{is K_B} A e^{-is K_B}$) separately and trying to equate them post hoc, **how does the modular automorphism group $\alpha_s$ act directly on spectral resource prices $C_F(\alpha_s(T))$?** Which resource prices are preserved, which transform covariantly as reciprocal null scalings, why does this action uniquely force Lorentzian rather than Euclidean signature, and what exact mathematical and physical obstructions restrict it?

---

## 1. Setup: Spectral Resource Prices and Modular Transformations on a Shared Relational System

Consider a quantum relational system consisting of:

1. **A regional algebra net and resource space.** A family of regional observable algebras $\{\mathcal{A}(R)\}$ indexed by regions $R$ (with an underlying spatial graph or lattice in the UV), together with a family of relational resources $T$ (bipartite/multipartite states, channels, or localized excitations) equipped with a physical preorder $\preceq_{\mathcal{P}}$ and an asymptotic spectrum $\Delta(\mathcal{P})$ of monotone multiplicative functionals $F : T \mapsto \mathbb{R}_{>0}$,
   $$F(T \otimes T') = F(T)\,F(T'), \qquad T \preceq_{\mathcal{P}} T' \implies F(T) \le F(T').$$
   Their logarithms define additive **spectral resource prices**:
   $$C_F(T) := \log_2 F(T), \qquad C_F(T \otimes T') = C_F(T) + C_F(T').$$
   On a spatial slice $\Sigma$, pairwise resource costs between localized subsystems define edge lengths $\ell_{ij}$ and a Riemannian spatial metric $h_{ij}$ (positive definite, CAT(0)/geodesic in the continuum IR limit).

2. **An intrinsic statistical modular flow.** Given a faithful reference state $\sigma_B$ on a regional algebra $\mathcal{A}_B$ (in finite dimensions, $\sigma_B > 0$; in the thermodynamic limit, a cyclic-separating vacuum vector $|\Omega\rangle$ with Tomita–Takesaki modular operator $\Delta_B = e^{-K_B}$), the **modular generator**
   $$K_B = -\log \sigma_B$$
   induces an intrinsic one-parameter automorphism group $\alpha_s : \mathcal{A}_B \to \mathcal{A}_B$ (and dual Schrödinger action $\alpha_s^*(T) = e^{-is K_B} T e^{is K_B}$ on states/resources):
   $$\alpha_s(A) = e^{is K_B} A e^{-is K_B}, \qquad s \in \mathbb{R}.$$

The unifying question of this work package is to study the **composite map**
$$s \longmapsto C_F\!\left(\alpha_s^*(T)\right)$$
directly, without postulating a background spacetime metric $g_{\mu\nu}$ in advance.

---

## 2. Structural No-Go and Compatibility Theorems

Before asking when modular flow generates Lorentzian geometry, we must establish when $C_F(\alpha_s^*(T))$ can transform nontrivially and covariantly at all. Two sharp theorems delineate the exact boundary.

### Theorem M-O1 (Unentangled Reference State No-Go)

**Statement.** *Let $\mathcal{H}_B = \bigotimes_{i \in B} \mathcal{H}_i$ be a finite-dimensional multipartite tensor product with a product (unentangled) faithful reference state $\sigma_B = \bigotimes_{i \in B} \sigma_i$. Then for every $s \in \mathbb{R}$:*
1. *The modular flow factorizes into local unitaries:*
   $$U_B(s) = e^{-is K_B} = \bigotimes_{i \in B} e^{is \log \sigma_i} \in \mathrm{LU}(B) \subset \mathrm{SLOCC}(B).$$
2. *Every bare Strassen/SLOCC-monotone spectral point $F$ (and every local-unitary-invariant entanglement price, including all Rényi/von Neumann entropies and pairwise mutual informations $I(i:j)$) is **identically stationary** under modular flow:*
   $$C_F\!\left(\alpha_s^*(T)\right) \equiv C_F(T) \qquad \forall\, s \in \mathbb{R},\; \forall\, T.$$

**Proof.** Since $\sigma_B = \bigotimes_i \sigma_i$ with $\sigma_i > 0$, taking the matrix logarithm gives a strictly 1-local sum $K_B = -\sum_i (\mathbb{I}_{\bar{i}} \otimes \log \sigma_i)$ whose summands pairwise commute. Hence $e^{-is K_B} = \bigotimes_i e^{is \log \sigma_i}$ is a product of invertible local unitaries, so both $\alpha_s^*(T) \preceq_{\mathrm{LU}} T$ and $T \preceq_{\mathrm{LU}} \alpha_s^*(T)$. By monotonicity of $F$ under $\preceq_{\mathrm{LOCC}} \supseteq \preceq_{\mathrm{LU}}$ (and $\preceq_{\mathrm{SLOCC}} \supseteq \preceq_{\mathrm{LU}}$), $F(\alpha_s^*(T)) \le F(T) \le F(\alpha_s^*(T))$, hence $C_F(\alpha_s^*(T)) = C_F(T)$ identically. $\blacksquare$

**Physical implication.** **Spatial entanglement in the reference state $\sigma_B$ is strictly necessary for modular flow to move, stretch, or boost any spectral resource price.** An unentangled vacuum cannot generate time evolution, boosts, or Lorentzian geometry from modular theory.

---

### Theorem M-1 (Fixed-Site Scrambling vs. Algebraic Net Covariance)

**Statement.** *Suppose $\sigma_B$ is spatially entangled across sites so that $K_B$ contains non-commuting multi-site couplings ($K_B \neq \sum_i K_i$). Then:*
1. *(Bare SLOCC obstruction.)* For generic $s \neq 0$, $U_B(s) = e^{-is K_B} \notin \mathrm{SLOCC}(B)$. Consequently, $\alpha_s^*$ does **not** preserve the bare fixed-site tensor product structure $\bigotimes_{i \in B} \mathcal{H}_i$ and does **not** preserve bare SLOCC equivalence classes or fixed-site pairwise entanglement prices $I(i:j)$: entanglement leaks into multi-site correlations across the lattice.
2. *(Net-covariance criterion.)* For a spatial resource price $C_F(R_1, R_2)$ associated with localized subregions $R_1, R_2 \subset B$ (or localized relational excitations $T_{R_1, R_2} \in \mathcal{S}(\mathcal{A}(R_1) \vee \mathcal{A}(R_2))$) to admit a well-defined geometric action $s \mapsto C_F(\alpha_s^*(T_{R_1, R_2}))$, it is **necessary and sufficient** that $\alpha_s$ act as a **covariant net automorphism** on the coarse-grained regional algebra net:
   $$\alpha_s\!\left(\mathcal{A}(R)\right) = \mathcal{A}\!\left(\phi_s(R)\right), \qquad \phi_{s+s'} = \phi_s \circ \phi_{s'},$$
   for a one-parameter family of causal-diamond/region diffeomorphisms $\phi_s$. Under this net-covariance condition:
   - **Intrinsic (internal) resource rank/entanglement prices are strictly invariant:** if $T$ is a bipartite state shared between orthonormal localized modes in $R_1$ and $R_2$, its internal entanglement spectrum (e.g., $S_{\mathrm{pair}} = 1\text{ ebit} = \ln 2$) is **preserved** because $\alpha_s^*$ maps orthonormal localized modes in $(R_1, R_2)$ unitarily to orthonormal localized modes in $(\phi_s(R_1), \phi_s(R_2))$.
   - **Relational separation / geometric resource prices transform by pullback along $\phi_s$:**
     $$C_F\!\left(\alpha_s^*(T_{R_1, R_2})\right) = C_F\!\left(\phi_s(R_1),\, \phi_s(R_2)\right).$$

**Proof.** Part (1) follows immediately from the fact that any Hermitian operator $K_B$ with nonzero multi-site interaction terms generates a 1-parameter subgroup $e^{-is K_B}$ whose Lie algebra element $-iK_B$ lies outside $\bigoplus_i \mathfrak{gl}(\mathcal{H}_i)$, so for small $s \neq 0$ the gate has nonzero entangling power across site bipartitions (verified explicitly in Suite MS1). For Part (2), if $\alpha_s(\mathcal{A}(R)) = \mathcal{A}(\phi_s(R))$, then for any pair of disjoint regions $R_1, R_2$, the restricted isomorphism $\alpha_s : \mathcal{A}(R_1) \vee \mathcal{A}(R_2) \xrightarrow{\sim} \mathcal{A}(\phi_s(R_1)) \vee \mathcal{A}(\phi_s(R_2))$ respects the regional tensor factorization $\mathcal{A}(R_1) \otimes \mathcal{A}(R_2) \xrightarrow{\sim} \mathcal{A}(\phi_s(R_1)) \otimes \mathcal{A}(\phi_s(R_2))$ (in the split-property / Type-I-factorized coarse-grained regime), hence preserves all internal bipartite entanglement invariants between the transported regions while mapping every geometric separation functional of $(R_1, R_2)$ to its value on $(\phi_s(R_1), \phi_s(R_2))$. Conversely, if $\alpha_s(\mathcal{A}(R))$ delocalizes into irreducible multi-region operators not contained in any $\mathcal{A}(\phi_s(R))$, no regional price assignment $C_F(R_1, R_2)$ can remain closed under $\alpha_s$. $\blacksquare$

> **Key conceptual shift for QRT:** Modular flow does **not** preserve fixed lattice labels; it preserves the **co-moving (algebraically transported) regional factorization**. Internal entanglement between transported modes is an invariant (Suite MS2: mode orthonormality preserved to $5.89 \times 10^{-16}$), while the **spatial/causal separation price** between those regions transforms by the geometric pushforward $\phi_s$.

---

## 3. Main Theorem: Modular Eigen-Prices Uniquely Force Lorentzian Signature $(-, +, +, +)$

We now show why the specific functional form of modular scaling—**real reciprocal exponentials** $e^{\pm 2\pi s}$ in the longitudinal plane together with **invariance** on the transverse bifurcation surface—mathematically **forces** a Lorentzian metric and strictly **excludes** Euclidean signature and non-quadratic Finsler deformations.

### Theorem M-2 (Algebraic and Multi-Wedge Finsler Uniqueness of Lorentzian Signature)

**Setup.** Consider a codimension-2 entangling/bifurcation surface $\mathcal{E}$ separating a spatial slice $\Sigma$ (locally $\mathbb{R}^3$ in the IR) into a half-space wedge $W$ and its complement $W'$. Let the local tangent space of spacetime displacements at $\mathcal{E}$ decompose into the transverse bifurcation plane $T\mathcal{E} \cong \mathbb{R}^2$ (coordinates $\Delta y, \Delta z$) equipped with a positive-definite spatial resource metric $h_\perp(\Delta x_\perp, \Delta x_\perp) > 0$, and the two-dimensional normal plane spanned by modular **eigen-price displacements** $(\Delta C_+, \Delta C_-)$ transforming under the wedge modular flow $\phi_s$ as:
$$\Delta C_+(s) = e^{+2\pi s}\,\Delta C_+(0), \qquad \Delta C_-(s) = e^{-2\pi s}\,\Delta C_-(0), \qquad \Delta x_\perp(s) = \Delta x_\perp(0). \tag{M2.1}$$

**Statement.**
1. *(Single-wedge bilinear classification & Euclidean exclusion.)* Let $G$ be any non-degenerate symmetric bilinear form on the 4-dimensional tangent space $V \cong \mathbb{R}^4$ with coordinates $(\Delta C_+, \Delta C_-, \Delta y, \Delta z)$. Then $G$ is invariant under the single-wedge modular boost $B_x(s) = \operatorname{diag}(e^{+2\pi s}, e^{-2\pi s}, 1, 1)$ for all $s \in \mathbb{R}$ **if and only if** $G$ belongs to the 4-dimensional subspace
   $$G(\Delta v, \Delta v) = -\kappa_0\,\Delta C_+ \Delta C_- + h_{\perp, ab}\,\Delta x_\perp^a \Delta x_\perp^b \qquad (\kappa_0 \neq 0,\; h_\perp = h_\perp^T). \tag{M2.2}$$
   Introducing real time/space coordinates via $\Delta C_\pm = \Delta x \pm c\,\Delta t$ (so $\Delta C_+ \Delta C_- = \Delta x^2 - c^2 \Delta t^2$), Eq. (M2.2) takes the **strictly indefinite Lorentzian form**
   $$\mathrm{d}s^2 = \kappa_0\!\left(-c^2\,\mathrm{d}t^2 + \mathrm{d}x^2\right) + h_{\perp, ab}\,\mathrm{d}x_\perp^a \mathrm{d}x_\perp^b \tag{M2.3}$$
   with signature $(-, +, +, +)$ whenever $\kappa_0 > 0$ and $h_\perp \succ 0$. Conversely, **no positive-definite (Euclidean) bilinear form** can be invariant under (M2.1): in particular, $G_{\mathrm{Eucl}} = \mathrm{diag}(1,1,1,1)$ violates invariance under $B_x(s)$ with Frobenius norm
   $$\|B_x(s)^T I_4 B_x(s) - I_4\|_F = 2\sqrt{2}\,|\sinh(2\pi s)|\sqrt{\cosh(4\pi s)} > 0 \quad \forall\, s \neq 0.$$
   (Equivalently, $\operatorname{tr}(B_x(s)^T I_4 B_x(s) - I_4) = 4\sinh^2(2\pi s) > 0$.)

2. *(Multi-wedge uniqueness of 3+1D Minkowski $\eta_{\mu\nu}$.)* Suppose the continuum IR system admits modular wedge flows along three mutually orthogonal spatial directions $(x, y, z)$ sharing a common local speed $c$ (equivalently, generated by the three hyperbolic boost matrices $B_x(s), B_y(s), B_z(s)$ acting on $(c\,\Delta t, \Delta x, \Delta y, \Delta z)$). Then the space of symmetric $4\times 4$ bilinear forms invariant under $\{B_x(s), B_y(s), B_z(s)\}$ is **strictly one-dimensional**:
   $$\ker\bigl(\mathcal{L}_{B_x} \oplus \mathcal{L}_{B_y} \oplus \mathcal{L}_{B_z}\bigr) = \mathbb{R} \cdot \operatorname{diag}(-1, +1, +1, +1). \tag{M2.4}$$
   Up to an overall positive scale factor, the **unique** invariant quadratic geometry is 3+1D Minkowski spacetime $\eta_{\mu\nu} = \operatorname{diag}(-1, +1, +1, +1)$.

3. *(Elimination of non-quadratic Finsler deformations.)* For a **single** wedge $B_x(s)$, non-quadratic homogeneous invariants exist—for example, the $p$-norm Finsler family on the spacelike wedge sector $x^2 > t^2$:
   $$F_p(t, x, y, z) := \Bigl[(x^2 - c^2 t^2)^p + (y^2 + z^2)^p\Bigr]^{1/(2p)}, \qquad p > 0, \tag{M2.5}$$
   which is identically invariant under $B_x(s)$ for every $p > 0$. However, requiring invariance under a second orthogonal wedge boost $B_y(s)$ **uniquely forces $p = 1$**, recovering the quadratic Lorentzian interval $\sqrt{-c^2 t^2 + x^2 + y^2 + z^2}$.

**Proof.**
*(1)* Write $G$ in the null basis $(+, -, y, z)$ with weights $w_+ = +2\pi$, $w_- = -2\pi$, $w_y = w_z = 0$. Under $B_x(s)$, each matrix entry transforms as $(B_x(s)^T G B_x(s))_{IJ} = e^{(w_I + w_J)s} G_{IJ}$. Invariance for all $s \in \mathbb{R}$ forces $G_{IJ} = 0$ whenever $w_I + w_J \neq 0$. The surviving zero-weight pairs are precisely $(+,-)$ (and symmetrically $(-,+)$) plus the $2\times 2$ transverse block $(y,y), (y,z), (z,z)$—a 4-dimensional linear space! Since the $(+,-)$ sub-block is $\begin{pmatrix} 0 & -\kappa_0/2 \\ -\kappa_0/2 & 0 \end{pmatrix}$, its eigenvalues are $\pm \kappa_0/2$, which **always have opposite signs** for any $\kappa_0 \neq 0$. Thus any non-degenerate $B_x$-invariant bilinear form with positive-definite transverse metric $h_\perp \succ 0$ necessarily has Lorentzian signature $(-, +, +, +)$. For the Euclidean identity $I_4$ in $(c\Delta t, \Delta x, \Delta y, \Delta z)$ coordinates, $B_x^T I_4 B_x - I_4$ has upper $2\times 2$ block $\begin{pmatrix} 2\sinh^2\chi & \sinh 2\chi \\ \sinh 2\chi & 2\sinh^2\chi \end{pmatrix}$ ($\chi = 2\pi s$), whose eigenvalues are $e^{\pm 2\chi}-1 \neq 0$ for $\chi \neq 0$.

*(2)* Writing $G$ in $(c\Delta t, \Delta x, \Delta y, \Delta z)$ coordinates, invariance under $B_x(s)$ forces $G_{0x} = G_{0y} = G_{0z} = G_{xy} = G_{xz} = 0$ and $G_{xx} = -G_{00}$. Repeating the identical argument for $B_y(s)$ forces $G_{yz} = 0$ and $G_{yy} = -G_{00}$, and $B_z(s)$ forces $G_{zz} = -G_{00}$. Hence $G = (-G_{00})\operatorname{diag}(-1, +1, +1, +1)$, a 1-dimensional space. (Notice also that the Lie commutators $[K_x, K_y] = -J_z$ automatically generate the full Lorentz group $SO^+(1,3)$!)

*(3)* Differentiating $F_p(B_y(s)\,v)^{2p} = (x^2 - c^2 t(s)^2)^p + (y(s)^2 + z^2)^p$ at $s = 0$ along the generator $\dot{t} = y/c$, $\dot{y} = ct$ yields
$$\left.\frac{\mathrm{d}}{\mathrm{d}s}\right|_{s=0} F_p(B_y(s)\,v)^{2p} = 2p\,c\,t\,y\left[(y^2 + z^2)^{p-1} - (x^2 - c^2 t^2)^{p-1}\right].$$
For this derivative to vanish identically on the open wedge domain $x^2 > c^2 t^2$ with $t, y \neq 0$, we must have $(y^2 + z^2)^{p-1} = (x^2 - c^2 t^2)^{p-1}$ identically, which holds **if and only if $p = 1$**. $\blacksquare$

> **Why this resolves the signature question in QRT:** Purely static spatial resource geometry ($C_F \to \ell_{ij} \to h_{ij}$) is Euclidean and cannot explain the minus sign in $-c^2\mathrm{d}t^2$. Conversely, a compact $SO(2)$ rotation on $(t,x)$ would preserve $+t^2 + x^2$. Modular flow of a spatially entangled vacuum generates **non-compact real reciprocal dilations** $e^{\pm 2\pi s}$ on opposite chiral/null sectors—the exact representation of $SO^+(1,1)$—whose unique bilinear invariant is the **indefinite** product $-\Delta C_+ \Delta C_- = c^2\Delta t^2 - \Delta x^2$.

---

## 4. Exact Finite-Torus Conformal Chord Eigen-Price (Theorem M-3)

To test Theorem M-2 directly on a **finite periodic microscopic lattice** (such as the $L = 128$ connected 3+1D BCC Wilson–Dirac lattice, with zero continuum Bisognano–Wichmann assumptions), we need the exact modular eigen-coordinate for a half-torus wedge $W = (0, L/2)$ on a periodic circle of circumference $L$.

### Theorem M-3 (Exact Half-Torus Conformal Chord Eigen-Price)

**Statement.** *Consider a 1+1D massless relativistic (conformal) chiral sector on a periodic spatial circle $x \in [0, L)$ partitioned into the half-circle wedge $W = (0, L/2)$ and its complement $W' = (L/2, L)$. The continuum modular Hamiltonian on $W$ has local inverse-temperature (modular lapse) profile*
$$\beta_{\mathrm{torus}}(x) = \frac{L}{c}\sin\!\left(\frac{2\pi x}{L}\right) \qquad \left(\beta_{\mathrm{torus}}(x) \xrightarrow{x \ll L} \frac{2\pi x}{c}\right). \tag{M3.1}$$
*Under the chiral modular flow $\dot{x}_\pm(s) = \pm c\,\beta_{\mathrm{torus}}(x_\pm) / (2\pi) \cdot 2\pi = \pm L\sin(2\pi x_\pm / L)$ (with conventional $2\pi$ normalization $\mathrm{d}x_\pm/\mathrm{d}s = \pm L \sin(2\pi x_\pm / L)$):*
1. *The **exact multiplicative modular eigen-price** on $W = (0, L/2)$ is the conformal tangent-chord coordinate:*
   $$C^{\mathrm{chord}}(x) := \frac{L}{\pi}\tan\!\left(\frac{\pi x}{L}\right), \qquad C^{\mathrm{chord}}(x) \xrightarrow{x \ll L} x + \mathcal{O}\!\left(\frac{x^3}{L^2}\right). \tag{M3.2}$$
2. *Along modular flow, right-moving ($\alpha_x = +1$) and left-moving ($\alpha_x = -1$) chiral excitations obey exact reciprocal scaling and null-product invariance for **all** $x \in (0, L/2)$ and **all** $s \in \mathbb{R}$:*
   $$C_+^{\mathrm{chord}}(s) = e^{+2\pi s}\,C_+^{\mathrm{chord}}(0), \qquad C_-^{\mathrm{chord}}(s) = e^{-2\pi s}\,C_-^{\mathrm{chord}}(0), \qquad C_+^{\mathrm{chord}}(s)\,C_-^{\mathrm{chord}}(s) = C_+^{\mathrm{chord}}(0)\,C_-^{\mathrm{chord}}(0). \tag{M3.3}$$
3. *For **any** finite-width chiral wavepacket $|\psi_\pm(s)\rangle$ supported inside $W$, the **geometric-mean chord price** (exponential of the expectation of the additive Lie-group coordinate $\ln C^{\mathrm{chord}}(x)$)*
   $$C_\pm^{\mathrm{geom}}(s) := \exp\!\Bigl(\big\langle \ln C^{\mathrm{chord}}(x) \big\rangle_{\psi_\pm(s)}\Bigr) \tag{M3.4}$$
   *transforms **exactly** as $C_\pm^{\mathrm{geom}}(s) = e^{\pm 2\pi s} C_\pm^{\mathrm{geom}}(0)$ with **zero finite-width Jensen bias**, and for any two-packet chiral Bell pair spanning $(x_1, x_2)$ the bipartite chord separation $\Delta_\pm^{\mathrm{chord}}(s) := C_\pm^{\mathrm{geom}}(x_2(s)) - C_\pm^{\mathrm{geom}}(x_1(s))$ satisfies $\Delta_\pm^{\mathrm{chord}}(s) = e^{\pm 2\pi s}\Delta_\pm^{\mathrm{chord}}(0)$ and $\Delta_+^{\mathrm{chord}}(s)\,\Delta_-^{\mathrm{chord}}(s) = \mathrm{const}$.*

**Proof.** Differentiating $\ln C^{\mathrm{chord}}(x) = \ln(L/\pi) + \ln\tan(\pi x / L)$ along $\mathrm{d}x/\mathrm{d}s = \pm L\sin(2\pi x / L)$ gives:
$$\frac{\mathrm{d}}{\mathrm{d}s}\ln C^{\mathrm{chord}}(x) = \frac{\pi / L}{\sin(\pi x/L)\cos(\pi x/L)}\,\frac{\mathrm{d}x}{\mathrm{d}s} = \frac{2\pi / L}{\sin(2\pi x/L)}\cdot\Bigl(\pm L\sin\frac{2\pi x}{L}\Bigr) = \pm 2\pi.$$
Integrating immediately yields $\ln C_\pm^{\mathrm{chord}}(s) = \ln C_\pm^{\mathrm{chord}}(0) \pm 2\pi s$, i.e., Eq. (M3.3). For any normalized wavepacket density $\rho_s(x) = |\psi_s(x)|^2$ pushed forward by $\phi_s$,
$$\big\langle \ln C^{\mathrm{chord}}(x) \big\rangle_s = \int_0^{L/2} \ln C^{\mathrm{chord}}(\phi_s(x))\,\rho_0(x)\,\mathrm{d}x = \big\langle \ln C^{\mathrm{chord}}(x) \big\rangle_0 \pm 2\pi s,$$
so exponentiating yields $C_\pm^{\mathrm{geom}}(s) = e^{\pm 2\pi s} C_\pm^{\mathrm{geom}}(0)$ identically for arbitrary wavepacket profiles. By linearity of the common factor $e^{\pm 2\pi s}$, differences $\Delta_\pm^{\mathrm{chord}}(s) = C_\pm^{\mathrm{geom}}(x_2(s)) - C_\pm^{\mathrm{geom}}(x_1(s))$ scale identically, preserving $\Delta_+^{\mathrm{chord}}\Delta_-^{\mathrm{chord}}$. $\blacksquare$

---

## 5. Exact Taxonomy of Mathematical and Physical Obstructions

A rigorous assessment must identify not only when modular action produces Lorentzian geometry, but also **precisely where it fails**. Four distinct obstructions govern the regime of validity:

| ID | Obstruction | Exact Mechanism | Empirical Signature (Suites MS1–MS5) |
|---|---|---|---|
| **M-O1** | **Unentangled reference state** ($\sigma_B = \bigotimes_i \sigma_i$) | $e^{-is K_B} \in \mathrm{LU} \subset \mathrm{SLOCC}$; zero action on every spectral price | Suite MS1 ($g=0$): $\max|\Delta I_{01}| = 5.77 \times 10^{-15}$ |
| **M-O2** | **Fixed-site bare-SLOCC scrambling** (generic entangled $K_B$) | $e^{-is K_B} \notin \mathrm{SLOCC}$; breaks fixed-site tensor product unless lifted to covariant regional algebra net $\alpha_s(\mathcal{A}(R)) = \mathcal{A}(\phi_s(R))$ | Suite MS1 ($g=1$): $I_{01}$ drops from $1.386$ to $0.137$, leaking $0.267$ onto $(0,2)$ |
| **M-O3** | **UV lattice cutoff / near-horizon discreteness** ($x_0 \sim a$) | Discrete lattice Wilson dispersion + finite cut distance $x_0 \approx 2a$ break conformal/Bisognano–Wichmann flow as contracting $C_-(s)$ hits $x=0$ | Suite MS5 ($x_0 = 2.0, \sigma = 0.9$): $C_-$ error jumps to $20.17\%$, null product deviates by $11.25\%$ |
| **M-O4** | **Massive / non-conformal chiral mixing** ($m_f x_0 / c_{\mathrm{ir}} \gtrsim 1$) | Bare mass $m_f \beta$ couples $\alpha_x = +1$ and $\alpha_x = -1$ inside $K_W^{\mathrm{BCC}}$ (non-local massive modular kernel); pure null chiral scaling breaks down (though full 3+1D massive boosts still preserve $E^2 - c^2 k_x^2 = m_{\mathrm{eff}}^2$ for positive-energy mass-shell packets!) | Suite MS5 ($m_f = 1.20$): $C_+$ error jumps to $32.33\%$, $C_-$ error to $33.59\%$ |

### Subtlety Distinguishing M-O4 (Chiral Null Scaling vs. Massive Boosts)

Notice a subtle and physically crucial distinction revealed jointly by **Suite MS3** and **Suite MS5**:
- In **Suite MS3**, a massless 3+1D fermion with nonzero transverse momentum $k_y > 0$ behaves inside the $(t, x)$ wedge as a **1+1D massive particle** with effective mass $m_\perp = c_{\mathrm{ir}} k_y$. A chiral spinor ($\alpha_x = \pm 1$) is no longer an eigenstate of the Hamiltonian when $m_\perp > 0$, so pure chiral null scaling $C_\pm(s) = e^{\pm 2\pi s} C_\pm(0)$ mixes left and right movers (as quantified in MS5 for bare mass $m_f > 0$).
- Yet a **positive-energy** wavepacket in the 3+1D wedge (MS3) still obeys the exact **massive Lorentz boost laws**:
  $$E(s) = E(0)\cosh(2\pi s), \qquad k_x(s) = -\frac{E(0)}{c_{\mathrm{ir}}}\sinh(2\pi s), \qquad E(s)^2 - c_{\mathrm{ir}}^2 k_x(s)^2 = c_{\mathrm{ir}}^2 k_y^2 = \mathrm{const}, \qquad x(s) \approx x_0\cosh(2\pi s).$$
  The breakdown in MS5 therefore measures the **loss of pure massless chiral decoupling** (and for large $m_f \sim c_{\mathrm{ir}}/a$, genuine lattice UV non-locality of $K_W^{\mathrm{BCC}}$ when the Compton wavelength $\xi = c_{\mathrm{ir}}/m_f$ approaches the lattice spacing), whereas in the continuum IR regime ($a \ll \xi \ll L$), the modular flow remains a Lorentz boost even for massive fields!

---

## 6. Honest Boundary of What Is Proved vs. What Remains Open

To maintain strict scientific precision:

1. **What IS rigorously proved here:**
   - **Necessity of entanglement (Theorem M-O1)** and **necessity of net covariance over fixed-site SLOCC (Theorem M-1)**.
   - **Exact algebraic and Finsler uniqueness of 3+1D Lorentzian signature $(-, +, +, +)$ (Theorem M-2)** from reciprocal modular eigen-price scaling $C_\pm(s) = e^{\pm 2\pi s} C_\pm(0)$ and multi-wedge consistency.
   - **Exact finite-torus conformal chord eigen-price (Theorem M-3)** and its empirical emergence directly from the raw numerical Peschel modular matrix $K_W^{\mathrm{BCC}} = \log((1 - C_W)/C_W)$ of the 3+1D connected BCC lattice ground state (documented in [02_microscopic_bcc_experiments_and_obstructions.md](file:///c:/Users/Lenovo/Downloads/qc-oai/QRT_modular_action_on_spectral_prices/02_microscopic_bcc_experiments_and_obstructions.md)).

2. **What is NOT yet proved (the remaining foundational gap in QRT):**
   - In MS2 and MS3, the modular operator $K_W^{\mathrm{BCC}}$ is derived microscopically from the BCC ground state without continuum boost assumptions, **but** the spatial eigen-price $C^{\mathrm{chord}}(x)$ is evaluated using the BCC lattice coordinate $x$ (which coincides with spatial geodesic/chord distance on the uniform lattice), rather than being extracted purely operationally from an asymptotic Strassen resource preorder $\preceq_{\mathcal{P}}$ on an unlabeled abstract Hilbert space without graph coordinates.
   - Furthermore, the connected BCC Wilson–Dirac Hamiltonian already possesses an emergent isotropic IR Dirac cone ($c_{\mathrm{ir}} = 4J$), which is *why* its ground-state correlation matrix $C_W$ yields a geometric Bisognano–Wichmann modular operator in the IR. Deriving that IR relativistic vacuum structure from a purely non-geometric relational dynamics—and extending the modular-price correspondence to **interacting** (non-Gaussian) and **curved/backreacting** spacetimes where $K_B$ receives $\mathcal{O}(R)$ curvature corrections—remains the next open frontier.
