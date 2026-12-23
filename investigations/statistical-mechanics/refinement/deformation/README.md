# Exchanging two local energy evolutions in the projected Dirac band

In the long-wavelength sector of the flat cubic π-flux band, reversing two local energy pulses produces the displacement predicted from an independently defined spatial translation and the measured cone speed. For pulses whose gradients point in different directions the spinor also rotates. Dropping that rotation leaves a measurable discrepancy. A lattice-scale wave packet retains a large discrepancy even with smooth pulse profiles.

## Physical transformations

Use the half-filled, weak-hopping projected docking band on a cubic torus. Set the effective hopping magnitude, lattice spacing and \(\hbar\) to one. The fixed signs on positive links are \(\eta_j=(1,(-1)^x,(-1)^{x+y})\). The one-body Hamiltonian and local energy pulse generator are

\[
h=-\sum_j\eta_j(T_j+T_j^{-1}),\qquad h_f=\tfrac12(fh+hf).
\]

Here \(f\) reweights the previously identified local allocation of the hopping energy. Thus \(e^{-it h_f}\) and \(e^{-it h_g}\) are actual changes in evolution of the modeled band. The pulse order gives access to their commutator. The energy dispersion \(E_\pm(k)=\pm2\sqrt{\sum_j\cos^2 k_j}\) independently fixes \(v=2\) at the Dirac node. The spatial calibrator is the translation by two sites, which preserves the magnetic gauge. Removing its node phase gives \(-T_{2e_j}\). We define \(p_j\) by the principal phase of this unitary divided by two. For a slow envelope this is exactly its crystal momentum in the magnetic Brillouin zone. For the spin response we separately differentiate the physical hopping with respect to a uniform link phase. Dividing this current by \(v\) gives \(A_j=-i\eta_j(T_j-T_j^{-1})/2\). The parameters in these translations, currents and pulse profiles are fixed before the comparison. [Earlier band construction and energy allocation](../../native-partition/response/README.md)

## Prediction

Near the node \(h=-iv\alpha_j\partial_j\), with \(\{\alpha_i,\alpha_j\}=2\delta_{ij}\). Write \(W=f\nabla g-g\nabla f\) and \(P[W]=\tfrac12\sum_j\{W_j,p_j\}\). Applying the product rule to \(h_f=-iv(f\alpha_j\partial_j+\alpha_j(\partial_j f)/2)\) gives

\[
[h_f,h_g]=-iv^2P[W]-\frac{v^2}{4}\sum_{ij}[\alpha_i,\alpha_j]\,\partial_i f\,\partial_j g .
\]

The first-order derivative on the packet reduces to \(-v^2 W\cdot\nabla\). Its scalar multiplication term is \(-v^2(\nabla\cdot W)/2\). The remaining Clifford commutator is a local spin rotation proportional to the curl of \(W\). For \(f(x),g(x)\) it vanishes identically. For \(f(x),g(y)\) its coefficient is \(f'(x)g'(y)\). At finite spacing we symmetrize this coefficient with the separately defined \([A_x,A_y]\), preserving anti-Hermiticity. The spin term and all three coefficients follow from the continuum calculation.

## Reproduction

Each cubic torus has antiperiodic boundary conditions and \(L=16,32,64,128,256\). Both source profiles are positive smooth bands whose widths scale with \(L\). The wave packet has a fixed parity spinor, a smooth two-dimensional envelope, and momentum offset \(O(1/L)\) from the node in all three directions. Sources are constant in \(z\), so the exact magnetic Bloch sector at \(q_z=\pi/2+\pi/L\) requires only two stored layers. Norm errors below divide the norm of the difference on the packet by the norm of the native commutator on that packet. This is convergence on the probed states. A uniform cutoff-wide operator-norm estimate would be a stronger claim.

| \(L\) | Parallel gradients | Crossed gradients, translation only | Crossed gradients, including spin |
|---:|---:|---:|---:|
| 16 | 0.851503 | 0.774580 | 0.730236 |
| 32 | 0.206504 | 0.284046 | 0.195496 |
| 64 | 0.048798 | 0.191560 | 0.047139 |
| 128 | 0.012026 | 0.180618 | 0.011671 |
| 256 | 0.002996 | 0.178886 | 0.002911 |

