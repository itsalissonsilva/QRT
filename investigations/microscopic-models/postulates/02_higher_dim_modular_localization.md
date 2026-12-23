# Solution to Problem 2: Deriving the Round Lorentz Cone and Higher-Dimensional Modular Localization ($d > 1$)

## 1. Diagnosis of the Gap in QRT

In Section 4.5 and Appendix C of QRT (and audited in `WP-M2`), relativistic modular localization works cleanly in $d = 1$ spatial dimension ($1+1$D) because the positive quadrant $\mathbb{R}_+^2$ of two commuting half-sided modular inclusions (HSMIs) is linearly equivalent to the $1+1$D forward light cone. In $d > 1$ spatial dimensions ($2+1$D and $3+1$D), three severe obstacles appeared:

1. **The Orthant Obstruction:** Taking $d+1$ independent commuting HSMIs yields the polyhedral orthant $\mathbb{R}_+^{d+1}$, whose flat boundary faces make it linearly inequivalent to the round Lorentz cone $V_+^{(d,1)} = \{(E, \vec{p}) : E \ge \|\vec{p}\|_2\}$. Previous analysis (`WP-M2`, Q15–Q16; QRT Appendix C, p. 29) concluded that excluding the orthant requires *assuming* a quadratic form $h$ and a transitive rotational symmetry group $SO(d)$ going beyond spectral compatibility.
2. **Unmotivated Higher-Dimensional Cross-Relations:** Algebraic reconstruction theorems in $d \ge 2$ (Wiesbrock 1997, 1998; Kähler–Wiesbrock 2001; Buchholz et al. 2000) require **half-sided modular intersections** ($\pm$-HSMI) and specific algebraic cross-relations among modular groups that appeared to encode Minkowski wedge geometry by hand.
3. **The Bisognano–Wichmann Gap:** Even given Poincaré covariance with positive energy, a net can carry a covariant representation violating the Bisognano–Wichmann property (Brunetti–Guido–Longo 1993; Morinelli 2018).

We resolve **Obstacle 1 unconditionally** using QRT's own genuine spectral structure (Theorem 2.1), and resolve **Obstacles 2 and 3** by deriving half-sided modular intersections, exact $\mathfrak{iso}(d,1)$ Poincaré closure, and Bisognano–Wichmann from a single information-theoretic relational gluing law: the **Null-Cut Markov Valuation** (Theorem 2.2).

---

## 2. Theorem 2.1: CAT(0) Spectral Rigidity Forces the Round Lorentz Cone Without Rotational Symmetry

The key insight missed in prior QRT analyses is that Strassen's genuine spectrality on a translation-invariant spatial slice $\Sigma \cong \mathbb{R}^d$ is **already strong enough to force a Euclidean inner product**, with **zero $SO(d)$ rotational symmetry assumed**.

### Theorem 2.1 (CAT(0) Parallelogram Collapse & Lorentz Cone Selection)

Let $V \cong \mathbb{R}^{d+1}$ ($d \ge 1$) be an operational translation space equipped with a clock functional $\tau: V \to \mathbb{R}$ and rest vector $e \in V$ ($\tau(e) = 1$), so $V = \mathbb{R}e \oplus \Sigma$ with $\Sigma = \ker \tau \cong \mathbb{R}^d$. Suppose:
1. **(Translation-Invariant Genuine Spectral Length Metric):** On the spatial slice $\Sigma$, the calibrated pair resource prices $d(x, y) = c \log_2 F(D_{xy}(2))$ arise from a genuine spectral point $F \in \mathrm{Sp}(\mathcal{S})$ and form a translation-invariant length metric $d(x, y) = \|x - y\|$ (inducing the standard vector topology on $\Sigma$).
2. **(Dynamical Propagation–Resource Identification, Theorem 1.2):** The causal reachability cone $C \subset V$ is determined by propagation time relative to the resource metric:
   $$v = t e + x \in C \quad \Longleftrightarrow \quad t \ge c_{\mathrm{light}}^{-1} \, d(0, x) = c_{\mathrm{light}}^{-1} \|x\|.$$

**Then (without assuming $SO(d)$ rotational invariance, isotropy, or any quadratic form):**
1. The norm $\|\cdot\|$ on $\Sigma$ satisfies the exact **parallelogram law**:
   $$\|u + v\|^2 + \|u - v\|^2 = 2\|u\|^2 + 2\|v\|^2 \qquad \forall u, v \in \Sigma.$$
