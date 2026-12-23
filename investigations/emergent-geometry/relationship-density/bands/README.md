# One-way matter channels at a fixed frequency

A frequency defined by the stationary laboratory clock supplies a resolution without assigning cells of a prescribed proper area. In the isotropic, homogeneous massless sector of the BCC model, the number of independent right-going matter modes per proper area approaches \(\omega^2/(2\pi)\) at a fixed positive frequency \(\omega\). The physical rod area enters only when comparing the result with the channel count. There is a separate question of what state each mode carries. In the negative-energy sea these positive-energy modes are empty.

## Microscopic observable

Take the twofold-degenerate positive band of the original four-component massless Wilson–Dirac hopping, with Wilson coefficient \(r=1/2\), fixed proper laboratory time, and Cartesian material spacing \(a\). The instantaneous Hamiltonian at a uniform sharp gain \(j\) is \(jH_0\). For \(k=ap\), write \(P=\cos k_x\cos k_y\cos k_z\). The energy \(E\) is given by

\[
 E=\frac{j}{a}\epsilon(k),\qquad
 \epsilon^2=\sum_i(\sin k_i\prod_{l\ne i}\cos k_l)^2+r^2(1-P)^2 .
\]

The expression comes from the four microscopic port vectors. Its linear slope in the flat reference fixes the velocity unit. It preserves the Wilson dispersion at every spacing. The mass term used to implement moving clocks elsewhere in the model is absent from the massless field studied here. [Original port implementation](../../common-state-sector/code/propagation.py)

A channel on a plane of normal \(n\) is a solution at \(E=\omega\) with positive normal group velocity, counted once per orthogonal transverse momentum and spin. Divide by the **material** aperture area in the large-aperture limit. Each sheet of the energy surface projects to allowed transverse momenta, yielding

\[
 \nu_n(j,a)=\frac{2}{(2\pi a)^2}
 \int_{\epsilon=a\omega/j}(\hat v\cdot n)_+\,dS_k .
\]

