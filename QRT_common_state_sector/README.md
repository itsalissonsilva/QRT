# Which state changes admit a common Lorentzian geometry?

We found a sufficient class in one controlled microscopic model. The inputs are a sharp pattern of correlations between neighboring bond registers, a massless Dirac field prepared in its conformal vacuum, and a calibrated local price service. An affine spatial dependence of the register amplitudes produces a particularly useful example. On one initial slice its rods and its field state agree with a flat reference. Under the same law its rods subsequently acquire intrinsic curvature, its matter and clocks see the corresponding spacetime, and its continuum field modular flow on suitable balls has the lapse independently calculated from the rods. The small curvature-dependent change of the finite-lattice modular matrix remains poorly resolved.

This model extends the earlier investigation by placing the correlation observable in the native matter hopping. In the previous oscillator crystal the signal band was independent and its rods curved without the band responding. The new construction supplies one way to make the missing connection. The original oscillator pulse still has its measured clock and propagation mismatch. [Earlier state-dependence experiments](../QRT_state_dependent_geometry/README.md)

## The states and the fixed microscopic law

Each bond has two quantum registers at each end. Differences between the two ends record an amplitude \(u_e\) and phase \(\phi_e\). Entangled pairs can encode either record with identical one-end density matrices and identical amounts of pair entanglement. The same local interaction on every bond multiplies its Wilson hopping by \(1+\tfrac14u_e\cos(t+\phi_e)\). The microscopic clock advances the phase. The rest-mass term and the cut-pricing rule stay fixed.

The following conditions identify the sector studied here.

1. **One recorded history for the probes.** The sharp preparations give one effective amplitude and phase on every bond. In the homogeneous family there is a necessity result as well. If all independently prepared matter probes undergo the same deterministic unitary evolution over a time interval, the clock distribution must be supported on one resolved gain history, up to operational degeneracies. For the cosine controller this means one complex amplitude \(u e^{i\phi}\). This criterion follows from the rank-one channel of a unitary and requires enough temporal or energy resolution to separate histories. A broad phase mixture gives a carrier purity of 0.98968 where a single unitary predicts 1. [Controller proof and simulated pulses](docs/controller.md)
2. **A spatial profile compatible with the desired geometry.** For \(g=-dt^2+J^{-2}d\mathbf x^2\), conformal flatness is equivalent to the spatial Hessian of \(J\) being pure trace. Locally \(J=A(t)+\mathbf b(t)\cdot\mathbf x+c(t)|\mathbf x|^2\). We proved the full modular and geometric identification on the affine subfamily, for spherical regions within a causal patch. This criterion has scope within the isotropic gain model. Other mechanisms for geometric modular flow remain possible. [Classification and proof](docs/affine_sector.md)
3. **A specified field state and algebra.** The massless conformal vacuum on the propagating field algebra supplies the geometric modular transformation. A generic excitation on the same sharp controller background need not have that modular Hamiltonian. For sharp entangled controller pairs at a fixed material cut, each cut bond contributes a maximally mixed half and each interior pair is pure. Including superpositions of geometries, or comparing regional controller supports across preparations, requires extra choices. [Field-algebra test](docs/modular.md) · [Existing fixed-geometry matter counterexamples](../QRT_state_dependent_geometry/docs/curved_state_variation.md)

The sharp-sector result is exact for a fixed discrete-time microscopic update. There is also a spatially local, time-independent Hamiltonian bounded below on each finite specimen, with quadratic rotor kinetic energies. It realizes the sharp history to controlled accuracy using finite-width entangled phase packets. At fixed cutoff, finite volume and fixed observation time, a Duhamel estimate gives an \(O(I^{-1/2})\) joint-state error as the rotor inertia \(I\) increases. In a directly evolved example at \(I=1024\), the two carrier trace distances from the sharp-history prediction were 0.000130 and 0.000176. The reference rotor energy increases with \(I\); the bound is not uniform in graph size or ultraviolet cutoff. The amplitude pattern, synchronization, constitutive hopping law and the inverse-amplitude readout are supplied by the model. [Autonomous Hamiltonian and numerical recoil check](docs/autonomous_rotor.md)

## Curvature and clocks in an initially flat rod geometry

The affine preparation gives \(J=1+0.12x\sin t\) in the tested slab. Its reference has \(u_e=0\) everywhere. These two states belong to **the same hardware** and have identical initial spatial rods. On the affine patch

\[
h=J^{-2}\delta,\qquad ds^2=-dt^2+J^{-2}d\mathbf x^2,\qquad
R^{(3)}=-6(0.12\sin t)^2 .
\]

At the origin the four-dimensional scalar has the same value. At \(t=\pi/3\), the scalar reconstructed by differentiating the measured local price Gram was **−0.0647985**, compared with **−0.0648000** from the analytic geometry. A nonzero spacetime scalar distinguishes this history from any coordinate description of flat spacetime. The readout is a calibrated local shared-label tariff; its inverse-gain circuitry helps enforce agreement of its local tensor with the principal hopping symbol. Extended propagation, moving-clock phase and regional modular matrices provide separate tests of that identification.

| Measurement in the affine preparation | Finest native BCC result | Curved-rod prediction | Fixed unit-rod prediction |
|---|---:|---:|---:|
| Light-packet displacement | 1.101100 | 1.101651 | 1.047198 |
| Massive-packet displacement | 0.734086 | 0.725466 | 0.689584 |
| Moving Ramsey rate relative to rest | 0.747889 | 0.737913 | 0.712239 |

