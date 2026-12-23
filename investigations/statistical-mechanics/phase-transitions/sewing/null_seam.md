# A joint relativistic receiver can detect a change invisible to both of its components

A charge-conserving phase preparation of the free massless Dirac vacuum leaves the entire state on each of two separated intervals unchanged. A receiver that reunites charged modes from the two intervals has a strictly positive vacuum modular-energy response. The result can be evaluated for the full field algebra of the two intervals. The amount of information lost when the phase record is discarded is a separate statistical measurement.

## Preparation and receiver

Use one chiral component of the complex Dirac field in \(1+1\) dimensions, with \(u\) its physical light-ray coordinate in speed-one units. The vacuum covariance restricted to this characteristic data is
\[
 C(x,y)=\tfrac12\delta(x-y)-\frac{i}{2\pi}{\rm PV}\frac1{x-y}.
\]
The detector collects two *longitudinally disjoint* intervals \(A=(-b,-a),\,B=(a,b)\), \(0<a<b\), on this ray. Each has width \(\ell=b-a\); their centers are separated by \(D=a+b\). These are not two adjoining transverse generators of a null-plane half-space. Their union has a bilocal modular Hamiltonian. A common affine translation of the packets and detector offsets transports the comparison. The geometry and pulse histories are referred to the same vacuum clock.

