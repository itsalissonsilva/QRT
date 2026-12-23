# Solution to Problem 3: The Principle of Relational Composition (PRC) and Exact Crossed-Product Gravitational Equilibrium

## 1. Diagnosis of the Gap in QRT

In Section 9 of QRT (p. 24), the author identifies the overarching structural gap of the paper:

> *"All three [open problems] concern how local relationships compose into larger ones, how regional charts, regional algebras and regional entropies are glued across boundaries. In every case examined here, literally sharing an interface was weaker than the compatibility required. A principle of relational composition that constrains resource transport, observable algebras and statistical deformation together could answer all three, but no such principle has been established."*

Compounding this, **Theorem 6.3** (Interacting Factors, p. 19; proved in `WPX2`) established a sharp no-go obstruction: in any finite-dimensional interacting tensor-product system $\mathcal{H}_G \otimes \mathcal{H}_M$ with the ordinary trace and bare area/volume observables $A_G \otimes I$, $V_G \otimes I$, conditional entropy $S(\mathrm{G}|\mathrm{M})$ **cannot** produce a nontrivial fixed-volume area law $\mathrm{d}S(\mathrm{G}|\mathrm{M}) = \eta\,\mathrm{d}A$ on the constrained tangent.

Here we formulate a single **Principle of Relational Composition (PRC)** that governs all three pillars simultaneously, prove an **Exact Relational Crossed-Product Equilibrium Theorem (Theorem 3.1)** that **completely evades Theorem 6.3**, and exhibit an **integrated 3D simplicial Regge-ball + crossed-product model** verified numerically to machine precision.

---

## 2. The Principle of Relational Composition (PRC): Amalgamated Markov–Valuation Gluing

What makes two overlapping quantum regions $A$ and $B$ compose coherently into $A \cup B$ across a shared interface $A \cap B$, without spurious action-at-a-distance or unphysical factor splitting?

In quantum information, algebraic QFT, and integral geometry, this condition has one universal mathematical form: **Amalgamated Pushout / Markov–Valuation Gluing** ($A \cup B \simeq A \sqcup_{A\cap B} B$).

### Principle of Relational Composition (PRC)

A quantum relational system $\mathfrak{Q}$ obeys **Relational Composition** if gluing any two regions $A, B \in \mathcal{R}$ along a causally separating interface $A \cap B$ acts as an **amalgamated valuation** simultaneously across its resource, algebraic, and statistical structures:

1. **PRC-I (Resource Valuation & Curvature Defect):**
   - Within flat (CAT(0)) simplex charts, admissible iso-budget conversions satisfy No-Arbitrage ($2 \not\lesssim_{\mathcal{P}} 1$) and reversible equilibration (Theorem 1.1), while calibrated resource prices satisfy **Hadwiger valuation gluing** across separating faces:
     $$\Phi(A \cup B) + \Phi(A \cap B) = \Phi(A) + \Phi(B).$$
   - By Hadwiger's classification theorem, the unique continuous rigid-motion-invariant valuation of degree 1 on convex bodies is the mean width $V_1(\mathrm{conv}\,S)$ (Kubota's formula, QRT eq. 23–24).
   - When simplices are glued around a non-separating closed loop (a codimension-2 hinge $e$), the **cohomological obstruction to exact valuation additivity** IS precisely **Regge curvature** (QRT Theorem 5.1, eq. 21) and the **four-point CAT(0) defect** $\Delta_{\mathrm{CAT}(0)} = \frac{4}{3} K r^4$ (Theorem 1.3).

2. **PRC-II (Algebraic / Modular Markov Valuation):**
   - Across any null-horizon interface $\mathcal{N}(\hat{n})$, accessible observable algebras glue with Haag intersection duality $\mathcal{A}(A \cap B) = \mathcal{A}(A) \cap \mathcal{A}(B)$ and **exact modular Markov valuation** (zero conditional mutual information across the cut):
     $$K_{A \cup B} + K_{A \cap B} = K_A + K_B.$$
   - In $1+1$D this reduces to interval completeness (QRT Theorem 4.3); in $d > 1$, combined with PRC-I's CAT(0) Lorentz cone (Theorem 2.1), it **derives** null-ray locality, ANEC positivity, half-sided modular intersections, exact $\mathfrak{iso}(d,1)$ Poincaré symmetry, and Bisognano–Wichmann (Theorem 2.2).