2. By the Jordan–von Neumann theorem, there exists a unique positive-definite inner product $h(\cdot, \cdot)$ on $\Sigma$ such that $\|x\| = \sqrt{h(x, x)}$.
3. Every non-Euclidean norm ($\ell^p$ for all $p \neq 2$, all polyhedral norms, and every asymmetric simplex gauge arising from an orthant $\mathbb{R}_+^{d+1}$) is **strictly excluded**.
4. The causal cone $C = \{t e + x : t \ge 0, \, h(x, x) \le c_{\mathrm{light}}^2 t^2\}$ is **automatically a round Lorentz cone** linearly isomorphic to $V_+^{(d,1)}$ (and self-dual with respect to the Lorentzian metric $g = -c_{\mathrm{light}}^2 d\tau^2 + h$).

### Proof

Because $d(x, y) = \|x - y\|$ is a translation-invariant length metric on $\mathbb{R}^d$ (hence homogeneous of degree 1: $\| \lambda x \| = |\lambda| \|x\|$, and symmetric since $D_{xy}(2) = D_{yx}(2)$) arising from a genuine spectral point $F \in \mathrm{Sp}(\mathcal{S})$, OpenAI (2026, Cor. 3.4 & Thm. 4.3; QRT Appendix A eq. 55) guarantees that every quadruple $(A, B, C, D) \in \Sigma^4$ obeys the CAT(0) four-point inequality:
$$d(A, C)^2 + d(B, D)^2 \le d(A, B)^2 + d(B, C)^2 + d(C, D)^2 + d(D, A)^2.$$
For arbitrary $u, v \in \Sigma$, set $(A, B, C, D) = (u, u + v, v, 0)$. Then:
- $d(A, C) = \|u - v\|$, $d(B, D) = \|u + v\|$,
- $d(A, B) = \|v\|$, $d(B, C) = \|u\|$, $d(C, D) = \|v\|$, $d(D, A) = \|u\|$.

Substituting into the CAT(0) inequality yields the upper parallelogram bound:
$$\|u - v\|^2 + \|u + v\|^2 \le 2\|u\|^2 + 2\|v\|^2 \qquad \forall u, v \in \Sigma.$$
Now replace $(u, v)$ by $\big(\frac{u+v}{2}, \frac{u-v}{2}\big)$ in this exact inequality. Using homogeneity of the length norm:
$$\|v\|^2 + \|u\|^2 \le 2\left\|\frac{u+v}{2}\right\|^2 + 2\left\|\frac{u-v}{2}\right\|^2 = \frac{1}{2}\big(\|u+v\|^2 + \|u-v\|^2\big),$$
which yields the reverse inequality:
$$2\|u\|^2 + 2\|v\|^2 \le \|u + v\|^2 + \|u - v\|^2 \qquad \forall u, v \in \Sigma.$$
Combining both inequalities gives the exact parallelogram identity $\|u + v\|^2 + \|u - v\|^2 = 2\|u\|^2 + 2\|v\|^2$. By the Jordan–von Neumann theorem (1935), $h(u, v) := \frac{1}{4}(\|u+v\|^2 - \|u-v\|^2)$ is a positive-definite inner product with $\|x\|^2 = h(x, x)$. Finally, an orthant $\mathbb{R}_+^{d+1}$ ($d \ge 2$) has a simplex cross-section whose gauge is asymmetric (violating $D_{xy}(2) = D_{yx}(2)$), and its symmetrized $\ell^1$ or $\ell^\infty$ norms violate the parallelogram law; hence only the round Lorentz cone $C = \{t e + x : t \ge 0, \, h(x, x) \le c_{\mathrm{light}}^2 t^2\}$ survives. $\square$

### Numerical Verification (Suite 2A)

In [`code/verify_all_theorems.py`](code/verify_all_theorems.py) (`suite_2a_cat0_parallelogram_collapse`), testing $\ell^p$ norms on $\mathbb{R}^3$ against the CAT(0) four-point bound yields:
- $\ell^1$: max violation `4.0000` (excluded)
- $\ell^{1.5}$: max violation `1.0397` (excluded)
- $\ell^3$: max violation `0.4126` (excluded)
- $\ell^\infty$: max violation `1.0000` (excluded)
- $\ell^2$ (Euclidean): max violation `8.88e-16` (`1.42e-14` over 500 random vector pairs in $\mathbb{R}^4$).

---

## 3. Theorem 2.2: Deriving Modular Intersections, $\mathfrak{iso}(d,1)$, and Bisognano–Wichmann from Null-Cut Markov Gluing

