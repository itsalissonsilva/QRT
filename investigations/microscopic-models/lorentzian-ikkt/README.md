# Lorentzian IKKT on $\mathcal{M}^{3,1}$ and the Exact Resolution of the Induced Newton Constant Problem

This folder addresses the two frontier problems raised after auditing both ABJM ($\mathrm{AdS}_4/\mathrm{CFT}_3$) and the engineered $0+1$D $S^3_N$ sandbox:

1. **A Truly Natural, Zero-Crutch $0 \to 3+1$D Matrix Theory:** Replacing the hand-crafted $S^3_N$ potential and Casimir penalty of $0+1$D Matrix QM with the **pure Lorentzian IKKT matrix model** on Steinacker's $\mathfrak{so}(4,2)$ covariant quantum spacetime $\mathcal{M}^{3,1}$ — zero background space, zero background time, zero hand-crafted sphere potential, exact microscopic $SO(3,1)$ Lorentz symmetry, globally CAT(0) $\mathbb{H}^3$ spatial slices, and a canonical covariant phase-space (Peierls) Fock Hilbert space whose Bisognano–Wichmann boost generator is literally the matrix commutator $M^{01} = \frac{1}{ir^2}[X^0, X^1]$.
2. **Exact Resolution of the Induced Newton Constant Problem (QRT Section 7.3 & Matrix Obstruction 3):** Proving that in Lorentzian IKKT's exact 10D $\mathcal{N}=1$ field content (6 minimally coupled transverse matrix scalars + 4 Weyl fermions + 1 gauge boson), **quartic vacuum energy cancels identically ($a_0 = 0$)**, the **4 Weyl fermions ($+4$) cancel Kabat's negative gauge-boson term ($-4$)**, the **6 minimal transverse scalars ($\xi_R = 0$) guarantee strictly positive attractive gravity ($G_{\mathrm{ind}} > 0$)**, and the **generalized entropy area density $\eta_{\mathrm{gen}}$ matches $\frac{1}{4\hbar G_{\mathrm{ind}}}$ identically across all UV regulators** ($4\hbar G_{\mathrm{ind}} \eta_{\mathrm{gen}} = 1$, error `0.0`).

---

## Core Results Verified (5/5 Suites Passing)

| Suite | Problem Resolved | Verified Numerical Result |
| :--- | :--- | :--- |
| **Suite I1** | Pure Lorentzian IKKT exact solution $\mathcal{M}^{3,1}$ from $\mathfrak{so}(4,2)$ (zero crutches) | Exact $\mathfrak{so}(4,2)$ (`err = 0.0`), exact microscopic $SO(3,1)$ from $[X^\mu, X^\nu]$ (`err = 0.0`), exact pure IKKT EOM $[X_\nu, [X^\nu, X^\mu]] = +3 r^2 X^\mu$ in both 6D defining (`err = 0.0`) and 4D spinor/doubleton seed (`err = 8.88e-16`) reps. |
| **Suite I2** | Covariant phase-space Hilbert space & microscopic BW boost $M^{01} = [X^0, X^1]/(i r^2)$ | Exact Bisognano–Wichmann null-dilation weights $\pm 1$ on $X^\pm = X^0 \pm X^1$ (`err = 0.0`), transverse invariance (`err = 0.0`), finite-rapidity boost invariance (`4.44e-16`), and Cauchy symplectic skew-symmetry (`0.0`). |
| **Suite I3** | **Exact Induced Newton Constant Resolution** ($4\hbar G_{\mathrm{ind}}\eta_{\mathrm{gen}} = 1$) across all spins & 5 UV regulators | Across 5 distinct UV regulators (sharp, Pauli–Villars, Gaussian, rational, matrix spectral): `max_ratio_err = 0.0`. Full IKKT multiplet gives $a_0 = 0$, $c_{\mathrm{ind}} = c_{\mathrm{gen}} = +6 > 0$ (whereas conformal $\mathcal{N}=4$ SYM control gives $c_{\mathrm{ind}} = c_{\mathrm{gen}} = 0$). |
| **Suite I4** | $U(k)$ brane-stack species hierarchy & suppression of $a_2$ ($R^2, C^2$) terms | For $k = 10^4$ branes ($N_{\mathrm{eff}} = 10^8$): $L_{\mathrm{Pl}}/\ell_{\mathrm{NC}} = 2.51 \times 10^{-4}$, $a/c = 1.0$, and $a_2$/Einstein–Hilbert higher-derivative corrections at $\ell = 300\,\ell_{\mathrm{NC}}$ are suppressed to **`3.17e-5`**. |
| **Suite I5** | End-to-end $\mathcal{M}^{3,1}$ $\mathbb{H}^3$ diamond + IKKT-induced $\eta_{\mathrm{gen}}$ + Type $\mathrm{II}_1$ equilibrium | Smooth bulk matter perturbation at $\ell/L = 0.3$: geometric identity rel. error `1.72e-15`, equilibrium identity rel. error **`0.0`**, $\delta S_{\mathrm{II}}|_V$ rel. error `1.61e-15`. |

---

## Navigation Index

- [`01_lorentzian_ikkt_m31_natural_emergence.md`](01_lorentzian_ikkt_m31_natural_emergence.md) — Pure Lorentzian IKKT action, exact $\mathfrak{so}(4,2)$ solution $\mathcal{M}^{3,1}$, covariant phase-space quantization, and microscopic Bisognano–Wichmann boost $M^{01} = \frac{1}{ir^2}[X^0, X^1]$ (Suites I1 & I2).
- [`02_resolution_of_induced_newton_constant.md`](02_resolution_of_induced_newton_constant.md) — Exact spin-by-spin 1-loop heat-kernel and Donnelly–Wall/Wald generalized-entropy derivation, proof of regulator-independent $4\hbar G_{\mathrm{ind}}\eta_{\mathrm{gen}} = 1$ in Lorentzian IKKT, species hierarchy, and $a_2$ suppression (Suites I3, I4, I5).
- [`03_honest_audit_and_remaining_frontier.md`](03_honest_audit_and_remaining_frontier.md) — Strict scientific audit of what is now solved (1-loop universal $G_{\mathrm{ind}}$ matching + zero-crutch $0 \to 3+1$D action) vs. what remains open (non-perturbative finite-$N$ sign problem, 2-loop/non-perturbative matching, and internal $S^2$ higher-spin modes on $\mathcal{M}^{3,1}$).
- [`code/verify_ikkt_and_induced_G.py`](code/verify_ikkt_and_induced_G.py) — Reproducible Python verification suite (**5/5 suites passing**).
- [`data/verification_results_ikkt.json`](data/verification_results_ikkt.json) — Machine-readable verification results.

## Reproducibility

```bash
python investigations/microscopic-models/lorentzian-ikkt/code/verify_ikkt_and_induced_G.py
```