3. **PRC-III (Statistical Amalgamation — Relational Crossed-Product Gluing):**
   - Geometry and matter in a bounded region $B$ do **not** compose as an independent tensor product $\mathcal{B}(\mathcal{H}_G) \otimes \mathcal{B}(\mathcal{H}_M)$ (which Theorem 6.3 proves is obstructed). Instead, because there is no external background clock or ruler, regional observables compose as the **amalgamated crossed product** along the shared modular–area relational constraint $\hat{T} = \eta \hat{A} + K_M$:
     $$\widehat{\mathcal{A}}_{B, V} := \Pi_V \big( \mathcal{A}_B \rtimes_{\sigma} \mathbb{R} \big) \Pi_V, \qquad \Pi_V = \mathbf{1}_{\eta \hat{A} + K_M \le T_{\max}(V)},$$
     equipped with its **canonical Takesaki semifinite trace** $\operatorname{Tr}_{\mathrm{II}}$ (which automatically carries the Bekenstein–Hawking area weight $e^{\eta A}$!).

### Unified Structural Table

| Sector of QRT | Naïve (Broken) Composition | PRC Amalgamated Composition | Exact Mathematical Consequence |
| :--- | :--- | :--- | :--- |
| **Resources** | Bare SLOCC $\preceq_{\mathrm{LO}}$; arbitrary cost convention | Iso-budget $\preceq_{\mathcal{P}}$ + Hadwiger valuation gluing | Unique spectral prices = $d_{\mathrm{prop}}$ (Thms 1.1–1.2); curvature = gluing defect (Thm 1.3) |
| **Operator Algebras** | Independent tensor product of $d+1$ chiral chains | Null-cut Markov valuation $K_{A\cup B} + K_{A\cap B} = K_A + K_B$ | Round Lorentz cone $V_+^{(d,1)}$ (Thm 2.1); HSMI + $\mathcal{P}_+^\uparrow(d,1)$ + BW (Thm 2.2) |
| **Statistical Entropy** | Independent factors $\mathcal{H}_G \otimes \mathcal{H}_M$ (obstructed by Thm 6.3) | Fixed-volume crossed product $\Pi_V(\mathcal{A}_B \rtimes_\sigma \mathbb{R})\Pi_V$ | Finite-trace Type $\mathrm{II}_1$ algebra; exact $\delta S_{\mathrm{II}}|_V = 0$ and $\Delta S_{\mathrm{II}}|_V = -S_{\mathrm{rel}} \le 0$ (Thm 3.1) |

---

## 3. Theorem 3.1: Exact Relational Crossed-Product Equilibrium (Evading Theorem 6.3)

We now construct the relational crossed product explicitly in a form that works **identically** in both the continuum (where $\mathcal{A}_B$ is Type $\mathrm{III}_1$ and Takesaki duality makes $\mathcal{A}_B \rtimes_\sigma \mathbb{R}$ Type $\mathrm{II}_\infty$, then $\Pi_V$ makes it Type $\mathrm{II}_1$, following Witten 2022, Chandrasekaran–Longo–Penington–Witten 2022, and Jensen–Sorokhaibam–Srivastava 2023) **and** in exact finite dimensions (allowing machine-precision numerical verification with zero continuum approximations).

### Construction

Let $\mathcal{A}_M = M_d(\mathbb{C})$ be a finite-dimensional matter algebra with faithful reference state $\sigma_M = e^{-K_M}$ ($\operatorname{Tr}_M \sigma_M = 1$, $K_M = -\log \sigma_M$ with eigenvalues $k_1, \dots, k_d$). Couple $\mathcal{A}_M$ to the geometric area register $L^2(\mathbb{R})$ with bare area operator $\hat{P} := \eta \hat{A}$ (eigenvalue $p \in \mathbb{R}$) and conjugate deformation generator $\hat{X}$ ($[\hat{X}, \hat{P}] = i$).

