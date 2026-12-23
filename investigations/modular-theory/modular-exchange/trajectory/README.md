# Advancing the physical clock on the shared-lapse affine patch

Evolving the original flat sea for 64 native clock ticks gives a balance residual of \(+0.1685334\) nats per phase radian. This calculation uses the four local resource prices to determine the proper area and the fixed-volume station masks. A second preparation places the homogeneous material sea on the curved readout slice. A translation-averaged collar in that preparation gives \(+0.17602(2)\) at the same spacing \(a=0.25\), using the smooth affine rod metric. Both tests resolve a positive residual. They have distinct matter preparations and detector prescriptions.

## Microscopic preparation and fixed-volume variation

Take the earlier sharp-clock BCC controller, with two correlated endpoint registers per edge and a massless, occupied Wilson matter field. Every edge carries a maximally entangled difference record of Schmidt rank \(D\). The phase register advances by one each tick after the matter pulse. The amplitude pattern \(u_e=\operatorname{clip}(0.48x_e,-1,1)\), where \(x_e\) is the bond midpoint, is conserved. Throughout the patch this gives \(J=1+b(t)x,\ b(t)=0.12\sin t\) and \(h=J^{-2}\delta\) in the smooth limit. Choose the readout phase \(t_*=\pi/3\). We evolve the sea first from the original flat slice, and separately prepare it on this readout slice for the registered-detector calculation. Both preparations use the same amplitude pattern and native evolution. The continuum conformal modular statement concerns the massless matter algebra on a diamond contained in the affine patch. [Native clock and controller](../../../emergent-geometry/common-state-sector/docs/controller.md) · [Continuum shared lapse](../../../emergent-geometry/common-state-sector/docs/affine_sector.md) · [Earlier evolved-sea control](../../../emergent-geometry/common-state-sector/docs/evolved_sea.md)

Mark the matter ball \(D_{\rm ball}\) by its central laboratory \(x=0\) and its constant proper volume \(4\pi(0.5)^3/3\). Use the entire proper inner ball \(X\) and all stations \(Y\) outside the outer ball, with the intervening proper gap \(\epsilon=0.14\) centered on the surface of \(D_{\rm ball}\). The flat volume radius 0.5 is inherited from the earlier affine experiment. The gap is a detector choice, small enough to admit native bond bridges at the stated spacings. Solve for \(\ell(t)\) from \(4\pi\int_0^\ell [\sinh(bs)/b]^2ds=V\) at every phase. A sphere at proper radius \(s\) has material radius \(r_s=\sinh(bs)/b\) and center \(\xi_s=(\cosh(bs)-1)/b\). Use the three radii \(s=\ell-\epsilon/2,\ell,\ell+\epsilon/2\).

At the reference, \(b=0.10392305,\ \dot b=0.06,\ \ell=0.49991004\). The spatial scalar-curvature derivative is \(-12 b\dot b\). The smooth material radii are 0.43005308, 0.50013495 and 0.57024329. Differentiating their proper geometry gives \(\dot A=0.001958\) (approximately). Independently integrating the *curved* shared lapse gives \(\dot A=6b\dot b\int_{D_{\rm ball}}w\,dV\), agreeing within the reported differencing tolerance. We use the smooth limiting rod metric to select the microscopic stations. Finite forward-star anisotropy and the separate continuum modular-curvature limit remain qualifications of that interpolation.

## What is measured

In the sharp history the matter and controller factors remain independent at every tick. A Bell edge joining \(X\) to \(Y\) contributes \(\log D\) to the half excess mutual information. Every other edge contributes zero. Thus \(E_\epsilon=N_{XY}\log D\) on any one registration. Let \(P\) be the omitted collar. For these pure states
\[
 \tfrac12L=S(M_Y)+N_{YP}\log D,\qquad S(Y)=S(M_Y)+N_{Y,\mathrm{out}}\log D ,
\]
where \(N_{Y,\mathrm{out}}=N_{YP}+N_{XY}\) counts bonds with exactly one end in \(Y\). For the matter contribution the identity \(I(M_Y:M_P)+I(M_X:M_Y)=2S(M_Y)\) uses purity of the full matter field. This permits independent evaluation of the two terms from the appropriate bond categories. The entropy of exterior matter equals that of its finite ball complement.

The area coefficient is fixed with independent flat parallel detectors at the same separation and with the same aperture. Equal weighting over uniform plane normals matches the spherical sampling of the cubic material. The site density is \(1/(4a^3)\), the four undirected bond orientations have length \(d=\sqrt3\,a\), and the bridge width for a plane is \((|\mathbf d\cdot n|-\epsilon)_+\). Averaging gives
\[
 \eta_\epsilon=\frac{\log D}{2a^3d}\,(d-\epsilon)_+^2 .
\]
There is no fitted entropy constant. This detector has a finite-resolution, orientation-averaged coefficient. At fixed physical gap, sufficiently fine native links can no longer span the collar. This sharp controller cannot yield a nonzero continuum coefficient in that limit. A coefficient from a critical Wilson or elastic controller cannot be transferred to these registers.

