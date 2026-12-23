# A wedge and an optical aperture in one interacting vacuum

We use \(c=\hbar=1\), signature \(+---\), and the light pole mass \(m=1\) as the unit of energy. The state is prepared in a single Poincaré vacuum. The comparison concerns the first variation around this vacuum. All signals are theoretical calculations.

## Dynamics and detector

Let \(X=(\phi,\chi)^{\mathsf T}\) and \(S\) be three real scalars. We specify the tree action by

\[
{\cal L}=\tfrac12\partial_\mu X^{\mathsf T}e^{bS\sigma_x}\partial^\mu X
+\tfrac12(\partial S)^2-\tfrac12(m^2\phi^2+M^2\chi^2+\Lambda^2 S^2),
\quad (m,M,\Lambda)=(1,24,512),\quad b=1/512 .
\]

The kinetic matrix has positive eigenvalues for every real \(S\), and the classical vacuum has zero fields. The theory is used as a weakly coupled Lorentz-invariant effective field theory. The masses and normalizations of the three zero-background fields are vacuum input. At nonzero coupling the heavy field can decay into \(\phi\chi\). Here \(\Lambda\) is its tree mass, and it enters only the vacuum calibration at zeroth order and off-resonant exchange at tree level. The flat metric supplies the microscopic causal structure, while the change of the effective \(\chi\) metric is a physical observable. Establishing a common resource metric for every field or a UV completion would require additional evidence.

The transition vertex \(bS\,\partial\phi\cdot\partial\chi\) permits a test wave of \(\chi\) to convert to \(S\) and back. Eliminating the intermediate field gives the nonlocal tree term

\[
\tfrac{b^2}{2}(\partial\phi\cdot\partial\chi)(\Lambda^2+\square)^{-1}
(\partial\phi\cdot\partial\chi).
\]

At leading derivative order the inverse mass-shell tensor of \(\chi\) changes by \(+\kappa Q^{\mu\nu}\), with \(\kappa=b^2/\Lambda^2\) and \(Q_{\mu\nu}=\delta\langle\partial_\mu\phi\,\partial_\nu\phi\rangle\) vacuum subtracted. The covariant perturbation is \(H_{\mu\nu}=-\kappa Q_{\mu\nu}\). The known probe rest mass fixes the overall scale of the mass shell, which a measurement of null trajectories alone would leave ambiguous. This is the finite-frequency effective optical geometry. The wavefront at arbitrarily high frequency is outside this derivative expansion. The finite-mediator calculation retains both intermediate propagators. It infers spacings from the rest and moving probe transfers before comparing them with the matter stress.

## Two states at equal energy

Each source is a real tensor \(B^{ij}\) multiplying the microscopic minimal stress \(T_{ij}\). Its vacuum spectral projection has compact, smooth support in invariant mass \(\omega\) and total spatial momentum. We retain the leading two-light-particle form factors in that projection. The three preparations have central frequencies \(2.6,3.2,3.6\), with half-width \(0.24\) each and \(|\mathbf P|<0.24\). The two upper windows overlap slightly. Each run prepares a distinct normalized wave function. All windows lie below the four-light-particle threshold. The microscopic label tensors are \(xx,yy,zz,(x+y)(x+y)/2,(x+z)(x+z)/2,(y+z)(y+z)/2\), where \(x,y,z\) are unit vectors and juxtaposition denotes the outer product. These rotations span the symmetric spatial stress tensor. A trace, a pure \(xz\) shear and a mixed source are separate checks. Stress conservation reduces a symmetric four-tensor to six independent components at timelike momentum.

For the normalized vector \(|\Phi_B\rangle\perp|\Omega\rangle\) let \(E_B\) be its vacuum-subtracted energy. Set \(a_B^2=E_\star/(E_B-E_\star)\), \(E_\star=10^{-4}m\), and prepare

\[
|\psi_\varphi\rangle=(|\Omega\rangle+a_Be^{i\varphi}|\Phi_B\rangle)/\sqrt{1+a_B^2},
\qquad \varphi=\pi/6,\ 5\pi/6 .
\]

Both preparations have exactly equal total energy for any exact energy measurement \(E_B\), since the vacuum is an energy eigenstate. In the simulation \(E_B\) is calculated to leading order in the interacting vacuum expansion. Its measurement fixes the preparation amplitude without using either the entropy or the area. The superpositions are coherent. An incoherent mixture would remove the tested signal.

Write \(k=(1,\mathbf n)\), \(D=P\cdot k>0\), and \(v\) for the affine parameter with \(t=v\) on the reference ray. The positive-frequency packet phase on a generator is \(e^{-iDv}\). Its half-ray integral is \(-i/D\); the first affine moment is \(-1/D^2\), with the integrals understood by a smooth limit. Thus the incident unweighted flux of the interference term is proportional to \(\sin\varphi\), whereas its first moment is proportional to \(-\cos\varphi\). The diagonal excited-state contribution is identical within each pair. The two states can have equal energy and equal unweighted incident flux even though the first affine moments differ. Tables report the interference terms. For the moment, the area and the modular charge, the value for the first phase is half the difference of the two preparations. No negative total energy is involved.

## Statistical measurement

For the right wedge with normal \(\mathbf n\), the vacuum boost has the normalization

