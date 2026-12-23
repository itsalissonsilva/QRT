# Six spatial stresses in a Lorentzian vacuum

A shear-producing scalar preparation changes the independently priced transverse geometry in the leading four-dimensional bulk description of the large-rank, level-one ABJM vacuum. The same positive entropy density, calibrated on the unperturbed boundary vacuum, predicts the area signal of all six rotated sources. A pure off-diagonal preparation stretches and contracts the two principal axes of a ray bundle even when its area is stationary. These are analytic and numerical results in the local, linear semiclassical limit of a specified holographic theory.

There are three distinct observables. The calibration uses boundary vacuum disk entropy. The perturbed statistical observable is the first variation of a bulk matter wedge entropy, with a minus sign. The geometric observable is the price of a specified communication task using two kinds of physical bulk probes. The AdS/CFT dictionary and the two-derivative bulk dynamics enter the calculation. Deriving the same dynamics or the exterior completion algebra from the QRT postulates alone remains open.

## Fixing the coefficient before preparing matter

In ABJM at fixed level \(k=1\) and large rank \(N\), localization fixes the universal disk entropy term to \(-F\), where \(F=\pi\sqrt{2k}\,N^{3/2}/3+o(N^{3/2})\). The vacuum extremal hemisphere of radius of curvature \(L\) has renormalized area \(-2\pi L^2\). These are finite terms obtained using the matched boundary cutoff. Their ratio defines

\[
\eta_{\rm vac}=\frac{F}{2\pi L^2}
 =\frac{\sqrt{2k}\,N^{3/2}}{6L^2}
\quad\text{at leading order.}
\]

