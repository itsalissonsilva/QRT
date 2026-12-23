# The positive null correlation spectrum of a dynamical angular mode

A scalar excitation in a relativistic vacuum can change the positive exterior correlation factor and a physical clock through a single native interaction. The response can be obtained from the actual fermion pair wavefunction. Two physical flavors coupled to an angular vibration give a finite first-order state response and an independent optical test. A second clock in the same system also exposes the limit of the construction.

## Preparation and domain of the calculation

Use units \(\hbar=c_{\rm material}=1\). Two positive-metric Dirac fields have Yukawa masses \(m_1=M\sin\theta,\ m_2=M\cos\theta\). For example take two real scalar condensates with ordinary kinetic terms, a potential fixing a radial minimum and a much softer angular restoring force at \(\theta_0\), and a diagonal equal-strength Yukawa coupling to their components. At the minimum arrange the radial and angular mass eigenvectors along the two principal directions of this potential. Write \(\phi=f(\theta-\theta_0)\) for the canonical angular field. Its Yukawa derivatives are \(g_1=m_2/f,\ g_2=-m_1/f\). The angular mode of mass \(\mu<2\min m_i\) is stable to a fermion-pair decay. A weak, band-selected preparation creates a vacuum-to-one-angular-particle tangent. A matter source on the condensate directly addresses the mode; a fermion bilinear with nonzero pole overlap can also select it by frequency. Use localized smooth packets, positive longitudinal carrier momenta, and a reference clock outside the packet. A lower-energy decay channel and a background angular velocity are excluded. The vacuum is Lorentz invariant. This is a weak-coupling effective field calculation. Vacuum tadpoles are removed at the chosen minimum. Scalar self-interaction corrections, radial mixing and higher loops lie outside the leading semiclassical condensate and leading Yukawa order used here.

For an explicit choice with Cartesian scalar \(X\in\mathbb R^2\), put \(V=\lambda(|X|^2-f^2)^2/4+\mu^2(\hat t\cdot X)^2/2\), \(X_0=f(\sin\theta_0,\cos\theta_0)\), \(\hat t=(\cos\theta_0,-\sin\theta_0)\), and take \(m_i(X)=M X_i/f\). The radial mass is \(\sqrt{2\lambda}f\) and the angular mass is \(\mu\). The scalar action is invariant under reflection of the angular coordinate about this vacuum, so its native even stress has zero vacuum-to-one-angular-mode matrix element before Yukawa corrections. Renormalized vacuum and physical pole quantities are fixed in the weak-coupling expansion.

The measured matter consists of the positive-norm species, including the angular field. Work with the complete canonical null good-component algebra, or with common transverse resolution followed by a limit. A scalar displacement of a free-reference vacuum has zero first-order scalar entropy and zero canonical scalar stress. At the order linear in preparation amplitude and \(g_i\), the fermion state derivative is the pure Gaussian tangent of a virtual fermion pair in the angular particle's wavefunction. Fermion–scalar entanglement and fermion wavefunction renormalization at higher order require the full interacting modular observable. Computations use no longitudinal zero modes or independently added scalar stress improvement. Terms localized at the cut accompany a different improvement convention. [Null cut modular Hamiltonian](https://arxiv.org/abs/1703.10656) · [Light-front Yukawa zero modes](https://arxiv.org/abs/hep-th/9711022)

## Pair creation determines the spectrum