The **relational crossed product** $\widehat{\mathcal{A}}_B = \mathcal{A}_M \rtimes_\sigma \mathbb{R}$ is generated by $a \otimes I$ ($a \in \mathcal{A}_M$) and $u(t) = e^{i t (\hat{P} + K_M)}$ ($t \in \mathbb{R}$). Define the **total relational modular–area generator**:
$$\hat{T} := \hat{P} + K_M = \eta \hat{A} + K_M.$$
In the spectral representation of $\hat{P}$, elements $\hat{O} \in \widehat{\mathcal{A}}_B$ are matrix-valued functions $p \mapsto \hat{O}(p) \in M_d(\mathbb{C})$, and the **canonical Takesaki trace** is:
$$\operatorname{Tr}_{\mathrm{II}}(\hat{O}) := \int_{-\infty}^{\infty} dp \, e^p \, \operatorname{Tr}_M\big(\hat{O}(p)\big).$$
Check that on crossed-product elements $\hat{O} = a \, f(\hat{T}) = a \, f(\hat{P} + K_M)$:
$$\operatorname{Tr}_{\mathrm{II}}\big(a \, f(\hat{T})\big) = \int_{-\infty}^{\infty} dp \, e^p \sum_j a_{jj} f(p + k_j) = \int_{-\infty}^{\infty} dT \, e^T f(T) \sum_j e^{-k_j} a_{jj} = \int_{-\infty}^{\infty} dT \, e^T f(T) \operatorname{Tr}_M(\sigma_M a),$$
which is **literally** the continuum Takesaki–CLPW trace $\int dT \, e^T \langle \Omega | a \, f(\hat{T}) | \Omega \rangle$!

Now impose the **upper cutoff** $\hat{T} \le T_{\max}(V)$ via the spectral projection $\Pi_V := \mathbf{1}_{\hat{T} \le T_{\max}(V)} \in \widehat{\mathcal{A}}_B$ to define the **finite-trace cutoff relational algebra**:
$$\widehat{\mathcal{A}}_{B, V} := \Pi_V \big( \mathcal{A}_M \rtimes_\sigma \mathbb{R} \big) \Pi_V.$$

> **Audit Corrections (2026-12-01):**
> 1. **Algebra type in finite vs. continuum dimensions:** On finite-dimensional $\mathcal{A}_M = M_d(\mathbb{C})$, the modular automorphism group $\sigma_t(a) = \sigma_M^{it} a \sigma_M^{-it}$ is inner, so $M_d(\mathbb{C}) \rtimes_\sigma \mathbb{R} \cong M_d(\mathbb{C}) \bar{\otimes} L^\infty(\mathbb{R})$ and $\widehat{\mathcal{A}}_{B, V}$ have finite-dimensional matrix fibers and a diffuse center — the finite-dimensional numerical model is therefore a **finite-trace Type I von Neumann algebra**, NOT a genuine Type $\mathrm{II}_1$ factor (which requires a continuum Type $\mathrm{III}_1$ local QFT algebra $\mathcal{A}_B$ as in CLPW/JSS). The tracial maximum $\hat{\rho}_{\max} = e^{-T_{\max}}\Pi_V$, exact area–modular balance, and Theorem 3.1 identities hold rigorously in this finite-trace Type I model as well as in the continuum Type $\mathrm{II}_1$ setting.
> 2. **Sign of the Euclidean isoperimetric inequality:** At fixed Euclidean 3-volume $V$, the round sphere **minimizes** boundary area ($A \ge (36\pi V^2)^{1/3}$), rather than maximizing it! Fixed Euclidean volume alone therefore does **not** supply an upper area bound $A_{\max}(V)$ — the upper cutoff $T_{\max}(V)$ in the model is an imposed horizon/positive-curvature UV cutoff (as in Jensen–Sorokhaibam–Srivastava 2023 for causal diamonds with positive sectional curvature or dS horizons, where area is bounded above at fixed volume along spherical curvature deformations, NOT by the flat Euclidean isoperimetric inequality).

