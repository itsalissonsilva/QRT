# Regional entropy of a ball selected at fixed proper volume

On the sharp bond histories the matter and controller state is a product. A cut between stations divides some maximally entangled edge pairs, giving the *complete* regulated entropy

\[
S_{\rm full}(B)=N_\partial(B)\log D
  -\operatorname{tr}[C_B\log C_B+(1-C_B)\log(1-C_B)] .
\]

Here \(D\) is the combined phase-and-amplitude register dimension at one bond end. Each native, undirected bond crossing the boundary is counted once, and the one-particle covariance has four components per station. We used the massless conformal-vacuum preparation on its central slice. Its finite-torus regulator is the filled negative band of the homogeneous Wilson matrix with an antiperiodic \(x\) seam. This is a direct preparation on the readout slice. The earlier calculation tested evolving that sea within a causal collar at another radius and time. Regional restrictions and entropy logarithms here were recalculated on the selected sites. [Previous controller and spectral-price specification](../../../emergent-geometry/common-state-sector/docs/controller.md) · [Previous evolved-sea check](../../../emergent-geometry/common-state-sector/docs/evolved_sea.md)

## Variations and the cut

Prepare the spatial gain \(J(x)=j+bx\) at the synchronized phase maximum so that \(\dot J=0\). Keep the meter, station lattice, apparatus rules and initial field preparation fixed. Only the relative amplitude labels of the bonds change. Positivity is required across the ball; the profile can be clipped to the existing allowed range outside the relevant patch. The raw calculations use \(b=0,0.12\) and \(j=1,1.04\). A phase register of size 32 and a signed-amplitude register of size 501 can represent all four profiles at the tested raw bond midpoints prior to clipping. Thus \(D=16{,}032\) gives one admissible realization. The cut counts and field entropies are reported separately for other choices of \(D\). Smooth response parameters refer to the resolved-label limit or to a family of cuts. The individual sharp register labels at fixed finite \(D\) are discrete.

Every comparison uses a geodesic ball centered at the material origin, with volume \(4\pi s^3/3\) in both specimens. For the limiting calibrated rods \(h=J^{-2}\delta\), let \(r\) denote proper radial distance to the boundary. Its proper area and coordinate sphere parameters follow directly from the hyperbolic metric:

\[
V(r)=\frac{\pi}{b^3}\big[\sinh(2br)-2br\big],\quad
A=4\pi\frac{\sinh^2(br)}{b^2},\quad
\rho=j\frac{\sinh(br)}b,\quad
\xi=\frac{j}{b}[\cosh(br)-1].
\]

The station mask is a coordinate sphere of radius \(\rho\) centered at \(x=\xi\). Changing \(j\) at fixed \(b\) is a useful null test. The scalar curvature \(-6b^2\), proper area, volume and intrinsic isometry class are constant. The material cut and the density of clock registers per unit proper area change. In the material chart the ruler pulses distinguish \(j\) from its reference value. Requiring an identical central gain or identical proper ultraviolet cutoff across preparations would restrict this family.

## Individual microscopic balls

First take \(s=1.03\). We selected stations using the full finite-spacing rod tensor, including the forward-port anisotropy. In the rescaled coordinates \(\mathbf y=\mathbf x/j\), a rotation of the two transverse axes diagonalizes that tensor to the inverse squares of \(1+b y_x,\ 1+b y_x+c,\ 1+b y_x-c\), with \(c=ba/(2j)\) at station spacing \(a\). We shot unit-speed geodesics in solid angle to a common radius and integrated the rod volume by the divergence theorem with the *measured-metric* density. Solving for the radius matches volume before any entropy calculation. A second angular quadrature checks the radius. Candidate stations near the boundary were classified by boundary-value geodesics. Degrees of freedom remain whole stations. The volume of the smooth rod region is fixed exactly to numerical accuracy; the number of selected station cells is an outcome. [Finite rod-distance implementation](../../../emergent-geometry/common-state-sector/code/affine_modular_ball.py)

| Grid side \(P\), \(a=8/P\) | Flat sites → affine sites | Flat cut pairs → affine cut pairs | Flat → affine field entropy, nats |
|---:|---:|---:|---:|
| 24 | 27 → 27 | 104 → 104 | 27.3444 → 27.3444 |
| 32 | 65 → 64 | 152 → 152 | 44.8327 → 44.4970 |
| 40 | 137 → 147 | 296 → 292 | 81.1487 → 82.8432 |
| 48 | 259 → 244 | 440 → 424 | 123.9668 → 119.9487 |

Here \(j=1\) and the affine slope is 0.12. The independently computed limiting proper area *increases* by 0.0406803 at this volume. Individual microscopic cuts have plateaus and jumps. The apparent sign of an entropy change can depend on the boundary shell. At \(P=32\), doubling the torus at fixed spacing keeps the cut counts identical and changes both displayed matter entropies by less than 0.0002 nats. These are actual single-ball entropies, with no continuum subtraction. [All four preparations and box controls](../results/moving_cut.json)

## Paired registrations and a fixed range of volumes

For a separate positive and null test we use the **limiting rod metric** to select native stations. The coarser microscopic metric above gives an independent cut sensitivity check. Draw \(s\) uniformly in \([0.925,1.075]\times1.03\), following the earlier boundary-shell protocol. For each \(s\), the two balls have the *same* proper volume. Translate the lattice registration over a primitive BCC cell. For a homogeneous material covariance the translation-averaged entropy of a coordinate sphere depends only on \(\rho\). The center shift \(\xi\) can therefore be removed by a change of integration variable for each state. We pair the Euclidean centers in evaluating this average. The resulting samples estimate a difference of averages and do not track a common material center for each individual registration. The separately tabulated anchored balls address that comparison.

