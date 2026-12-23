# Optical areas from a massive probe in a scalar vacuum

This calculation asks what transverse length a probe would register when matter is prepared in a coherent vacuum–pair pulse. Source preparation, probe readout and entropy calibration are independent. The source couples to the minimally coupled scalar stress. The readout uses amplitudes for the tagged scalar probe to scatter from both particles. The clock is the rest phase of the same probe. The entropy calibration enters only after these operations.

## Microscopic dynamics

Use signature \(+---\) with \(\hbar=c=1\). For matter \(\phi\), probe \(\chi\) and mediator \(S\), take the kinetic matrix of \((\phi,\chi)\) to be \(\exp(\alpha S\sigma_x)\). Give \(S\) canonical kinetic energy and all three fields positive quadratic masses. The kinetic matrix has eigenvalues \(\exp(\pm\alpha S)>0\). The Lorentz-invariant perturbative vacuum about zero fields has pole masses \(m=1\), \(M=24\) and \(\Lambda=512\) in light-mass units. Choose \(\alpha=1/512\) in inverse light-mass units. The model is a derivative effective field theory, with parameters fixed before the preparations. Its completion at high energy is unspecified.

The leading transition vertex is \(+\alpha S \partial\phi\cdot\partial\chi\). At tree order it induces

\[
 \frac{\alpha^2}{2}
  (\partial\phi\cdot\partial\chi)(\Lambda^2+\Box)^{-1}
  (\partial\phi\cdot\partial\chi).
\]

When the intermediate virtuality is small compared with \(\Lambda^2\), the local term has coefficient \(\kappa/2=\alpha^2/(2\Lambda^2)\). The tagged probe pole in a weak source then reads

\[
 \big(\eta^{\mu\nu}+\kappa Q^{\mu\nu}\big)l_\mu l_\nu=M^2,
 \qquad Q_{\mu\nu}=\delta\langle:\partial_\mu\phi\partial_\nu\phi:\rangle .
\]

The dimensionless spatial strain is \(+\kappa Q_{ij}\) to first order. Its absolute normalization is measurable using the fixed pole mass and the rest clock. These rods and rays belong to the tagged probe. A universal geometry for every excitation, an exact ultraviolet signal front and interacting loop corrections are separate claims.

## Reading the probe independently of curvature

Consider one source Fourier component consisting of on-shell momenta \(p,q\), \(P=p+q\), \(P^2=s\). Launch a dilute plane-wave probe \(l=(E,\mathbf l)\) on its vacuum mass shell. Register the two sideband amplitudes at \(l'=l+bP\), \(b=\pm1\). Multiply the sideband field amplitude relative to the incoming beam by the known bare inverse propagator \(M^2-l'^2\) to obtain \(Y_b\). Its tree-level transfer per matter pair is

\[
 Y_b=-\alpha^2\left[
 \frac{(p\cdot l)\,[q\cdot(l+bP)]}{\Lambda^2-(l+bp)^2}
 +\frac{(q\cdot l)\,[p\cdot(l+bP)]}{\Lambda^2-(l+bq)^2}
 \right].
\]

The two terms represent the two possible assignments of the matter particles to the two transition vertices. The preparation weights multiply this vertex. The receiver samples the complex probe field while the pulse passes. Its space–time Fourier transform has locally driven, off-shell components at \(l+bP\). A far-away particle counter measuring on-shell outgoing quanta would define a different observable. Source momentum has timelike support above the pair threshold, and all intermediate virtualities in these settings are far below the mediator pole. Keeping both denominators retains the finite-mass exchange at this tree order.

For a tensor field with a local probe pole, \(Y_b=\kappa\,l^\mu Q_{\mu\nu}(l+bP)^\nu\), where here \(Q_{\mu\nu}\) denotes the pair matrix element. Averaging \(Y_+\) and \(Y_-\) removes the term linear in \(P\). Denote this average by \(\overline Y\). A rest measurement gives \(z=\overline Y(M,\mathbf0)/M^2\). For any unit transverse tangent \(t\), counterpropagating probes give the length-squared slope

\[
 h_{tt}^{\rm read}=
 \frac{\tfrac12[\overline Y(E,+kt)+\overline Y(E,-kt)]-E^2 z}{k^2},
 \qquad E^2=M^2+k^2.
\]

The average of the two launches removes the time–space cross term. If the local pole holds, \(h_{tt}^{\rm read}=\kappa Q_{tt}\). The code measures the two sidebands first and applies this kinematic inversion to the measured amplitudes. Thus the same analysis records departures from a common inferred strain when the heavy propagator is retained.

For screen normal \(n\), take orthonormal tangents \(a,b\) and read the fractional area slope \(d=(h_{aa}^{\rm read}+h_{bb}^{\rm read})/2\). The whole-plane observable integrates this quantity over the transverse impact plane. It selects \(\mathbf P_\perp=0\) while retaining the full signed longitudinal momentum. For such a Fourier component the two transverse translations are Jacobi fields, up to longitudinal displacements of the screen that affect its area only at second order. Flat late-time data fix their normalization. Equivalently the optical area response for that mode is exactly its transverse length trace to first order in the pulse. This equivalence uses the whole transverse plane or exact homogeneity. For a finite aperture or single ray the transverse gradients contribute, and the path deviation must also be calculated.