Choose null coordinates with \(2p^+p^-=m^2+p_\perp^2\) and plane waves \(e^{ip^+v}\) on the sheet. A physical scalar Fourier coefficient \(\phi_Q\) creates an off-diagonal covariance between an empty positive mode \(p\) and an occupied mode \(-l\). Here \(p^++l^+=Q^+>0,\ x=p^+/Q^+,\ k=p_\perp-xQ_\perp\). In a two-component spin basis the free constrained spinor map is \(D(p_\perp)=m+i\sigma_\perp\cdot p_\perp\). Eliminating the constrained component gives the good-component Hamiltonian \(D^\dagger(2P^+)^{-1}D\), with \(m\) shifted by the native \(g\phi\). Its matrix element linear in the source is
\[
  V_{p,-l}=\frac{g}{2}\left[
       \frac{m-i\sigma_\perp\cdot p_\perp}{p^+}
       -\frac{m-i\sigma_\perp\cdot l_\perp}{l^+}\right]\phi_Q.
\]
The physical light-front energy denominator is \(Q^- -p^- -l^-\), strictly negative on this shell. Division gives the entire spin matrix of the projected pair tangent,
\[
 \delta P_{p,-l}=F_i(x,k)\,\phi_Q,\qquad
 F_i=\frac{g_i\,[m_i(2x-1)\mathbf1+i\sigma_\perp\cdot k]}
  {k^2+m_i^2-x(1-x)\mu^2}.
\]
This is also obtained by solving the linear covariance evolution with the on-shell scalar source and selecting its subthreshold particular solution. Independent incoming fermion–antifermion wavepackets are excluded by the pole preparation. All transverse momenta and both physical spin components are present. This step fixes the change of exterior correlations before a modular or geometric observable is evaluated.

For a cut at \(\gamma\), the two cross terms are explicitly \(\phi_Q F_i e^{iQ^+\gamma}e^{-ip^+u+il^+w}\) and their adjoints with the two momenta interchanged, where \(u,w>0\) are exterior and interior distances. Transverse Fourier phases supply the amplitude at the ray. For the full operator, Mellin-transform these two terms and multiply by the adjoint reference polar isometry \(-i\) after reflection, obtaining \(Z_{st}\). Put \(h_s=[2\cosh(\pi s)]^{-1}\). The positive-factor variation, including off-diagonal spin, momentum and boost frequencies, is specified by
\[
 (\delta |X|)_{st}=\frac{h_s Z_{st}+h_t Z_{ts}^\dagger}{h_s+h_t}.
\]
This formula is on mixed modes or finite spectral windows, with the trace limit specified below. It follows by differentiating \(|X|^2=X^\dagger X\). A packet changes the positive factor even when its spin trace vanishes in an individual component.

Here is the physically relevant diagonal per unit transverse area. Define \(D_i(x)=m_i^2-\mu^2x(1-x)\), and integrate the spin-scalar part over \(d^2k/(2\pi)^2\). Since \(m_1g_1+m_2g_2=0\) by the mass circle,
\[
 B(x)=\int\frac{d^2k}{(2\pi)^2}\sum_i\frac{m_i g_i}{k^2+D_i(x)}
 =\frac{m_1g_1}{4\pi}\log\frac{D_2(x)}{D_1(x)}.
\]
The cancellation uses two physical responses of opposite sign. Neither entropy has negative sign in the definition of the receiving algebra. Combine the regulated species before the ultraviolet limit. Individual positive factors have signed derivatives whose separate transverse traces diverge logarithmically. The combined first variation converges as a common high-frequency cutoff is removed. Different asymptotic cutoffs for the two flavors can leave a finite contact term.

For the unit real field at the cut, \(2\operatorname{Re}(\phi_Qe^{iQ^+\gamma+iQ_\perp\cdot y})=1\), the spin and transverse trace of the diagonal is
\[
 H'(s)=-\frac{\tanh(\pi s)}{2\pi}\int_0^1
 \frac{(2x-1)B(x)}{\sqrt{x(1-x)}}\,
 \sin\!\left[s\log\!\frac{x}{1-x}\right]\,dx .
\]
In detail, each Mellin wave is \(w^{-1/2+is}/\sqrt{2\pi}\). The two plane-wave terms on the two half-lines give multipliers \(e^{-\pi s}e^{is\log(p^+/l^+)}\) and \(e^{+\pi s}e^{-is\log(p^+/l^+)}\) over \(2\cosh(\pi s)\sqrt{p^+l^+}\). Multiplication by \(-i\) and taking the real part produces the displayed odd sine. A complex field phase multiplies the integral by its real field at the ray because \(B(1-x)=B(x)\). Thus the entire traced boost-frequency profile is fixed by the native pair amplitude.

## Independent modular contraction and stress

