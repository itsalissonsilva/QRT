# From a fermion pair to its exterior spectrum and its optical signal

Consider a Lorentz-invariant weakly coupled quantum field theory in four spacetime dimensions. A matter source produces a coherent vacuum-to-pair amplitude of a Dirac field of mass \(m\). An ordinary neutral scalar of mass \(\mu\) couples to its density with Yukawa coupling \(y\). A distinguishable Dirac probe of mass \(M\) reads the scalar with coupling \(Y\). Both fermions, the mediator and the receiver are in one theory. The baseline vacuum has zero density after tadpole subtraction. Use signature \(+---\) and \(\hbar=c_{\rm light}=1\). The local interactions are \(-y\phi:\bar\psi\psi:-Y\phi:\bar\chi\chi:\). The scalar has a positive kinetic term; a stabilizing potential and a finite effective-theory cutoff can be chosen independently. The computation is linear in the prepared state variation, to lowest nonzero order in each readout. It does not require quantizing a metric.

## Physical preparation and spectral selection

Prepare a smooth fermionic scalar-density wavepacket. In the free limit a weak pulse coupling to \(:\bar\psi\psi:\) selects pair amplitude \(F(P)\bar u(p)v(q)\), \(p+q=P\). The pulse and its conjugate produce the real variation. Select total invariant mass squared \(s=P^2>4m^2\), away from threshold and exchange resonances, using the source spectrum. Write \(B(x)=\delta\langle:\bar\psi\psi:(x)\rangle\) and \(B_P\) for its complex real-part amplitude. Smooth superpositions of these amplitudes are allowed; a single plane wave is a matrix-element kernel or finite-volume mode. Fix the physical preparation to have no homogeneous incoming scalar wave. An unfiltered compact pulse on an interacting vacuum can excite that wave at the same order as the optical signal. A smooth timelike invariant band separated from the scalar pole selects the required channel. A time-compact approximation must bound its leakage. An unexcited detector flavor avoids exchange with identical source particles in the leading forward readout.

There is one scalar amplitude per total four-momentum in this source class. In standard relativistic phase-space normalization \(\int d\Phi_2=\beta/(8\pi)\), \(\beta=\sqrt{1-4m^2/s}\). The spin sum for the scalar norm is \(2(s-4m^2)\). The response of \(B_P\) to the positive-frequency source amplitude therefore contains the factor \(s\beta^3/(4\pi)\), with the overall source phase and real-part convention fixed by the preparation. This factor is nonzero on the admitted band; division near threshold is ill-conditioned.

## Positive polar factor from the prepared spinors

Let \(k\) be a future null generator, \(D=P\cdot k>0\), and \(z\) the pair angle cosine in its center-of-momentum frame, oriented so that \(p_k=D(1+\beta z)/2,\ q_k=D-p_k\). The numerator of the flux covariance per scalar-density amplitude is fixed by the Dirac trace
\[
 \operatorname{tr}[(\slashed p+m)(\slashed q-m)\slashed k]=4m(q_k-p_k).
\]
The factor of one half converting a real-part amplitude to its positive-frequency component gives \(V(z)=m(q_k-p_k)/(s-4m^2)\). Under the angular average \(dz/2\), the positive-frequency cross kernel is consequently \(V(z)B_P e^{iP\cdot x}e^{-ip_k u+iq_k w}\), with its Hermitian conjugate at the opposite momenta. Here \(u,w>0\) denote the two affine distances from the cut. The transverse phase and spin components of the full kernel follow from the same pair spinors.

Write \(X=(1-E)PE=W H\) for the cross covariance at the cut. Use vacuum reflection \(W=i\,\mathrm{reflection}\) and Mellin functions \(u^{-1/2+i\sigma}/\sqrt{2\pi}\). Transforming both legs of the kernel gives the spin-summed local diagonal
\[
 \delta H_{\sigma\sigma}(x)=
 -\tanh(\pi\sigma)\int_{-1}^1\frac{dz}{2}\,
 \frac{V(z)}{\sqrt{p_kq_k}}\,
 \operatorname{Im}\!\left[B_P e^{iP\cdot x+i\sigma\log(p_k/q_k)}\right].
\]
The sine term survives the angular integral. Terms independent of the relative pair momentum would give a different spectrum. For the full operator, let \(Z=W^\dagger\dot X\), using the pulled-back receiver. In the vacuum Mellin basis with \(h_\sigma=(2\cosh\pi\sigma)^{-1}\), differentiation of \(H^2=X^\dagger X\) gives
\[
 \dot H_{ij}=\frac{h_iZ_{ij}+h_j\overline{Z_{ji}}}{h_i+h_j}.
\]
Both formulas are linear in the **physically prepared** pair amplitude. At finite boost resolution they are ordinary matrix equations. The continuum comparison uses smooth vacuum-subtracted matrix elements. [Derivation and localized packet check](dirac/README.md)

