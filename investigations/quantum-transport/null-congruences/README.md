# Exterior completion on neighboring BCC null rays

In the original sharp-register BCC Lorentzian model, composing neighboring null relationships does **not** in general transport exterior statistical availability in proportion to optical screen area. The two can be tested in one three-dimensional system. A local source prepares a different matter vacuum. After its release the same two-dimensional family of null rays has the same propagation in both preparations, including on a background where its area changes along the rays. A complete planar matter receiver has a nonzero completion response. We also found a specific way the native hopping can transport the entanglement responsible for an increase in completion. Whether a one-way optical aperture can collect those correlations at a common rate per unit proper area remains open in a dynamical phase.

## Why the original congruence distinguishes the two responses

Fix the conserved sharp link registers and clock history. The microscopic propagator of the Wilson fermion is then a number-conserving one-particle unitary \(U(t,0)\). The operator identity
\[
 \{c_i(t),c_j^\dagger(0)\}=U_{ij}(t,0)\,\mathbf 1
\]
means that the sum of the particle-addition and particle-removal amplitudes gives the same transfer matrix in every matter preparation. The source has been switched off and the launch data are fixed. Hence neighboring retarded packet centroids, the price Gram evaluated at their positions, and the optical Jacobi area built from those displacements are all unchanged **under the matter variation**. This holds on a spatially curved, time-dependent programmed history. The area can still vary along the generator, and an addition-only detector can respond to Pauli blocking.

We tested both transverse directions with four neighboring BCC wavepackets. Changing the prescribed link texture gave final area ratios of 1.005820 and 0.997778 against a flat control of 1.000000. For two different matter preparations the combined retarded area agreed to numerical precision within each texture. The local bias blocked 30.63% of the squared addition-mode amplitude in one test. Thus the choice of propagation observable has a measurable effect. [Native optical transport, two-axis packet data and control preparations](bcc/README.md)

In this construction the preparation energy is the Hamiltonian of the matter in the specified, frozen register sector. It selects the complete matter ground state when the retained matter algebra contains the source. A degenerate spectator register can add a constant optimized entropy if its state is left free. The running shift clock has no native ground-energy functional for the full Floquet system. In the bounded rotor variant, a separate finite-system result shows that a unique minimizing corner of the electronic energy can keep the rotor gains pinned on an open interval of matter biases in the large-inertia limit. Finite inertia, degenerate minima and collective phases remain distinct cases. [Energy conditions and rotor calculation](bcc/README.md)

## A complete half-space distinguishes matter preparations with identical optical geometry

In the flat member of the same three-dimensional family, take the matter receiver \(M=\{z>0\}\). Prepare the ground state of \(H-s\int f T_{00}\), with a compact nonnegative matter clock bias supported strictly inside \(M\), and restore \(H\) before observation. In Dirac continuum units \(\hbar=c=1\), the separated vacuum stress correlator and purity give
\[
 \left.\frac{d C_M}{ds}\right|_0
 =-2\pi\int_{z<0}(-z)\dot T_{00}(\mathbf x)\,d^3x
 =-\frac{\pi^3 C_T}{120}\int_{z>0}\frac{f(\mathbf x)}{z^3}\,d^3x,
 \qquad C_T=2/\pi^4 .
\]
The integration through the **opposite** half-space avoids all source contact terms. This predicts a negative exterior response with an absolute coefficient for one Dirac field. The BCC covariance calculation uses neither the stress correlator nor a geometric entropy coefficient. With 128,000 BCC sites and a local source 8.5 site units from the cut, it gave \(-3.3732\times10^{-5}\) nats per unit bias. The infinite-half-space prediction for that source is \(-3.4554\times10^{-5}\). The nearest-site response can have even the opposite sign, and the far face of the finite slab affects larger depths. The full depth and size records are supplied. The continuum conclusion concerns the first variation with the indicated regulator order. [Derivation, all source depths and numerical controls](stress/README.md)

