# A scalar-pole transport law and its Dirac determinant normalization

## The transformation on a physical spectral subspace

Consider a parity-even Poincaré vacuum with an isolated spin-zero particle of mass \(\mu>0\). Let a weak preparation have a vacuum-to-one-particle tangent on this branch. Label its real spacetime wavefunction by \(\varphi(x)\), using any fixed normalization. Assume that the operational price, clock and propagation protocol has a covariant metric linearization on this branch and that the matter receiver has the vacuum null first law with the actual local stress. Both are physical hypotheses about the apparatus. The state can vary throughout; no link labels or trajectories are clamped. We first work with the **state derivative** at the reference detector. Moving a detector contributes separately below.

At rest, rotation invariance allows only a scalar multiple of the spatial identity and an independently specified time-time component in a symmetric tensor vacuum-to-particle matrix element. After boosting, the two covariant tensors are \(\eta_{\mu\nu}\) and \(p_\mu p_\nu\). Translation gives the phase of each matrix element. Conservation of the stress fixes their relative coefficients in that tensor. In position space the most general responses on the entire mass shell are therefore
\[
 \delta T_{\mu\nu}=\tau(\partial_\mu\partial_\nu-\eta_{\mu\nu}\Box)\varphi,\qquad
 h_{\mu\nu}=2g\,\eta_{\mu\nu}\varphi+
 h_L\partial_\mu\partial_\nu\varphi .
\]
The metric coefficients come from the *independently operated* instrument. They may vanish. Scalar form factors are constant at fixed invariant mass, including for nonlocal covariant form factors regular on that shell. This statement excludes an additional material rest-vector in either readout. Translation and covariance determine the two functional forms before their relative normalization is asked for.

