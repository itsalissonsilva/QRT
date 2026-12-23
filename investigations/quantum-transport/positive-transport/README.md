# Positive exterior correlations and optical focusing in a relativistic vacuum

**A physical interaction can determine the positive exterior correlation factor and the optical area in the same relativistic vacuum.** We obtain a nonzero first-order equality for a specified clock and a physically selected scalar excitation. We calculate the correlation spectrum from the microscopic matter vertex, the stress from a separate pressure measurement, and the local rod from a communication price. The coefficient is fixed before the comparison. A second clock in the same vacuum gives an oppositely signed area change. The result identifies a common physical cause on this sector and leaves the species-independent gravitational law open.

There is also a distinction between two possible claims. The full positive factor records how correlations are distributed across boost frequencies, transverse modes and species. Focusing uses one modular-weighted integral of that factor. Different preparations can have identical optical area histories on an entire null sheet, and the same weighted integral, while their positive spectra differ. Equality of the full spectrum is a stronger requirement than the relational equation needs.

## One vacuum, three independent readings

Consider two positive-norm Dirac species coupled to two components of a scalar condensate in \(3+1\) dimensions. Their physical masses are \(m_1=M\sin\theta,\ m_2=M\cos\theta\). An angular vibration \(\phi=f\,\delta\theta\), of mass below both fermion-pair thresholds, produces native mass slopes \(g_1=m_2/f,\ g_2=-m_1/f\). The vacuum preserves Lorentz symmetry. A matter pulse with spectral support at the angular pole selects the same state for all readouts. The calculations below are to first order in the state variation and leading Yukawa order. Units are \(\hbar=c_{\rm light}=1\).

| Reading | How the coefficient is obtained |
|---|---|
| Exterior correlation spectrum | The light-front Dirac Hamiltonian gives the positive-to-negative-frequency pair amplitude for each flavor, including its two spin components. Restricting it to the physical cut and taking its polar derivative gives \(\delta H\), with \(H=|X|\) for cross covariance \(X\). |
| Matter completion and stress | The independently known vacuum weight \(2\pi\sigma/\sinh(\pi\sigma)\) contracts \(\delta H\). Both real flavors enter. The resulting \(c/\phi=0.00368236464\) also equals \(-2\pi\tau\) from an independent equal-time Dirac pressure integral, where \(\delta T_{kk}=\tau\partial_k^2\phi\). |
| Transverse area | The mass phase and interference fringes of probe species \(i\) read a length factor \(1+b_i\phi\), \(b_i=g_i/m_i\). A local binary-label task charges a qubit when the two endpoints lie on opposite sides of a randomly placed fringe threshold. Its mean charge per proposed task gives that same rod scale. The length of each transverse Jacobi vector then gives \(d_i=\delta a_i/a_0=2b_i\phi\). |

With \(m_1=1,m_2=2,f=20,\mu=0.16\), the flat pressure and clock calibrations predict \(\eta_1=0.0184118\). The modular spectral calculation gives, for the full profile of the selected excitation in every null direction,
\[
 c=\eta_1 d_1,\qquad c''=-2\pi\,\delta T_{kk}=-\eta_1\,\delta R^{(1)}_{kk}.
\]
Reversing the perturbation reverses the profiles. The finite sum over both flavors cancels the leading ultraviolet divergence of the state response because \(\sum_i m_i g_i=0\). An absolute moving-aperture vacuum entropy has a separate detector response. The rod uses a specified local service in the optical and slowly varying limits. Its finite-chart threshold probabilities were checked by raw trials. The calculation establishes the negative state entropy derivative; its identification with optimized completion uses the regulated original-energy hypotheses described below. [Complete derivation, calibration and code](collective/README.md)

The second clock has \(b_2=-0.025\) where \(b_1=+0.1\), and consequently gives \(\eta_2=-0.0736473\). Everything on the statistical side is held fixed, including the state and both flavors in the receiver. In this phase, demanding a common nonzero fractional gain \(g_i/m_i=b\) would give \(0=\sum_i m_i g_i=b\sum_i m_i^2\). The sign disagreement therefore follows from the same microscopic relation that made the state response finite.

## How much of the spectrum the optics determines