For a shifted-lattice average, exact spherical lens volumes count bridges. For each of the eight oriented neighbor vectors \(\mathbf d\), the volume of start sites in \(X\) ending in \(Y\) is
\[
 V_- - \mathrm{Vol}\bigl(B(r_-)\cap [\,B(r_+)+(\xi_+-\xi_-)\hat x-\mathbf d\,]\bigr).
\]
Multiplication by the site density and summation counts each bridge once. A second intersection calculation counts \(Y\)-to-collar bonds and the cut at the exterior sphere.

For matter the material sea is homogeneous at readout. Translation-averaged ball entropy depends only on its material radius. Its derivative is the density times \(4\pi r^2\) times the angular average of the entropy increment incurred when a station enters the ball. We evaluate the full negative-energy covariance before and after each station inclusion. Six randomized Sobol quadratures give the stated standard errors. At fixed mask the instantaneous matter entropy derivative is exactly zero for this initial sea: both the reference reduced logarithm and the native hopping Hamiltonian are even under matter time reversal, whereas their Hermitian commutator times \(i\) is odd. The program checks the commutator using the full first-neighbor halo, including when the finite-volume covariance derivative is nonzero.

## Three measured responses

Rates are nats per radian of the native clock, with \(\mathcal J=\dot S(M_D)+\dot S(Y)\), \(\mathcal L=\dot L/2\), \(\mathcal R=\dot E_\epsilon-\eta_\epsilon\dot A\). Modular interpretation of the moving-mask rates is specified below. The endpoint dimension for the representative normalization is \(D=384\times2001\).

| Spacing | \(\dot E_\epsilon\) | \(\eta_\epsilon\dot A\) | \(\mathcal J\) | \(\mathcal L\) | \(\mathcal R\) | \(\mathcal J-\mathcal L-\mathcal R\) |
|---:|---:|---:|---:|---:|---:|---:|
| 0.25 | −0.154249 | +0.168360 | 0.779318 | 0.925909 | −0.322609 | +0.176018 ± 0.000018 |
| 0.20 | −0.316487 | +0.203971 | 1.217940 | 1.522396 | −0.520458 | +0.216002 ± 0.000139 |
| 0.125 | −0.485537 | +0.183646 | 3.117264 | 3.572125 | −0.669183 | +0.214322 ± 0.001099 |

The sign of the measured boundary-information slope is opposite the planar area prediction. Relative motions of the two material interfaces and their centers alter the number of bonds that can bridge them. The matter slopes in the central ball are positive. The measured residual therefore also agrees with the independent expression \(\dot S(M_D)+\eta_\epsilon\dot A\). The errors quantify angular integration of microscopic entropy jumps. These material-regulated entropies, with limited spacings and finite physical separation, do not extrapolate a gravitational constant. The native sharp-clock field algebra and controller factorization are specific to the model.

## Moving masks and reference modular operators

The spatial average is an operational ensemble over a registered detector or a translation of the lattice relative to its prepared gain profile. The report averages the information **conditional on the reported station masks**. It excludes entropy of random choice of the readout geometry. Each trial compares the same proper volume and gap. The continuous average uses the smooth affine gain, or sufficiently finely resolved amplitude records. Finite amplitude rounding on arbitrary translations is distinct from the exactly representable anchored specimen below.

For a finite catalogue of masks \(s\), use a classical register for the mask and transport the known endpoint clocks by their native end-local shifts. At the reference the conditional regional states for the same mask are identical up to these recorded support identifications. For a common family of output spaces one can use the conditional generator \(K_{\rm cond}=\bigoplus_s[-\log\sigma_s]\). The exact first-law remainder for the conditional entropy is \(-\sum_s p_t(s)D(\rho_{s,t}\Vert\sigma_s)\) after subtracting the change of its conditional modular expectation. In particular changes in \(p_t(s)\) give \(\sum_s\dot p_s S(\sigma_s)\) at the reference. They are shape terms from the detector. This is not the commutator of a single fixed regional generator.

One precise finite-regulator convention assigns an arbitrarily small independent positive sampling probability to each possible mask and admixes an arbitrarily small tracial state to each quantum output. Take derivatives before removing these additions. The conditional first law then holds on faithful supports. The readout-slice fixed-mask entropy slopes vanish by time reversal for matter and by the local transport for the Schmidt records. The remaining shape slopes converge to the translation-averaged entropy slopes above since the catalogue is finite and entropy is continuous. Exterior matter entropy was evaluated via purity before smoothing, equivalently by this finite-volume limit. The table gives these conditional entropy derivatives. A bare exterior logarithm in the laboratory basis at fixed rank is generally singular. Adjacent sharp clock records can be orthogonal, and finite differences of an untransported infinite modular expectation have no such interpretation.

## A fixed-registration native tick

We also evolved both signs of one actual microscopic tick on a period-24 torus at \(a=0.25\), starting from the sea on the readout slice. The amplitude offsets on this anchored specimen are exactly representable in the 2001-level amplitude register. The protocol uses the clipped midpoint Wilson Hamiltonian in both directions with the native clock shift. Its generic offset keeps all three masks the same across these ticks. The two reported matter entropy slopes are computed from the propagated spinor covariance. The discrete centered differences are entropy changes, not identities for finite modular expectation changes.