Having derived the round Lorentz cone $V_+^{(d,1)}$ purely from spectral CAT(0) rigidity (Theorem 2.1), every unit spatial direction $\hat{n} \in S^{d-1}$ (with respect to the spectral inner product $h$) defines an operational **wedge** $W(\hat{n}) = D(\{x \in \Sigma : h(\hat{n}, x) > 0\})$ bounded by the future null hyperplane $\mathcal{N}(\hat{n}) = \{x^\mu : t = h(\hat{n}, \vec{x})\}$, ruled by null rays parameterized by $(x^+, x_\perp) \in \mathbb{R} \times \mathbb{R}^{d-1}$.

In $1+1$D, Theorem 4.3 of QRT reduced operational–modular equivalence to a single gluing condition (**interval completeness**). What is its exact higher-dimensional generalization on a null hyperplane $\mathcal{N}(\hat{n})$?

### Definition (Null-Cut Markov Valuation Law)

For any cut function $\gamma: \mathbb{R}^{d-1} \to \mathbb{R}$, let $W_\gamma = \{x \in \mathcal{N}(\hat{n}) : x^+ > \gamma(x_\perp)\}''$ be the causal domain of dependence of the upper null sheet above $\gamma$, with accessible algebra $\mathcal{A}(W_\gamma)$ and full modular Hamiltonian $K_\gamma = -\log \Delta_{W_\gamma}$ in the reference state $\Omega$.

The system satisfies the **Null-Cut Markov Valuation Law** if for every pair of cuts $\gamma_1, \gamma_2$ on a common null hyperplane $\mathcal{N}(\hat{n})$ (writing $\gamma_1 \vee \gamma_2 = \max(\gamma_1, \gamma_2)$ for $W_{\gamma_1} \cap W_{\gamma_2}$ and $\gamma_1 \wedge \gamma_2 = \min(\gamma_1, \gamma_2)$ for $W_{\gamma_1} \cup W_{\gamma_2}$):
$$K_{\gamma_1 \vee \gamma_2} + K_{\gamma_1 \wedge \gamma_2} = K_{\gamma_1} + K_{\gamma_2}$$
(on a common dense domain of finite-energy states; equivalently, vanishing conditional mutual information $I(W_{\gamma_1} \setminus W_{\gamma_2} : W_{\gamma_2} \setminus W_{\gamma_1} \,|\, W_{\gamma_1} \cap W_{\gamma_2}) = 0$, the exact operator-algebraic Markov property of Casini–Teste–Torroba 2017).

### Theorem 2.2 (Emergence of Higher-Dimensional Modular Localization from Null-Cut Markov Gluing)

Let $R \mapsto \mathcal{A}(R)$ be a translation-covariant net of von Neumann algebras in $d+1$ dimensions ($d \ge 2$) whose translation group $U(a)$ has joint spectrum in the spectral Lorentz cone $\overline{V_+^{(d,1)}}$ (Theorem 2.1), with cyclic-separating vacuum $\Omega$ for wedges and null-cut intersections, Haag intersection duality $\mathcal{A}(W_1 \cap W_2) = \mathcal{A}(W_1) \cap \mathcal{A}(W_2)$, and the **Null-Cut Markov Valuation Law**. Then:

