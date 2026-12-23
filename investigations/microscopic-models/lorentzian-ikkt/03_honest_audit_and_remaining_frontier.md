# 3. Honest Audit: What Lorentzian IKKT + Induced-$G$ Resolution Achieves vs. What Remains Open

## 3.1 Full Comparison Across All Three Realizations Investigated

| Requirement | ABJM ($\mathrm{AdS}_4/\mathrm{CFT}_3$) | $0+1$D YM on $S^3_N$ (Sandbox) | **Lorentzian IKKT on $\mathcal{M}^{3,1}$ ($U(k)$ Stack)** |
| :--- | :--- | :--- | :--- |
| **Background spacetime** | Fixed $2+1$D boundary $\mathbb{R} \times S^2$ | Global time $t$ only ($0 \to 3$D space) | **None at all ($0 \to 3+1$D spacetime)** |
| **Natural action (zero crutches)?** | Yes (maximal SUSY CS–matter) | **No** ($S^3_N$ flux + Casimir penalty engineered) | **Yes** (pure 10D SYM matrix action, zero Casimir penalty) |
| **Microscopic $SO(3,1)$ Lorentz?** | Emergent via $\mathfrak{so}(3,2) \to \mathfrak{iso}(3,1)$ | **No** (Galilean $SO(4) \times \mathbb{R}_t$ only) | **Yes — exact microscopic $[X^\mu, X^\nu] = i r^2 M^{\mu\nu}$** |
| **Spatial slice CAT(0) spectrality** | Globally CAT(0) ($\mathbb{H}^3$) | Chordal CAT(0); geodesic $S^3$ ($K > 0$) | **Globally CAT(0) ($\mathbb{H}^3$ FLRW slices)** |
| **Cosmological constant** | Locked to $\Lambda < 0$ | $K > 0$ ($S^3_N$) | **Expanding $k=-1$ FLRW ($a_0 = 0$ quartic CC cancelled!)** |
| **Resolution of $G_{\mathrm{action}} = G_{\mathrm{ent}} = G_{\mathrm{dyn}} = G_{\mathrm{eq}}$** | **Exact non-perturbative** (localization + Ward) | Open | **Exact at 1-loop, regulator-independent** ($4\hbar G_{\mathrm{ind}}\eta_{\mathrm{gen}} = 1$, $+6 = 6 + 4 - 4 > 0$) |
| **Non-perturbative UV-IR & Hilbert space** | **Best controlled** (unitary $\mathrm{CFT}_3$ Hilbert space) | Finite-$N$ Hamiltonian Hilbert space | **Semiclassical Peierls/Fock Hilbert space** (full non-perturbative $0+0$D sign problem open) |

---

## 3.2 What Is Now Solved vs. What Genuinely Remains Open

### Genuinely Solved in This Folder

1. **Zero-crutch $0 \to 3+1$D Matrix Realization:** Replacing $0+1$D $S^3_N$ with **pure Lorentzian IKKT on $\mathcal{M}^{3,1}$** eliminates every hand-crafted term (no Myers $S^3$ flux, no Casimir penalty, no non-relativistic Galilean boost obstruction) and embeds the Bisognano–Wichmann boost directly inside the matrix algebra as $M^{01} = \frac{1}{ir^2}[X^0, X^1]$.
2. **Exact 1-Loop Resolution of the Induced Newton Constant Problem:** For Lorentzian IKKT's exact field content ($6$ minimal scalars + $4$ Weyl fermions + $1$ gauge boson), the quartic vacuum energy cancels ($a_0 = 0$), the fermion ($+4$) and Kabat gauge ($-4$) terms cancel each other, the 6 minimal transverse scalars ($\xi_R = 0$) guarantee strictly positive gravity ($G_{\mathrm{ind}} > 0$) with **zero scalar contact discrepancy**, and the exact relation $4\hbar G_{\mathrm{ind}} \eta_{\mathrm{gen}} = 1$ holds **independently of the UV regulator profile $f$** (Suite I3: `err = 0.0` across 5 regulators), unifying all four definitions of $G$ in QRT Section 7.3.
3. **Control of Higher-Derivative $a_2$ Corrections:** On a $U(k)$ brane stack ($k \gg 1$), the Planck length sits parametrically below the noncommutativity scale ($L_{\mathrm{Pl}} = \frac{\sqrt{2\pi}}{k}\ell_{\mathrm{NC}} \ll \ell_{\mathrm{NC}}$), and $C^2/R^2$ corrections are suppressed by $(\ell_{\mathrm{NC}}/\ell)^2 \log(\ell/\ell_{\mathrm{NC}}) \ll 1$ (Suite I4: `3.17e-5` at $\ell = 300\,\ell_{\mathrm{NC}}$).

### Three Open Problems Remaining in Lorentzian IKKT (No Overclaiming)

1. **Higher-Spin ($S^2$-Fiber) Tower on $\mathcal{M}^{3,1}$:** Just as fuzzy $S^3_N$ had an $S^2$ internal fiber, Steinacker's doubleton space $\mathcal{M}^{3,1}$ is a twisted $S^2$-bundle over $\mathbb{H}^3$ (carrying a finite tower of higher-spin modes $s = 0, 1, \dots, n$ with ultra-small mass/couplings, Steinacker 2024). In our 1-loop $G_{\mathrm{ind}}$ calculation above, we evaluated the spin-$0, \frac{1}{2}, 1$ standard IKKT multiplet; computing the exact contribution of the finite-$n$ higher-spin $\mathcal{M}^{3,1}$ fiber modes (and verifying whether they modify $c_{\mathrm{ind}}$ equally in $W_{\mathrm{eff}}$ and $\eta_{\mathrm{gen}}$ via the same conical heat-kernel identity) is a concrete next calculation.
2. **Beyond 1-Loop / Non-Perturbative Matching ($G_{\mathrm{ind}} \to G_{\mathrm{exact}}$):** Theorem I3 proves $4\hbar G_{\mathrm{ind}} \eta_{\mathrm{gen}} = 1$ rigorously at **one loop** (and Cooperman–Luty 2014 give strong arguments via the stress-tensor Ward identity / Wald–Iyer Noether charge that the match persists to all loop orders when regularized covariantly), **but** a completely non-perturbative finite-$N$ proof directly from the Lorentzian IKKT matrix integral (analogous to ABJM's localization proof) remains open.
3. **Non-Perturbative Construction of Subregion Algebras in $0+0$D Lorentzian IKKT:** In Suite I2, the Fock Hilbert space and Tomita–Takesaki modular flow are constructed semiclassically around the saddle $\mathcal{M}^{3,1}$ via covariant phase-space (Peierls) quantization. Defining a **non-perturbative** operator-algebraic Hilbert space directly from the $0+0$D Lorentzian IKKT matrix integral (and overcoming its complex phase sign problem numerically) remains a major open problem in matrix quantum gravity.