The independent modular weight \(L(\sigma)=2\pi\sigma/\sinh(\pi\sigma)\) yields \(c=-\int L\,\delta H_{\sigma\sigma}\,d\sigma\) for the negative first state entropy variation. The transform of \(\operatorname{sech}(\pi\sigma)\) gives \(2\pi(p_k-q_k)/D^2\) for the real pair amplitude before the angular integral. Since \(\langle(p_k-q_k)^2\rangle=D^2\beta^2/3\),
\[
 c_P(x)=-\frac{2\pi m}{3s}\operatorname{Re}\big[B_Pe^{iP\cdot x}\big].
\]
There was no optical input or use of the stress first law to obtain this expression. The physical symmetric Dirac stress inserts independently a factor \((p_k-q_k)/2\) at the current vertex. Its angular spin trace gives
\[
 \delta T^{(P)}_{kk}
 =-\frac{mD^2}{3s}\operatorname{Re}\big[B_Pe^{iP\cdot x}\big],
 \qquad c_P''=-2\pi\,\delta T^{(P)}_{kk}.
\]
As a check, on this spin-zero channel conservation and the flat trace \(\delta T^\mu{}_\mu=mB\) give \(\delta T_{\mu\nu}^{(P)}=(m/3)(\eta_{\mu\nu}-P_\mu P_\nu/s)B^{(P)}\). This expression already shows which independent stresses the preparation omits. The associated first-order total energy of a localized coherence vanishes. Local stresses can have either sign.

## Optical readout from the same physical preparation

The scalar field equation and absence of a homogeneous wave give \((\Box+\mu^2)\delta\phi=-y B\) and \(\delta\phi_P=y B_P/(s-\mu^2)\). The code also integrates the forced time-domain oscillator with an adiabatically switched source from zero initial data. The retarded susceptibility is determined at fixed physical couplings before the entropy is evaluated. An exactly massless pole is an explicit choice of phase here. Radiative protection of its mass has not been derived.

The heavy Dirac probe measures \(M+Y\delta\phi\) through its local dispersion and rest phases. A neutral comparison of two proper-time paths avoids reading a global phase. Two massive beams launched at fixed local rapidity \(\zeta\) give an interference wavevector difference \(2(M+Y\delta\phi)\sinh\zeta\,n\). The launch speed is dimensionless relative to the local signal cone and the resulting fringe scale is measurable. A flat calibration then gives the spatial length factor \(\Omega=1+Y\delta\phi/M\). The rest-clock phase and the principal light cone give the same conformal metric \(g_{\mu\nu}=\Omega^2\eta_{\mu\nu}\) for these probes. Equivalently, the four-dimensional Dirac equation with this external mass at the order calculated is mapped by the usual spinor rescaling to the constant-mass Dirac equation in that conformal metric.

A local QRT communication meter can use this fringe phase. In a convex chart with locally unwrapped phase, draw isotropic \(n\), freeze a uniform threshold in a fixed reference span and require completion of a shared binary label. Crossing the frozen partition costs one qubit and suffices by local relay. The phase difference gives its splitting probability. For each proposed task the mean charge is proportional to \(\mathbb E_n|n\cdot\Delta x|(M+Y\delta\phi)\); the same flat hardware calibrates both variations. If the apparatus admits only trials splitting the chart, its independently recorded admission probability is essential for the absolute scale. This is a specific, designed local communication service. It uses the phase of a propagating field and the original binary tariff. It does not establish this scale for every preparation cost. Angular sampling, homogeneous calibration, time resolution and gradient errors for this protocol are detailed in the companion calculation. [Local communication price](collective/README.md)

The semiclassical readout requires a range \(1/(M\sinh\zeta)\ll\ell_{\rm chart}\ll L_{\rm texture}\), with temporally resolved fringes. One can increase \(M\) keeping the weak couplings and the independently predicted normalization explicit. Actual null curves stay straight in conformal coordinates. Two orthogonal Jacobi separation fields at equal affine parameter have proper area \(\Omega^2a_0\) to first order; the shift of emission or observation parameter multiplies the zero reference expansion. With \(d=\delta a/a_0\),
\[
 d_P=\frac{2Yy}{M(s-\mu^2)}B^{(P)},\qquad
 \delta R_{kk}=-d'',\qquad
 \eta(s)=-\frac{\pi m M}{3yY}\frac{s-\mu^2}{s}.
\]
Use matched affine labels, an unperturbed distant clock, and vanishing value and expansion in the tails of smooth packets. A finite sum of plane waves instead uses the oscillatory, zero-homogeneous-mode solution. The sign in \(\eta\) follows from the healthy scalar kinetic term, the physical Yukawa couplings and the independently calculated Dirac stress. No Einstein equation or gravitational source was used.

## Three consequences of independent calibration

