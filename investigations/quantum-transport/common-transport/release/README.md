# Autonomous transport after the preparing source is released

The oscillator preparation, transmission tariff and propagating probe can be compared with **every preparing detuning off**. The unperturbed many-body Hamiltonian generates the state evolution, the bond measurements and the later probe propagation. A large number of independently fluctuating copies gives a controlled optical limit even when the carrier moves faster than the internal bond dynamics. In this model, a varying transverse optical area tracks the matter-bank completion to first order across an entire pulse. The resident matter still lacks a relativistic vacuum boost.

## One physical Hamiltonian and its preparation

Use the [paired oscillator BCC model](../partner/README.md), with \(N\) copies \(l\) of the two endpoint modes \(a,b\) on each edge. In units \(\hbar=1\) let
\[
 H=H_R+\sum_e X_e\otimes T_e,\quad
 H_R=\sum_{e,l}\{\omega(n_a+n_b)+\gamma(ab+a^\dagger b^\dagger)\}_{el},\quad
 X_e=N^{-1}\sum_l Q_{el}^2,\qquad Q=(q_a-q_b)/\sqrt2 .
\]
\(T_e\) is the original Hermitian Wilson transfer, including its edge contribution to the on-site Wilson difference. It conserves carrier number. Each copy contributes equally to the ordinary parity-even carrier intensity. The \(1/N\) keeps one bond's flat speed finite as the number of copies is varied. Stability in the one-carrier sector is assured for sufficiently large \(N\) at any fixed finite carrier hopping, since each copy's negative quadratic perturbation is bounded in form by \(\|T_e\|Q_{el}^2/N\) and the free oscillator has strictly positive stiffness. We prepare in the *conserved zero-carrier sector*, where all \(T_e\) annihilate the empty carrier vacuum. This does not minimize over different carrier fillings.

Prepare with \(H-s\sum_{e,l} f_e n_{a,el}\). The biases act on measured matter endpoints. At native rest-clock time zero switch them all off. The subsequent resident state is the product of independently evolving squeezed pairs. For a bank containing the source at preparation the original energy and matter record uniquely certify that state at time zero. For any subsequent cut, the original energy still exceeds the finite-volume vacuum energy by \(O(s^2)\). The entropy maximum at the same original energy budget and fixed matter record has global entropy \(O(s^2|\log s|)\), since the finite collection of gapped oscillators has a finite low-temperature partition function. Hence the *first variation* of matter-conditioned completion is \(-\delta S_M\) for these receivers even when source containment or finite-bias uniqueness is unavailable. No bond reading is included in the matter constraints.

The bank retains the assigned matter endpoints on the entrance side of the chosen cut, including fully enclosed pairs and the empty local carrier modes. Its active endpoint marginal has the geometric occupation distribution of mean \(n(t)\); its entropy is \(h(n)=(1+n)\log(1+n)-n\log n\). A second remote boundary may be kept in an unperturbed region. Raw crossing counts, finite pixel assignment and the distinction between a family of equal-time banks and a full causal null algebra are as in the paired model. The ground has finite entanglement across a cut, despite the zero carrier number.

The entropy-bound ordering is uniform *per copy* at a fixed finite lattice. The original energy excess is at most \(N C s^2\) for the bounded source profiles, and the empty-carrier partition function factorizes exactly across copies. Thus dividing the Gibbs upper bound by \(N\) gives \(O(s^2|\log s|)\) uniformly in \(N\). A large total preparation energy across many copies does not create an extra per-copy first variation.

## What survives the release

Let \(m=\langle ab\rangle\) and \(n=\langle n_a\rangle=\langle n_b\rangle\). Difference-charge conservation and a pure Gaussian pair give \(|m|^2=n(n+1)\); the far endpoint remains the exact number partner with a time-dependent pair phase. At the unperturbed vacuum \(m_0=-\gamma/(2\Delta)\), \(2n_0+1=\omega/\Delta\), \(\Delta=\sqrt{\omega^2-\gamma^2}\). At every post-release time, differentiating purity about that *stationary* reference yields
\[
 \delta\operatorname{Re}m=-(\omega/\gamma)\delta n.
\]
Equivalently \(2\omega\,\delta n+2\gamma\,\delta\operatorname{Re}m=0\) is the vanishing first variation of the independently conserved original pair energy. The imaginary part of \(m\) is allowed to vary. In particular the real-squeezing, static formula for \(n\) as a nonlinear function of \(\langle Q^2\rangle\) need not remain true at finite bias after release. The above *differential* does.

