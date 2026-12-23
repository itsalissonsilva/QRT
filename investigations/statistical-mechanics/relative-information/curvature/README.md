# What the finite-collar correction measures

For a ball observed from its interior and exterior, the first correction to the proper-area response can be written in terms of spatial scalar curvature and the normal component of spatial Ricci curvature at the observed sphere. This result uses a scale-invariant material vacuum and a specified two-interface detector. A smooth perturbation can preserve proper volume and area, and even keep the boundary scalar curvature fixed, while this detector reads a nonzero information change.

## Exact first variation of the two-interface measurement

Use a round reference ball of material radius \(R\), fixed proper gap \(\epsilon=2a\), and the half mutual information \(E=I(\mathrm{inner}:\mathrm{exterior})/2\). Assume rotational and dilation invariance of the reference material correlations, existence of the shape derivative, and zero state contribution to the first derivative when material masks are fixed. The acoustic coherent-displacement control has this last property exactly. Dilation invariance gives \(E=H(\log[r_+/r_-])\) for concentric spheres, with \(r_\pm=R\pm a\). The flat calibration \(\eta_s=(8\pi R)^{-1}\partial_R E_{\rm flat}(R,\epsilon)\) varies both flat radii at fixed gap. No value of \(H\) is needed. [Earlier acoustic calibration](../../../emergent-geometry/collective-geometry/elastic_ball/README.md)

Vary the rod metric by \(\dot h_{ij}=-2j\,\delta_{ij}\), and let \(m(r)\) be the spherical average of \(j\). Fixed proper volume requires mean material displacement \(d=3R^{-2}\int_0^R r^2m(r)\,dr\) of the central surface. Moving a proper distance \(s\) from that surface gives mean material velocity
\[
v(s)=d+\int_R^{R+s}m(r)\,dr,\qquad
\dot A=8\pi R[d-Rm(R)] .
\]
For nonspherical perturbations only the mean normal velocity of each interface contributes to the first shape derivative about this rotational vacuum. The pointwise interface can still be nonspherical.