1. **Broadband response.** For a massless mediator the same \(\eta\) works across the full admitted timelike scalar pair band, all null directions and translated cuts. Its sign is positive for oppositely signed source and probe charges. If the fractional mass response \(y/m=Y/M\) is required to be common, the coefficient is negative. This discrepancy occurs even when all the predicted profiles coincide with their own independently calculated signed coefficients. These observations concern a timelike response; a universal static gravitational pole does not follow.
2. **A positive shell with equal fractional mass coupling.** Take \(\mu^2>s_0>4m^2\). The same-sign couplings then give a positive \(\eta(s_0)\) for all momenta and directions on the one invariant shell. A finite-energy localized continuum preparation has nonzero bandwidth. The absolute change is \(\pi mM\mu^2|1/s-1/s_0|/(3|yY|)\). In the example \(m=1,M=64,\mu=3.6,y=.003,Y=.192,\sqrt{s_0}=2.5\), \(y/m=Y/M\) and the independently predicted coefficient is \(124919.03\) in these units. The prediction tested at pair masses 2.47 and 2.53 differs from the calculated completion by \(-4.51\%\) and \(+4.77\%\), respectively. The weak, heavy exchange particle may decay; the tree-level off-resonance response used here is well separated from its pole. Equal bare fractional mass coupling is a specified choice; a native symmetry enforcing operational universality, including the source fermion's exchange corrections, is an additional requirement.
3. **A restriction on positive broadband scalar exchange.** Let the same reciprocal, nonderivative scalar vertex act on source and probe with a common fractional charge. On a transparent timelike interval let its independently measured propagator be \(D(s)=C+\int \rho(dt)/(s-t)\), with positive spectral measure, a possible constant contact \(C\), and convergent or suitably once-subtracted dispersion. Put \(G(s)=-sD(s)\). On a positive branch the physical ratio is \(\eta=\kappa/G\) for constant \(\kappa>0\), and
   \[
     sG'(s)-G(s)=s^2\int\frac{\rho(dt)}{(s-t)^2}\ \ge 0,\qquad
     \frac{d\log\eta}{d\log s}\le-1 .
   \]
   Thus a positive constant ratio over a finite transparent interval is excluded for this class of reciprocal scalar responses. The bound assumes no momentum-dependent contact terms or form factors in the vertices. It makes no assertion about spin-two exchange, general relational dynamics, or absorptive intervals. For a common multiplet of healthy massless mediators, the sign follows directly from the nonnegative quadratic form of the charges in the inverse kinetic matrix.

## What the Jacobi measurement can identify

On the scalar-source band, knowledge of the spacetime Fourier transform of the optical response gives \(B_P=M(s-\mu^2)d_P/(2Yy)\). The scalar pair spectral density then fixes \(F(P)\); the off-diagonal spinor and Mellin formulas determine the entire leading positive polar response. This needs the spacetime dependence of the field and the physically restricted preparation, including the source phase. Division must be restricted away from zeros in the spectral and instrumental response.

A single complete null sheet has less information. Fix \(P^0-P^3=D>0,\ P_\perp=0\). Two different pair masses can have the same phase on every generator of the sheet. For massless exchange choose amplitudes with \(B_{P_1}/s_1=B_{P_2}/s_2\). Their entire optical area histories and their modular-weighted completions coincide there, while the factor \(\beta\) in the boost spectrum is different. The archive gives explicit spectra at masses \(2.23m\) and \(3.96m\). Even access to the whole metric can lose information outside the scalar preparation class, as the independent Goldstino and flavor controls show. [Spectral and optical records](scalar_pairs.json)

## Completion, receiver transport and perturbative accuracy

The calculation uses the matter state variation on the same transported algebra, with its reference vacuum value subtracted on that algebra. It excludes a raw change in how many vacuum modes a finite moving detector admits. On a conformal perturbation the affine clock changes, the null set is unchanged, and the sampling correction to the *vacuum-subtracted first state response* vanishes at the flat reference. Raw detector entropy can include a first-order area-dependent vacuum term even then.

For the optimized matter-conditioned completion \(C_M\), take the state derivative first in a regulated finite box with a unique gapped vacuum, trace-class low-temperature partition function and measured original energy. Remove a scalar zero mode with a physical infrared boundary or a small mass before this derivative. A smooth pure perturbation costs \(O(\varepsilon^2)\) original energy, and the Gibbs upper bound on the optimizing total entropy is \(O(\varepsilon^2|\log|\varepsilon||)\) at fixed regulator. Thus \(\delta C_M=-\delta S_M\) there. Take vacuum-subtracted local, smooth-packet matrix elements and the bulk limit afterwards. Uniform interchange of those limits for an absolute continuum completion has not been proved.

The statistical calculation is order one in the response to the normalized source before a Yukawa correction. The first nonzero geometric response contains one power of each Yukawa coupling. Their product times the prevailing \(1/(yY)\) normalization is what is compared. Renormalized vacuum tadpoles vanish. A free coherent scalar displacement has zero first-order canonical stress and entropy. Loop corrections to both, possible stress improvements, source-operator mixing, and changes to the interacting vacuum modular observables require a common regulator and boundary terms at higher orders. All source momenta must be below the UV cutoff and all measurements inside the geometric-optics regime. Comparisons between numerical quadratures measure numerical precision at these orders. [Solver and all assumptions encoded in the numerical checks](scalar_pairs.py)
