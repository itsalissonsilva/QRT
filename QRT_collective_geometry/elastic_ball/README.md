# Curved balls in the critical BCC hopping-link vacuum

Positive proper-area scaling for separated planar regions does not determine their curved-ball entropy response at finite resolution. We tested the previously quantized BCC elastic model, with its original mass \(M=0.2\), speed-matched neighbor spring \(\kappa=1.072219621216242\), and the critical on-link stiffness \(K=0\). Its hopping links have one acoustic mode and three optical modes. We used the empty-fermion sector in which that collective ground state is stable. The matter subtraction vanishes exactly. Occupying a half-filled sea in the unpinned linear-gain model destabilizes its bulk energy. [Hamiltonian, planar scaling and filled-sector instability](../../QRT_stationary_relationship_scaling/elastic/README.md)

## Region and independently calibrated coefficient

Use \(E=I(C_-:C_+)/2\), in nats. The inner region contains every link midpoint inside the interior geodesic sphere. The outer region contains everything outside the exterior geodesic sphere. The two observed boundaries lie at signed radial proper distances \(-\epsilon/2,+\epsilon/2\) from the nominal ball boundary. We fix the proper volume of the nominal ball, the proper resolution \(\epsilon\), the microscopic spring constants, and the rod readout. At finite period the global link state is pure, so \(2E=S(\mathrm{inner})+S(\mathrm{outer\ ball})-S(\mathrm{collar})\). This calculates the half-mutual information of the complete quantum link algebra. A single-region entropy with a fixed material cutoff is a different observable.

Two flat measurements have distinct meanings at finite \(\epsilon/R\).

* For the **planar calibration**, increase the flat slab thickness up to \(32\epsilon\) while keeping the gap \(\epsilon\), and count a single interface. The flat densities are 0.00201331 at gap \(1a\) and 0.000619502 at gap \(2a\), with \(a=1\) the material spacing. Doubling the thickness from \(16\epsilon\) changes them by 0.29% and 0.24%. This is a numerical thick-slab reference. The equal-width-and-gap coefficient of the previous package would transfer a different detector shape.
* For the **flat spherical calibration**, vary the resolution-matched ball radius at zero bulk curvature and measure \(\eta_{\rm sphere}=(8\pi R)^{-1}\partial_R E_{\rm flat}(R,\epsilon)\). This gives the area hypothesis its own flat, local slope on the very shape it is to predict. All curved slopes and area changes are held out.

The ball and the plane share the same Gaussian covariance \(X=(MV)^{-1/2}/2,\ P=(MV)^{1/2}/2\). The incidence identity \(V=\kappa(16\mathbf1-B^TB)\) reduces the real-space Fourier calculation for each link pair to four station Green functions plus an optical contact term. The station stiffness eigenvalue is \(8(1-\cos k_x\cos k_y\cos k_z)\). A half-step shift of \(k_x\) removes the free uniform mode. Independent diagonalization of all 216 real-space link oscillators at period six checks the entire covariance matrix. [Ball solver and diagnostics](curved_ball.py) · [Flat deep-slab runs](plane.json)

## A stationary, intrinsically curved elastic state

A common affine mean \(\mu_e=\mu_0+b x_e\) at the link midpoints is a stationary bulk solution at \(K=0\). Indeed the eight incident midpoints at a station have average position equal to that station's position. Hence \(B^TB\mu=16\mu\) on every interior link. A boundary strain selects the slope and mean. In the periodized calculation fluctuations around \(\mu\) have the previous antiperiodic seam. Writing the stiffness about this mean changes the linear forces only at the seam. The Gaussian covariance is independent of the mean. This construction defines a normalizable finite-volume ground state with boundary support in the empty-port sector. A freely evolving regular, spherically symmetric quadratic mean would instead have a bulk force.

The prior RMS short-pulse rod reads

\[
J(x)=\sqrt{\frac{(\mu_0+bx)^2+\sigma_q^2}{\mu_0^2+\sigma_q^2}},\qquad
h=J^{-2}(dx^2+dy^2+dz^2).
\]

At period 48, \(\sigma_q^2=0.306212394\). The spatial scalar curvature at the origin is \((4\sigma_q^2-6\mu_0^2)b^2/(\mu_0^2+\sigma_q^2)^2\). For \(\mu_0=1\) it is negative and the metric has a finite curvature radius. The full finite-variance expression is used for tomography. In particular a coherent hopping amplitude measures the mean and need not report this RMS rod. This experiment makes no claim that the matter or full modular flow follows this metric.

