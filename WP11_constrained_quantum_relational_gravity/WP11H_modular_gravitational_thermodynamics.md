# WP11H — Modular gravitational thermodynamics

Revised 28 November 2026. **The old H.1/H.2 common-measure no-go interpretation is withdrawn.** The original version is [archived](archive/pre_sign_audit/WP11H_modular_gravitational_thermodynamics.md). See [the sign audit](WP11_SIGN_AUDIT.md) for derivations and independent checks.

## H1. Matter entropy and generalized entropy

For a declared gauge-invariant regional algebra, algebraic entropy depends on its blocks and center; an extended Hilbert-space prescription can add edge terms. For the scalar factor used in the present calibration, ordinary matter entanglement is distinct from gravitational area and nonminimal Wald contact terms.

A regulator for a static energy sum does not, by itself, regulate a state's replica partition functions. Comparing that energy to an unregulated ground-state entropy is not a common-measure test.

## H2. Correct common-measure construction

Use one scalar operator \(D_g=-\nabla_g^2+m^2+\xi R_g\), the covariant scalar measure, the same proper-time lower limit \(\epsilon\), and the same counterterms for the smooth geometry and the cone. With \(J_\epsilon=\int_\epsilon^\infty ds\,e^{-m^2s}/s^2\),

\[
\Gamma_{\rm PT}\supset-\frac{1/6-\xi}{32\pi^2}J_\epsilon\int\sqrt gR.
\]

Independently, the planar cone trace has defect coefficient
\((n^{-1}-n)/12-\xi(1-n)+O((n-1)^2)\). Differentiating its determinant gives

\[
S_{\rm matter,reg}=\frac{A_\Sigma J_\epsilon}{48\pi},\qquad
S_{\rm contact}=-2\pi\xi A_\Sigma\langle\phi^2\rangle_{\rm PT}
=-\frac{\xi A_\Sigma J_\epsilon}{8\pi},
\]

\[
S_{\rm cone}=S_{\rm matter,reg}+S_{\rm contact}
=\frac{A_\Sigma(1-6\xi)J_\epsilon}{48\pi}
=\frac{A_\Sigma}{4G_{\rm ind}}.
\]

The variance is \(\langle\phi^2\rangle_{\rm PT}=J_\epsilon/(16\pi^2)\), also obtained by differentiating the same regulated determinant with respect to \(m^2\).

A term \(b_R\int\sqrt gR\) in that action contributes \(-4\pi b_R A_\Sigma\) to its replica entropy. Thus matched counterterms preserve equality with the total action coupling. They do not determine its finite physical value.

## H3. Replacement for Theorem H.1 and Corollary H.2

At fixed regulator and fixed counterterms, on the flat reference background,

\[
\frac{\partial}{\partial\xi}\frac1{4G_{\rm ind}}
=-\frac{J_\epsilon}{8\pi}
=-2\pi\langle\phi^2\rangle_{\rm PT}
=\frac1{A_\Sigma}\frac{\partial S_{\rm cone}}{\partial\xi}.
\]

Both slopes have the same sign. Ordinary matter entropy is independent of \(\xi\) on this flat background; the contact term supplies the change.

The earlier opposite-slope calculation paired a spectral-energy action with a positive weighted oscillator variance, without a common replica functional. It also neglected the \(F'\) contribution to variation of the action. The positive weighted variance is not the response of the complete spectral-energy functional. The old numerical rows diagnose that unmatched comparison; they do not establish a physical-norm obstruction.

Proper-time regulation does not imply physical Pauli–Villars ghosts. No negative-norm particle is present in the calculation. Conversely, this regulated continuum expression is not claimed to be an exact finite-dimensional density-matrix entropy.

## H4. Numerical common-measure test

The [new results](code/results/common_measure_audit.json) cover two proper-time cutoffs, three masses, three nonminimal couplings, and a nonzero fixed curvature counterterm. The maximum cone/action discrepancy is \(1.61\times10^{-13}\). A separately integrated cutoff shell gives the same change on both sides.

The nonminimal cone statement is only first order at \(n=1\), with a declared smooth-cone/regular-domain prescription. Finite-\(n\) singular potentials require additional control.

At \(\xi=1/6\), the leading generalized area coefficient vanishes but ordinary entropy remains positive. At \(\xi>1/6\), a negative induced generalized coefficient is not a negative von Neumann entropy.

## H5. Modular and horizon interpretation

The earlier 1+1 modular-boost calibration is retained. It does not establish local causal horizons in dynamical geometry or curved 3+1 modular energy flux.

The entropy first law and the matched area coefficient remove the previous sign objection to a conditional thermodynamic route. They do not independently supply dynamical horizons, the required equilibrium assumptions, a gravitational variational domain, or Einstein's equations.

## H6. Revised coupling comparison and gate

| Coupling | Audited status |
|---|---|
| Proper-time action coupling | Positive induced inverse-coupling shift for a minimal scalar; total value depends on matching. |
| Proper-time generalized-entropy coupling | Equals the action coupling with matched contact terms and counterterms. |
| Constraint-response coupling | Same coefficient in the assumed GR extension; not an independent measurement. |
| Spectral-energy action coupling | A different prescription with opposite induced sign; no common covariant replica extension constructed here. |
| Spectral Regge normalization | Still lacks a physical coupling calibration. |

**Gate 9 passes for the supplied-covariance scalar common-measure calibration.** It remains open as a microscopic gravitational-thermodynamic derivation in the relational model. The unresolved issue is independent dynamical geometry and its constraints, not positive physical norm.

