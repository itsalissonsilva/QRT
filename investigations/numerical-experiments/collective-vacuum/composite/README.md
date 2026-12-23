# Collective pole and the two finite-frequency susceptibilities

## Origin of the massless response

The large-\(N\) reparametrization-invariant scalar model of Carone, Erlich and Vaman has a determinant action. In four dimensions its clock-free expression is \(S=\int d^4x\,\sqrt{|\det\sum_a\partial_\mu\phi_a\partial_\nu\phi_a|}/V(\phi)\), with the stated regularization and choice of expansion. Equivalently the matter action can be written with an algebraic auxiliary metric and a constraint on the total stress. Integrating out that metric yields the determinant. Expanding the matter determinant about the postulated flat saddle or summing the scalar stress bubbles gives collective exchange between the scalar species. The starting action contains no kinetic term for an independent metric. General covariance and the specific scalar interaction are substantive model inputs. The field whose stress prepares the source and the massive probe measuring the dispersion both belong to this scalar theory. [Scalar construction](https://arxiv.org/abs/1610.08521) · [Corrected amplitude and multiple species](https://arxiv.org/abs/1710.09367) · [Clock-free formulation, section IV](https://arxiv.org/abs/1911.13166)

The flat, critical saddle requires a vacuum condition. With three confluent Pauli–Villars masses the leading bath potential is

\[
V_{0,\rm crit}=\frac{N}{128\pi^2}
\left[B^2-4Ba+2a^2\ln(B/a)+3a^2\right],
\qquad a=M^2,\quad B=\Lambda^2 .
\]

It cancels the momentum-independent term of the inverse collective response. Normal ordering and the flat-background tadpole condition accompany it. The value follows from the regulated zero-source bath and is fixed before the pulse calculation. The original clock-and-ruler gauge degenerates at the critical point. The clock-free construction recovers the large-\(N\) expansion by adding and subtracting the same background tensor. A Lorentzian saddle and its continuation from a Euclidean determinant are part of this calculation. No positive microscopic Hilbert space realizing the finite-mass PV subtraction, selection of this signature from real microscopic configurations, or stability of the critical point at finite \(N\) has been demonstrated here. The conserved species stress entering the flat-saddle experiment also differs from the constrained total stress of the fully reparametrization-invariant theory. [Original model and gauge issue](https://arxiv.org/abs/1911.13166) · [PV bubble calculation and critical value, Eqs. 2.28–2.45 and Appendix A](https://arxiv.org/abs/2512.06132)

## Bath calculation at the pulse frequencies

There are \(N=2^{20}\) bath fields of mass \(M=2\), a light source of mass \(1\), and a common regulator \(\Lambda=512\). A tagged bath species can serve as the probe. The external invariant mass is \(2.36\le\omega\le3.84\). Pair creation by the heavy bath begins at \(4\). Below that threshold the Euclidean continuation gives the real part and the entire leading retarded response. The one light flavor has a lower cut but contributes only at subleading relative order in \(1/N\). Its absorptive response and the other subleading diagrams are outside the calculation.

For a minimally coupled scalar with no bare curvature terms, its regulated determinant has the Euclidean expansion

\[
\Gamma_E=-\frac{N}{2(4\pi)^2}\int\sqrt g
\left[\cdots+\frac{I_1}{6}R+
R_{\mu\nu}F_{\rm Ric}R^{\mu\nu} + R F_R R +O(\mathcal R^3)\right],
\qquad
I_1=\frac{B}{2}+a\ln(a/B)-\frac{a^2}{2B}.
\]

Here \(I_1=\int_0^\infty W(\tau)d\tau/\tau^2\), with the confluent Pauli–Villars vacuum weight \(W=e^{-a\tau}-e^{-B\tau}[1+(B-a)\tau+(B-a)^2\tau^2/2]\). Write \(b=NI_1/[12(4\pi)^2]\), which has units of mass squared. At timelike \(s=\omega^2\),

\[
\begin{aligned}
F_i(s)&=\int_0^\infty W(\tau) f_i(-s\tau)\,d\tau/\tau,\\
f(x)&=\int_0^1d\alpha\, e^{-\alpha(1-\alpha)x},\\
f_{\rm Ric}(x)&=\frac1{6x}+\frac{f(x)-1}{x^2},\\
f_R(x)&=\frac{f(x)}{32}+\frac{f(x)}{8x}-\frac7{48x}-\frac{f(x)-1}{8x^2}.
\end{aligned}
\]

The expansion is quadratic in the perturbation and keeps the frequency dependence at that order. No fit to the graviton propagator or to the optical measurements is needed. The code integrates the Taylor series in \(s/(4M^2)\) through 400 coefficients. The largest argument in the packets is \(0.9216\). The second calculation described below independently checks convergence through the edge of the packet support. [Nonlocal scalar heat kernel, Eqs. 5.1–5.5](https://arxiv.org/abs/1203.2034)

In the rest frame of timelike four-momentum the two irreducible *spatial response* channels are the traceless spin-two tensor and the scalar trace. The matter stress source is coupled with its original coefficient \(hT/2\). Using positive spatial strain, the inverse Hessian gives

\[
h_2=-\frac{u_2(s)}{bs}T_2,\qquad
h_0=\frac{u_0(s)}{2bs}T_0,
\quad
u_2(s)=\frac{1}{1+6sF_{\rm Ric}/I_1},\qquad
u_0(s)=\frac{1}{1-12s(F_{\rm Ric}+3F_R)/I_1}.
\]

For example, for a Euclidean perturbation of spatial norm one at \(q=(Q,\boldsymbol 0)\), the induced local quadratic action is \(+b Q^2/4\) for traceless polarization and \(-b Q^2/2\) for \(h_{ij}=\delta_{ij}/\sqrt{3}\). The scalar here is a response to virtual conserved traces. Its sign gives the constrained trace response of massless exchange and is not a measurement of a third on-shell physical polarization. Both factors \(u_i\) tend to one at zero frequency. Consequently trace reversal and \(1/s\) follow together in the infrared. The common \(b\) also follows from the independent vacuum shear bubble at zero momentum. Finite momenta split the two response factors. The source preparation and the detector use the full factors at each Fourier node.

## Direct scalar oscillator check

To verify both the scalar sign and the frequency correction independently, expand the microscopic action itself on a time-dependent spatial deformation \(\gamma_{ij}=\delta_{ij}+e_{ij}h(t)\), with either a unit-norm traceless polarization or \(e=I/\sqrt3\). For each spatial loop momentum \(k\), rescale the scalar to canonical time kinetic normalization by \((\det\gamma)^{1/4}\). Its Euclidean oscillator has time-dependent potential \(k^\mathsf{T}\gamma^{-1}k+a+v'+v^2\), \(v=(\log\det\gamma)'/4\). Subtract the static response and its \(Q^2\) slope. The first subtraction implements the flat vacuum. The finite slope is independently calculable from that same PV bath. The remaining frequency dependence follows from the propagator of this *scalar* oscillator. The frequency integral of two propagators is \(1/[E(4E^2+Q^2)]\), where \(E^2=k^2+a\). Performing the angular average and continuing to \(Q^2=-s\) gives

\[
\Delta\Gamma^{(2)}_{\rm rem}
=-\frac{Ns^2}{4}\int\frac{k^2\,dk}{2\pi^2}\,
{\cal P}_{a,B}\frac{L_e}{E(4E^2-s)},
\qquad
L_2=\frac{k^4}{120 E^4},\qquad
L_0=\frac{(3E^2-k^2)^2}{48 E^4}.
\]

The PV operation on a function of squared mass is \({\cal P}_{a,B}f=f(a)-f(B)+(B-a)f'(B)-(B-a)^2f''(B)/2\). Evaluating this convergent three-momentum integral and restoring the vacuum slope reproduces both response factors from the nonlocal heat kernel. At the highest band edge \(u_2=0.99988811926\) while \(u_0=1.00065588804\). The two algorithms agree to the displayed precision. The constant \(b=72\,503\,981.0027\) comes exclusively from the zero-source bath.

Run the solver from the workspace root with \(\texttt{python investigations/numerical-experiments/collective-vacuum/composite/bubble.py}\). [Solver](bubble.py) · [Numerical record](bubble.json)