Doubling the linear size reduces the full relative discrepancy by approximately four at the larger sizes. The corresponding rescaled signals \(L^2\|[h_f,h_g]\psi\|\) are 164.45 and 80.99 at \(L=128\), and 165.75 and 81.56 at \(L=256\). Thus the relative comparison resolves a nonzero signal in macroscopic units. On slowly varying packets the centered lattice derivative of the envelope differs from its continuum limit first at cubic order, giving the expected relative \(O(L^{-2})\) error for these profiles.

Three controls probe the physical scope of this comparison.

* **Adding a fermion above the occupied sea.** The packet with arbitrary parity spinor tests a one-body operator and can contain occupied modes. Applying the exact positive-energy projector before the experiment gives an available added-particle orbital. Its initial negative-energy weight is below \(3\times10^{-29}\) throughout. The full relative errors in the parallel and crossed cases are respectively 0.048602 and 0.045534 at \(L=64\), 0.011979 and 0.011284 at \(L=128\), and 0.002984 and 0.002815 at \(L=256\). The final norm is taken in the full band. The calculation follows the extra orbital under the common evolution of the half-filled state with and without the added particle.
* **Resolving the material lattice.** Holding the packet's longitudinal offset near \(\pi/4\) as \(L\) grows leaves a parallel-profile error of 0.6363 at \(L=128\) and 0.5994 at \(L=256\). Near this offset the longitudinal slope of \(E^2/2\) is proportional to \(\sin(2q)/2\), whereas the phase of the cell translation gives \(q\). This predicts a limiting relative discrepancy of \(\pi/2-1\simeq0.571\) for the chosen quasi-monochromatic sequence.
* **Finite-time order exchange.** Direct matrix exponentiation of both pulse orders on the 288 modes of the \(L=12\) computational sector gives relative differences from the native commutator of 0.21658, 0.10837, and 0.05418 after dividing by \(t^2\), for \(t=0.08,0.04,0.02\). The expected finite-pulse correction is linear in \(t\).

Run `python -B investigations/statistical-mechanics/refinement/deformation/bracket.py --write` from the workspace root. It needs NumPy, SciPy and threadpoolctl. [Implementation](bracket.py) · [Output for every size and control](bracket.json)

## Position-dependent cone speed

As a distinct control set \(X=x/L\) and prescribe the hopping gain \(c(X)=1+0.30\cos(2\pi(X-0.16))+0.08\sin(4\pi X)\). It ranges from 0.747 to 1.376 on the finest grid. The new Hamiltonian is \(h_c=\{c,h\}/2\). Repeat the two physical pulses using \(\{f,h_c\}/2\) and \(\{g,h_c\}/2\) with the same univariate profiles. This gives hopping weight \((c_i+c_j)(f_i+f_j)/4\) on link \(ij\) for the first pulse. The lattice pulse is computed directly with this product before expanding in gradients.

The homogeneous band at each frozen gain has cone speed \(2c\). In the Dirac limit the two effective lapse profiles are \(cf,cg\), so \((cf)\partial_x(cg)-(cg)\partial_x(cf)=c^2 W_x\). All gradients point along \(x\), eliminating the spin rotation. Both predictions below use the original cell-translation generator in material coordinates.

| \(L\) | Local cone \(c^2W_x\), relative error | Uniform reference cone \(W_x\), relative error |
|---:|---:|---:|
| 32 | 0.195217 | 0.510986 |
| 64 | 0.046156 | 0.355504 |
| 128 | 0.011377 | 0.322608 |
| 256 | 0.002834 | 0.314842 |

The commutator detects the independently prescribed local propagation coefficient. It does not select how to divide this optical coefficient between clock rate and spatial metric. The gain here is an external background, and a signal at finite wavelength distinguishes its laboratory realization.

## What the experiment resolves

This gives an infrared test of the matter-field response to changing the order of two physical local evolutions, with independent spatial calibration and a falsifying ultraviolet control. The finite regulated Fock operators obey \([d\Gamma(h_f),d\Gamma(h_g)]=d\Gamma([h_f,h_g])\). Normal ordering can move a vacuum expectation into a scalar term, which a one-body packet cannot measure. This test measures the action on fields and an extra particle. It uses a fixed background, selected projected band, and external physical pulses. The clock and link registers have no dynamics in this calculation. A gravitational constraint, equivalence of two entire histories, the curved-metric structure function, vacuum replica variation, and a Ward identity for a dynamical geometry would each need additional evidence. The covariance motivation comes from the local stress-energy algebra. [Schwinger, *Energy and Momentum Density in Field Theory*](https://journals.aps.org/pr/abstract/10.1103/PhysRev.130.800)