1. **(Exact Transverse Ray Additivity — Lattice Valuation Theorem):** On any discrete transverse partition $\{1, \dots, M\}$ of $\mathbb{R}^{d-1}$, the valuation law $K(\gamma \vee \gamma') + K(\gamma \wedge \gamma') = K(\gamma) + K(\gamma')$ holds for all $\gamma, \gamma' \in \mathbb{R}^M$ if and only if $K(\gamma)$ decomposes additively across individual null rays with zero cross-ray interaction:
   $$K(\gamma) - K(0) = \sum_{a=1}^M \mathcal{F}_a(\gamma_a), \qquad \mathcal{F}_a(s) := K(s e_a) - K(0).$$
   In the continuum (under transverse continuity / distribution regularity on the finite-energy domain), $K_\gamma - K_0 = \int_{\mathbb{R}^{d-1}} d^{d-1}x_\perp \, \mathcal{F}_{x_\perp}(\gamma(x_\perp))$.
2. **(Linearity and ANEC Positivity along Null Rays):** Under null-translation covariance $U(a\ell_+) W_\gamma U(-a\ell_+) = W_{\gamma + a}$ ($P_+ \ge 0$) and Borchers dilation scaling $\Delta_0^{it} U(a\ell_+) \Delta_0^{-it} = U(e^{-2\pi t} a \ell_+)$, the ray functional is strictly linear in the cut shift and positive:
   $$K_0 - K_\gamma = 2\pi \int_{\mathbb{R}^{d-1}} d^{d-1}x_\perp \, \gamma(x_\perp) \, \mathcal{E}_+(x_\perp), \qquad \mathcal{E}_+(x_\perp) \ge 0,$$
   where $\int d^{d-1}x_\perp \, \mathcal{E}_+(x_\perp) = P_+$ is the total positive null momentum and $\mathcal{E}_+(x_\perp)$ is the ray-local Averaged Null Energy (ANEC) operator obeying $\Delta_0^{it} \mathcal{E}_+(x_\perp) \Delta_0^{-it} = e^{-2\pi t} \mathcal{E}_+(x_\perp)$.
3. **(Derivation of Half-Sided Modular Intersections & Parabolic Lorentz Generators):** Let $W_1 = W_0$ ($\gamma_1 = 0$) and let $W_2 = W_{\vec{\alpha}}$ be a tilted wedge sharing the null hyperplane $\mathcal{N}(\hat{n})$ with linear cut $\gamma_2(x_\perp) = \vec{\alpha} \cdot x_\perp$. Then:
   - The modular difference between the two wedges is **precisely the parabolic Lorentz (null-rotation) generator**:
     $$K_{W_1} - K_{W_2} = 2\pi \sum_{j=1}^{d-1} \alpha_j M_{+j}, \qquad M_{+j} := \int_{\mathbb{R}^{d-1}} d^{d-1}x_\perp \, x_\perp^j \, \mathcal{E}_+(x_\perp).$$
   - The modular difference for the intersection $W_1 \cap W_2$ (cut $\gamma_{1\cap 2}(x_\perp) = \max(0, \vec{\alpha} \cdot x_\perp) \ge 0$) is a **positive operator** with exact Borchers dilation weight $e^{-2\pi t}$:
     $$K_{W_1} - K_{W_1 \cap W_2} = 2\pi \int_{\vec{\alpha}\cdot x_\perp > 0} d^{d-1}x_\perp \, (\vec{\alpha}\cdot x_\perp) \, \mathcal{E}_+(x_\perp) \ge 0,$$
     $$\Delta_{W_1}^{it} \big(K_{W_1} - K_{W_1 \cap W_2}\big) \Delta_{W_1}^{-it} = e^{-2\pi t} \big(K_{W_1} - K_{W_1 \cap W_2}\big).$$
     Hence $(W_1 \cap W_2 \subset W_1)$ and $(W_1 \cap W_2 \subset W_2)$ are **half-sided modular inclusions**, i.e., **$(W_1, W_2)$ is automatically a half-sided modular intersection** (Wiesbrock 1997; Kähler–Wiesbrock 2001)!
4. **(Full Poincaré Closure $\mathcal{P}_+^\uparrow(d,1)$ and Automatic Bisognano–Wichmann):** Taking the modular boost $K_{W_0}$, the Markov-derived null-rotation generators $M_{+j}$ ($j = 2, \dots, d$) on $\mathcal{N}_+(\hat{n})$ and $M_{-j}$ on the opposite null hyperplane $\mathcal{N}_-(\hat{n})$, together with the positive null translations $P_+, P_-$, generates the **complete proper orthochronous Poincaré Lie algebra $\mathfrak{iso}(d,1)$** (dimension 6 for $d=2$; dimension 10 for $d=3$). Because the Lorentz boosts *are* generated directly by the wedge modular groups $\Delta_W^{it}$ themselves, the resulting unitary representation of $\mathcal{P}_+^\uparrow(d,1)$ **satisfies the Bisognano–Wichmann property by construction**, ruling out the non-BW twisted representations of Morinelli (2018).

### Proof

*(Part 1 — Exact Finite-Lattice Proof for Arbitrary Signs):* Let $\gamma = (\gamma_1, \dots, \gamma_M) \in \mathbb{R}^M$. Define $\gamma^+ = \max(\gamma, 0) \ge 0$ and $\gamma^- = \min(\gamma, 0) \le 0$. Applying the valuation law to the pair $(\gamma, 0)$ yields
$$K(\gamma) + K(0) = K(\gamma^+) + K(\gamma^-).$$
Thus it suffices to prove additivity separately on the nonnegative cone $\mathbb{R}_+^M$ and nonpositive cone $\mathbb{R}_-^M$. On $\mathbb{R}_+^M$, we proceed by induction on the number $k$ of nonzero coordinates of $\gamma$. For $k \le 1$, the identity $K(\gamma) - K(0) = \sum_a \mathcal{F}_a(\gamma_a)$ is tautological (with $\mathcal{F}_a(0) = 0$). For $k \ge 2$, split $\gamma = \gamma^{(1)} + \gamma^{(2)}$ with disjoint supports and both in $\mathbb{R}_+^M$; then $\gamma^{(1)} \vee \gamma^{(2)} = \gamma$ and $\gamma^{(1)} \wedge \gamma^{(2)} = 0$. The valuation law immediately gives
$$K(\gamma) + K(0) = K(\gamma^{(1)}) + K(\gamma^{(2)}) \implies K(\gamma) - K(0) = \big(K(\gamma^{(1)}) - K(0)\big) + \big(K(\gamma^{(2)}) - K(0)\big).$$
The identical argument applies to $\mathbb{R}_-^M$ (where disjoint-support vectors satisfy $\gamma^{(1)} \wedge \gamma^{(2)} = \gamma$ and $\gamma^{(1)} \vee \gamma^{(2)} = 0$). Summing the $\gamma^+$ and $\gamma^-$ decompositions gives $K(\gamma) - K(0) = \sum_{a=1}^M \mathcal{F}_a(\gamma_a)$ for all $\gamma \in \mathbb{R}^M$. Conversely, any additive sum of single-coordinate functions trivially satisfies the valuation identity since $\{\max(a,b), \min(a,b)\} = \{a, b\}$.

*(Part 2):* For a constant cut $\gamma \equiv a > 0$, $W_a = U(a\ell_+) W_0 U(-a\ell_+) \subset W_0$ with $P_+ \ge 0$. By Borchers' theorem (QRT Theorem 4.2 converse), $(W_a \subset W_0)$ is a half-sided modular inclusion with $K_0 - K_a = 2\pi a P_+ \ge 0$ and $\Delta_0^{it}(K_0 - K_a)\Delta_0^{-it} = e^{-2\pi t}(K_0 - K_a)$. Under a uniform null shift by $a$, $K_{\gamma + a} - K_a = U(a\ell_+)(K_\gamma - K_0)U(-a\ell_+)$. Evaluating on a single-ray perturbation $\gamma = s \mathbf{1}_{B_\epsilon(x_\perp)}$ gives $f_{x_\perp}(s + a) - f_{x_\perp}(a) = U(a\ell_+) f_{x_\perp}(s) U(-a\ell_+)$ where $f_{x_\perp}(s) := -\mathcal{F}_{x_\perp}(s)$. Because $W_\gamma \subset W_0$ for any $s \ge 0$, monotonicity of the modular operator forces $f_{x_\perp}(s) \ge 0$ for $s \ge 0$. For a ray whose integrated null translation commutes with $U(a\ell_+)$ (as holds for the ANEC density $\mathcal{E}_+(x_\perp) = \int dx^+ T_{++}(x^+, x_\perp)$, which is invariant under shifts along $x^+$), Cauchy's additive functional equation $f_{x_\perp}(s+a) = f_{x_\perp}(s) + f_{x_\perp}(a)$ together with positivity for $s \ge 0$ forces exact linearity $f_{x_\perp}(s) = 2\pi s \, \mathcal{E}_+(x_\perp)$ with $\mathcal{E}_+(x_\perp) \ge 0$. Integrating over $x_\perp$ at $s = 1$ gives $\int d^{d-1}x_\perp \mathcal{E}_+(x_\perp) = P_+$.

*(Part 3):* Substituting $\gamma_2(x_\perp) = \vec{\alpha}\cdot x_\perp$ and $\gamma_{1\cap 2}(x_\perp) = \max(0, \vec{\alpha}\cdot x_\perp)$ directly into Part 2 yields the formulas for $M_{+j}$ and $K_{W_1} - K_{W_1 \cap W_2}$. Since $\mathcal{E}_+(x_\perp) \ge 0$ and $\max(0, \vec{\alpha}\cdot x_\perp) \ge 0$, $P_{1\cap 2} := \frac{1}{2\pi}(K_{W_1} - K_{W_1 \cap W_2}) \ge 0$. Since $\Delta_0^{it}$ acts as dilation $x^+ \mapsto e^{-2\pi t} x^+$ along every null ray (scaling $\mathcal{E}_+(x_\perp) \mapsto e^{-2\pi t} \mathcal{E}_+(x_\perp)$ while preserving $x_\perp$), we have $\Delta_{W_1}^{it} P_{1\cap 2} \Delta_{W_1}^{-it} = e^{-2\pi t} P_{1\cap 2}$. By Araki–Zsidó (2005) / Wiesbrock (1997), this is equivalent to the half-sided modular inclusion $\Delta_{W_1}^{it} \mathcal{A}(W_1 \cap W_2) \Delta_{W_1}^{-it} \subseteq \mathcal{A}(W_1 \cap W_2)$ for $t \le 0$. By symmetry on $W_2$, $(W_1, W_2)$ is a half-sided modular intersection.

*(Part 4):* In the Lorentz algebra $\mathfrak{so}(d,1)$, let $K_1 = M_{01}$ be the boost of $W_0$, $M_{+j} = M_{0j} + M_{1j}$ ($j = 2, \dots, d$) the parabolic null rotations derived from $\mathcal{N}_+$, and $M_{-j} = M_{0j} - M_{1j}$ the opposite parabolic null rotations derived from $\mathcal{N}_-$. Then:
- $[K_1, M_{\pm j}] = \pm M_{\pm j}$ (exact modular dilation weight),
- $M_{0j} = \frac{1}{2}(M_{+j} + M_{-j})$ recovers all transverse boosts,
- $M_{1j} = \frac{1}{2}(M_{+j} - M_{-j})$ recovers all rotations in the $(1, j)$ planes,
- $[M_{1i}, M_{1j}] = -M_{ij}$ recovers all transverse rotations ($2 \le i < j \le d$),
- $[M_{1j}, P_+ - P_-]$ recovers all transverse translations $P_j$.
Thus these modularly generated operators close onto the full $\frac{(d+1)(d+2)}{2}$-dimensional Poincaré algebra $\mathfrak{iso}(d,1)$ (and by Kähler–Wiesbrock 2001 integrate to a unitary positive-energy representation of $\mathcal{P}_+^\uparrow(d,1)$ whose boosts are literally $\Delta_W^{it}$, enforcing Bisognano–Wichmann). $\square$

### Numerical Verification (Suites 2B & 2C)

From [`data/verification_results.json`](data/verification_results.json):
- **Suite 2B (Lattice Valuation Decomposition):** On $M = 5$ transverse rays with $4\times 4$ Hermitian operator-valued functions over 200 random signed cuts, the ray-decomposition reconstruction error is `4.67e-15`, while adding a bilinear cross-ray interaction $\gamma_0 \gamma_1 C$ produces a valuation violation of `2.528`.
- **Suite 2C (Exact $\mathfrak{iso}(d,1)$ Lie Closure):** Starting solely from $K_1$, the Markov null-cut generators $M_{\pm j}$, and the two null translations $P_\pm$:
  - **$d = 2$ ($2+1$D):** Exact closure to dimension `6` (`max_iso_constraint_error = 0.0`, `max_boost_dilation_weight_error = 0.0`).
  - **$d = 3$ ($3+1$D):** Exact closure to dimension `10` (`max_iso_constraint_error = 0.0`, `max_boost_dilation_weight_error = 0.0`).

---

## 4. Summary of How Problem 2 Is Resolved

1. **The orthant $\mathbb{R}_+^{d+1}$ is eliminated unconditionally** by Theorem 2.1: genuine spectrality (CAT(0)) on a translation-invariant spatial slice forces the Jordan–von Neumann parallelogram law and therefore the round Lorentz cone $V_+^{(d,1)}$ **without assuming $SO(d)$**.
2. **Higher-dimensional modular localization ($d > 1$)** is reduced from ad hoc Minkowski wedge indexing + modular intersection axioms + Bisognano–Wichmann (Postulate 3) to **one relational gluing law**—the Null-Cut Markov Valuation $K_{\gamma_1 \vee \gamma_2} + K_{\gamma_1 \wedge \gamma_2} = K_{\gamma_1} + K_{\gamma_2}$—which derives transverse ray additivity, ANEC positivity, half-sided modular intersections, full $\mathfrak{iso}(d,1)$ Poincaré closure, and Bisognano–Wichmann.
3. Crucially, this exact valuation law is the **modular instance of the single Principle of Relational Composition** developed in [`03_principle_of_relational_composition.md`](03_principle_of_relational_composition.md).