In the free Dirac reference, choose the convention in which the exterior partner is \(i\) times affine reflection. For an incoming particle and hole of positive affine momentum magnitudes \(p,q\), let \(A\) include their spin and transverse overlaps. At cut \(v\) their contribution is
\[
 \delta H_{\sigma\sigma}
 =-\frac{\tanh(\pi\sigma)}{2\pi\sqrt{pq}}\,
       \operatorname{Im}\!\left[A e^{i(p+q)v+i\sigma\log(p/q)}\right].
\]
This follows by Mellin transforming the prepared two-point function on both sides of the cut. The modular-weighted integral and the local point-split stress can then be calculated separately. They give \(c''=-2\pi\delta T_{kk}\) for each transfer and each smooth superposition. A direct wavepacket calculation at 51 cuts and transverse locations gave a maximum difference of \(7.61\times10^{-13}\) between the positive-factor entropy response and the integrated boost. These are numerical checks of continuum identities. [Full off-diagonal polar derivative and wavepacket tests](dirac/README.md) · [Vacuum null modular generator](https://arxiv.org/abs/1703.10656)

For scalar-bilinear matter preparations, the pair amplitude at fixed total momentum has a known spin and angular structure times a single source amplitude. On a band with nonzero response, a complete **spacetime** optical measurement determines that amplitude. The formulas then reconstruct the full leading positive factor. For general preparations, flavor-antisymmetric transfers can change individual spectra without producing a first-order singlet optical signal. Even for scalar preparations, restriction to one null sheet loses a momentum component. The left panel below gives two explicit four-dimensional preparations with identical optical histories on that sheet. Their boost spectra differ; the independently weighted integrals agree to \(1.5\times10^{-13}\) in the calculation. [Source selection and reconstruction](scalar_exchange.md)

![The spectra of two sources with equal null-sheet area, and a broadband test of independently calibrated scalar exchange.](polar_and_optical.png)

The right panel uses a second relativistic construction. A physical scalar mediates between a fermion-pair preparation and a heavy clock. For massless exchange, the positive modular response (circles) follows the flat-calibrated optical reading (solid line) over four different pair masses. Giving the mediator a mass changes its physical dispersion; retaining the calibration gives the dashed line. The two panels compare separate source preparations in the same scalar-exchange model. [Source, units and figure code](plot.py)

## Does the matching survive a change of energy or clock?

In the exchange model the answer can be derived as a function of invariant energy. Let \(s=P^2>4m^2\) be the squared invariant pair mass, \(B_P\) the prepared scalar density, \(\mu\) the mediator mass, \(y\) its coupling to the source of mass \(m\), and \(Y\) its coupling to the clock of mass \(M\). With no homogeneous incoming scalar wave, the directly weighted fermion spectrum and optical area have the amplitudes
\[
 c_P=-\frac{2\pi m}{3s}B_P,\qquad
 d_P=\frac{2Yy}{M(s-\mu^2)}B_P,\qquad
 \eta(s)=-\frac{\pi mM}{3yY}\frac{s-\mu^2}{s}.
\]
The \(1/s\) in the first reading comes from the boost-frequency integral and the spin trace. The propagator in the second is independently fixed by the native wave equation. This is why a common source can sometimes match the complete affine profile across multiple energies. The comparisons use a weak-coupling, vacuum-subtracted state response and a heavy-probe optical limit.

- **Across a band.** Massless exchange supplies exactly the required frequency dependence at this order. Opposite scalar charges give positive \(\eta\); common fractional mass coupling gives negative \(\eta\). Across three launch directions and four independently chosen pair masses, the numerical relative RMS discrepancies were below \(10^{-9}\). These are errors in evaluating the leading formulas, not bounds on radiative or optical corrections.
- **With common fractional clock coupling.** A heavier exchanged scalar gives a positive \(\eta\) below its pole on a fixed timelike mass shell. A preparation with nonzero bandwidth samples the predicted dispersion of \(\eta(s)\). For a transparent reciprocal scalar exchange with positive spectral measure and momentum-independent vertices, every positive branch obeys \(d\log\eta/d\log s\le-1\). This limits a specific candidate mechanism for a universal coefficient. [Proof, direct spin traces, forced wave equation and held-out tests](scalar_exchange.md)
- **For a tensor-valued optical response.** The Volkov–Akulov Goldstino gives an independent example in which a symmetry fixes the leading probe coframe from a physical Weyl bilinear. The resulting relation for minimally coupled probes is \(d=-\hbar\Box c/(\pi F^2)\), in the signature and normalization of that report. There are two extra derivatives relative to a constant entropy–area coefficient. Two preparations with equal full stress and probe metric still differ in their boost spectra. [Coframe, source and optical determinant](alternative/README.md)

## Implication for the relational equation

For the angular excitation and a specified clock, all three quantities in the proposed focusing relation have now been calculated from one relativistic effective theory. The result is a first state variation of the *same vacuum*, with a common affine reference and independent spectral and optical calibrations. The finite-regulator pure-state preparation and original-energy budget give \(\delta C_M=-\delta S_M\) on their specified domain. Its continuum use here is for a matched, vacuum-subtracted response on a transported receiver. A raw proper-resolution entropy, arbitrary non-Gaussian perturbations and an exact finite-coupling gravitational phase are separate open problems. [Receiver, completion and regulator order](scalar_exchange.md)

**The remaining physical requirement is one positive, clock-independent optical response to independent stress perturbations.** The angular mode tests one stress family generated by one scalar wavepacket. Null directions can be varied freely on it; the rest of the matter stresses and the second clock supply independent tests. If a common response with matched affine anchors holds for arbitrary physical stress variations and all null directions, conservation and the Bianchi identity give the linearized Einstein equation up to the vacuum constant. With the established fixed-volume ball and common-lapse hypotheses one then obtains \(\delta\langle K_B\rangle=2\pi\eta\,\delta\mathcal C_{\rm spec}[w_B]\). None of the coefficients measured for these individual clocks supplies a universal Newton constant.

## Reproduction

Run the following from the workspace parent with Python, NumPy, SciPy and threadpoolctl. The verifier copies the solvers into a fresh temporary directory, regenerates all five numerical archives and compares their entries. Matplotlib is required only to regenerate the figure.

~~~powershell
python investigations/quantum-transport/positive-transport/verify.py
~~~

[Verification program](verify.py) · [Recorded reproduction](verification.json) · [Detailed three-end quadrupole derivation from the preceding investigation](../common-transport/partner/quadrupole.md)