The longitudinal metric term is an infinitesimal coordinate change. Around a flat, initially parallel beam the transverse optical-area fraction from the Weyl term in four dimensions is \(2g\varphi\) for a localized pulse and matched affine anchors. Direct computation gives \(\delta R_{kk}=-2g\,\partial_k^2\varphi\). Independently the statistical cut integral gives
\[
 c=-\frac{2\pi}{\hbar}\tau\varphi,\quad
 c'=-\frac{2\pi}{\hbar}\tau\partial_k\varphi,\quad
 c''=-\frac{2\pi}{\hbar}\tau\partial_k^2\varphi .
\]
Both integrals use vanishing incoming or outgoing value and slope, with the same choice on the two instruments. For a cut referenced at a finite common endpoint the affine offsets have to be measured. The result for arbitrary wavepackets on this single, nondegenerate branch and all null directions is
\[
 \eta_{\rm pole}=-\frac{\pi\tau}{\hbar g},\qquad
 (c,c')=\eta_{\rm pole}\,(\delta a/a_0,\delta\theta).
\]
The ratio follows from ordinary flat-space measurements of residues. It cannot be inferred from the particle mass or spin alone. In an exact covariant theory a weak periodic calibration at one on-shell rest frequency suffices. A zero-frequency compression need not have the same dispersive form factor. Translations along and between rays act on the same scalar wavefunction. Additivity on adjoining disjoint transverse supports for the true null-algebra first variation follows by transverse integration and the vacuum null modular valuation. A finite detector with mutually overlapping mode ranges has to use its joint algebra, with its seam contribution. [Null modular generator](https://arxiv.org/abs/1703.10656)

Different poles can have different ratios. Several particles of the same mass require equality of the corresponding residue vectors. Generic continuum excitations and transverse spin-two states are beyond this theorem. A scalar wavepacket obeying the mass-shell equation can source an improvement-shaped conserved stress at first order, and its integrated original energy has no first variation. The theorem supplies no static matter density of arbitrary spatial shape or independently specifiable transverse shear. A constant-area background and a matter-blind detector would have \(g=0\), outside the proposed construction.

## A common-measure calculation with dynamical matter mass

The elementary model for the residues uses a light scalar order parameter coupled to one massive Dirac field by a Yukawa interaction. There is a stable pole below the fermion-pair threshold, \(0<\mu<2m\), at sufficiently weak coupling provided no lower decay channel is open. Quantize both fields. On a vacuum-to-pole tangent the Dirac mass shift \(\delta m=y\,\delta\langle\phi\rangle\) supplies a common perturbation. The scalar wavefunction normalization cancels from the ratio. To the order retained, the heavy-field response is the ordinary one-loop Dirac response to this shift. The minimal, tadpole-subtracted free scalar stress has zero vacuum-to-one-scalar matrix element. Scalar self-interactions and their induced improvement coefficients must be included if of the same order. This section fixes them absent at the order studied. Neither an Einstein kinetic term nor an independent spacetime metric is needed.

A carrier of rest frequency \(m+\delta m\) accumulates phase \(\int(m+\delta m)ds_{\rm material}\) in geometrical optics. The locally measured attenuation constant of a zero-energy, below-gap Dirac transfer is also \(m+\delta m\) in material units with microscopic speed one, up to finite-wavelength and gradient errors. The corresponding common rod and clock scaling, *if the resource-price protocol realizes it*, is \(\Omega=(m+\delta m)/m\); it gives \(g=1/m\) when \(\varphi=\delta m\). A mass gap is not alone a proof of a genuine spectral price for a quantum task. Heralding cost, endpoint coupling, material-to-proper resolution and affine calibration must be specified in such an implementation. The determinant below predicts the coefficient for this independently testable optical response.

### Ordinary and replica responses at zero frequency

Use \(\hbar=1\) for the computation and signature \((-+++)\). For one four-component Dirac field define \(I_\epsilon(m)=\int_{\epsilon^2}^\infty ds\,s^{-2}e^{-m^2s}\). The ordinary Euclidean determinant on a smooth source metric gives \(-b(m)\int\sqrt g R\) with \(b=I_\epsilon/(96\pi^2)\). Indeed the squared Dirac operator contains \(R/4\). Its heat coefficient is \(\mathrm{tr}(R/6-R/4)=-R/3\), multiplied by the fermion factor \(+1/2\) in the proper-time action. The source metric here is a probe of the physical stress at a flat reference. Integrating over it or postulating a metric saddle would change the model.

The actual planar replica of a free Dirac field in this convention gives the entropy density \(s_\epsilon=I_\epsilon/(24\pi)\). This coefficient can be calculated independently by resolving the plane into transverse momenta. There are two Dirac spinors in each reduced channel, with squared mass \(m^2+p_\perp^2\). Differentiating the single-cut entropy and then integrating the transverse channels yields
\[
 s_\epsilon'(m)
 =-\frac{m}{6\pi}\int_0^\infty \frac{p\,e^{-\epsilon^2(p^2+m^2)}}{p^2+m^2}\,dp
 =-\frac{m}{12\pi}E_1(m^2\epsilon^2).
\]
Here \(E_1(x)=\int_x^\infty e^{-u}du/u\). Both traces must use the same subtraction convention. The massive Dirac area term and the independent stress-correlator derivation are established in [Casini, Mazzitelli and Testé](https://arxiv.org/abs/1412.6522).

Varying \(+\hbar b(m)\int\sqrt{-g}R\) in the Lorentzian generating functional at the flat reference gives \(\delta T_{kk}=2\hbar b'(m)\partial_k^2\delta m\). No Einstein equation is varied. The flat leading response is consequently
\[
 \tau(0)=-\frac{\hbar m}{24\pi^2} E_1(m^2\epsilon^2),\qquad
 \eta_{\rm fixed}(0)=-m s_\epsilon'(m)/2
   =\frac{m^2}{24\pi}E_1(m^2\epsilon^2).
\]
The completion sign uses the negative of the matter-state entropy derivative on the pure selected branch. The formula is a vacuum **mass derivative** of an ordinary matter entropy. The positive replica area entropy \(s_\epsilon A\), the entropy of an unobserved extra species, and this derivative have distinct meanings.

### Independently measurable dispersion on a massive shell

A propagating light scalar has nonzero invariant frequency even at rest. The following correction survives after subtracting the zero-frequency residue. In the rest frame the one-particle Dirac Hamiltonian at the reference is \(H=\alpha\cdot p+\beta m\), \(E=(p^2+m^2)^{1/2}\). The physical pressure vertex is \(p_z\alpha_z\), and the actual mass vertex is \(\beta\). Denoting positive- and negative-energy projectors by \(P_\pm\),
\[
 \mathrm{tr}\,P_-\,p_z\alpha_z\,P_+\,\beta=-2m p_z^2/E^2 .
\]
The symmetric positive-negative frequency denominators in a weak harmonic perturbation give \(4E/[4E^2-\mu^2]\). Subtract the static pressure response, retaining the same covariant vacuum and stress prescription at each frequency. The finite change in the coefficient of \(\partial_k^2\delta m\) is
\[
 \frac{\tau(\mu)-\tau(0)}{\hbar}
 =-\,\frac{m}{12\pi^2}\,x\int_0^1\frac{u^4\,du}{1-x+xu^2},\qquad
 x=\frac{\mu^2}{4m^2}.
\]
This follows by integration over the physical three-momentum and substitution \(u=|p|/E\). In a renormalizable continuum stress prescription with a fixed \(R\,\delta m\) contact, the difference removes its constant ambiguity. A regulator at finite physical cutoff can add higher-derivative local terms suppressed when \(m\epsilon,\mu\epsilon\ll1\). An explicitly allowed \(R\Box\phi\) term would require its own calibration. Combining the continuum difference with the displayed proper-time subtraction defines the matching scheme. This is not an exact evaluation of a finite-cutoff dynamical heat kernel.

This predicts a **frequency-dependent correction even within linear response**. A zero-frequency fit applied without it generally misses a massive on-shell amplitude. The full ratio \(-\pi m\tau(\mu)/\hbar\) is fixed by the flat ordinary and replica calculations before selecting a pulse or its direction. At \(y=0\) the geometry preparation decouples and the derivation of a nonzero signal ceases to apply. Turning on \(y\) weakly makes the collective carrier mass and the vacuum correlations vary in the same state. The quantitative determinant computation tests the leading heavy-Dirac contribution. An exact result at arbitrary coupling would require the operational form factors of the chosen full system.

### An absolute normalization with a positive matter receiver

There is a second calibration that never identifies two curvature counterterms by convention. Consider an actual planar receiving aperture accepting the Dirac modes \(|p_\perp|<\Lambda\) and the full longitudinal continuum. The half-space is open in two transverse spatial directions. This detector carries the ordinary positive fermion state, with the transverse modes counted by their physical density. In a uniform scalar perturbation each transverse momentum is preserved. Each admitted channel has longitudinal boost symmetry. Its static vacuum null stress vanishes, independently fixing the pressure subtraction. The axial state/mass response then follows directly from the measured \(p_z\alpha_z\) and \(\beta\) vertices:
\[
 \frac{\tau_\Lambda(\mu)}{\hbar}
 =-2m\int_{|p_\perp|<\Lambda}
 \frac{d^2p_\perp\,dp_z}{(2\pi)^3}
 \frac{p_z^2}{E^3(4E^2-\mu^2)} .
\]
At \(\mu=0\), \(\int dk_z\,k_z^2/(k_z^2+M^2)^{5/2}=2/(3M^2)\) with \(M^2=m^2+|p_\perp|^2\). Consequently
\[
 \frac{\tau_\Lambda(0)}{\hbar}
 =-\frac{m}{24\pi^2}\log(1+\Lambda^2/m^2).
\]
Independently, differentiating the actual half-line vacuum entropy of each admitted Dirac channel gives \(-m/(6M^2)\) for each of the two spin copies. Summing gives \(\partial_m s_\Lambda=2\pi\tau_\Lambda(0)/\hbar\). The axial short-distance divergence in the area **density** drops out of this mass derivative. For \(\mu>0\) the integral for the ordinary stress remains absolutely convergent. The numerical experiment below measures the absolute entropy derivative on the same aperture directly through its covariance, including its finite-frequency part. This supplies an explicit flat calibration of the accepted heavy-sector state variation with no adjustable contact coefficient.

The disk has a physically distinguished normal. Its axial boosts preserve \(p_\perp\); rotating the complete instrument in an isotropic reference gives the same measurement. A finite transverse gate is a nonlocal projector on the plane. Sub-pencils with short transverse features can mix accepted and rejected modes, so its measurements do not establish full Lorentz covariance for every localized detector. The partial stress is that of the *admitted* modes; unobserved stress above the disk and propagation of the light scalar must be accounted for separately before equating it to the complete physical stress. [Absolute aperture calculation](aperture.py) · [Stress and entropy readings](aperture.json)

### What changes at fixed proper resolution

One must specify the state variation for a receiver whose elementary lengths change. For a spatially uniform strain set \(m_s=m\Omega_s\). A resolution fixed in the proposed proper units requires material cutoff \(a_s=\epsilon/\Omega_s\). The unshifted proper-time expression gives the exact reference identity
\[
 s_{a_s}(m_s)=\Omega_s^2 s_\epsilon(m).
\]
Accordingly the **raw** total derivative of the selected Dirac completion \(-A_{\rm mat}s_{a_s}(m_s)\) carries coefficient \(-s_\epsilon(m)\) per proper area strain. It is negative and dominated by the reference area term. Even with an exactly covariant proper detector, the positive fixed-receiver coefficient above cannot be transferred to this raw observable. The static result follows by changing variables in the proper-time integral; an inhomogeneous generalization to a physical detector with finite resolution requires its shape response.

For a differentiable family of retained algebras \(M_s\), the operational **state-only response** has an exact first-variation simplification. Carry both the perturbed state and a fresh reference calibration through the same physical receiver:
\[
 \frac{d}{ds}\big[C(\rho_s;M_s)-C(\rho_0;M_s)\big]_0
 = (D_\rho C)(\rho_0;M_0)\,\dot\rho .
\]
Budgets and any geometry-register preparation conditions must be those appropriate to each preparation in this comparison. In the pure certificate case \(C=-S_M\) the displayed cancellation is immediate. Thus a matched-reference state experiment at fixed proper resolution can use the fixed-receiver derivative to first order. Measuring the total change from the original receiver \(C(\rho_s;M_s)-C(\rho_0;M_0)\) is another experiment. The reference readout with \(M_s\) makes the difference separately measurable. At \(m=1,\epsilon=0.18\) the two static coefficients, even their signs, are recorded in the numerical file. This addresses a detector change. If integrating out degrees of freedom makes the UV cutoff a dynamical property of the *state* rather than an external receiver setting, a click setting cannot subtract that contribution by itself.

Local stress improvement is another independent issue. For example a finite \(R\,F(m)\) introduces a local shift of the pressure form factor while leaving the flat-space dynamics unchanged. A compensating endpoint term can then keep the true half-space modular generator unchanged. The ordinary stress, conditional replica, and spatially resolved detector must agree on the physical boundary term. Altering a contact term to fix the desired coupling would invalidate the comparison. Absolute finite coefficients in the proper-time scheme are not universal positive-Hilbert-space measurements. A microscopic lattice or UV completion must fix its own physical value. [Boundary terms and stress improvement](https://arxiv.org/abs/1412.6522)

### Same positive aperture with the material setting transported

We also performed this comparison in one fixed infinite-line continuum Dirac Hilbert space. Keep the transverse disk above. In the longitudinal direction admit \(N\) orthonormal cardinal-sine modes with momentum cutoff \(K=\pi/a\), where \(a=L/N\) and \(L=10/m_0\) at the reference. Their covariances are obtained from the same infinite-line negative-energy projector at each momentum. No lattice hopping is changed when a detector setting changes. This is a finite bank of band-limited receiver modes; its sinc functions have tails outside a sharply bounded local interval. Comparing its response with the limiting half-space stress is an accuracy test.

Under \(m_s=m_0\Omega\), a bank held at the same proper resolution and proper longitudinal size has material \(a_s=a/\Omega,\ L_s=L/\Omega,\ \Lambda_s=\Omega\Lambda\). Its dimensionless channel occupation spectrum at transverse momentum \(\Omega p_\perp\) is exactly the original one at \(p_\perp\). Transverse channel density per unit material area changes by \(\Omega^2\). Therefore the complete raw coefficient for this homogeneous mass family is \(-s_{\rm bank}\). This explains its sign directly from the occupations and the native positive Dirac trace. The claim does not rely on conical regularization.

At \(m_0=1,\Lambda=4,N=192\), separate centered runs gave raw \(\eta=-4.5587722\), matched state \(\eta=+0.0388708\), and detector-motion contribution \(-4.5976430\), in nats per unit reference area. The independently evaluated ordinary pressure vertex on the admitted bands gave \(+0.0374894\). Combining that pressure measurement with the separately measured detector-motion contribution predicts \(-4.5601535\) for the total. The residual is \(0.0013813\); the corresponding residuals at 24, 48 and 96 axial cells were \(0.03397,0.01335,0.00446\). The finite-bank modular generator has no exact half-space boost formula. Rotating the aperture and its measured normal together preserves the vacuum result by isotropy. This tests changes of orientation of the whole flat instrument. It does not turn a band-limited bank into every tilted or curved physical wedge. A static original vacuum has zero longitudinal null stress in the continuum boost-invariant channel. Its raw receiver-motion entropy term cannot simply be assigned to a new local matter stress. [Transported detector and ordinary pressure calculation](proper_aperture.py) · [Separate state, motion and total measurements](proper_aperture.json)

The second static calculation uses the dispersive ordinary susceptibility at positive material cutoff and finite \(K\); the pressure residue is the small-frequency coefficient after subtracting the static response. In the \(\Lambda=4m\) aperture with complete longitudinal continuum it gives \(0.03757666\) for \(\eta(0)\) and \(0.03960934\) on the \(\mu=1.2m\) shell. On a separate axial regulator with 384 sites the absolute restricted-covariance entropy slope at that frequency was \(-0.0826445\) compared with \(-0.0792187\) predicted by the ordinary pressure. These are responses of the admitted massive Dirac sector. They do not measure a bare scalar stress, a contribution from excluded ultraviolet channels, or the entropy of additional microscopic geometry records.

## Independent calculation and scope

The solver compares three routes. The primary check diagonalizes the four-dimensional spin matrices inside the convergent three-momentum spectral integral. A second check integrates the transverse-channel replica derivative at zero frequency. A third builds a **restricted covariance** on a long periodic cylinder, retains all transverse momenta by quadrature and contracts its actual modular logarithm with the difference of the harmonic and static sea projectors. The axial Wilson regulator in this last check is introduced channel by channel as a numerical method. The finite frequency difference is compared to \(2\pi [\tau(\mu)-\tau(0)]/\hbar\) with no fit. The box, finite resolution and transverse quadrature are recorded. This avoids counting evaluations of the analytic shape formula as independent measurements. [Solver](determinant.py) · [Measurements](determinant.json)

The representation theorem supplies common transport on a scalar shell, with the normalization specified by independent residues. The determinant exhibits a fixed-sign heavy-fermion contribution and a universal dispersive increment in its stated scheme. The conclusion for a native physical Lorentzian vacuum still needs the *same* proper-resolution receiver, actual modular stress including endpoint terms, and separately priced Weyl response to have these nonzero residues. The computation does not supply a massless helicity-two branch, spin-independent universality or a static gravitational potential.
An independent check of the separated source profiles in the main study inverts the ordinary mixed propagator directly by three-dimensional sine and cosine Fourier transforms on the spacelike momentum axis. The maximum absolute difference from the pole-plus-continuum profiles was \(4.82\times10^{-18}\) across value, slope and second derivative at twelve events. This checks the spectral inversion, normalizations and derivatives. It does not identify the subtraction scale of that calculation with the raw regulated matter entropy. [Independent Fourier inversion](audit_remote.py) · [Comparison with the source record](audit_remote.json)