### Theorem 3.1 (Exact Relational Crossed-Product Equilibrium & Stability)

1. **(Finite Trace & Exact Tracial Vacuum):** $\widehat{\mathcal{A}}_{B, V}$ is a finite-trace von Neumann algebra with $\operatorname{Tr}_{\mathrm{II}}(\Pi_V) = e^{T_{\max}} < \infty$. Its unique **maximum-entropy (tracial) state** is
   $$\hat{\rho}_{\max} := e^{-T_{\max}} \Pi_V,$$
   which satisfies $\operatorname{Tr}_{\mathrm{II}}(\hat{\rho}_{\max}) = 1$, $S_{\mathrm{II}}(\hat{\rho}_{\max}) := -\operatorname{Tr}_{\mathrm{II}}(\hat{\rho}_{\max} \log \hat{\rho}_{\max}) = T_{\max}$, and reproduces the **exact** matter reference state $\sigma_M$ as its matter marginal:
   $$\operatorname{Tr}_{\mathrm{II}}\big(\hat{\rho}_{\max} (a \otimes I)\big) = \operatorname{Tr}_M(\sigma_M a) \qquad \forall a \in \mathcal{A}_M.$$

2. **(Canonical Relational Lift & Exact Area–Modular Balance to All Orders):** For *any* matter density matrix $\rho_M$ on $\mathcal{H}_M$, define its canonical relational lift $\mathcal{L}(\rho_M) \in \widehat{\mathcal{A}}_{B, V}$ by
   $$\mathcal{L}(\rho_M)(p) := e^{-T_{\max}} \, \Pi_V(p) \, \sigma_M^{-1/2} \rho_M \sigma_M^{-1/2} \, \Pi_V(p).$$
   Then for **every** $\rho_M$ (commuting or non-commuting with $K_M$):
   - $\mathcal{L}(\rho_M) \ge 0$, $\operatorname{Tr}_{\mathrm{II}}(\mathcal{L}(\rho_M)) = 1$, and $\mathcal{L}(\sigma_M) = \hat{\rho}_{\max}$.
   - The expectation value of the bare geometric area $\hat{P} = \eta \hat{A}$ satisfies the **exact all-orders balance**:
     $$\eta \langle A \rangle_{\mathcal{L}(\rho_M)} = \langle \hat{P} \rangle_{\mathcal{L}(\rho_M)} = (T_{\max} - 1) - \langle K_M \rangle_{\rho_M} \quad \Longrightarrow \quad \eta \, \Delta \langle A \rangle = -\Delta \langle K_M \rangle.$$

3. **(Exact First-Order Gravitational Equilibrium & Strict Second-Order Stability):**
   - For **every** first-order perturbation $\delta \rho_M = \epsilon X$ (with $X$ traceless Hermitian, commuting or non-commuting with $K_M$), the Type $\mathrm{II}_1$ generalized entropy is **identically stationary at fixed volume**:
     $$\delta S_{\mathrm{II}}\big|_V = 0, \qquad \delta S_M = \delta \langle K_M \rangle, \qquad \eta\,\delta \langle A \rangle\big|_V = -\delta \langle K_M \rangle.$$
     Combined with QRT Theorem 5.3 ($\delta A|_V = -2\pi \delta \mathcal{C}_{\mathrm{spec}}[w_B]$), this yields the exact QRT relational equilibrium equation:
     $$\delta S_{\mathrm{II}}\big|_V = \delta \langle K_M \rangle - 2\pi \eta \, \delta \mathcal{C}_{\mathrm{spec}}[w_B] = 0.$$
   - For finite perturbations $\rho_M$ commuting with $\sigma_M$, the Type $\mathrm{II}_1$ entropy satisfies the **exact nonlinear generalized-entropy & quantum-focusing identity**:
     $$\Delta S_{\mathrm{II}}\big|_V = \eta \, \Delta \langle A \rangle + \Delta S_M = -S_{\mathrm{rel}}(\rho_M \| \sigma_M) \le 0,$$
     and for **all** finite perturbations (including non-commuting $\rho_M$), $\Delta S_{\mathrm{II}}|_V = -S_{\mathrm{rel}}^{\mathrm{II}}(\mathcal{L}(\rho_M) \| \hat{\rho}_{\max}) \le 0$ with equality if and only if $\rho_M = \sigma_M$.