As a second readout, consider the observed phase of the probe at a crest of a real cosine perturbation. For a unit modulation write \(a_b=Y_b/[2(M^2-l'^2)]\). Taking the time derivative of the observed phase gives \(\delta E=-P^0(a_--a_+)\). Infer the lapse from \(-2\delta E(\mathbf0)/M\) and use \(-2E\,\delta E\) in the length inversion. The two momenta are launched transverse to \(\mathbf P\), so the linear momentum shift along \(\mathbf P\) does not change their squared momentum. For the phase-shifted packets in the test, the in-phase component multiplies each real crest result by \(\cos\theta\). This method retains the finite probe response time. Agreement with the independently inverted sidebands can be tested by changing \(k/M\).

## Homogeneous checks and the shear sign

In the center-of-mass frame write \(E_\phi=\omega/2\), \(r^2=E_\phi^2-m^2\). The pair matrix elements of the canonical stress and derivative operator obey \(Q_{ij}=2r_i r_j\), \(T_{ij}=Q_{ij}-2E_\phi^2\delta_{ij}\). The six directions \(x,y,z,(x+y)/\sqrt2,(x+z)/\sqrt2,(y+z)/\sqrt2\) span all spatial symmetric tensors. The shear-only preparation uses \(B=(xz+zx)/2\) and the source is \(B^{ij}T_{ij}\).

Rotational invariance fixes the responses of the traceless and trace components. On this shell,

\[
 h_2=\kappa T_2,\qquad
 h_0=-\kappa\,\frac{r^2}{3E_\phi^2-r^2}\,T_0 .
\]

For shear alone and \(k_{\rm null}=(1,n)\), \(T_{kk}=T_{nn}\), while \(d=-\kappa T_{nn}/2\). The completion target \(c=-\delta K_B=+2\pi T_{nn}/\omega^2\) for the real crest follows from the half-ray affine moment. On the screen \(n=(x+z)/\sqrt2\) at \(\omega=3.2\), the homogeneous finite-exchange reconstruction gives \(d=-4.73045\times10^{-12}\) for the lower sideband at \(k/M=0.55\), the raw phase gives \(-4.74815\times10^{-12}\), and \(c=+0.398197\) in the same per-shell convention. The other tilted screen reverses both signs. The trace-to-shear ratio of the \(\eta\)'s that would be required is \((3E_\phi^2-r^2)/(2r^2)=1.96154\) on this shell. Both signs and the channel ratio follow from the microscopic interaction before the vacuum coefficient is used.

## Normalizable packet result

All nine preparations use the same target mean excitation energy \(10^{-4}m\). At band center \(3.2m\), with the pure \(xz\) preparation, the inferred wedge area on \(n=(x+z)/\sqrt2\) and the independently evaluated completion response are as follows. Here \(k/M=0.55\), \(\theta=\pi/6\), and the area is integrated over the whole transverse plane in units of \(m^{-2}\).

| Quantity | Result |
| --- | ---: |
| Completion response \(c=-\delta K_B\) | \(+1.04815168\times10^{-3}\) |
| Local metric area check | \(-1.24849272\times10^{-14}\) |
| Area from the two finite-mass sidebands | \(-1.25119718\times10^{-14}\) |
| Area from the uncorrected probe phase | \(-1.25536264\times10^{-14}\) |

Changing \(\theta\) to \(5\pi/6\) reverses these interference responses at equal preparation energy. Changing only the screen normal to \((x-z)/\sqrt2\) reverses them as well. Both optical readouts have the sign opposite to \(c\) on these two screens throughout the tested bands. The vacuum entropy calibration gives \(\eta>0\), so it predicts the opposite sign for this area.

The packet test covered three mass bands, seven screen orientations, four probe momenta, nine sources and two phases. At fixed band and probe momentum we computed the relative Euclidean norm of the area differences across all sources, screens and phases. The largest relative discrepancy against the local metric projection was \(5.8\times10^{-15}\) for the local sideband readout, \(2.18\times10^{-3}\) with the finite mediator, and \(2.22\times10^{-2}\) with the uncorrected crest phase. These are changes of readout within one tree calculation, distinct from uncertainties due to loops or ultraviolet completion.

The fastest beam had \(k/M=5\), vacuum speed \(5/\sqrt{26}=0.98058\) and energy \(122.38m\). For the very same shear pulse in the table its finite-exchange and raw-phase areas were \(-1.25119852\times10^{-14}\) and \(-1.25124275\times10^{-14}\). The shear sign persisted. Across the tensor channels the raw phase includes the finite response time of the rest clock, including at large launch momentum. At this fastest setting the aggregate phase discrepancies were 1.93%, 1.96% and 2.21% in order of increasing band center.

## Reproduction

Run the following commands from the workspace root.

~~~powershell
python investigations/numerical-experiments/interacting-vacuum/optics/sidebands.py
python investigations/numerical-experiments/interacting-vacuum/optics/packet_spectroscopy.py
~~~

The first script checks the homogeneous shells against six independent probe directions and eight screens, in both sidebands and at three probe momenta. The second uses the normalized three-dimensional states from the pulse module, both affine-moment phases and the whole-plane slice. It evaluates the source preparation and probe scattering over the two-body solid angle. The stored packet geometry prediction is an independently computed local metric cross-check. Neither reconstruction uses the value of \(\eta\). Both computations give theoretical linear-response readouts. The finite-energy interference factor is retained exactly for the coherence signal, which is odd under reversal of the vacuum–pair amplitude. Even preparation terms, loops, other interactions, and higher powers in that signal are outside this comparison.
