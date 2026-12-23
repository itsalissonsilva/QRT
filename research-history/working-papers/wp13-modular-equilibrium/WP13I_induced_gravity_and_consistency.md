# WP13I — Induced gravity and remaining consistency requirements

28 November 2026. **The corrected WP11 action/entropy correspondence is retained. WP13 has no independently measured gravitational equilibrium coefficient to compare with it.** This package does not repeat the large supplied-background determinant calculation.

## I1. Authoritative baseline and units

`research-history/working-papers/wp11-constrained-gravity/WP11_SIGN_AUDIT.md` supersedes the original universal negative-Newton-coupling interpretation. For one positive-norm scalar, the supplied covariant operator is \(D_g=-\nabla_g^2+m^2+\xi R_g\). The proper-time cutoff \(\epsilon\) has units length squared. The dimensionless one-loop determinant gives

\[
J_\epsilon(m)=\int_\epsilon^\infty\frac{e^{-m^2s}}{s^2}ds
=\frac{e^{-m^2\epsilon}}\epsilon-m^2E_1(m^2\epsilon),
\]

\[
G_{\rm ind}^{-1}=\frac{\hbar(1-6\xi)}{12\pi}J_\epsilon(m),\qquad
\eta_{\rm ind}=\frac{1-6\xi}{48\pi}J_\epsilon(m)
=\frac{G_{\rm ind}^{-1}}{4\hbar}.
\]

These conventions follow the same physical effective action, scalar measure, regulator and counterterms. For nonminimal coupling, the cone/generalized entropy includes the contact contribution \(-\xi A J/(8\pi)\); the matter von Neumann area term alone is \(AJ/(48\pi)\). Omitting the contact term creates a false mismatch. The heat-kernel coefficient is independently documented in [Vassilevich, Eq. (4.27)](https://arxiv.org/pdf/hep-th/0306138).

The minimal scalar shift is positive. At \(\xi=1/6\) this two-derivative induced contribution vanishes, and for larger \(\xi\) its sign changes; none of these statements is a universal claim about the total renormalized Newton coupling. Bare terms, counterterms, field content and a measurement prescription remain relevant. A positive spectral zero-point-energy functional and a covariant proper-time determinant are different regulated functionals, as the sign audit demonstrates.

## I2. What can actually be compared in WP13

| Coefficient | Present status | Independence |
|---|---|---|
| \(\eta_{\rm action}\) | Established in supplied WP11 scalar calibration | Calculated from determinant coefficient |
| \(\eta_{\rm entropy}\) | Matches in same-regulator generalized entropy | Same operator, measure and counterterms; consistency rather than independent microscopic selection |
| \(\eta_{\rm eq}\) | Not obtained from the physical vacuum/variation domain | No successful nontrivial gravitational equilibrium test |
| QEC central edge entropy \(\log d_z\) | Exactly computed in WP13F | Independent entropy contribution in a supplied encoding, with no demonstrated universal physical-area relation |

The finite fixed-geometry negative controls have nonzero matter response and zero geometric response for all \(\eta\). Thus they cannot determine \(\eta_{\rm eq}\) by regression. Setting \(\eta=1\) in diagnostic output is a declared dimensionless test convention, not a gravitational measurement. Defining area as \(\log d_z/\eta\) would make equality tautological and is not performed.

The three-dimensional Wilson–Dirac calibration is not the WP11 scalar determinant. Its field content and lattice regularization differ. No coupling equality is inferred across these two supplied models. A future comparison must identify a common matter sector, measure, regulator, physical geometry and independently measured area response. UV contributions already absorbed into the gravitational action cannot be counted again as an additional matter entropy term.

## I3. Canonical and holographic scope

WP12's reduced quantum shape phase space remains useful, but the current free-fermion benchmark has externally specified link geometry. It supplies no independent gravitational metric momentum, Einstein–Hilbert symplectic pullback or hypersurface-deformation generators. Internal charge/gauge constraints do not establish the deformation algebra with dynamical metric structure functions. This secondary test is left open, without treating a full ADM derivation as a prerequisite for the conditional route in WP13G.

Complementary recovery supplies a precise entropy decomposition in the finite QEC model. The [Harlow algebraic framework](https://arxiv.org/abs/1607.03901) and [JLMS](https://arxiv.org/abs/1512.06431) are relevant precedents. They do not supply an unproved holographic dictionary for the present network, and tensor-network cut capacity is not identified with independently reconstructed area. No RT relation or complete gravitational dynamics is derived.

**Decision:** Gate 8 retains the existing common-measure benchmark but does not achieve an independent three-way normalization. This limitation does not alter the earlier finite operational reconstruction results.