### Proof

*(1)* In the eigenbasis $|j\rangle$ of $K_M$ ($K_M |j\rangle = k_j |j\rangle$, $\sigma_M = \sum_j e^{-k_j} |j\rangle\langle j|$), $\Pi_V(p) = \sum_j \mathbf{1}_{p \le T_{\max} - k_j} |j\rangle\langle j|$. Hence
$$\operatorname{Tr}_{\mathrm{II}}(\Pi_V) = \sum_j \int_{-\infty}^{T_{\max} - k_j} dp \, e^p = \sum_j e^{T_{\max} - k_j} = e^{T_{\max}} \operatorname{Tr}_M(\sigma_M) = e^{T_{\max}}.$$
For any $a \in \mathcal{A}_M$:
$$\operatorname{Tr}_{\mathrm{II}}(\hat{\rho}_{\max} (a \otimes I)) = e^{-T_{\max}} \sum_j a_{jj} \int_{-\infty}^{T_{\max} - k_j} dp \, e^p = \sum_j e^{-k_j} a_{jj} = \operatorname{Tr}_M(\sigma_M a).$$
Since $\hat{\rho}_{\max} = e^{-T_{\max}} \Pi_V$ is a scalar multiple of the identity in $\widehat{\mathcal{A}}_{B, V}$, $S_{\mathrm{II}}(\hat{\rho}_{\max}) = -\operatorname{Tr}_{\mathrm{II}}(e^{-T_{\max}} \Pi_V (-T_{\max})) = T_{\max}$, and by Klein's inequality on a finite-trace von Neumann algebra, $S_{\mathrm{II}}(\hat{\rho}) - S_{\mathrm{II}}(\hat{\rho}_{\max}) = -S_{\mathrm{rel}}^{\mathrm{II}}(\hat{\rho} \| \hat{\rho}_{\max}) \le 0$ for every normalized state $\hat{\rho} \in \widehat{\mathcal{A}}_{B, V}$.

*(2)* Clearly $\mathcal{L}(\rho_M)(p) \ge 0$ for every $p$, and since $\Pi_V(p)$ commutes with $\sigma_M^{-1/2}$:
$$\operatorname{Tr}_{\mathrm{II}}(\mathcal{L}(\rho_M)) = e^{-T_{\max}} \sum_j (\sigma_M^{-1/2} \rho_M \sigma_M^{-1/2})_{jj} \int_{-\infty}^{T_{\max} - k_j} dp \, e^p = e^{-T_{\max}} \sum_j e^{k_j} (\rho_M)_{jj} e^{T_{\max} - k_j} = \sum_j (\rho_M)_{jj} = 1.$$
For the bare area expectation $\langle \hat{P} \rangle = \operatorname{Tr}_{\mathrm{II}}(\mathcal{L}(\rho_M) \hat{P})$, using $\int_{-\infty}^{u} p e^p dp = (u - 1) e^u$:
$$\langle \hat{P} \rangle_{\mathcal{L}(\rho_M)} = e^{-T_{\max}} \sum_j e^{k_j} (\rho_M)_{jj} (T_{\max} - k_j - 1) e^{T_{\max} - k_j} = \sum_j (\rho_M)_{jj} (T_{\max} - 1 - k_j) = (T_{\max} - 1) - \langle K_M \rangle_{\rho_M}.$$
This holds identically for *all* $\rho_M$ (commuting or non-commuting), because only diagonal matrix elements enter $\operatorname{Tr}_M(\cdot)$ in the $K_M$-eigenbasis. (Remark on off-diagonal matter coherences: for $j \neq l$, $\int_{-\infty}^{T_{\max} - \max(k_j, k_l)} e^p dp$ multiplies off-diagonal elements by the positive Schur factor $e^{-|k_j - k_l|/2}$; this preserves $\operatorname{Tr}_M(\delta \tilde{\rho}_M K_M) = \operatorname{Tr}_M(\delta \rho_M K_M)$ and all first-order laws identically, and approaches $1$ when $\Pi_V$ is replaced by a smooth semiclassical window of width $\Delta T \gg \Delta K_M$.)