The timing predictions use the same observed massive trajectory. A separate two-grid continuum-field check at the finer grid gives 0.745418 from the measured phase and 0.747050 from the rods. The finite width of the clock wavepacket and the adiabatic approximation limit the equality. In the spatially homogeneous expanding family, a three-dimensional packet and a separate null-band measurement give an additional check of clock and light-cone changes. [Affine flights and clock controls](docs/affine_flight.md) · [Homogeneous expanding sector](docs/propagation.md)

![Spatial curvature, excess light travel, and the difference between absolute and differential modular tests](results/sector_comparison.png)

## The independent modular test

Multiplying the candidate metric by \(J^2\) gives Minkowski spacetime in accelerated coordinates throughout the affine patch. A proper ball of radius \(\ell\) is a displaced Euclidean sphere on an auxiliary inertial slice. Pulling back its known vacuum modular flow gives the following weight in physical normal-time units, where \(r\) is the measured proper distance from its center and \(b=\partial_xJ\):

\[
w(r)=\frac{\cosh(|b|\ell)-\cosh(|b|r)}{|b|\sinh(|b|\ell)} .
\]

An independent calculation on the hyperbolic spatial rods gives \((DR_h)^*w=2|b|\coth(|b|\ell)\,h\), with zero boundary value and unit outward slope magnitude. This is a continuum shared-lapse result for the stated field and ball. The modular transformation in spacetime is conformal. An equal-time field modular generator can remain exactly the same for a fixed coordinate ball while its physical interpretation away from that slice changes. [Conformal derivation and tensor check](docs/affine_sector.md) · [Vacuum diamond construction](https://arxiv.org/abs/1102.0440)

We made three distinct microscopic comparisons.

- **Evolve the sea.** Starting with the homogeneous occupied Dirac sea, we evolved it under the actual clipped, time-dependent BCC Hamiltonian. On the rod-selected ball of proper radius 0.5 at \(t=\pi/3\) in the \(8^3\) physical box, all 256 transverse fibres together give a relative covariance difference of \(1.03\times10^{-6}\) from the flat equal-time reference. The projected modular difference is \(3.10\times10^{-6}\). This validates the local state used in the continuum argument for this time and specimen. [Evolved covariance, collar and box checks](docs/evolved_sea.md)
- **Compare the modular matrices on a ball of fixed proper radius.** Across four cutoffs we computed the regional logarithm on balls selected by the finite rod meter. At the finest cutoff the predicted affine generator differs by **4.14%** on 16 smooth material probes. Its much smaller change relative to the flat ball differs by **83.99%**. The two percentages use the measured generator and its measured change, respectively, as denominators. Averaging over a previously specified range of radii improves the comparison of oppositely oriented gradients to **28.48%** at the finest spacing. Those gradients have the *same* intrinsic curvature. The projected logarithms do not establish numerical convergence of a curvature-response coefficient. For an infinite-volume continuum limit of this vacuum sector there is a separate strong-convergence argument for bounded modular phases at fixed modular time. [Finite modular tests, even and odd comparisons, and scope of the continuum limit](docs/modular.md)
- **Locate a modular event using native light signals.** At the initially common coordinate ball, the continuum vacuum predicts where its central modular orbit reaches parameter \(s=0.45\). We converted this event to physical laboratory coordinates in the two state histories and located it independently by the crossing of counterpropagating BCC packets. The event's predicted spatial shift of \(-0.0134822\) compares with \(-0.0134749\) measured. The absolute finite-spacing time delay common to the two packets exceeds the predicted differential time shift, making the flat control essential. This compares the causal localization of the predicted event with matter transport. The lattice regional logarithms in the preceding test are the independent modular-operator measurement. [Off-slice event and packet controls](docs/modular_event.md)

To test the part sensitive to intrinsic curvature, we also took the even combination \((k_{+b}+k_{-b})/2-k_0\). It retains both the curvature correction and even boundary-displacement terms. On the finest radius-averaged sample the measured norm is **0.15599** and the prediction **0.03558**, with a relative matrix discrepancy of **87.17%**. This is the most relevant numerical limit on the shared-lapse claim. A close absolute profile and a well-aligned odd response do not by themselves determine the curvature correction. [All averaged complex matrices](results/affine_shell_matrices.npz)

## Consequence for the entropic route

This is an existence result for a prepared sector with state-dependent spatial and Lorentzian curvature. It explains how a correlation variable shared by the native interactions and a particular rod service can enter the same geometry, and how a specified vacuum can carry its geometric modular flow. It gives a falsifiable distinction between the full modular profile and its curvature-dependent change.

The construction leaves the selection and dynamics of this sector open. The amplitudes that choose the gradient are conserved control data, and the clock is synchronized in the preparation. The common interpretation concerns calibrated local prices, matter trajectories, the specified clock and the modular automorphism of the field algebra. Whether this automorphism also transports the full resource instrument, its allowed operations and its bills is a further operational question. At a fixed coordinate cut the homogeneous conformal vacuum can keep exactly the same field entropy while the physical size varies. A fixed-proper-volume comparison can instead change the site algebra and the number of cut controller bonds. A gravitational entropy balance requires its prescribed state variations, ultraviolet subtraction and stress response on that common sector. Backreaction and generalized-entropy stationarity have yet to be derived.

## Reproduction

The package contains the Python scripts, parameter choices and numerical records for each measurement. Run them from this directory with Python, NumPy, SciPy, threadpoolctl and Matplotlib, keeping the neighboring BCC model packages in place. Each linked technical note identifies its scripts. The following checks connect the results across experiments.

~~~powershell
python -B code/affine_geometry.py
python -B code/affine_packet.py
python -B code/plot_sector.py
python -B code/verify.py
~~~