Write \(u=\langle Q^2\rangle=n+\tfrac12-\operatorname{Re}m\) and \(u_0=(\omega+\gamma)/(2\Delta)\). A physical time-resolved pulse on the port has squared inclusive intensity \(\langle X_e^2\rangle=u_e^2(1+2/N)\) by independence and Gaussian fourth moments. Divide its square root by the single flat reading \(u_0\sqrt{1+2/N}\). The dimensionless inverse-price gain is \(J=u/u_0\), and \(\delta n=\gamma\,\delta J/(2\Delta)\) after release. This instantaneous measurement uses a pulse short compared with internal motion.

For the tested real number bias \(f_e\), the Heisenberg equations \(\partial_t n=-2\gamma\,\operatorname{Im}m,\ \partial_t m=-i[2\omega m+\gamma(2n+1)]\) give
\[
 \delta J_e(t,z)=\frac{\gamma}{2\Delta^2}\, f_e(z)\cos(2\Delta t)
\]
at physical time \(t\). Complex squeezed-state tangents can include the other quadrature. The identity between the entropy and gain differentials at a fixed time holds for those Gaussian tangents too. The independently measured empty-carrier quadratic commutators have the same oscillator poles \(\pm\Delta\) everywhere once the bias is removed. A small auxiliary matter clock pulse on independent copies therefore supplies a common position-independent native clock, including in a perturbed state.

## Why an actual carrier sees the mean gain

Fix a normalized one-carrier wavefunction \(\chi(0)\), and write \(\omega_R(t)=e^{-itH_R}\omega_R(0)\) for the *independently prepared* resident state in absence of a test carrier. Let
\(i\partial_t\chi(t)=\sum_e u_e(t)T_e\chi(t)\).
Subtract the product reference evolution \(\omega_R(t)\chi(t)\) from full joint one-carrier evolution. Duhamel's formula and vanishing connected covariance between distinct edges give
\[
 \|\Psi(t)-\omega_R(t)\chi(t)\|
 \le \int_0^t
 \left[\sum_e \frac{2u_e(\tau)^2}{N}\,\|T_e\chi(\tau)\|^2\right]^{1/2} d\tau .
\]
Restore \(1/\hbar\) in front of the integral for energy-dimensioned \(T_e\). The bound uses \(\|(X_e-u_e)\omega_R\|^2=2u_e^2/N\); it does not assume that adding the carrier leaves a finite-\(N\) medium unchanged. Each \(T_e\) only acts on the carrier at the edge endpoints. Fixed BCC degree bounds \(\sum_e\|T_e\chi\|^2\) by a degree constant times the squared single-link hopping scale, uniformly in the number of cells. The finite array bound applies to bounded position and aperture readouts. To recover conditioned centroids the detected probabilities must stay bounded away from zero.

This estimate replaces a slow, weak-elastic-probe restriction. A geometric-optics window requires \(a_{\rm lat}\ll\lambda_{\rm wave}\ll L_{\rm texture}\) and \(\lambda_{\rm wave}/v_{\rm flat}\ll\Delta^{-1}\). First choose the waveband, measurement time \(T\), and nonvanishing small source bias. Choose \(N\) so the bound is much smaller than the sought change and the finite launch-label separation. For a centered state derivative with step \(s\), a sufficient ordering is \(T\sup\|T_e\|/(\hbar\sqrt N)=o(|s|)\) at fixed macroscopic detector and then shrink the source step. Taking the deterministic mean-carrier limit first also suffices. The generic Duhamel bound controls the unscaled transfer to a specified accuracy; it does not prove an exact equality of source derivatives at every fixed \(N\). In particular it does not yield an absolute macroscopic residual tending to zero after multiplying an \(O(N^{-1/2})\) optical error by the extensive \(N\)-copy entropy coefficient.

For an independent finite-\(N\) quantum test, restrict the *carrier* to two adjacent ports of a single bond with \(T_e=t_h\sigma_x\). In its symmetric and antisymmetric sectors each relative oscillator evolves exactly under \(H_-^{\rm osc}\pm(t_h/N)Q^2\). Only the relative oscillator potential changes; the center oscillator cancels from the branch overlap. If \(\ell\) is the exact overlap for one Gaussian mode, the probability to cross the link is \([1-\mathrm{Re}(\ell^N)]/2\). This measures the full, unconditioned quantum transfer after releasing the original bias. The deterministic prediction is \(\sin^2(t_h\int_0^t u(\tau)d\tau)\). At \(t_h=4,\Delta=0.8,s f=0.08,t=1.12\), the exact probabilities for \(N=32,128,512,2048\) are \(0.55310,0.78888,0.92533,0.96787\), respectively, compared with \(0.98290\) from the independently integrated mean. Source derivatives at zero bias and two earlier readout times are also archived. The remaining finite-copy effects are substantive. This exact experiment concerns a single link, and the Duhamel bound gives the extension to the full graph.

