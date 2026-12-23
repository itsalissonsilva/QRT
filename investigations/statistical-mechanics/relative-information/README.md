# Relative information and relational equilibrium

At a fixed proper resolution, can the information shared across a boundary balance the matter entropy of a ball? There is an exact statistical mechanism for that balance. It requires a conservation law for an independently specified exchange and a condition on correlations with the omitted systems. A quantum exchange realizes both conditions. The native Wilson control admits fixed-volume stationary variations that violate the proposed entropy stationarity, even at a thermal reference. Its curved vacuum response and its thermal stationarity test probe different questions.

## An exact balance with a measurable remaining term

Let \(X=C_-M_-\) and \(Y=C_+M_+\) denote the complete inner and outer detector outputs. Write \(D\) for matter in the central ball and \(P\) for a purification of \(XY\), including the unobserved collar and any other omitted systems. At finite regulator define
\[
 E_\epsilon=\tfrac12[I(X:Y)-I(M_-:M_+)],\qquad \mathcal S=S(D)+E_\epsilon .
\]
The pure-state identity \(I(X:Y)+I(P:Y)=2S(Y)\) gives
\[
 \mathcal S=S(D)+S(Y)-\tfrac12 L,\qquad
 L=I(P:Y)+I(M_-:M_+).
\]
Here \(I(P:Y)=S(Y)+S(XY)-S(X)\), so determining \(L\) requires no access to a particular purifier. It counts the outer detector's correlations with unobserved systems and the matter information shared across the two detectors. Exchanging the roles of the inner and outer outputs gives an equivalent identity.

For reference marginals \(\sigma_D,\sigma_Y\), let \(K_i=-\log\sigma_i\). With common output algebras and the usual support condition, the following finite difference is exact:
\[
 \Delta\mathcal S=
 \Delta\langle K_D+K_Y\rangle
 -D(\rho_D\Vert\sigma_D)-D(\rho_Y\Vert\sigma_Y)
 -\tfrac12\Delta L .
\]
The sum of the two expectation values is meaningful even when the central matter region overlaps a detector. Interpreting it as a conserved physical charge requires its own argument. One sufficient realization has Gibbs marginals at a common inverse temperature for two independently specified energies whose sum is conserved in the allowed exchange. If the reference also minimizes \(L\) on that family, it maximizes \(\mathcal S\). At first order conservation and \(\dot L=0\) suffice for stationarity. A moving detector requires a specified comparison of outputs, including the shape derivative or any change in register count. The same formulas apply to smoothly transported output states.