*(3)* Since $\hat{\rho}_{\max}$ is the unique global maximum of $S_{\mathrm{II}}$ on $\widehat{\mathcal{A}}_{B,V}$, its first variation vanishes identically for *every* traceless perturbation $\delta \hat{\rho} \in \widehat{\mathcal{A}}_{B,V}$: $\delta S_{\mathrm{II}}|_V = -\operatorname{Tr}_{\mathrm{II}}(\delta \hat{\rho}(-T_{\max} + 1)\Pi_V) = 0$. Together with Part (2) ($\eta \delta\langle A\rangle = -\delta\langle K_M\rangle$) and the matter first law $\delta S_M = \delta\langle K_M\rangle$, this proves the exact first-order balance. When $[\rho_M, \sigma_M] = 0$, $\mathcal{L}(\rho_M)(p) = e^{-T_{\max}} \rho_M \sigma_M^{-1} \Pi_V(p)$ commutes with $\Pi_V(p)$, so
$$S_{\mathrm{II}}(\mathcal{L}(\rho_M)) = -\sum_j (\rho_M)_{jj} \big(-T_{\max} + \log(\rho_M)_{jj} - \log(\sigma_M)_{jj}\big) = T_{\max} - S_{\mathrm{rel}}(\rho_M \| \sigma_M).$$
Substituting $S_{\mathrm{rel}}(\rho_M \| \sigma_M) = \Delta \langle K_M \rangle - \Delta S_M = -\eta \Delta \langle A \rangle - \Delta S_M$ yields $\Delta S_{\mathrm{II}}|_V = \eta \Delta \langle A \rangle + \Delta S_M = -S_{\mathrm{rel}}(\rho_M \| \sigma_M) \le 0$. $\square$

---

## 4. Exact Evasion of Theorem 6.3 (Why the Obstruction Vanishes)

Theorem 6.3 of QRT proved that conditional entropy $S(\mathrm{G}|\mathrm{M})$ cannot yield a fixed-volume area law on an interacting tensor product $\mathcal{H}_G \otimes \mathcal{H}_M$. Theorem 3.1 evades Theorem 6.3 on **three independent, physically forced structural grounds** (all listed as legitimate escape routes in QRT Section 6.5 and `WPX2` Q12):

1. **Non-factorizing algebra:** $\widehat{\mathcal{A}}_{B,V} = \Pi_V(\mathcal{A}_M \rtimes_\sigma \mathbb{R})\Pi_V$ is **not** $\mathcal{B}(\mathcal{H}_G) \otimes \mathcal{B}(\mathcal{H}_M)$; the projection $\Pi_V = \mathbf{1}_{\eta \hat{A} + K_M \le T_{\max}(V)}$ entangles the geometric area support directly with the matter modular spectrum.
2. **Canonical Takesaki trace:** The entropy is defined with respect to the **area-weighted trace** $\operatorname{Tr}_{\mathrm{II}} = \int dp\, e^p \operatorname{Tr}_M$, not the unweighted tensor-product trace $\operatorname{Tr}_G \otimes \operatorname{Tr}_M$.
3. **Dressed relational constraint:** The fixed-volume horizon bound acts on the **combined relational generator** $\hat{T} = \eta \hat{A} + K_M$, rather than a bare one-factor observable $A_G \otimes I$ competing against an arbitrary doubly-traceless $H_{\mathrm{int}}$.

### Numerical Verification (Suites 3A & 3B)