The vacuum weight is \(L(s)=2\pi s/\sinh(\pi s)\). The completion response in the vacuum-subtracted state prescription (under the matter-conditioned first completion law) is \(c=-\int L(s) H'(s)\,ds\) times the scalar wave. The Fourier transform of \(\operatorname{sech}(\pi s)\) gives
\[
 \int ds\,\frac{2\pi s\sin(sd)}{\cosh(\pi s)}
 =\pi\,\operatorname{sech}(d/2)\tanh(d/2).
\]
At \(d=\log[x/(1-x)]\) this equals \(2\pi\sqrt{x(1-x)}(2x-1)\). Consequently
\[
 c=\mathcal A\,\phi,\qquad
 \mathcal A=\int_0^1(2x-1)^2B(x)\,dx .
\]
The absolute response uses the displayed cut prescription. A common finite proper cut that admits new transverse modes as the rods change has a vacuum change as well. Comparing the excited and reference states on the **same transported continuum algebra** defines the state derivative used here. A transported finite-resolution detector's raw absolute entropy can also contain its vacuum aperture variation. The interacting continuum statement concerns the linear observable, without an independently proved maximum-completion theorem for arbitrary unregulated continuum extensions.

The native good-component stress \(T_{vv}\) has momentum vertex \((p^+-l^+)/2\) on this pair. Its matrix element directly gives \(\delta T_{vv}= \tau\partial_v^2\phi,\ \tau=-\mathcal A/(2\pi)\). It also has a calculation entirely independent of the null reconstruction. In the physical rest frame of the stable pole take the ordinary Dirac pressure \(p_z\alpha_z\) and use the Yukawa mass transition \(\beta\) between negative and positive energy spinors. After the angular integral and static vacuum-pressure subtraction the residue is
\[
 \tau=-\frac{1}{3\pi^2}\int_0^\infty r^4 dr
 \sum_i\frac{g_i m_i}{(r^2+m_i^2)^{3/2}[\,4(r^2+m_i^2)-\mu^2\,]} .
\]
Here the difference at large \(r\) is integrable and physical minimal stress is used throughout. The light scalar has zero canonical first stress variation. A finite \(R\phi\) improvement would describe an additional choice of localized gravitational/pressure probe; the calculation fixes that choice at its minimal value. The global translation generator alone cannot fix such an improvement.

## Optics in this state and the second-clock test

The same angular wave shifts the on-shell Dirac mass from \(m_i\) to \(m_i+g_i\phi\). A freely moving packet of this species accumulates phase \(-\int(m_i+g_i\phi)ds_{\rm material}\) in the adiabatic eikonal limit. A mass clock can compare the vacuum and a neutral particle–antiparticle pair, or compare rest and moving paths on independent copies. Locally, a null round trip timed in these reference mass units measures a transverse radar separation multiplied by \(\Omega_i=1+b_i\phi,\ b_i=g_i/m_i\). The free retarded signal cone follows from the Dirac principal symbol. A separate readout in a quasistatic uniform region is the inverse attenuation length of below-gap, zero-frequency transfer. The Fourier denominator of this three-dimensional Dirac resolvent is \(k^2+(m_i+g_i\phi)^2\), giving the same exponential length. For a local attenuation reading require \(1/m_i\ll d\ll L_\phi\) and a resolved evanescent signal.

There is also an explicit communication-price experiment. In a locally homogeneous cell send two coherent positive-energy beams of species \(i\) with opposite velocities of equal, fixed rapidity \(\zeta\). The helicities can be paired for nonzero interference. A phase-stepped interference measurement recovers the unwrapped relative phase at each station,
\[
 H_n(x)=2p_i\,n\cdot(x-x_0),\qquad p_i=(m_i+g_i\phi)\sinh\zeta .
\]
The momenta follow from the native positive-energy spinor's velocity/current reading. An isotropic beam axis can be selected by uniform physical rotations of the preparation and any bounded local chart admits a fixed phase threshold window. No entropy, Jacobi area, or outcome of the ensuing task sets the beam momentum or threshold. Draw the beam axis and then a uniform threshold on \([-B,B]\) covering every chart phase in the stated weak variations. Freeze its binary station flags before assigning a Bell task. Start the task ancillas in product states, permit classical coordination, charge a qubit for each quantum transmission between unlike flags, allow native relays within either half, and allow no unmetered vacuum entanglement stock. Use independent preparations for the instrument and the state-response measurements. In a convex homogeneous cell the flagged halves are connected. Schmidt rank requires at least one transmitted qubit for a split pair, and one crossing suffices. An unsplit pair can be supplied within a half. Thus the exact average compulsory bill per *proposed* task is
\[
 \Pr(\text{split }i,j)=\frac{\mathbb E_n|H_n(x_i)-H_n(x_j)|}{2B}
 =\frac{p_i}{2B}\,|x_i-x_j|,
\]
where the \(p_i\) on the right labels the meter species. If tasks are assigned only when the chart is split, multiply the conditional bill by the independently recorded admission frequency. Renormalizing the chart to its own width after every perturbation would remove its strain signal. Keep \(B\), the rapidity and one physical reference price fixed in the flat experiment. The resulting ratio of local priced lengths is \(\Omega_i\). For any subset of the chart the same charge is its phase range averaged over directions and divided by \(2B\); after normalizing to the whole chart these are the Euclidean mean-width shared-label prices, which have a genuine tensor spectral extension by the Euclidean construction. The apparatus implements this tariff on shared labels. It makes no claim to measure a spectral point on arbitrary tensors. This phase-driven meter uses the binary interface service of the earlier rods construction and a different clocked source of the flags. [Euclidean spectral construction](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026) · [Binary billing simulation](phase_price.py) · [Records for two species and three preparations](phase_price.json)

The exact phase planes and connected half-cell routing are homogeneous reference experiments. In the slowly varying packet conduct the price readout in local cells whose size and duration are short compared with the texture scales and whose beams are spectrally resolved. The leading local plane-wave phase gradients are fixed by the same mass-shell and rapidity calibration. This is the local differential metric limit; arbitrary phase transport around a large curved chart, a finite-wavelength equality, and vacuum selection of this particular apparatus are separate claims.

Normalized to the flat clock outside the pulse, the proper screen area for initially parallel rays is \(\delta a_i/a_0=2b_i\phi\), and \(R^{(i)}_{kk}=-2b_i\partial_k^2\phi\). These formulas use the Weyl area of fixed generator labels and the area-independent reference affine parameter in the linearization. Null coordinate trajectories stay straight under a Weyl change; the normalization of the Jacobi vectors is measured by the transverse rods. The two affine anchors vanish for localized massive packets. The vacuum is covariant; arbitrary null direction and transverse translation are allowed on this scalar shell. The physical-mass phase reading uses wavelengths and gradients for which the eikonal approximation is valid. The spectral calculation itself uses the full invariant pole frequency, including its dispersion.

Combining independent physical phase and ordinary pressure calibrations predicts
\[
 \eta_i=-\pi\tau/b_i,\qquad c''=-2\pi\,\delta T_{kk}=-\eta_i\,\delta R^{(i)}_{kk}.
\]
No optical data enter the spectral kernel or its modular weight. With \(m_1=1,m_2=2,f=20,\mu=0.16\), flat calibrations give \(b_1=0.1,b_2=-0.025\), \(\tau=-0.0005860665342\), \(\eta_1=0.01841182318\), and \(\eta_2=-0.07364729273\). The same vacuum, source, aperture and stress are used for both clocks. The opposite signs tell us that this vacuum gives two different operational Weyl factors. For one specified clock and its locally priced rods the three profiles agree to the stated perturbative and optical orders. A universal proper metric, a species-independent price instrument selected by the vacuum, and the response to independent stress perturbations remain open. The mass circle actively prevents universality across the two clocks whenever the signal is nonzero, since \(b_i=b\) would imply \(0=\sum_i m_ig_i=b\sum_i m_i^2\).

The solver compares the two-component light-front vertex before and after energy reduction at 64 generic momenta. It integrates the positive Mellin diagonal with the fixed vacuum weight, computes the equal-time pressure by a different integral, and records common transverse cutoff convergence and sample rays on a signed four-mode Fourier sum. A finite Fourier sum represents packet components and uses the Fourier/Abel value for null integrations. Decaying packets are needed to impose anchors at infinity. All calculated values are leading response coefficients in the specified vacuum. [Solver](angular_pole.py) · [Numerical records](angular_pole.json)