\[
\delta K=2\pi\int d^2y\int_0^\infty v\,\delta T_{kk}(v,y)\,dv
=2\pi\int_{x\cdot n>0}(x\cdot n)\,\delta T_{00}(0,\mathbf x)\,d^3x .
\]

We use the minimal stress and the associated wedge prescription. Improvement terms for a scalar require consistent surface terms. The entire transverse plane is integrated for the wedge result. The factor \((2\pi)^2\delta^2(\mathbf P_\perp)\) selects a momentum slice of the original **three-dimensional normalized packet**. Renormalizing a one-dimensional packet on that slice would change the physical numbers. A central pencil is an additional local flux and area test. A separate solver constructs the spacelike boost from constituent energies. We use \(c=-\delta K\), adopting the QRT completion sign. The identification of \(c\) with an independently optimized microscopic recovery or completion entropy would require additional preparation and accessibility hypotheses. The wedge boost and the vacuum entanglement first law do not alone supply that identification. [Wedge and null modular generators](https://arxiv.org/abs/1703.10656) · [Scalar boundary terms](https://arxiv.org/abs/1610.02261)

The completely separate calibration uses the vacuum mutual information of two parallel half-spaces at proper separation \(1/m\), divided by twice their area. Reversing \(S\) maps \(b\) to \(-b\), so \(\eta=\eta^{(0)}+O(b^2)\) at fixed pole masses. The measured area starts at order \(b^2\), hence the product through that order uses \(\eta^{(0)}\). No sharp-cut gravitational entropy density is inferred from the finite collar. [Vacuum covariance calculation](calibration/README.md)

## Optical area and tagged rays

Start with parallel \(\chi\) rays in the incoming vacuum, fixed transverse launch labels and their vacuum affine normalization. Use a spacelike orthonormal transverse pair \(e_A\). For a covariant Fourier metric perturbation \(H e^{-iP\cdot x}\), the linear geodesic equation gives, per mode,

\[
\ddot\xi^\mu=i(DH^\mu{}_k-P^\mu H_{kk}/2)e^{-iP\cdot x}.
\]

The incoming solution has no added constant displacement or velocity. The smooth interference packet has \(D\) bounded away from zero. Its first-order displacement and velocity also decay at late affine time, so the pulse leaves no constant deflection or displacement that could distinguish past and future anchoring of this signal. Both measurements use the cut \(v=0\) of the reference generators. Comparing the transverse line elements of neighboring rays yields the fractional area at the cut

\[
d=-\tfrac12\sum_A H(\widetilde e_A,\widetilde e_A),\qquad
\widetilde e_A=e_A-\frac{P\cdot e_A}{D}k .
\]

Here \(d\) is the fractional change on a pencil. Its background-screen integral is the change \(\delta A\) of the whole aperture, which is finite after vacuum subtraction for these packets. A time-stepping check evolves two displaced pairs of rays and differentiates their separation with respect to the launch labels. For the full plane \(P\cdot e_A=0\) on the selected momentum slice, so the integrated displacement divergence vanishes. This permits measurement of the integrated area directly from transverse probe spacings. No null focusing equation or gravitational field equation is used to obtain the areas.

As an internal check of the derivation, write \(U=\langle\Omega|\phi^2|\Phi_B\rangle\) and use the covariant bilinear \(Q\) for the same transition. At leading order the two on-shell light particles give

\[
d=-\tfrac{\kappa}{2}\left(m^2U+\frac{P^2 Q_{kk}}{D^2}\right),\qquad
c=\frac{2\pi T_{kk}}{D^2},\qquad T_{kk}=Q_{kk}.
\]

The numerical area solver first transports the probe screen and only then checks this identity. Null stress, transverse screen motion and the vacuum coefficient are independently specified observables in the same action.

## Which response would a gravitational phase require?

At rest momentum \(P=(\omega,0)\), let \(h\) denote the spatial strain measured from the probe mass shell, so \(d_{\mathbf n}=(\mathrm{tr}\,h-h_{nn})/2\). Requiring \(c_{\mathbf n}=\eta d_{\mathbf n}\) for all \(\mathbf n\) uniquely specifies

\[
h_{\rm required}=\frac{2\pi}{\eta\omega^2}
     \big[(\mathrm{tr}\,T)\mathbf 1-2T\big].
\]

In this model the on-shell matrix elements give a different tensor susceptibility. With \(e=\omega/2\), \(r^2=e^2-m^2\), the scalar and traceless parts satisfy

\[
h_{\rm scalar}=-\kappa\frac{r^2}{3e^2-r^2}T_{\rm scalar},\qquad
h_{\rm traceless}=+\kappa T_{\rm traceless}.
\]

For pure shear the putative coefficient would be \(-4\pi/(\kappa\omega^2)\). For the scalar channel this number is multiplied by \((3e^2-r^2)/(2r^2)\). The ratio differs from unity at every finite tested frequency, and the shear sign conflicts with a positive vacuum information density. These algebraic quotients diagnose the incompatibility; neither enters the predictions. The finite packets and the frequency-resolved probe independently test whether the discrepancy survives smearing and finite probe resolution.

The gravitational target requires both trace reversal and the inverse-frequency-squared affine response. An interaction can transfer all five shear polarizations as well as the scalar stress into a transverse optical signal while transferring them with the wrong sign, relative weight and frequency dependence. The existence of a different collective vacuum that produces the required response remains open.
