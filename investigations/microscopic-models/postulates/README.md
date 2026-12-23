# Closing the Postulate Gap in Quantum Relational Theory

This folder contains a self-contained mathematical and physical investigation addressing the three core open weaknesses ("the Postulate Gap") identified in A. M. Silva's *Quantum Relational Theory: The Geometry of Quantum Relationships* (Sections 2.2, 4.5, 6.5, 7.3, and 9), building directly upon the verified results and obstruction records of `WP-M2` and `WPX2` without modifying any prior files.

## The Three Problems Addressed

1. **Problem 1 — Spectral Point Selection & Propagation–Metric Coincidence (Postulate 2 & Postulate 3):**
   *Why does a physical system's admissible processes select genuine spectral points with geometric meaning, and why do those resource distances coincide with physical propagation/metric distances rather than an arbitrary cost convention?*
2. **Problem 2 — Higher-Dimensional Relativistic Modular Localization in $d > 1$ (Postulate 3 & Section 4.5):**
   *In $d > 1$ spatial dimensions, how do the round Lorentz cone (rather than the polyhedral orthant $\mathbb{R}_+^{d+1}$) and relativistic modular localization (modular intersections, Poincaré covariance, and the Bisognano–Wichmann property) arise rather than being assumed?*
3. **Problem 3 — A Single Principle of Relational Composition (Postulates 2–4 & Theorem 6.3):**
   *What single "principle of relational composition" ties together resource conversion, operator algebras, and generalized-entropy variations—and evades the interacting-factor obstruction (Theorem 6.3) to yield gravitational equilibrium $\delta S_{\mathrm{gen}}|_V = \delta \langle K_B \rangle - 2\pi\eta\,\delta\mathcal{C}_{\mathrm{spec}}[w_B] = 0$?*

---

## Core Findings at a Glance

| Problem | Main Result | Key Mechanism / Theorem | Verification Suite |
| :--- | :--- | :--- | :--- |
| **1. Spectral selection & propagation metric** | **Proved** (Theorems 1.1–1.3) | Physical iso-action preorder $\preceq_{\mathcal{P}}$ collapses $\mathrm{Sp}(\mathcal{S}_{\mathcal{P}})$ via **no-arbitrage** ($2 \not\lesssim_{\mathcal{P}} 1$) + reversible trade-offs (Thm 1.1); SIE/QSL min-cost flow duality forces asymptotic carrier link-time $\mathcal{T}^*_{\mathrm{tot}}(D_{ij}(2)) = d_{\mathrm{prop}}(i,j)$ on **arbitrary inhomogeneous/curved graphs** with zero symmetry assumed (Thm 1.2); **Curvature–Spectrality Dichotomy** proves the CAT(0) four-point defect is $\Delta_{\mathrm{CAT}(0)}(r) = \frac{4}{3} K r^4 + O(r^6)$, so positive curvature *forces* local simplex charts (Thm 1.3). | Suites 1A, 1B, 1C (**PASS**) |
| **2. $d > 1$ modular localization** | **Proved unconditionally** for Lorentz cone (Thm 2.1); **derived** for $\mathcal{P}_+^\uparrow(d,1)$ & BW from Null-Cut Markov Gluing (Thm 2.2) | **CAT(0) Parallelogram Collapse** (Thm 2.1): genuine spectrality of a translation-invariant length metric forces the Jordan–von Neumann parallelogram law, eliminating all $\ell^p$ ($p \neq 2$) norms and all orthants $\mathbb{R}_+^{d+1}$ **without assuming $SO(d)$ rotational symmetry**, forcing the round Lorentz cone $V_+^{(d,1)}$. **Null-Cut Markov Valuation** $K_{A\cup B} + K_{A\cap B} = K_A + K_B$ forces additive null-ray localization, ANEC positivity, half-sided modular intersections, exact $\mathfrak{iso}(d,1)$ closure, and Bisognano–Wichmann by construction (Thm 2.2). | Suites 2A, 2B, 2C (**PASS**) |
| **3. Unified Principle of Relational Composition** | **Formulated & proved** (PRC + Thm 3.1 + 3D Regge-ball model) | **Principle of Relational Composition (PRC)** unifies all three sectors as *Amalgamated Markov–Valuation Gluing* ($A \cup B \simeq A \sqcup_{A\cap B} B$): Hadwiger valuation on resources, Markov valuation on modular Hamiltonians, and **Type $\mathrm{II}_1$ Relational Crossed Product** $\widehat{\mathcal{A}}_{B,V} = \Pi_V(\mathcal{A}_B \rtimes_\sigma \mathbb{R})\Pi_V$ on entropy. Thm 3.1 proves exact evasion of Thm 6.3, exact area–modular balance $\eta\,\Delta\langle A\rangle = -\Delta\langle K_M\rangle$, exact first-order stationarity $\delta S_{\mathrm{II}}|_V = 0$, and strict second-order stability $\Delta S_{\mathrm{II}}|_V = -S_{\mathrm{rel}}(\rho_M\|\sigma_M) \le 0$. | Suites 3A, 3B, 3C (**PASS**) |

---

## Navigation Index

- [`01_spectral_selection_and_propagation_metric.md`](01_spectral_selection_and_propagation_metric.md) — Full mathematical derivations and proofs for Problem 1 (Theorems 1.1, 1.2, 1.3).
- [`02_higher_dim_modular_localization.md`](02_higher_dim_modular_localization.md) — Full mathematical derivations and proofs for Problem 2 (Theorems 2.1, 2.2, 2.3).
- [`03_principle_of_relational_composition.md`](03_principle_of_relational_composition.md) — The unified Principle of Relational Composition (PRC), Theorem 3.1 (Relational Crossed-Product Equilibrium), explicit evasion of Theorem 6.3, and the integrated 3D simplicial Regge-ball model.
- [`04_honest_audit_and_remaining_frontier.md`](04_honest_audit_and_remaining_frontier.md) — Strict audit of proved vs. conditional claims, exact accounting of how Postulates 2–4 and (E1)–(E5) are transformed, and what remains open.
- [`code/verify_all_theorems.py`](code/verify_all_theorems.py) — Reproducible Python verification suite (8/8 suites passing).
- [`data/verification_results.json`](data/verification_results.json) — Exact numerical outputs of all 8 verification suites.

## Reproducibility

```bash
python investigations/microscopic-models/postulates/code/verify_all_theorems.py
```

All 8 suites pass with machine-precision residuals ($< 10^{-12}$ for exact algebraic identities; quadratic $O(h^2)$ refinement convergence to `0.9928` at 320 tetrahedra for the discrete-to-continuum weighted curvature ratio).
