# A fixed-center entropy test at the flat vacuum

Keep the same central laboratory and the same spherical material boundary \(|\mathbf x|=L\). Adjust the isotropic gain so that the proper volume enclosed by that boundary stays fixed. This compares the same degrees of freedom before and after the variation. The preparation uses the correlation-dependent Wilson hopping, constant mass term and inverse-amplitude price service of the [previous model](../../../emergent-geometry/common-state-sector/docs/controller.md). We use the quadratic member of its conformally flat gain profiles as a new test. The affine test within the previously studied family gives a separate result at a curved reference. [Affine fixed-cut experiment](fixed_cut.md)

## The geometry can change at first order

On a time-symmetric slice take

\[
J_c(r)=A(c)+cr^2,\qquad h_c=J_c^{-2}\delta,\qquad
4\pi\int_0^L\frac{r^2\,dr}{[A(c)+cr^2]^3}=\frac{4\pi L^3}{3}.
\]

The volume decreases monotonically with \(A\), so the volume condition determines the offset near \(A(0)=1\) without entropy data. The sphere is a geodesic sphere about the same material origin for each \(c\). Its proper radius is allowed to change. The metric has constant sectional curvature \(4Ac\); this follows, for example, from the areal radius \(r/J\) and radial proper element \(dr/J\). The boundary area is \(4\pi L^2/[A+cL^2]^2\). Differentiating at the flat reference gives

\[
A'(0)=-3L^2/5,\quad (R^{(3)})'(0)=24,\quad
\mathcal A'(0)=-16\pi L^4/5 .
\]

This is a first-order curvature change at the flat reference. The original affine slope \(b\), in contrast, gives spatial scalar \(-6b^2\) and a zero linear curvature response at \(b=0\).

## The lapse is determined independently

