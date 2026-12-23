# WP11G — Einstein dynamics and gravitational response

Revised 28 November 2026. This version corrects the Hamiltonian constraint and incorporates the four-dimensional response calculation. The [previous version](archive/pre_sign_audit/WP11G_einstein_dynamics_and_response.md) and [full audit](WP11_SIGN_AUDIT.md) are available.

## G1. The correct conditional Hamiltonian

For the GR branch with canonical metric \(h_{ab}\), momentum \(\pi^{ab}\), and the usual HKT representation assumptions,

\[
\mathcal H_\perp=
\frac{16\pi G}{\sqrt h}
(\pi^{ab}\pi_{ab}-\tfrac12\pi^2)
-\frac{\sqrt h}{16\pi G}({}^{(3)}R-2\Lambda_{\rm cos})
+\mathcal H_m,
\qquad
\mathcal H_a=-2h_{ab}D_c\pi^{bc}+\mathcal H_{m,a}.
\]

Here the scalar loop has been integrated out; any remaining matter in this simple displayed decomposition is minimally coupled. Keeping an explicit nonminimal \(R\phi^2\) field instead changes the canonical momenta and requires its full coupled Hamiltonian.

The previous curvature-only expression omitted the gravitational kinetic term and had the wrong potential sign. A curvature potential alone has vanishing self-Poisson bracket and cannot realize the normal-deformation algebra. HKT assumes a canonical metric sector; it does not construct one from matter energy densities.

## G2. Three levels of constraint evidence

| Level | What is actually supported |
|---|---|
| Matter on fixed geometry | The normal-normal energy-density bracket identifies the same characteristic metric as the matter principal symbol. This is the bracket tested by the lattice code. |
| Full parametrized field theory | Continuum embedding constraints \(C_\mu=P_\mu+h_\mu[X,\phi,\pi]\approx0\) are a supplied framework. Embedding momenta are absent from the existing lattice bracket code. |
| Dynamical gravity | Independent metric canonical pairs and their gravitational constraints have not been derived. |

Although the PFT spatial metric depends on canonical embeddings, the target geometry remains fixed. Embedding changes do not supply independent target-metric variations or propagating gravitons. A source effective action does not change that phase space.

## G3. Four-dimensional response

The [new determinant calculation](code/common_measure_audit.py) expands \(D_g=-\nabla_g^2+m^2+\xi R_g\) using a common four-dimensional proper-time cutoff. It includes all ten metric components, hence lapse and shift perturbations, and both the two-vertex loop and the second-order operator vertex.

For TT polarization \(e=\operatorname{diag}(0,1,-1,0)\), the coefficients of amplitude squared times temporal and spatial momentum squared are separately

\[
C_t=C_s=-B_{\rm PT}/4.
\]

At \(\epsilon=6.25,m^2=0.01,\xi=0\), both are \(1.68521655302931\times10^{-5}\). The full \(q^2\) quadratic form obeys the four gauge null-vector identities, including mixed contractions, to \(1.11\times10^{-19}\) absolute error across the tested masses/couplings. A flat-background cosmological tadpole subtraction is part of this test.

The result is the Lorentzian bulk combination
\({}^{(3)}R+K_{ab}K^{ab}-K^2\), with one coefficient. This is stronger than the old static TT/conformal ratio but remains a continuum calculation with supplied covariance.

## G4. Conditional physical interpretation

If this metric is independently made dynamical, if the GR constraints apply and if \(G_{\rm total}>0\), the two-derivative theory has two physical TT polarizations and their characteristic speed is the calibrated matter speed. The off-shell ten-component Hessian has four gauge null directions; its remaining rank six is not a propagating-mode count.

With \(h_{ij}=(1+2\psi)\delta_{ij}\), the static constraint gives \(\nabla^2\psi=-4\pi G_{\rm total}\rho\). With negligible anisotropic stress, \(\Phi=-\psi\), hence an attractive potential \(\Phi=-G_{\rm total}M/r\) for positive \(G_{\rm total}\).

The response coupling in this argument is the action coefficient, not a separate measurement. In proper time, minimally coupled scalars give a positive induced shift; the old requirement \(\xi>1/6\) applies only to the spectral-energy static functional.

## G5. Universality and Ward identities

The existing two-species bracket test supports common characteristic coefficients when one demands a single deformation generator in the tested scalar ansatz. Universal coupling to one metric remains conditional on the common covariant matter action; full nonlinear gravitational self-coupling is not independently reconstructed.

The new Ward check is a four-dimensional, all-component, two-derivative check of the induced functional. It does not prove anomaly-free microscopic quantum closure or a finite-momentum nonlocal Ward test. A nonzero uncancelled volume tadpole would require the corresponding Ward contact terms.

## Revised gates

- Gate 7 remains open: no gravitational field equations follow from the principal model's allowed embedding variations.
- Gate 8 is conditional: correct Newtonian sign and two TT polarizations follow in the independently dynamical GR extension with positive total coupling.
- The new result removes the regulator-sign objection to that extension; it does not derive the extension.