The ratio of the two variations of \(\log(r_+/r_-)\) gives the exact effective radial displacement,
\[
\frac{\dot E}{\partial_R E_{\rm flat}}
=\frac{v(a)+v(-a)}{2}
 - R\,\frac{v(a)-v(-a)}{2a}.
\]
This identity also applies when \(\dot A=0\). Smoothness across the collar gives the series
\[
\frac{\dot E}{\partial_R E_{\rm flat}}
= d-Rm+a^2\left(\frac{m'}2-\frac{R m''}6\right)
  +a^4\left(\frac{m'''}{24}-\frac{R m''''}{120}\right)+O(a^6)
\]
at \(r=R\), for fixed smooth profiles as \(a\to0\). On the flat background the angular means obey \(\langle\dot{\mathcal R}\rangle=4(m''+2m'/R)\) and \(\langle\dot{\mathrm{Ric}}(n,n)\rangle=2(m''+m'/R)\). Therefore, holding the flat calibration fixed during the curvature variation,
\[
\boxed{\frac{\dot E}{\eta_s}
=\dot A+\epsilon^2\int_{\partial B}
 \left(\frac{\dot{\mathcal R}^{(3)}}{12}
       -\frac{5\,\dot{\mathrm{Ric}}^{(3)}(n,n)}{24}\right)dA
 +O(\epsilon^4).}
\]
The remainder is at fixed \(R\) and fixed smooth tangent with the required bounded radial derivatives. In the quadratic family \(m=(r/R)^2-3/5\) all higher terms vanish and this reduces to the previous \(1-5\epsilon^2/(12R^2)\) ratio.

The Gauss equation gives an equivalent form for this linearization. On the reference two-sphere the trace-free second fundamental form is zero and \(\delta\int \mathcal R_{\partial B}dA=0\) by Gauss–Bonnet. The coefficient of \(\epsilon^2\) is consequently
\[
 -\delta\int_{\partial B}\left(\frac{\mathcal R^{(3)}}{48}
                         +\frac{5H^2}{96}\right)dA ,
\]
where \(H\) is the trace of the second fundamental form in the spatial slice. Several surface functionals share the same linearization on round spheres. This measurement supplies neither their nonlinear completion nor a Lorentzian bulk action.

## A zero-area test

With \(x=r/R\), choose the following smooth radial gain tangent over the measured patch,
\[
 j(x)=x^6-\frac{14}{5}x^4+\frac73x^2-\frac8{15}.
\]
It can be tapered outside the observed radii. Direct integration gives \(\int_0^1x^2j(x)dx=0\). At the boundary \(j(1)=0,\ j'(1)=-8/15,\ j''(1)=16/15\), with primes here taken in \(x\). Hence \(\dot V=\dot A=0\), \(\dot{\mathcal R}^{(3)}(R)=0\), and \(\int_B w\,\dot{\mathcal R}^{(3)}dV=0\) for the flat ball lapse. The normal Ricci projection changes. Its exact finite-collar response is
\[
 \frac{\dot E}{R\partial_R E_{\rm flat}}
 =-\frac49 t^2-\frac6{25}t^4+\frac67t^6,\qquad t=\frac{\epsilon}{2R}.
\]
The scale-normalized correction vanishes with \(t\). If \(\epsilon^2\eta_s\) approaches a positive coefficient, its dimensional entropy contribution can remain finite even as the leading term proportional to \(\eta_s\dot A\) vanishes. This distinction is relevant to stationarity of the absolute entropy functional.

I recalculated the independent flat interface derivatives of the massless radial scalar from nine Gaussian covariance restrictions per specimen. The \(l=0\) channel uses the half-line spectral integral. Higher partial waves use a finite Dirichlet wall. The four-point first derivatives use integer displacements of each boundary. The other interface is held fixed. [Radial scalar method](https://arxiv.org/abs/hep-th/9303048)

| Radius | Gap | \(\dot E/(R\partial_R E_{\rm flat})\) from covariances | Exact expression | \(\dot E\), nats per unit variation |
|---:|---:|---:|---:|---:|
| 32.5 | 16 | −0.0276384 | −0.0276201 | −0.00766854 |
| 48.5 | 24 | −0.0279214 | −0.0279108 | −0.00766228 |
| 56.5 | 16 | −0.0090053 | −0.0090000 | −0.00772375 |

Further checks use the quadratic profile and angular averages of the single-wave and localized profiles measured in the earlier Wilson control. The interface calculation here always uses the scalar vacuum and the inner/exterior aperture. For the three nonquadratic profiles halving \(\epsilon\) reduces the residual of the second-order expansion by approximately a factor of sixteen at the smallest gaps tested. [Calculation](response.py) · [Masks, derivatives and profile checks](results.json)

## Flat measurements for the four-interface Wilson detector

The earlier planar-calibrated Wilson experiment reads two finite shells. In that geometry let \(G_i=\partial_{r_i}E_{\rm flat}\), \(s_i=r_i-R\), and \(M_p=\sum_i G_i s_i^p\). The independent continuum dilation check is \(\sum_iG_i r_i=0\). Fixed-mask stationarity then gives \(\dot E=\sum_iG_i v(s_i)\). Through cubic order in the individual interface displacement series this is
\[
 (d-Rm)\sum_iG_i+\frac12m'M_2+\frac16m''M_3+\cdots .
\]
The \(G_i\) themselves depend on the gap. Scale invariance provides only one relation among the four \(G_i\). A planar coefficient alone does not set the two additional moments.

I calculated the four moments of orders zero to three by moving four sets of **flat** interfaces and inverting the cubic interpolation matrix. All measurements used the negative-energy material Dirac covariance. At \(R/\epsilon=4\) and 16 radial cells per gap these flat derivatives predict the previously measured radial, single-wave and localized slopes to within \(0.000025\) nats per normalized tangent unit. For the new zero-area sextic they predict \(+0.06445\) against \(+0.06473\) from an independent material-shell deformation. The corresponding values at \(R/\epsilon=6\), 12 cells per gap, are \(+0.02570\) and \(+0.02592\). The residual includes finite steps, the radial regulator and the continuation of the mesh between the four interfaces. This calculation fixes the four sensitivities entirely in flat space. [Flat interface measurements and direct test](four_interfaces.py) · [Wilson measurements](four_interfaces.json)

## Same-state comparison of detector apertures

A matched run isolates the effect of the detector aperture on the sextic tangent. It measures both observables on the same massless scalar covariance with identical central volume, area and proper gap. The finite-shell detector keeps an inner shell and an outer shell of width \(\epsilon\) each. The inner/exterior detector retains the two entire sides. Both use half the mutual information. We evaluated the flat masks displaced by up to two radial sites independently for each interface, took fourth-order differences, and contracted the resulting derivatives with the proper-distance interface velocities.

| Radius | Gap | Radial wall | Highest angular momentum | Inner/exterior \(\dot E\), nats | Finite shells \(\dot E\), nats |
|---:|---:|---:|---:|---:|---:|
| 48.5 | 12 | 384 | 90 | −0.00773051 | +0.00334478 |
| 64.5 | 16 | 512 | 110 | −0.00772692 | +0.00336791 |
| 64.5 | 16 | 768 | 135 | −0.00772789 | +0.00336811 |

The signs are opposite with the same field, perturbation and resolution. The last two rows isolate outer-wall and angular-cutoff sensitivity at fixed radial resolution. The acoustic geometry can be prepared by coherent displacements in the empty-port control, with unchanged fixed-mask entropies. A sextic mean would require a bulk force to remain stationary. These results concern the response of the proposed statistic. Whether the microscopic dynamics admits a common Lorentzian geometry and imposes physical equilibrium for these variations is a separate condition. [Matched-aperture solver](matched_detectors.py) · [Mask entropies and measured derivatives](matched_detectors.json)

## Reproduction

From this directory, run the following with NumPy, SciPy and threadpoolctl. The scripts import the preceding package's scalar entropy evaluator and Dirac solver. All reported curvature corrections refer to instantaneous equal-time spatial measurements.

~~~powershell
python -B response.py
python -B four_interfaces.py
python -B matched_detectors.py
~~~