We use two independently scrambled Sobol blocks and calculate each radius integral exactly between successive station-membership changes. The spatial registration average is numerical. Each sampled mask uses the actual finite negative-band covariance. The output records the two individual half-block estimates for checking spatial quadrature sensitivity. The entropy being averaged is the entropy conditional on the measured target volume and registration; no Shannon entropy of a mixture of different cuts is included.

For a sphere large enough that a native bond is shorter than its diameter, the exact translation average gives

\[
\langle N_\partial\rangle=\frac{2\pi\sqrt3}{a^2}\rho^2-\frac{\pi\sqrt3}{2} .
\]

This follows from the symmetric-difference volume of a sphere and its shift by the native edge vector. There are four positive edge orientations per primitive cell of volume \(4a^3\). The independent planar-cut coefficient, averaged over spherical normals, is \(\eta_{\rm cut}=\sqrt3\log D/(2a^2)\). As \(\rho^2=j^2 A/(4\pi)\), this gives \(\delta S_{\rm bonds}=\eta_{\rm cut}\,\delta(j^2 A)\) on the registered ensemble. In the centered sector \(j=1\) this agrees with \(\eta_{\rm cut}\delta A\) for the entire hyperbolic slope family, independently of which amplitude labels are carried by each pair. A varying \(j\) exposes the additional response. This agreement concerns how many pairs cross the selected boundary; every pair continues to carry the same entropy.

For the finite Dirac component we separately record its flat reference ratio \(\langle S_D\rangle_0/\langle A\rangle_0\) and its no-refit prediction for \(\Delta S_D\). This ratio is a finite-ball calibration including subleading terms, so it need not equal a continuum area coefficient. For each component and their complete sum, the flat dilation null gives a nonzero measured response even though every fixed-volume curvature prediction is zero.

| Grid | Centered curvature change, observed / predicted cut count | Observed / flat-ratio field entropy change | Complete entropy change, nats | Complete entropy change under flat dilation, nats |
|---:|---:|---:|---:|---:|
| 24 | 0.32314 / 0.32063 | 0.09077 / 0.08687 | 3.21953 | 86.51866 |
| 32 | 0.57192 / 0.57001 | 0.16314 / 0.15824 | 5.70065 | 154.14837 |
| 40 | 0.85719 / 0.89065 | 0.25070 / 0.25152 | 8.55034 | 231.37430 |

The centered curvature column changes \(b\) from zero to 0.12 at \(j=1\). Its mean proper area increases by 0.0411373. The dilation column changes \(j\) from 1 to 1.04 at \(b=0\); the predicted area and curvature responses are exactly zero. At the finest grid the latter cut acquires 23.20095 crossing edges on average, and its field entropy increases by 6.73478 nats. The complete-entropy columns use the stated finite \(D\). Sixteen registrations were used at each of the two coarser grids and eight at the finest. The separate finest-grid half-block estimates of the centered cut response are 0.88093 and 0.83346. The analytic full-registration result provides a direct check on residual quadrature error. The data support a centered leading area response of the sampled field entropy; these three finite resolutions do not establish a universal field coefficient. [Sample-level results, flat calibrations and controls](../results/moving_cut.json)

## Which first law is being tested?

The direct first derivatives of these averaged quantities can be measured without an amplitude difference. If a station first enters when the flat-equivalent radius reaches \(s_i\) and a cut observable has jump \(\Delta_i F\), then

\[
\partial_\theta \langle F\rangle_s
 =-\frac{1}{s_{\rm hi}-s_{\rm lo}}\sum_{s_{\rm lo}<s_i<s_{\rm hi}}
    (\partial_\theta s_i)\,\Delta_i F .
\]

At \(P=32\) we computed every cut-count and actual vacuum-entropy jump on eight registration samples. At the curved reference \(b=0.12,\ j=1\), varying \(j\) gives \(d\langle N_\partial\rangle/dj=370.3577\), \(d\langle S_D\rangle/dj=104.6512\) nats, and \(d\langle S_{\rm full}\rangle/dj=370.3577\log D+104.6512\), while \(dR^{(3)}=dA=dV=0\). Varying \(q=b^2\) at the same reference with \(j\) fixed gives \(d\langle N_\partial\rangle/dq=39.5884\) and \(d\langle S_D\rangle/dq=11.1547\) nats. The finite sampling tests the ensemble tangents; the nonzero translation-averaged cut derivative in the null direction also follows analytically. [Exact shell-jump derivatives and registration samples](../results/moving_cut_tangents.json)

In this experiment the matter entropy changes because a different restriction of the *same field state* is observed. The fixed-algebra entropy first law pairs a change in a density matrix with its reference modular generator. It does not convert this change of the boundary into a matter excitation or stress-energy source. The term \(S_D\) appears just once in the complete entropy. A separate first-law measurement on the same material algebra can be compared by moving the field state at fixed cut. Interpreting either this change of cut or the Bell area term as a gravitational coupling requires more than the shared lapse.

Run `python -B code/moving_cut.py` from the package root to reconstruct the native-volume masks, flat-vacuum restrictions, shell-averaged data and derivative checks. [Code](../code/moving_cut.py)