At the release event on a true continuum null plane, the same input also gives
\[
 \dot T_{kk}(\mathbf x)=\frac{\pi C_T}{64}
 \int d^3y\,\frac{13-7(\widehat{\mathbf x-\mathbf y}\cdot\mathbf n)^2}
 {|\mathbf x-\mathbf y|^7}\,f(\mathbf y),
 \qquad k=(1,\mathbf n).
\]
It is strictly positive outside any such nonzero source. With the vacuum null modular generator, each of two adjoining transverse pencil supports then has a nonzero statistical focusing response of the same sign. Joining the supports cannot cancel it. The optical variation of both pencils is zero. A separate occupied–empty BCC calculation measured the energy and directional stress away from the source. At box side 144 and separation 24 it recovered 96.1% and 92.4% of the continuum null-stress amplitudes parallel and perpendicular to the source displacement. The argument introduces no gravitational susceptibility and holds for any finite value assigned to \(\eta\). [Stress calculation](stress/README.md) · [Null-plane modular generator](https://arxiv.org/abs/1703.10656)

![Three-dimensional BCC stress and half-space completion measured independently of the continuum predictions.](three_dimensional_response.png)

The flat comparison can also use a positive-energy particle-addition probe. For a smooth local energy bias the change of occupied projector acting on a launch packet of momentum at least \(K\) is bounded by a source-dependent constant times \(K^{-2}\) in the Dirac continuum. One inverse power follows from the energy difference in the source matrix element. The other follows from orthogonality of positive and negative spinors at equal momentum. Thus the blocking correction disappears in the geometric-optics limit with the source held fixed. [Estimate and scale ordering](stress/README.md)

## What a detector receives on a curved null sheet

In the pre-existing curved clock texture we placed two finite receiving apertures on neighboring affinely propagated null bundles. Their combined background optical area fell from 3.99337 to 3.73452 over the sampled affine interval. Under the separately applied matter preparation that entire area profile was unchanged. At the four successive cut positions the joined matter-completion slopes on the finer lattice were \(+0.004093,-0.008440,+0.003818,-0.006206\) nats per unit bias. Independent finite differences agreed within \(3.7\times10^{-9}\). Two nonzero second differences remain if an arbitrary constant and linear affine term are subtracted.

The finite receiver measures coherent samples of the incoming Dirac components placed using the curved characteristics. Their CAR Gram determines the joint algebra. The continuum optical area comes from the independently reconstructed metric and ray separation, and the finite two-direction packet control above tests the response to matter directly. These are finite detectors with a terminal cap on two lattice resolutions. Their numbers do not give the modular Hamiltonian for the complete curved null wedge. Separate tilted, spacelike aperture calculations and exactly nested flat event tails probe the effect of changing the receiver. [Curved screen, spacelike controls and finite lattice qualifications](matter/README.md) · [Nested BCC null event detectors](events/README.md)

## A microscopic condition for positive statistical transport

At a selected pure vacuum, adjoining disjoint receiving modes \(D\) to the retained matter modes \(M\) changes the completion by exactly \(-S(D|M)\), at a common ground-state budget. Which modes the native propagation brings into the detector therefore has a definite statistical consequence. For a pure Dirac sea with occupied projector \(P\) and entrance projector \(E\), write \(C=EPE\) on the entrance space. The polar isometry
\[
 W=(1-E)PE\,[C(1-C)]^{-1/2}
\]
on its mixed modes identifies their exterior entanglement partners. A receiver that collects those partners can increase completion. Its overlap with \(W\) can be measured independently of the optical area, and incomplete capture gives a quantitative entropy error bound. Unitary propagation of positive-energy probe modes by itself supplies no first-order conditional entropy from empty vacuum modes.

For a four-station transverse entrance, the sixteen outgoing combinations selected by the *native hopping to both adjacent planes* captured **93.2%** of the vacuum partner weight. Adding them increased completion by **4.059 nats**. Reading just the forward plane or just the backward plane decreased it by **2.169 nats**. For two smaller adjacent entrances the combined response exceeded the sum of their individual responses by **0.237 nats**. Their output modes have a directly measurable CAR overlap. These are changes of the retained algebra at a fixed vacuum. They are distinct from the matter-state derivatives at a fixed receiver reported above. [Partner construction, error bound and the joining experiment](transport.md)

This identifies what an affirmative mechanism would need to establish. The native one-way aperture on a changing null screen would have to collect the occupied–empty correlations of the complete exterior. The number and spectra of the newly accessible modes, and the correlations shared with neighboring apertures, would have to predict the response using one flat normalization. In the tested BCC branches the optical transfer can stay fixed while that entanglement changes. The common transformation law is therefore an additional physical property a different admissible phase must demonstrate. The fixed-volume relational equation and its gravitational consequences remain conditional.

## Reproduction

From the workspace or the extracted archive run the command below with Python, NumPy, SciPy and threadpoolctl. The verifier copies the numerical solvers and their shared model modules into a temporary directory, regenerates the data there and compares them with the archived results. The figure additionally uses Matplotlib. The archive includes the preceding vacuum-selection proof and seam-optimization report.

~~~powershell
python investigations/quantum-transport/null-congruences/verify.py
~~~

[Verification program](verify.py) · [Run record](verification.json) · [Figure source](plot_response.py) · [Earlier vacuum selection proof](../../statistical-mechanics/optimal-completion/vacuum.md) · [Earlier seam optimization](../../statistical-mechanics/optimal-completion/seam/README.md)