A smooth external pulse coupled to the physical \(U(1)\) current implements the one-particle multiplication \(\psi(u)\mapsto e^{i\theta\lambda(u)}\psi(u)\), up to the convention for charge. Choose \(\lambda=1\) on a neighborhood of \(A\), zero on a neighborhood of \(B\), with smooth compact transitions outside both intervals. A finite-energy preparation can be made with smooth transitions. The global phase symmetry leaves the vacuum on \(A\) invariant, and the pulse acts identically on \(B\). This follows for the full local CAR algebras and entails equality of the vacuum stress in the two open components. The current pulse can carry charge or energy density in the transition buffers. Propagation after release is free. The joint detector must be able to interfere a mode from \(A\) with a mode from \(B\), using a common calibrated charge phase. The bilinear \(a_A^\dagger a_B\) preserves total charge. An instrument restricted to separate local neutral observables without such transport would discard this phase. [Chiral Fermi-sea phase pulses](https://arxiv.org/abs/cond-mat/0604017) · [Physical null covariance conventions](../../../quantum-transport/common-transport/null/README.md)

There are two source operations. In a **coherent branch**, apply \(+\theta\) to the vacuum. In a **randomized preparation**, choose \(+\theta\) and \(-\theta\) equiprobably and withhold that bit from the receiver. A coherent controlled pulse with two orthogonal control states gives the same reduced matter state when that control is inaccessible. The two preparations have identical local readings in \(A\) and \(B\), and identical changes in joint modular energy. They have different changes in the joint entropy.

## Full continuum modular energy

Use the vacuum modular generator \(K_{A\cup B}\) of the actual fermion algebra. Its off-diagonal kernel between components is proportional to \(2\pi i\,\delta(z(x)-z(y))/(x-y)\), with the sign fixed for the filled-frequency convention above, where
\[
 z(x)=\ln\!\left[-\frac{(x+b)(x-a)}{(x+a)(x-b)}\right].
\]
The local kernel has zero expectation change, since the phase is constant in each region. In contracting the cross kernel with \(C(y,x)=i/[2\pi(x-y)]\), the reference integrand is \(-\delta(z(x)-z(y))/(x-y)^2\). The phase multiplies the two ordered contractions by conjugate factors. The vacuum-subtracted answer is consequently
\[
 \Delta\langle K_{A\cup B}\rangle=2(1-\cos\theta)F,\qquad
 F=\int_A dx\int_B dy\,\frac{\delta(z(x)-z(y))}{(x-y)^2}.
\]
This evaluation uses the known full modular Hamiltonian. It does not approximate it by the sum of two single-interval stress generators; that sum would give zero. [Casini and Huerta, equations 44–48](https://arxiv.org/abs/0903.5284)

The matched point in \(A\) for \(y\in(a,b)\) is \(x=-ab/y\). Since \(z'(y)=2(b-a)(y^2+ab)/[(b^2-y^2)(y^2-a^2)]\), changing variables gives
\[
 F=\int_a^b\frac{ab(b^2-y^2)(y^2-a^2)}{2(b-a)(y^2+ab)^3}\,dy
   =\frac{1-2\alpha\cot(2\alpha)}{8},\qquad
 \alpha=\arcsin(\ell/D).
\]
For the last equality put \(y=\sqrt{ab}\tan\phi\); the endpoints in \(\phi\) are \(\pi/4\mp\alpha/2\). The coefficient is positive and behaves as \(\ell^2/(6D^2)\) at large separation. It becomes unbounded when the gap between the intervals closes and the two different phase plateaus would need to meet. The separated-interval experiment keeps their transition buffers physical.

## Entropy and access to the phase record

At any finite resolution consisting of local test modes separately supported in \(A\) and \(B\), a coherent branch conjugates the two-interval density operator by a unitary on its first component. Its regional spectrum and mutual information are unchanged. Its positive modular energy is entirely relative entropy. For the randomized preparation the two branches have equal entropy and different joint states. The joint entropy gain is the Holevo information \(\chi\) of the two phase records on this detector. It also equals the decrease of mutual information between the components since both marginals are stationary. In the continuum, information between strictly separated intervals and the Holevo quantity have relative-entropy definitions. Their use avoids assigning an absolute continuum entropy to either local algebra.

At fixed faithful finite resolution \(n\) let \(C_n\) be the true vacuum covariance on the retained modes and \(h_n=\log[(1-C_n)/C_n]\). Write \(F_n=-\mathrm{Re}\,\mathrm{tr}[(h_n)_{AB}(C_n)_{BA}]\). Differentiation of the actual density matrices gives
\[
 \Delta S_{\rm mix,n}=F_n\theta^2+O_n(\theta^4),\qquad
 \Delta S_{\rm branch,n}=0,\qquad
 \Delta\langle K_n\rangle_{\rm mix,branch}=2(1-\cos\theta)F_n .
\]
The mixture has no \(O(\theta)\) state tangent, so at \(O(\theta^2)\) its entropy is determined by the vacuum modular expectation. Treating the mixture as a Gaussian with its new averaged covariance at finite \(\theta\) would give the wrong entropy.

A smaller, well-defined continuum instrument supplies an explicit lower bound on \(\chi\) for the full two-interval receiver. Take one normalized real profile \(\sqrt{2/\ell}\sin(\pi x/\ell)\) on each interval in local coordinates. Their mixed covariance has magnitude \(z_0=|C_{AB}|>0\); each occupation is \(1/2\). Wick contraction gives vacuum weights \(1/4-z_0^2\) in the empty and filled sectors. In the one-particle sector there are diagonal elements \(d=1/4+z_0^2\) and off-diagonal modulus \(z_0\). The two randomized branches reduce just this last element by \(\cos\theta\). The exact eigenvalues of the mixed two-mode density matrix are therefore
\[
  1/4-z_0^2,\quad 1/4-z_0^2,\quad d+z_0\cos\theta,\quad d-z_0\cos\theta .
\]
Its entropy increases by \(z_0\log[(1/2+z_0)/(1/2-z_0)]\theta^2+O(\theta^4)\). It is strictly positive at \(\theta\not\in\pi\mathbb Z\). Holevo information cannot increase when the other interval modes are discarded. Hence even the full joint receiver loses a strictly positive amount of interregional information under this preparation. The exact result for the continuum \(K\), the exact finite-mode entropies and this continuum lower bound are distinct statements; no interchange of the weak-pulse and regulator limits for the full mixture entropy is required.

For a specified pure prepared global state, including a source control when used, the attainable state-merging cost for moving the **entire compatible complement** of the retained finite receiver into it is \(-S(M)\) nats. The mixed detector can thus acquire a strictly more negative signed completion in a known-pure-source challenge while each local completion is invariant. This statement requires that the control and all the complementary modes are on the sending side and the preparation certificate fixes the pure global source. If the randomizer is instead an inaccessible environment or the budgets admit extra global states, its optimized completion is a separate problem. The complements used for the separate local challenges also overlap. Their costs are not automatically the disjoint-bank joining cost of the routing circuit.

## Independent checks and interpretation

We compressed the continuum Cauchy projector onto normalized top-hat subcells, computed each \(h_n\) by diagonalization and applied the physical phase pulse. The cell matrix integral uses \(s\log|s|\), the double primitive of the Cauchy kernel. The complete continuum answer was obtained separately by integrating the bilocal modular kernel. Rows below use 256 modes in each interval; the code checks seven nested resolutions and the small-packet Holevo bound.

| \(D/\ell\) | Full modular coefficient \(F\) | Resolved \(F_{256}\) | Fractional shortfall |
|---:|---:|---:|---:|
| 1.5 | 0.10460349 | 0.10313697 | 0.01402 |
| 2 | 0.04942503 | 0.04896680 | 0.00927 |
| 4 | 0.01082692 | 0.01075239 | 0.00688 |

The bilocal term demonstrates an actual relativistic statistical contribution which every separate local vacuum measurement misses. A finite-energy pulse supplies it, and its decay with separation follows from the measured affine aperture. Coherent reversal erases it branch by branch. Genuine irreversible production requires erasing or thermalizing a record, with a specified resource account. There is no optical focusing in this fixed flat free field. The union here is a longitudinally disconnected receiver, not a ball or a cut consisting of one half-line on each transverse generator. Its calculation establishes neither a correction to the field equations nor the full interacting null-vacuum completion. [Solver](null_seam.py) · [Full numerical record](null_seam.json)
