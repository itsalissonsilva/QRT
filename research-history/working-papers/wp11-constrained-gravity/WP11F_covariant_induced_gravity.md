# WP11F — Covariant induced gravity

Revised 28 November 2026 after the supplementary sign audit. The original report is [archived](archive/pre_sign_audit/WP11F_covariant_induced_gravity.md). Derivations, numerical tables and scope are in [the sign audit](WP11_SIGN_AUDIT.md).

## F1. Physical norm and regulator choice

The scalar has a positive physical Hilbert space. A positive spectral-energy weight and a covariant proper-time determinant are different regulated functionals of the same fluctuation operator. Positivity of the former weight does not select a unique permissible regulator of this matter theory. Proper time does not require negative-norm physical particles.

The earlier diagnosis that the coordinate cutoff was the *sole* source of noncovariance was stronger than the evidence. The comparison identifies a major cutoff effect and improves static covariance ratios; discretization of the operator and curvature still leaves finite-lattice errors.

## F2. The common operator

The static operator is \(A=M^{-1/2}VM^{-1/2}\), approximating \(-\Delta_h+m^2+\xi R_h\), with \(M=\sqrt h\). The continuum four-dimensional extension is \(D_g=-\nabla_g^2+m^2+\xi R_g\), with the covariant scalar measure. This extension and its metric dependence are supplied calibration inputs.

The [new code](code/common_measure_audit.py) evaluates both prescriptions on the exact same finite matrices and rejects negative eigenvalues. The old static results remain useful as finite-cutoff measurements, with their stated errors.

## F3. Theorem F.1 corrected and restricted

For \(E_F=\frac12\operatorname{Tr}\sqrt A F(A/\Lambda^2)\), the two-derivative local coefficient is

\[
B_F=\frac{1/6-\xi}{16\pi^2}M_F,\qquad
M_F=\int_0^\infty dt\sqrt{\frac{t+m^2}{t}}F((t+m^2)/\Lambda^2)>0.
\]

At \(m=0\), \(M_F=\Lambda^2\bar F\). The old formula omitted the massive threshold dependence; it is valid as a massless or leading-UV result.

For the same operator in the proper-time determinant, with proper-time lower limit \(\epsilon\),

\[
B_{\rm PT}=-\frac{1/6-\xi}{32\pi^2}J_\epsilon(m),\qquad
J_\epsilon=\int_\epsilon^\infty ds\,s^{-2}e^{-m^2s}.
\]

The vacuum ultrastatic reduction and its exact eigenvalue weight are derived in audit section 1. A finite thermal circle additionally has nonzero winding contributions.

With \(\Gamma_E\supset-\int\sqrt gR/(16\pi G)\), the proper-time induced shift is

\[
G_{\rm ind}^{-1}=\frac{1-6\xi}{12\pi}J_\epsilon.
\]

Thus minimal positive-norm scalar matter gives a positive shift in this covariant prescription. The spectral-energy prescription gives the opposite sign. Neither statement fixes a renormalized Newton constant without counterterm/matching conditions.

## F4. Same-background comparison

For both functionals, \(a_2^{\rm conf}=2B\) and \(a_2^{\rm TT}=-B/2\). At \(m^2=0.01,\Lambda=0.4\), the common \(40^2\times160\) minimal-scalar calculation gives:

| Prescription | Conformal \(a_2\) | TT \(a_2\) | TT/conformal |
|---|---:|---:|---:|
| Positive spectral energy | \(3.90875\times10^{-4}\) | \(-9.62771\times10^{-5}\) | −0.2463 |
| Proper time | \(-1.34137\times10^{-4}\) | \(3.48471\times10^{-5}\) | −0.2598 |

The full [results](code/results/same_operator_comparison.json) include \(\xi=0,1/6,1/3\) and two cutoff scales. Nonminimal conformal lattice errors are substantial in some rows; the continuum zero at \(\xi=1/6\) is not inferred from those residuals. Flat subtraction, the fitted volume response and the curvature coefficient are kept separate.

At two derivatives the difference can be matched by a local curvature counterterm. The full finite-cutoff functionals also differ in higher-order terms.

## F5. Theorem F.2 corrected

For the **spectral-energy functional alone**, with a nonnegative nonzero weight and no independent curvature counterterm, the continuum induced static TT stiffness is positive iff \(\xi>1/6\). This is not a no-go for minimally coupled positive-norm induced gravity.

For the **four-dimensional proper-time prescription**, the induced-only two-derivative TT kinetic and gradient coefficients are both positive for \(\xi<1/6\). At \(\xi=1/6\) both vanish at this order. The physically relevant condition after matching is positive total inverse Newton coupling.

A negative static stiffness alone does not prove a tachyon without a specified kinetic term. If a covariant wrong-sign EH term supplies both terms, the issue is the negative kinetic-energy residue rather than a negative propagation-speed squared.

The Born–Oppenheimer observation remains: the unconstrained DeWitt trace direction does not by itself refute positive physical norm of reduced GR. Actual gravitational constraints are needed to justify the reduction.

## F6. Four-dimensional result and limits

An independent continuum determinant expansion includes all ten metric components, second-order operator vertices and the four-dimensional cutoff. Temporal and spatial TT coefficients agree, and the mixed linearized Ward identities pass at order \(q^2\). Audit section 5 provides the calculation and residuals.

After Wick continuation and the appropriate treatment of boundary terms,

\[
\Gamma_L^{(2\ {\rm derivatives})}
=\frac1{16\pi G_{\rm total}}\int N\sqrt h
\left({}^{(3)}R+K_{ab}K^{ab}-K^2-2\Lambda_{\rm cos}\right).
\]

The volume term requires its own renormalization condition. Higher-curvature terms, nonlinear metric quantum dynamics and microscopic gravitational constraints are not established.

## Revised gates

- Gate 5 passes as a supplied covariant scalar/operator/measure calibration.
- Gate 6 now passes for the two-derivative four-dimensional effective-action structure in that calibration, including healthy minimal-scalar induced sign in proper time.
- Promoting the calibrated geometry to an independently dynamical canonical metric remains open. Neither this determinant nor a static curvature fit supplies that promotion.