For the stationary test take the volume \(4\pi(2.5)^3/3\) and gap 2. Integrate radial geodesics of \(h\) over the polar launch angle. In a material plane their proper-speed equations are \(x'=J\cos\theta,\ y'=J\sin\theta,\ \theta'=J_x\sin\theta\). The angular Jacobi field yields the proper area of each sphere of revolution. Integrating this area in proper radius fixes the target volume independently of entropy. The geodesic masks select the actual finite BCC links. We average the measured entropies of individually translated specimens, without mixing their states. The central gain is held fixed. The continuum isotropic rod metric selects regions at the lattice cutoff. This does not include finite-star anisotropy corrections to that interpolation. [Geodesic solver, angular refinement and paired measurements](stationary_ball.py) · [Stationary data](stationary.json)

| Dimensionless central rod gradient \(RJ'(0)\) | Central scalar curvature | Proper area | Flat planar prediction \(\eta\Delta\mathcal A\), nats | Measured \(\Delta E\), nats |
|---:|---:|---:|---:|---:|
| 0 | 0 | 78.53982 | 0 | 0 |
| 0.35 | −0.09359 | 79.99710 | +0.000903 | \(-0.000430\pm0.000115\) |
| 0.60 | −0.27505 | 82.43502 | +0.002413 | \(+0.000468\pm0.000179\) |

Each row uses the same 1,024 lattice translations, in eight independently scrambled Sobol replicates. Each stated uncertainty is the standard error of the paired difference across replicates. The proper volume was 65.44984695 in all three runs. Doubling the geodesic angular sampling changes the final area by less than \(10^{-6}\). The areas and quoted scalar curvatures are those of the calibrated smooth interpolation. Both held-out changes miss the deep-planar area prediction at this resolution. The first sample even gives a negative mean change while the area increases. These estimates do not determine the sign of the long-wavelength response. Here the boundary is only 2.5 lattice steps from the center, while the proper collar has width two. Calibration with the flat spherical tangent would predict still larger increases for these two samples.

## A fixed-volume derivative that separates area from the regulator

Set \(J=A+k(r/R)^2\), with dimensionless \(k\). Choose \(A(0)=1\) and solve \(4\pi\int_0^Rr^2J^{-3}\,dr=4\pi R^3/3\). This profile comes from a local coherent displacement of the actual oscillators, using \(\mu(r)^2=(1+\sigma_q^2)J(r)^2-\sigma_q^2\). The covariance stays fixed, and geometry changes in the readout. One can prepare this time-symmetric snapshot with the original springs. Holding it stationary would require the calculated external bulk force \(V\mu\). For this family the continuum spatial curvature is constant and its derivative at flat reference is \(24/R^2\). The area slope is \(\mathcal A'=-16\pi R^2/5\).

Writing \(s=\pm\epsilon/2\), the two material bounding radii obey

\[
r_s(0)=R+s,\qquad v(s)=\partial_k r_s(0)=\tfrac25s+s^2/R+s^3/(3R^2).
\]

A single fixed registration of a finite lattice produces a staircase. We differentiate the **translation average** with a surface integral. For each boundary, condition a native link midpoint to lie on the sphere and calculate the actual entropy increment from moving that one oscillator across it. The derivative equals the area times the mean increment over surface normals, since there is one link midpoint per unit material volume. Orientation classes contribute equally under the sphere integral. The inner derivative is half the sum of the signed increments for adding the oscillator to the inner ball and recovering it from the collar. The outer derivative is half the difference between adding it to the full outer ball and adding it to the collar. Both are multiplied by their independently known radii velocities. The flat spherical calibration uses the sum of the two boundary derivatives at unit velocity, without curvature information.

For \(R=2.5a,\ \epsilon=2a\), six independently scrambled 64-direction estimates at period 48 give 

| Quantity | Nats per unit \(k\) |
|---|---:|
| Direct curved information response | \(-0.034782\pm0.000265\) |
| Flat deep-plane density times \(\mathcal A'\) | \(-0.038925\) |
| Flat spherical slope times \(\mathcal A'\) | \(-0.047936\pm0.000440\) |
| Paired difference, actual minus spherical prediction | \(+0.013154\pm0.000638\) |

Uncertainties are standard errors across randomized angular-quadrature replicates. They do not account for lattice artifacts. The deep-plane coefficient predicts the sign and overestimates the magnitude by about 12% relative to the observed slope. The local flat sphere coefficient is \(0.00076292\pm0.00000700\), and the actual slope is 0.726 times its prediction. These are near-cutoff balls with only two material steps across the gap. At the less-resolved gap \(1a\), \(R=2.5a\), the actual slope \(-0.17359\pm0.00393\) is *larger* in magnitude than the planar prediction \(-0.12650\). The local flat spherical calibration at that gap has a larger quadrature uncertainty. A unique regulator-independent curvature correction cannot be inferred from these finite BCC values. The smaller sample on identical directions at periods 48 and 80 checks periodic-image effects separately. [Refined calculation](refined.json) · [Cases and period control](results.json)

## Continuum finite-collar correction

The long-wavelength massless acoustic mode in the material vacuum is a flat spatial scalar CFT. For concentric material spheres its finite separated-region information is \(H(\log[r_+/r_-])\) by scale invariance. No assumption about the function \(H\) or its value is required. Under a fixed-volume variation set \(a_c=\epsilon/2\). The velocities above satisfy

\[
v_\pm=-2R/5+2a_c^2/(3R)+[2/5+a_c^2/(3R^2)]r_\pm .
\]

The dilation term annihilates the continuum information. Meanwhile the flat density predicts \(\eta_{\rm sphere}\mathcal A'=-(2R/5)\partial_R E_{\rm flat}\). Thus

\[
\frac{E'}{\eta_{\rm sphere}\mathcal A'}
=1-\frac{5}{12}\frac{\epsilon^2}{R^2}.
\]

This is a finite-resolution response for the **inner-ball/exterior half-mutual information**. An area-only law is recovered at leading order in \(\epsilon/R\) for this tangent, and a computable correction remains at finite resolution. On the actual link lattice a further term \(\big[2/5+a_c^2/(3R^2)\big]\,(r_-\partial_-+r_+\partial_+)E\) measures breaking of material scale invariance. The Monte Carlo derivative obeys this decomposition for every replicate. The ratio uses a local flat spherical calibration. Transferring a flat *planar* density can additionally import a flat shape correction.

An independent radial Gaussian solver checks the continuum argument. For angular momentum \(l\), the canonically normalized radial field has hopping \(-1\) and diagonal \(2+l(l+1)/r^2\), at unit radial-step regulator. Restrict its covariances to the inner ball, outer ball and collar and sum the entropies with multiplicity \(2l+1\). Four-point symmetric differences in both bounding radii give the flat and held-out curved slopes. The \(l=0\) mode uses the exact half-line sine-wave spectral integral to remove its large infrared wall effect. With 384 radial sites, at \(\epsilon/R=32/32.5\) the numerical ratio is 0.59620 against 0.59606 from the formula. At \(16/32.5\) it is 0.89999 against 0.89901. The remaining wall, mesh and angular controls are archived. This spherical solver is a cross-check on the continuum acoustic field, separate from the finite BCC oscillator calculation. [Radial calculation](radial_check.py) · [Results](radial.json) · [Scalar spherical entropy method](https://arxiv.org/abs/hep-th/9303048)

There is a stationary interpretation of the same correction in a controlled limit. Take a large common displacement compared with \(\sigma_q\), and hold a finite fractional gradient on the observed patch. The normalized RMS gain tends to \(J(x)=1+Bx\). Its rod geometry is hyperbolic, and a proper ball of radius \(\ell\) has areal radius \(s_B(\ell)=\sinh(B\ell)/B\). Its material image is a sphere of that radius centered at \((\cosh(B\ell)-1)/B\) along \(x\). The two collar spheres have different centers. In the continuum vacuum their mutual information depends on their inversive distance, because a conformal spatial transformation relates them to concentric spheres. Substitution gives the identical flat-collar readout at effective central radius \(R_{\rm eff}=(\epsilon/2)s_B(\ell)/s_B(\epsilon/2)\). At fixed volume, \(s_B(\ell)=R+B^2R^3/10+O(B^4)\). The relative correction to the initial area response is again \(1-5\epsilon^2/(12R^2)\). The ray calculation on the finite-variance affine state does not use this sharp-mean limit. [Conformal cross ratios for sphere mutual information](https://arxiv.org/abs/2103.15847)

## An exact counterexample at fixed resolution

Let \(\ell(r)=1/J(r)=1+t\psi'(r)+d(t)H(r)\). Choose \(\psi(r)=(r-R)\exp[1-1/(1-((r-R)/a_c)^2)]\) inside the collar and zero outside. Let \(H\) be a smooth positive bump supported inside \(r<R-a_c\). Fix \(d(t)\) by the nominal ball's proper volume. The two collar half-widths are fixed **exactly**, since \(\psi(R)=\psi(R-a_c)=\psi(R+a_c)=0\). The area is \(4\pi R^2(1+t)^2\), while all material masks and their entropy spectra are identical for this displacement. At \(R=2.5,\epsilon=2\), the same finite specimen gives \(E=0.03840190019\) nats at \(t=-0.02,0,+0.02\). Its area increases from 75.42964 to 81.71282 at volume 65.44985. Direct curvature quadrature gives \(-\tfrac12\int w_0\,\partial_t R^{(3)}\,dV=157.0796322\), matching the area slope 157.0796327. Every nonzero flat-calibrated density thus predicts a response in this example whereas the measured response is exactly zero.

This observation applies to a time-symmetric preparation or a profile held by external forces. Its curvature varies on the scale of the unobserved collar. Taking \(\epsilon\) to zero while retaining this construction changes the deformation itself. It does not disprove the leading smooth-background, small-resolution law. [Calculation](fixed_masks.py) · [Data](fixed_masks.json)

## Reproduction

Use Python, NumPy, SciPy and threadpoolctl. The plane calculation imports the preceding stationary package's elastic Hamiltonian. Run in this directory.

~~~powershell
python -B plane.py
python -B curved_ball.py
python -B curved_ball.py --refine
python -B stationary_ball.py
python -B radial_check.py
python -B fixed_masks.py
python -B verify_ball.py
~~~

The verification script compares the native Fourier covariance with direct diagonalization of all 216 oscillators on a small BCC specimen. Their maximum absolute difference is \(1.2\times10^{-15}\) or less. Against the analytic hyperbolic ball, the interpolated geodesic surface agrees within \(2.9\times10^{-8}\) in lattice units. The same script checks the archived planar predictions, translation errors, fixed-volume curvature identity and radial controls. [Verification](verify_ball.py)