Prepare the massless conformal vacuum on the initial slice. Its field covariance in densitized Cauchy coordinates is the homogeneous sea. The fixed coordinate ball has the usual vacuum lapse \(w_0=(L^2-r^2)/(2L)\) in flat Cauchy units. In physical normal-time units its lapse is \(w=w_0/J\). One can check the operator identification directly. The continuum native Hamiltonian in these coordinates is \(H_J=\{J,H_0\}/2\), and the first-order Dirac operator obeys \(\{w,H_J\}/2=\{wJ,H_0\}/2\). The same canonical regional generator then gives precisely the ordinary ball weight. On a static quadratic patch the time generator is also a linear combination of the flat time translation and temporal special conformal generator. This interpretation uses the conformal vacuum of the field algebra and a causal diamond contained in the patch. The finite model prepares the same sea at readout. There is no need to assume that it is the ground state of every globally completed inhomogeneous Hamiltonian. [Vacuum sphere modular flow](https://arxiv.org/abs/1102.0440) · [Parent common-sector derivation](../../../emergent-geometry/common-state-sector/docs/affine_sector.md)

With \(s\) the proper radial coordinate, the areal radius \(f=r/J\) satisfies \(df/ds=(A-cr^2)/J\). Direct differentiation gives \(dw/ds=-(A+cL^2)f/L\) and \(\partial_n w=-1\) at the boundary. Using \(\mathrm{Ric}_h=8Ac\,h\) in the adjoint gives

\[
(DR_h)^*w=\frac{2(A-cL^2)}{L}\,h .
\]

At the reference, \(\int_Bw_0\,dV=4\pi L^4/15\). The proposed geometric side per unit \(\eta\) is therefore \(-\tfrac12(24)(4\pi L^4/15)=-16\pi L^4/5\), including its sign and normalization.

## The complete entropy on this cut

Each geometry-carrying link is initially a pure entangled pair, independent of the Dirac state. Changing a difference label is an end-local translation. For the continuous rotor preparation it is multiplication of its momentum amplitudes by \(e^{-ik\phi_e}\) on one end. The resulting unitary is a product over physical stations. It factors as \(U_B\otimes U_{\bar B}\) across the material sphere. Thus \(\rho_B(c)=U_B\rho_B(0)U_B^\dagger\) and the regional spectrum is invariant. Equivalently, the density matrix factors between the field and the controllers, and

\[
S_{\rm full}(B)=S_{\rm Dirac}(B)+\sum_{e\text{ crossing } B} S(\rho_{e,L}).
\]

All terms are unchanged as \(c\) varies. The vacuum field has the same cut, measure and covariance for every preparation; the endpoints have the same Schmidt probabilities. Thus \(S'_{\rm full}=S'_{\rm controllers}=S'_{\rm Dirac}=0\). This is a unitary statement about the actual regulated entropy. It does not require taking the logarithm of a density matrix outside its support.

For \(L=1\), a BCC torus of physical side 8, 32 sites per Cartesian period and the phase rotor width \(s=4\), the cut contains 59 stations and crosses 152 Bell-type rotor pairs. Each contributes 2.805233 nats and the actual restricted Wilson sea contributes 42.817295 nats. The complete entropy is **469.212695 nats**. The same computation at 24 sites per period gives 319.088612 nats on its own cut. Probe flavours initially in local vacua add zero. A fixed ancillary amplitude pair, if included, adds its own constant per crossed bond. Absolute values depend on the regulator and the included physical registers.

As a separate direction at the same flat reference, change the occupations of one projected particle–hole packet at fixed geometry. The full entropy slope at period 32 is **13.957312** nats per unit occupation, from the actual regional field logarithm. Independent small-dose entropy differences extrapolate to 13.957311. This tangent has fixed volume and curvature; it changes the matter energy. The two variations show why a relation between matter excitation and geometry needs a restriction on the allowed joint states.

## A smooth realization using the same rotor Hamiltonian

Exact sharp labels of a finite difference register take discrete values. A derivative between ideal sharp configurations denotes a regulated continuum comparison. A genuinely smooth state path is also available in the existing bounded-below rotor Hamiltonian. With fixed bond coupling \(g=1/4\) and \(u=1\), prepare relative-momentum packets \(\sum_k f_k e^{-ik\phi_e}|-k,k\rangle\) with real symmetric \(f_k\) centered at zero. They are at rest and time-reversal symmetric on the initial slice. At an edge, the actual short-pulse intensity reads out

\[
J_{\rm read}^2=\left\langle(1+g\cos\theta_e)^2\right\rangle
 = 1+2gC_1z+\tfrac12g^2[1+C_2(2z^2-1)],\quad
 z=\cos\phi_e,\quad C_n=\sum_k f_{k+n}f_k .
\]

This monotone map on the range used sets the desired midpoint gain by changing only the endpoint phase. It keeps the link entropy exactly constant for every packet width. At finite width a single deterministic matter history is approximate; the onset and the mean hopping can differ. For fixed finite graph and observation time one may take momentum width \(s\to\infty\) with \(s/I\to0\). The free relative-angle spread is \(O(1/s+Ts/I)\) around the *static* central phase. Duhamel's estimate from the rotor model then gives the static gain evolution on any fixed patch to controlled accuracy. For example \(s=I^{1/4}\) also keeps the mean free kinetic energy \(O(s^2/I)\) bounded. Positivity and locality are inherited from the rotor Hamiltonian. The volume condition is imposed on the rods, independently of the choice of \(s\). No uniform error for a simultaneous infinite-volume and sharp-clock limit is assumed. [Rotor control and bounds](../../../emergent-geometry/common-state-sector/docs/autonomous_rotor.md)

All gains can be bounded outside the tested ball and a causal collar. If equal global mean energy is desired, an exterior translated copy with the opposite change in the **mean interaction coefficient** compensates its expectation against the homogeneous sea. The free rotor energy is phase independent. Take the two copies disjoint, including their collars, and use the same reference and translated edge orientations. This optional condition fixes the mean alone. The main test imposes proper volume and time symmetry; it does not require these preparations to minimize the interacting Hamiltonian.

## Check with the native price Gram

We retuned the offset to preserve the integral of the volume density of the **native four-port price Gram** for both signs \(c=\pm10^{-4}\), independently at station spacings 0.25 and 0.125. The same spacing-specific volume retuning was applied to the finite entropy samples at \(c=-0.02,0,+0.02\). For quadrature we use a smooth extension of the four-midpoint stencil through each specified material profile. Integrating its boundary cofactor and differentiating the Gram in Cartesian coordinates gives an area slope of **−10.0530965** at both spacings. Three locations give scalar slopes within \(4.1\times10^{-7}\) of 24. A second check uses only actual BCC stations, reserving every third star to check the reconstruction. A quadratic reconstruction of the flat-reference metric tangent at spacing 0.125 gives area slope −10.05309 and scalar slope 24.000008. Its residual volume slope is \(4.1\times10^{-6}\). Finite outgoing-star tensors can have anisotropy; the centered material sphere is exactly geodesic in the limiting isotropic metric.

The result rules out an area response of the complete microscopic entropy for these admissible fixed-volume preparations with fixed material cutoff and nonzero flat entropy density. It leaves open an equilibrium submanifold with fewer variations and entropy prescriptions with an independently motivated proper-distance regulator or gravitational entropy term. [Calculation](../code/centered_ball.py) · [Raw entropy, volume, area, curvature and rotor data](../results/centered_ball.json)