## Nonstationary null transport and both affine anchors

For layers uniform in two transverse coordinates, the flat-calibrated BCC star gives the inverse spatial metric \(h^{-1}=A^2\), where \(A=\sum_e J_e\,e e^T/4\). This follows independently from the direct inclusive transfer meter and from the mean Wilson band. With the common rest-clock calibration the metric is \(ds^2=-dt^2+h_{ij}(t,z)dx^idx^j\). In a unit-emitter-frequency parallel bundle normal to the flat entrance the two transverse covariant momenta vanish. The two transverse translations are thereby orthogonal connecting Jacobi fields at equal affine parameter, even with time dependence. Thus the relative area is \(\sqrt{\det h_{\perp\perp}(t(v),z(v))}\). The photon frequency is generally changing, so setting \(v=t\) in the *perturbed* metric would be incorrect. The solver integrates Hamilton's null equations for \(t,x,y,z,p_z,-p_t\). The reference area is constant; differentiating its sampling point contributes zero to the linear area response. The undisturbed reference entropy density likewise has zero sampling derivative.

For a cubic axial launch \( \delta a/a_0=-\frac12\sum_e\delta J_e\). Each port species crosses a full axial face with flat density \(\rho_0=1/(4a_{\rm lat}^2)\). The \(N\)-copy crossing-bank entropy and independently priced optical area yield the per-copy identity in the stated optical limit
\[
 \frac{c_N(v)}{N}
 =-\rho_0 h'(n_0)\frac{\gamma}{2\Delta}\sum_e\delta J_e(t_0(v),z_0(v))
 =\eta_1\frac{\delta a(v)}{a_0},\qquad
 \eta_N=N\eta_1=N\rho_0\log(1+1/n_0)\frac{\gamma}{\Delta}.
\]
Profiles supported strictly away from the entrance have zero variation of both initial area and expansion. Differentiating along this same anchored affine coordinate gives \(c_N'/N=\eta_1\delta\theta\) and \(c_N''/N=-\eta_1\delta R_{kk}\) for the probe metric in linear optics. The Ricci calculation uses all four spacetime components and the independently evaluated first and second \(t,z\) derivatives of the price metric. This relates a resident information profile to probe geometry in this medium. No equation for the physical stress of the resident matter was used.

Spatial coordinates in the solver are \(x/L\), clock time in units \(L/v_{\rm flat}=2.4\) inverse bare oscillator frequencies, and \(v\in[0,1]\) is affine distance in units of \(L\). Derivatives of the reported dimensionless area with respect to physical affine length carry \(1/L\) and \(1/L^2\). The microscopic transverse density uses lattice units separately. No sub-site texture is assumed. Three continuum profiles at source step \(10^{-4}\) give a maximum per-copy completion–area defect below \(1.42\times10^{-10}\) between the mean-propagation ray solution and directly evolved resident entropy. The independent Ricci check has maximum absolute error \(0.00184\) in these macroscopic curvature units. These are continuum ray and finite-difference errors; they do not bound microscopic finite-wavelength or finite-copy errors. The numerical examples launch along \(z\); cubic permutations give the corresponding rotated preparations. General transverse gradients and tilted planes require their own area/crossing comparison. [Autonomous solver](released.py) · [All profiles, frequencies and finite-copy measurements](released.json)

## Scope of the correspondence

The perturbations change the quantum variables that carry both information and transmission, and all ray measurements take place after release under the original interaction. The measured crossing densities and sector restrictions remain essential. \(\eta_N\) is finite and fixed independently at each specified regulator, while it grows with the number of resident copies per reference area. The exact per-copy relation in the deterministic optical limit supplies no finite species-independent Newton constant.

The complete *unbiased* energy of each resident bond pair is stationary to first order and remains so at every subsequent time. Its two endpoint readings under the symmetric physical split are equal. Consequently their boost-weighted original energy still has zero response even on profiles with \(c_N''\ne0\). There is no separately verified Lorentz-covariant null stress for these gapped resident oscillators, and suppression of carrier–medium entanglement does not provide one. The released protocol establishes a nontrivial autonomous entropy–Jacobi mechanism for the medium and probe. It leaves the identification with the vacuum modular stress of the complete retained matter and the gravitational relational equation open.
