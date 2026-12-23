# Locating an off-slice modular event with native BCC signals

The conformal vacuum assigns a definite spacetime event to the center of a ball following modular evolution. Two synchronised bond preparations can have the same initial ball, sea and modular generator, while assigning **different physical laboratory coordinates** to that event. We used counterpropagating native matter packets to localize it in both preparations. [Computation](../code/modular_event.py) · [Crossings and resolution controls](../results/modular_event.json)

## Geometric prediction

Use the unit ball centered at \(x=0\) on the initial \(t=0\) slice. For both the homogeneous reference \(J=1\) and the affine history \(J=1+b(t)x,\ b(t)=0.12\sin t\), the initial rods are homogeneous. Both field preparations use the same massless negative-energy sea. In auxiliary Minkowski coordinates \((T,X)\) at the initial slice, choose the forward convention for the conformal vacuum modular vector, including the factor \(2\pi\) for \(K=-\log\rho_B\). On the central orbit, \(dT/ds=\pi(1-T^2)\), so \(s=0.45\) selects

\[
(T_*,X_*)=(\tanh(\pi s),0)=(0.888280790,0).
\]

The previously derived spatial rods give \(J^{-2}\delta_{ij}\) in the affine sector with unit lapse. The conformally related metric \(J^2g\) in the patch is flat. Its transformation to the same \(T,X\) coordinates is

\[
\theta(t)=0.12(1-\cos t),\quad
T_0(t)=\int_0^t\cosh\theta(u)\,du,\quad
X_0(t)=\int_0^t\sinh\theta(u)\,du,\quad
T=T_0+x\sinh\theta,\quad X=X_0+x\cosh\theta .
\]

The target in the affine laboratory is \((t,x)=(0.88869726,-0.01348221)\). In the flat history it is \((0.88828079,0)\). Both inversions precede matter propagation. Since the initial slice agrees with \(T=0\) and the tetrad is common at that instant, the two conformal null lines through this event start at physical stations \(x=\mp T_*\). Those initial stations and the initial momentum signs determine the microscopic flight experiment. [Continuum field and affine construction](modular.md)

## Native detector

Start two massless positive-energy packets with carrier momentum \(+28\) or \(-28\), zero transverse momentum, longitudinal Gaussian position width \(0.15\), and the two predetermined centers. They are planar in the transverse directions. The longitudinal fibre is the native BCC Wilson Hamiltonian with \(r_W=1/2\). The periodic longitudinal box has coordinate length eight. The finite physical coupling clips the amplitude \(\,0.12x\) outside \(|x|<0.25/0.12\). The full clipped hopping enters the propagation. The predicted null paths up to the crossing stay inside the affine slab.

For the homogeneous control we propagate the positive-band momentum components exactly at each lattice spacing. For the evolving controller, each native tick uses midpoint sampling and a fourth-order approximation to the resulting constant Hamiltonian exponential. We locate the crossing of the two *measured spatial probability centroids* by local cubic interpolation. In both specimens the event time and position are evaluated independently. Subtracting the flat crossing at the same regulator removes the leading part of the common lattice group-speed error. Independent tick, width and Wilson controls are in the record.

| Longitudinal sites | Ticks per period | Affine minus flat \(\Delta t\) | Affine minus flat \(\Delta x\) |
|---:|---:|---:|---:|
| 800 | 1536 | +0.00048528 | −0.01295753 |
| 1600 | 3072 | +0.00043153 | −0.01336145 |
| 3200 | 6144 | +0.00042010 | −0.01345264 |
| 6400 | 12288 | +0.00041737 | −0.01347485 |
| Continuum modular target | | +0.00041647 | −0.01348221 |

At the finest resolution the curved and homogeneous packet centroids crossed at absolute times \(0.88914665\) and \(0.88872928\). Their differential event agreed with the predicted time shift to **0.216%** and the predicted spatial shift to **0.0545%**. The common finite-spacing delay in each absolute arrival was about \(4.5\times10^{-4}\); it exceeds the predicted differential time. Taking the paired subtraction and checking spatial convergence are important for this observable. The largest norm error there was \(3.1\times10^{-10}\). The maximum measured probability beyond the affine slab remained below \(9\times10^{-16}\) on all four runs. At 3200 stations changing the width from 0.15 to 0.12 changes the two shifts by \(3.0\times10^{-8}\) and \(2.4\times10^{-7}\). The native regulator has \(r_W=1/2\); an auxiliary run at \(r_W=0\) retains the signs and gives differential errors of 1.07% and 0.27% at 3200 stations.

The experiment measures the two-dimensional time and longitudinal position of a plane-front crossing. Transverse translation and reflection symmetry let us read the representative on the center axis; a transversely localized detector has yet to be tested. The input value \(s=0.45\) comes from the analytic conformal-vacuum modular orbit. These native signals test its **physical causal localization**. This experiment does not run lattice modular evolution or measure the modular parameter with a microscopic clock.