The data-processing inequality proves \(E_\epsilon\ge0\). Saturating it at a differentiable interior reference makes \(\dot E_\epsilon=0\), which cannot cancel a nonzero matter slope. In the finite-difference identity the relative entropies use a *fixed* physical reference. This distinction is essential. [Derivation, equality conditions and exchange models](variational/README.md) · [Relative entropy and recovery under a channel](https://arxiv.org/abs/1509.07127)

## Does physical exchange give stationarity?

**A positive example.** A resonant exchange redistributes one excitation between two qutrits. Exchange symmetry and a spin-singlet preparation select a unique reference with Gibbs marginals at \(\beta_{\rm th}\Delta=\log 2\). Purity and the chosen detector algebras give \(L=0\) across the entire pure single-excitation sector. Following preparation, the pulse conserves the two qutrits' combined excitation energy exactly. At the reference it produces \(\dot S(D)=-\log2\) and \(\dot E_\epsilon=+\log2\) nats per radian. The finite decrease of \(\mathcal S\) from its maximum equals the sum of two relative entropies. This is a statistical model with fixed spatial registers and no assigned area or curvature. [Quantum pulse and finite-difference checks](variational/README.md)

**A microscopic Wilson counterexample.** We applied the candidate functional to the connected BCC Wilson control with its native gain operator, a thermal active geometry flavor at half filling in mean, and the test port empty. Writing \(h(k)\) for the Wilson symbol, take a two-sided ensemble tangent of its covariance \(C_t=C_0+t\cos(4k_x)h(k)\). This commutes with \(h\). Its support in position space misses each onsite and nearest-neighbor block used by the rod. The total mean energy and particle number, all native rod readings, detector regions, proper volume and matter marginal stay fixed. The tangent changes a higher conserved mode charge. An isolated Gibbs state cannot realize this population change by its own free evolution.

For the 14-site inner shell and 38-site outer shell at inverse temperature 2, we measured \(\dot{\mathcal S}=+0.08882607\) nats per unit \(t\) on the period-24 specimen. At period 16 the result was \(+0.08882568\). The first law of the *global* Gibbs entropy gives zero along this variation. The new balance resolves the discrepancy quantitatively: \(\dot{\langle K_D+K_Y\rangle}=-0.05998030\) and \(\dot L=-0.29761275\). Integer path enumeration independently proves a nonzero leading coefficient, \(\dot{\mathcal S}=(221/16384)\beta_{\rm th}^{3}+O(\beta_{\rm th}^{5})\), near infinite temperature. Here \(\dot{\mathcal C}_{\rm spec}=\dot{\langle K_D\rangle}=0\). The original gravitational equality reads \(0=0\) along this perturbation even though the proposed microscopic entropy changes. [BCC calculation and its physical domain](native/README.md)

**A fluctuating shared charge.** A connected two-rail exchange Hamiltonian has an exactly known fixed-charge ground state. Its number \(k\) of excitations in the relationship registers fluctuates. In a sector-symmetric family \(\mathcal S\) exceeds the complete first-rail entropy by \(H(k)/2\). Maximizing the candidate therefore predicts a charge variance approaching \(3/2\) times its true value. A reversible, three-rung pulse gives the exact first derivative \((3/10)\log3\) at fixed total charge and zero first-order energy cost. This exposes a shared statistical record that prevents cancellation even for a pure quantum ground state. [Ground-state derivation and twelve-qubit check](exchange/README.md)

## Curvature and the sign in the QRT equation

In the paper's fixed-volume convention \(\dot A=-2\pi\dot{\mathcal C}_{\rm spec}[w_B]=-\frac12\int_B w_B\,\dot R^{(3)}\,dV\). Define the finite-resolution residual on **the same variation** by \(\dot{\mathcal R}_\epsilon=\dot E_\epsilon-\eta_\epsilon\dot A\), using a prior flat calibration. With differentiable output states, the two identities combine to give
\[
 \dot{\langle K_D\rangle}-2\pi\eta_\epsilon\dot{\mathcal C}_{\rm spec}
 =\dot{\langle K_D+K_Y\rangle}-\tfrac12\dot L-\dot{\mathcal R}_\epsilon .
\]
This equation separates three questions one can check independently. Does the physical transformation conserve the indicated modular sum? How much does the information shared with omitted systems and between the matter outputs change? How accurately does the calibrated boundary information follow area? Independent vanishing is sufficient. Compensating nonzero terms are also possible and would need their own dynamical explanation. [Manuscript's relational-response theorem](../../../manuscripts/geometry-of-relationships/source/sections/s7_gravity.tex)

We reran the localized stationary Wilson profile at \(R/\epsilon=4\). In its continuum Dirac sector the observed \(\dot E_\epsilon=+0.00207328\) nats per radian of microscopic mixing, while the flat calibration gives \(\eta_\epsilon\dot A=+0.00224135\). Thus \(\dot{\mathcal R}_\epsilon=-0.00016807\). The compensated central matter cut has zero entropy slope in this comparison. A good prediction of the geometric term is compatible with a nonstationary *sum*. [Fresh curvature and plane calculations](native/README.md)

For the continuum acoustic control with an inner ball and an exterior across a symmetric collar, we derived the next term at a round flat reference for smooth conformal rod tangents whose fixed-mask information has zero first derivative. With \(\eta_s\) measured from the flat sphere's radial entropy slope,
\[
 \frac{\dot E_\epsilon}{\eta_s}
 =\dot A+\epsilon^2\int_{\partial B}
 \left(\frac{\dot R^{(3)}}{12}-\frac{5\,\dot{\mathrm{Ric}}^{(3)}(n,n)}{24}\right)dA
 +O(\epsilon^4)
\]
at fixed reference radius and smooth deformation. For the earlier quadratic profile it gives the exact factor \(1-5\epsilon^2/(12R^2)\). A held-out smooth deformation has \(\dot V=\dot A=\dot R^{(3)}|_{\partial B}=0\) and a nonzero information derivative from the normal Ricci term. In the same scalar vacuum at \(R=64.5,\epsilon=16\), the inner-ball/exterior readout gives \(-0.007728\) nats per unit deformation. Restricting both detectors to shells one gap wide gives \(+0.003368\) nats. Detector aperture alone can reverse the sign. If \(\eta_s\) itself scales as \(\epsilon^{-2}\), a correction of order \(\epsilon^2\) in the *normalized* response can be finite in entropy units. These tests do not determine a bulk \(R^2\) or Weyl coupling. [Curvature expansion, held-out profiles and scalar covariance tests](curvature/README.md)

## Implication for the equilibrium hypothesis

The missing dynamical statement can now be measured. For the same physical transformations that move a ball and its matter, one needs control of the modular exchange, the two omitted-information contributions, and the absolute finite-resolution residual in the small-ball limit. The shift of a free Wilson mode shows why specifying admissible transformations is necessary. It changes information without changing any local rod. The qutrit exchange shows how a genuine microscopic conservation law can enforce cancellation. A curved spacetime realization still requires all these tests on one system with nontrivial matter modular flow.

We quantified the rod-insensitive variation on a five-dimensional family of Wilson mode occupations. At inverse temperature two, the greatest absolute collar response divided by \(\sqrt{2D(\rho\Vert\sigma)/N}\) in the infinitesimal limit is 0.027357 for the specified shells, where \(N\) is the number of stations. Fixing the additional charge changed by the original test still leaves a response of 0.002956. Periods 32 and 40 agree on these numbers. This is a susceptibility within a specified family of ensemble changes. It supplies a way to compare independently justified restrictions on admissible variations. [Fixed-rod susceptibility and direct relative-entropy test](susceptibility/README.md)

## Reproduction and provenance

The archive includes the solvers, raw numerical outputs, the prior BCC control package and the article's statement of the relational theorem. Run the following from the extracted root with Python, NumPy, SciPy and threadpoolctl. The experiment reports give commands for repeating the larger calculations.

~~~powershell
python -B investigations/statistical-mechanics/relative-information/verify.py
~~~

The sources of the three-profile figure and the original spherical correction are the [collective-geometry experiment](../../emergent-geometry/collective-geometry/README.md) and its [elastic-ball report](../../emergent-geometry/collective-geometry/elastic_ball/README.md). The work-package labels beside the pasted figures refer to other project notes.