The native 384-level clock gives a central matter slope of order \(10^{-9}\) nats per radian. Both bond-count slopes vanish on this mask plateau. Its geometric residual is \(-0.16833\), and the total balance residual is \(+0.16833\) nats per radian. Halving the tick interval reduces the small matter slope. The data include both the fixed 384-level entropy normalization for temporal comparison and the 768-level register's own calibration. The registered-ensemble table shows that the failure persists after resolving station-crossing effects. In ideal continuous time the fixed algebra's matter modular flux is zero at this particular initial state, while the proper area already changes.

## Original flat sea evolved to the curved readout

The physical history starts from the negative-energy projector of the flat Hamiltonian at phase zero. We apply the successive, spatially varying Wilson pulses up to the readout. Transverse translation invariance allows the full occupied projector on a period-24 torus to be propagated in 144 independent momentum fibres (256 on the period-32 torus). We also shoot geodesics in the diagonalized four-port rod metric, with squared lengths weighted by \(J^{-2},(J+ba/2)^{-2},(J-ba/2)^{-2}\). This interpolates the forward-star prices on the affine patch. We set the proper radius by the enclosed proper volume, integrate the geodesic-sphere area, and solve boundary-value geodesics for the near-shell stations. The interior, central and exterior-complement masks agree across the two adjacent ticks and with their smooth-affine station lists. Consequently the measured changes in both controller bond counts vanish. The proper area still changes.

| Torus period | Clock levels | Ticks to readout | \(\mathcal J\) | \(\mathcal L\) | \(\mathcal R\) | Balance |
|---:|---:|---:|---:|---:|---:|---:|
| 24 | 384 | 64 | −0.0000134445 | −0.0000079992 | −0.16853883 | +0.16853338 |
| 24 | 768 | 128 | −0.0000134541 | −0.0000080065 | −0.17718283 | +0.17717738 |
| 32 | 384 | 64 | −0.0000015582 | −0.0000007864 | −0.16853883 | +0.16853806 |

Each row uses its own independently calibrated \(\log(2001\times\text{clock levels})\). Holding the 384-level entropy calibration fixed in the second row for step-size comparison gives a residual of +0.16855596. The exact central readout matter generator applied to the adjacent covariance difference gives −0.00000544524 in the first row, while the central entropy slope is −0.00000544524 to the shown precision.

As an independent check, the instantaneous Wilson current \(-i[H(t_*),C(t_*)]\) of the evolved period-24 state gives central modular flux −0.00000544772 and exterior supported matter entropy rate −0.00000800643. With the four-port proper area derivative at phase increment 0.001, this yields \(\mathcal J=-0.00001345415,\ \mathcal L=-0.00000800643,\ \mathcal R=-0.16856941\), and balance +0.16856396. Here the matter tangent is exact for the Wilson generator held at the readout phase. The finite-step native clock results above carry no continuous-clock assumption.

**Meaning of the exterior logarithm.** The finite-tick table compares successive regional entropies on the unchanged masks. Its exterior matter entropy equals that of the outer ball complement by global purity. At an instant the entropy derivative likewise equals the complement's faithful logarithm paired with its covariance derivative. Zero or unit exterior covariance eigenvalues have zero first derivative on a differentiable two-sided path; differentiating with a positive faithful regulator before removing it gives the same supported first-order flux. Endpoint records on bonds internal to the exterior undergo a known end-local shift. Transporting those record supports back to their reference frame leaves their entropy unchanged. In a fixed laboratory basis neighboring sharp records can instead occupy orthogonal supports. The literal, untransported finite-step expectation of the full \(-\log\rho_Y(t_*)\) then diverges. The values above measure finite entropy slopes and the locally transported first-order quantity. They do not supply a finite bare exterior expectation across ticks.

The continuum shared-lapse result and the finite four-port interpolation enter at different levels. The table measures the native statistical variation and the proper-area comparator on this detector. It does not establish exact continuum modular flow of the finite lattice or an entropy coefficient surviving the fixed-gap continuum limit. [Joint unrounded measurements](native_balance.json) · [Evolved correlators](history.json) · [Instantaneous currents](current.json) · [Geodesics and station checks](four_ports.json)

## Reproduction

Use Python, NumPy, SciPy and threadpoolctl.

~~~powershell
python -B investigations/modular-theory/modular-exchange/trajectory/response.py
python -B investigations/modular-theory/modular-exchange/trajectory/tick.py
python -B investigations/modular-theory/modular-exchange/trajectory/history.py
python -B investigations/modular-theory/modular-exchange/trajectory/four_ports.py
python -B investigations/modular-theory/modular-exchange/trajectory/combine.py
~~~

[Shape response and direct commutators](response.py) · [Quadrature replicates and independent lapse integral](results.json) · [Native tick solver](tick.py) · [Propagated covariance results](tick.json)