Independently, flux quantization and the eleven-dimensional kinetic term determine \(\kappa_4^2=8\pi G_4\). With \(\hbar=1\), \(R_7=2L\), \(R_7^6=32\pi^2Nk\ell_p^6\), \(16\pi G_{11}=(2\pi)^8\ell_p^9\), and \(G_4=3kG_{11}/(\pi^4R_7^7)\), their product is \(\kappa_4^2\eta_{\rm vac}=2\pi\). No perturbed stress, price, or modular spectrum enters either calibration. The disk value is independent statistical input from the dual theory. [Calibration and uplift](benchmark/abjm_reference.md) · [ABJM](https://arxiv.org/abs/0806.1218) · [Localization](https://arxiv.org/abs/1110.4066) · [Universal disk entropy](https://arxiv.org/abs/1102.0440)

## Which matter and which rods?

Take the real scalar with internal moduli \((X_1,X_2,X_3,X_4)=(e^\chi,e^{-\chi},1,1)\) in the consistent four-dimensional sector of the sphere compactification. The scalar potential has a stationary vacuum at the origin, and the mass \(m^2L^2=-2\) obeys the AdS stability bound. Use locally short-wavelength, normalizable pair wave packets. The calculations below give the leading Fourier kernel near the timelike center-of-momentum frame of such packets. Finite AdS wave functions and finite preparation envelopes were not numerically evolved. [Consistent truncation](https://arxiv.org/abs/hep-th/9903214)

The third and fourth internal great circles supply separate massive Kaluza–Klein clocks. Along each orbit the warp factor and the corresponding internal metric coefficient are exactly one throughout this classical scalar deformation. At geometric-optics order the rest mass is \(|J|/R_7\). A change in the internal moduli therefore cannot mimic an external shear by shifting these clocks' rest masses. Finite wave-packet width, polarization and gravitational dressing require further analysis. The hierarchy is \(1\ll\omega L\ll J\ll R_7/\ell_p\). The implementation uses \(N=2^{84}\) as a scale choice, \(J=2048,3072\), and two different launch speeds. It evaluates leading formulas at these parameters, without a finite-\(J\) or finite-\(N\) error estimate.

Price length with an explicit local task. On identically prepared copies, launch counterpropagating probe beams on a fixed-energy shell sampled with the physical weight \(d^3p\,\delta(E(p)-E_*)\). Split the chart by a uniform threshold on the unwrapped fringe phase. Remote registers must receive a shared Bell pair whenever their labels fall on opposite sides. They start with no consumable entanglement. Crossing the split costs one transmitted qubit, and a relay achieves that cost. The same-side tasks cost zero in the cut tariff. The mean is over every proposed task, and the threshold window is fixed wide enough to cover the local chart. This is an operational instrument with a declared service and tariff. A theory of unrestricted boundary operations would require its own price derivation.

For an edge \(e\), the split probability is proportional to the shell average of \(|p\cdot e|\). Writing the spatial metric as \(I+h\) and \(s\) for a unit coordinate covector, the perturbed shell density is proportional to \([s^\mathsf T(I+h)^{-1}s]^{-3/2}\). Differentiating the probability at the flat reference gives

\[
\frac{\delta\ell_e}{\ell_e}
=2\frac{\langle|s\cdot e|\,s^\mathsf Ths\rangle}{\langle|s\cdot e|\rangle}
 -\frac32\langle s^\mathsf Ths\rangle
=\frac{e^\mathsf T h e}{2|e|^2}.
\]

The solver evaluates the angular integrals for each priced edge. The three coordinate edges and their three pairwise sums reconstruct the spatial Gram matrix by polarization. Two transverse connecting fields of an initially parallel bundle then give its full strain \(D_n\) and its fractional area response \(d_n=\operatorname{tr}D_n\). Spatial translation symmetry of the leading Fourier component makes the fields transverse at equal affine parameter. The affine-time shift multiplies zero background expansion in the local flat limit. Prices do not use the entropy signal.

## Rotating one physical preparation

Let \(u\) be the preparation axis. Use a weak vacuum-to-two-particle coherence of the canonical scalar, with opposite spatial momenta, summed coherently over direction \(\hat p\). The source amplitude is \(w_u(\hat p)=[15(\hat p\cdot u)^2-3]/2\). Its sign is a relative phase set by the source. Its moments are \(\langle w_u\rangle=1\) and \(\langle w_u\hat p_i\hat p_j\rangle=u_i u_j\). Write \(B\) for the Fourier amplitude of the first change of \(\langle:\!\phi^2\!:\rangle\), and \(\omega\) for the sum of the pair energies. Matrix elements of the minimally coupled scalar stress give

\[
\delta T_{0\mu}=0,\qquad
\delta T_{ij}=\frac{B\omega^2}{4}(u_i u_j-\delta_{ij}).
\]

These are signed first variations about the vacuum. Mean excitation energy of the normalized preparation begins at second order. \(xx,yy,zz,xy,xz,yz\) are the six independent components in this rest frame. Conservation fixes time components for this nonzero timelike Fourier mode. The source is generated once for each of \(x,y,z,(x+y)/\sqrt2,(x+z)/\sqrt2,(y+z)/\sqrt2\). Their stresses span the symmetric spatial tensors.

With no added free gravitational wave, the two-derivative compactified action gives \(-\Box\bar h_{\mu\nu}/2=\kappa_4^2\delta T_{\mu\nu}\) locally. At timelike total momentum the sourced coefficient is unique. After trace reversal the spatial strain is \(h_{ij}=-\kappa_4^2 B u_i u_j/2\). If \(E_n\) has the two orthonormal transverse vectors as rows, the price calculation gives \(D_n=E_n h E_n^\mathsf T/2\). Thus

\[
d_n=-\frac{\kappa_4^2 B}{4}\,[1-(n\cdot u)^2].
\]

For the statistical calculation restrict the perturbed matter covariance to the vacuum Rindler receiver. Let \(c_n=-\delta S_{\rm matter}\) per unit reference screen area, in the same Fourier convention as \(d_n\). For the pair, the change in occupation of a boost mode of frequency \(\sigma\) is proportional to \(B\cos[\sigma\log(p_k/q_k)]/\sinh(\pi\sigma)\), with \(p_k,q_k>0\) the two null frequencies and the average weighted by \(w_u\). Weighting by the vacuum modular energy \(2\pi\sigma\) gives

\[
c_n=-\frac{\pi B}{2}[1-(n\cdot u)^2]
    =\frac{2\pi}{\omega^2}\delta T_{kk}
    =\eta_{\rm vac}d_n .
\]

The solver integrates the boost spectrum as well as the pair momentum distribution. The analytic integral is \(\int_0^\infty \sigma\cos(\sigma y)/\sinh(\pi\sigma)\,d\sigma=\tfrac14\operatorname{sech}^2(y/2)\). Along the null ray the Fourier phase gives \(c_n''=-2\pi\delta T_{kk}=-\eta_{\rm vac}\delta R_{kk}\). The corresponding matter coefficient with conventional units is \(2\pi/\hbar\). Identifying \(c_n\) with optimized exterior completion additionally requires the QRT preparation, energy and receiver-algebra hypotheses. [Vacuum modular generator for null cuts](https://arxiv.org/abs/1703.10656)

## Pure shear and numerical checks

Subtract half of each of the \(x\) and \(z\) preparations from the \((x+z)/\sqrt2\) preparation at the level of amplitudes. This is an allowed coherent source. Every diagonal stress cancels, leaving only \(T_{xz}=T_{zx}=B\omega^2/8\). For a ray along \(y\) the priced strain in the ordered \((x,z)\) screen is

\[
D_y=-\frac{\kappa_4^2 B}{8}
  \begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]

One principal length increases and the other decreases by the same fraction. The first area derivative vanishes on that screen. Tilting the ray to \((x+z)/\sqrt2\) or \((x-z)/\sqrt2\) instead gives \(\eta_{\rm vac}d_n=+\pi B/4\) or \(-\pi B/4\), respectively. This sign change and the direct off-diagonal reading distinguish the result from an isotropic change of rods.

![Pure xz shear, with the rotating-ray area response and the directly priced transverse strain](pure_shear.png)

| Leading bulk calculation | Result |
|---|---:|
| Source axes × screen normals × frequencies | \(6\times8\times3=144\) |
| Additional signed combinations across the frequencies | 9 |
| Rank of the source stress matrix | 6 |
| Largest \(\lvert c_n-\eta_{\rm vac}d_n\rvert\), \(B=1\) | \(4.4\times10^{-13}\) |
| Largest relative error reconstructing the six stresses from prices, Frobenius norm | \(4.9\times10^{-15}\) or less |
| Largest difference of the two priced spatial Grams, in \(\kappa_4^2 B\) units | \(3.4\times10^{-16}\) or less |

The frequencies are \(\omega L=32,64,96\). The agreement quantifies numerical evaluation of independently specified observables within the same effective equations. It gives no error bound for quantum-gravity, curvature, or laboratory corrections. [Implementation](abjm_shear.py) · [Every source, screen and reconstruction](abjm_shear.json)

The six readings also give a criterion that can be exported to a microscopic candidate. At this timelike Fourier momentum let \(H\) be the spatial Gram perturbation determined from its prices. Equality on six independent screens implies the matrix identity

\[
\delta T=\frac{\eta_{\rm vac}\omega^2}{4\pi}
             [(\operatorname{tr}H)I-H]\qquad(\hbar=1).
\]

This follows by equating the directional quadratic forms \(n^\mathsf T\delta T n\) and \(\eta_{\rm vac}\omega^2[\operatorname{tr}H-n^\mathsf THn]/(4\pi)\). It fixes both the trace response and the sign and frequency dependence of all five traceless responses. The leading Einstein propagator supplies exactly this tensor structure in the ABJM benchmark. Measuring the corresponding matrix from native QRT preparations and prices would test for that structure without postulating the propagator.

## Controls and limits

* **Asymptotically flat vacuum.** The compactified type-II string vacuum also passes all six components. A tree-level replica cone fixes the reference density before the scalar excitation, and a separate field equation gives the response. The run includes 108 source–screen–frequency comparisons and a localized pulse sampled at 31 affine cuts. This supplies a Minkowski example with a gravitational cone calibration. The ABJM test has the additional independent boundary entropy observable. [Flat-space calculation](resonance/README.md)
* **Nongravitational shear.** The positive-tension brane model also produces genuine priced shear. Its inferred signed conversion is \(-4\pi f^4/(\hbar\omega^2)\). It has the wrong sign for a positive area density and changes when the preparation frequency doubles. Thus producing stress-sensitive rods is a weaker requirement than the common statistical normalization. [Brane control](native/README.md)
* **Finite rank.** Boundary localization independently tests the range of the leading calibration. In the full ABJM conventions the ratio of the disk and stress-two-point calibrations is \(64F/(\pi^2c_T)=1-3/(2kN)+O(\log N/N^{3/2})\). At \(k=1,N=2\) the exact ratio is \(12\log(16\pi)/(7\pi^2)\simeq0.680413\). A finite-rank shear prediction requires the corresponding corrected entropy functional, dynamics, and probes. The two vacuum observables alone do not give that prediction. [Finite-rank calculation and sources](benchmark/finite_n.md)

The positive result answers a restricted existence question. A Lorentzian quantum theory with a known gravitational dual supports shear-generating matter, operational probes, and a statistically calibrated area response to six independent stresses. A direct computation using only microscopic boundary preparation and pricing operations, including the optimized null-cut completion, remains outstanding.

## Reproduction

From this directory, run the following with Python, NumPy, SciPy and threadpoolctl. The verifier copies the solvers to a temporary directory, regenerates all four numerical records, and compares them with the archived records. Matplotlib is needed only to regenerate the figure.

~~~text
python verify.py
python plot.py
~~~

[Verification record](verification.json) · [Six-stress solver](abjm_shear.py) · [Plot source](plot.py) · [Additional benchmark notes](benchmark/README.md)