The factor two is positive-band spin degeneracy. The direction of motion selects one sign of the normal group velocity, and negative-energy holes would define another channel ensemble. The calculation measures the rank of the ideal homogeneous propagation problem at an energy. A transmission probability through a scatterer, an information rate with a specified encoding, and a regional entropy each require an additional calculation. The projected-energy-surface formula is the conventional ballistic mode count. [Schep, Kelly and Bauer, *Ballistic transport and electronic structure*](https://repository.tudelft.nl/file/File_f4064618-d706-4ac6-a778-9180f9b4bfaf)

For one BCC component a representative reciprocal domain is \(k_x\in[-\pi,\pi)\), \(k_y,k_z\in[-\pi/2,\pi/2)\); the transverse boundary identifications include shifts in \(k_x\). The Wilson zero requires \(P=1\), which leaves a single cone in this domain. At the largest energy tested, \(\epsilon\leq0.15\) implies \(P\geq0.7\) and \(\sum_i\tan^2 k_i\leq(0.15/0.7)^2\). Every on-shell momentum is near the origin. On the small shell, each component of \(\nabla\epsilon^2\) has the sign of \(k_i\), as can also be checked directly from the dispersion. This gives a single radial root in every direction and the minimum longitudinal energy at \(k_x=0\) for the [100] cut. Counting an unprojected cubic momentum torus of side \(2\pi/a\) would include reciprocal copies.

At small \(a\omega/j\), projecting the cone gives a disk of material-momentum area \(\pi(\omega/j)^2\). Thus

\[
 \nu_n(j,a)=\frac{\omega^2}{2\pi j^2}
 \left[1+O((a\omega/j)^2)\right],
 \qquad \frac{N_+}{A_{\rm proper}}=j^2\nu_n(j,a).
\]

The \(j^{-2}\) in the channel count comes from propagation. The rod measurement used for comparison gives \(A_{\rm proper}=A_{\rm material}/j^2\). Raw cut links instead have \(N_{\rm links}/A_{\rm proper}=j^2\sum_e|n\cdot e|/(4a^2)\), where \(e\) runs over the four signed port representatives. [Rod and cut calibration](../../../gravitation/entropy-balance/docs/cut_density.md)

## Held-out gains and lattice checks

The readout frequency is \(\omega=1\) in the calibrated flat laboratory units. The gains \(0.8,0.9,1.1,1.2\) all lie inside the controller range. At each spacing and orientation the sole comparison reference is its directly calculated \(j=1\) density. No gain or coefficient is estimated from the test cases. Results use [100], [110] and [111] cuts.

| \(a\omega\) | Maximum deviation of proper density from its flat reference over directions and held-out gains |
| ---: | ---: |
| 0.12 | 0.503869% |
| 0.06 | 0.123228% |
| 0.03 | 0.030641% |
| 0.015 | 0.007650% |

At \(a\omega=0.015\), the [100] material densities at \(j=0.8,1,1.2\) are 0.248718, 0.159171 and 0.110532. Their proper densities are 0.159179, 0.159171 and 0.159166. The continuum value is \(1/(2\pi)=0.159155\). At the same spacing the raw crossing densities per proper area are 2844.44, 4444.44 and 6400 for that orientation.

The integrator solves for the constant-energy surface along each ray, finds where the normal velocity changes sign, then integrates the projected flux. Doubling angular quadrature at the largest shell level changes these counts by at most \(4.2\times10^{-12}\) fractionally. Direct four-port energies agree with the product form to \(1.2\times10^{-16}\) in lattice units. At [100] a separate two-dimensional projected-disk integration agrees with the flux integral to \(5\times10^{-16}\) fractionally.

An independent finite-aperture check enumerates transverse momentum points of an actual periodic material square, evaluating the four-port symbol at \(k_x=0\). With \(a=0.015\) and side 480 the spin-resolved numbers at \(j=0.8,1,1.2\) are 57,298, 36,658 and 25,490. The proper densities are 0.159161, 0.159106 and 0.159313. These integer counts have the expected finite-aperture steps. The tabulated thermodynamic counts above integrate over continuous transverse momentum. [Output for all gains, sizes and normals](results.json)

## Time resolution and state dependence

The original register clock can drive a homogeneous history \(J(t)=1+(j-1)\cos t\). A centered observation window of width \(T\) measures an unwrapped, mean phase frequency from the exact commuting evolution,

\[
 U(T/2,-T/2)=\exp[-iH_0 T\bar J_T],\qquad
 \bar J_T=1+(j-1)\frac{\sin(T/2)}{T/2}.
\]

The definition uses a chosen low-band branch or time samples for phase unwrapping. An unrestricted spectrum inferred from a single stroboscopic unitary would be aliased. The limit of \(N_+/A_{\rm proper}(0)\) in this readout is \(\omega^2(j/\bar J_T)^2/(2\pi)\). A short window or a stationary physical sector is required for the instantaneous-area interpretation. Over one full drive cycle, the evolution operator is exactly independent of \(j\). For the two extreme gains the apparent density per central proper area is then 0.64 and 1.44 times flat, respectively. This is a property of the phase-averaged protocol. Direct frequency resolution in a single short pulse also requires an appropriate signal bandwidth and duration.

For a slowly varying geometry one can freeze \(J\) on a patch with material wavelengths much shorter than its variation length and much longer than \(a\). Integrating the resulting local phase-space expression predicts a leading count \(\omega^2\int dA_{\rm proper}/(2\pi)\). The homogeneous band calculation does not measure transmission through the curved bulk or prove a curvature correction to entropy. Even on a stratified [100] interface, a mode with conserved transverse momentum must belong to the projected bands at both asymptotic leads to transmit. The overlap is bounded by the projected area of the smaller lead disk; hence a remote lead can change a transmission experiment at the same local rod area.

The restriction of the Dirac sea to any family of purely positive-energy annihilation modes is a pure Fock vacuum, with covariance zero and von Neumann entropy zero. A different occupation ensemble can give the same modes positive entropy. The material ball algebra includes local combinations of both energy signs and has its own entanglement. A transfer of information from the geometry registers to the outgoing modes would require an operationally specified interaction and preparation, followed by an entropy or distinguishability calculation on its outputs. An independent calculation measures the actual vacuum mutual information across a collar of fixed proper thickness. [Two-slab vacuum experiment](vacuum/README.md)

Run from the workspace root with Python and NumPy.

~~~powershell
python investigations/emergent-geometry/relationship-density/bands/channels.py
~~~