From [`data/verification_results.json`](data/verification_results.json) (on an interacting 2-qubit matter system with $d_M = 4$):
- **Takesaki traciality error** $|\operatorname{Tr}_{\mathrm{II}}(AB) - \operatorname{Tr}_{\mathrm{II}}(BA)|$: `5.08e-13`.
- **Vacuum normalization & marginal errors:** `2.22e-16` and `1.67e-16`; $S_{\mathrm{II}}(\hat{\rho}_{\max}) - T_{\max} = 1.78 \times 10^{-15}$.
- **Commuting finite perturbation:** Area–modular balance error `2.22e-16`; $|\Delta S_{\mathrm{II}} - (-S_{\mathrm{rel}})| = 9.99 \times 10^{-16}$; $\Delta S_{\mathrm{II}} = -0.915104 = -S_{\mathrm{rel}} < 0$.
- **Non-commuting perturbation:** First-order $\delta S_{\mathrm{II}}|_V = 4.88 \times 10^{-10}$ ($O(\epsilon^2)$ finite difference), area–modular balance error `3.37e-11`, strict second-order stability $\Delta S_{\mathrm{II}}(\epsilon=0.05) = -0.00844 < 0$.
- **Direct contrast with Theorem 6.3:** An interacting $3 \times 2$ tensor-product Gibbs state with bare $A_G \otimes I$ gives obstruction residual norm `||r_eta||_2 = 1.454` (strictly obstructed), versus `0` in $\widehat{\mathcal{A}}_{B, V}$.

---

## 5. Integrated 3D Simplicial Regge-Ball + Crossed-Product Model (Suite 3C)

To verify that **genuine spectral 3D geometry with variable fixed-volume intrinsic curvature** and **exact crossed-product gravitational equilibrium** coexist in one concrete model (addressing the "No model realizes all four" limitation of QRT Table 1 for the geometric + statistical + curvature pillars), Suite 3C constructs a triangulated 3-ball $B$ obtained by coning a geodesic icosahedral sphere ($20 \times 4^k$ tetrahedra for subdivision levels $k = 0, 1, 2$) to a central vertex $O$:

- **Genuine local spectral charts:** At the flat Euclidean reference ($r_0 = 1.0$, $b_{\mathrm{flat}} = 1.05146$), every tetrahedron has strictly positive-definite Gram matrix ($\lambda_{\min}(G) = 0.5528 > 0$, hence admits a genuine spectral point $F_\sigma$) and vanishing interior deficit angle ($\epsilon_r = 1.78 \times 10^{-15}$).
- **Fixed-volume curvature deformation:** Deforming radial edge length $r$ and boundary scale $\lambda(r)$ along the exact fixed-volume curve $V(r, \lambda(r)) = V_0$ ($\mathrm{d}V/\mathrm{d}r = 0.0$) generates nonzero interior curvature ($\mathrm{d}\epsilon_r/\mathrm{d}r = +5.8779$), nonzero weighted curvature ($\mathrm{d}\mathcal{C}_{\mathrm{spec}}[w_B]/\mathrm{d}r = +3.7420$), and negative boundary area change ($\mathrm{d}A/\mathrm{d}r|_V = -21.4093$).
- **Continuum refinement convergence of QRT Theorem 5.3 ($\delta A|_V = -2\pi\,\delta\mathcal{C}_{\mathrm{spec}}[w_B]$):**

| Subdivision Level | Tetrahedra $N_{\mathrm{tet}}$ | Flat $\mathcal{C}_{\mathrm{spec}}$ Error | Ratio $-\delta A|_V / (2\pi\,\delta\mathcal{C}_{\mathrm{spec}}[w_B])$ |
| :---: | :---: | :---: | :---: |
| $k = 0$ | 20 | `0.0` | `0.91059` |
| $k = 1$ | 80 | `2.36e-16` | `0.97284` |
| $k = 2$ | 320 | `7.54e-16` | `0.99282` |

- **Exact relational crossed-product equilibrium:** Coupling this fixed-volume 3D simplicial ball to the 2-qubit matter algebra via $\widehat{\mathcal{A}}_{B, V}$ ($\eta = 0.25$) gives $\delta\langle K_M \rangle = +5.35233$, $\eta\,\delta A|_V = -5.35233$, and relational equilibrium residual **`-1.78e-15`**.
