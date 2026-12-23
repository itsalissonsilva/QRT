# A three-dimensional half-space test on the original BCC Dirac branch

This test asks whether the **same matter preparation** changes the optimal exterior and the physical area transported by neighboring null rays. It gives an explicit comparison for a complete planar receiver. In the original sharp, flat BCC register sector the physical optical response to a released matter bias vanishes. The exterior has a finite, nonzero response to a bias strictly inside the retained half-space, even when evaluated entirely from correlations on the other side of the cut.

## Physical inputs

Use the four-component, half-filled massless Wilson–Dirac band on one connected BCC lattice, Wilson parameter \(1/2\), primitive volume \(v_0=4\) in the original Cartesian site units and speed \(c=1\) at the Dirac point. Set \(\hbar=1\) throughout. There are two particle spin states at the one Dirac point in a primitive Brillouin zone. We use antiperiodic boundary conditions in all three finite directions. The half-filled sea is unique at finite size. The flat sharp gain sector is held fixed by the native evolution. The preparation Hamiltonian in this sector is \(H-s B_f\), where \(B_f=\sum_x f_x h_x\) and \(h_x=\{\Pi_x,H\}/2\) is the local one-particle energy, second quantized. This divides the actual link energy equally between endpoints. The weights can be fixed by a local matter clock, without consulting entropy, curvature or optical response.

The source is switched off before the comparison. If its finite support is inside the retained region, the region's matter data and the original prepared energy uniquely certify the ground-state extension *in the fixed sector*. Thus \(\dot C_M=-\dot S_M\). The full one-particle transfer under the released Hamiltonian is independent of the occupation projector. In particular the sum of the addition and removal amplitudes gives the same retarded propagation and Jacobi map on every preparation. The beam launch conditions and the readout clock are common. A four-packet measurement on the curved branch and the distinction between the prescribed clock and a bounded stationary energy are documented separately. [Native BCC band and optical protocol](../../../gravitation/null-focusing/optical/null_geometry.md) · [Sector and energy assumptions](../bcc/README.md)

If the preparation specifies only a conserved register label and leaves a degenerate spectator fiber free, the certificate fixes the pure matter factor. Maximizing over the spectator adds its constant maximum entropy to both completions. Fixing the actual Bell vector also fixes this factor. The completion derivative used below is the same in the two protocols. The curved shift clock itself has no absolute ground energy for its Floquet step. The frozen-preparation budget used in that sector is the native matter Hamiltonian at the specified clock phase.

## Continuum result from the stress two-point function

Take \(M=\{z>0,t=0\}\). The observation point \(\mathbf x\) is outside the support of a smooth compact source \(f(\mathbf y)\). For the ground state of \(H-sB_f\), the linear static susceptibility is the connected Euclidean two-point function integrated over all imaginary time. This follows by inserting the excited states of the unperturbed Hamiltonian and performing \(\int_0^\infty e^{-(E_n-E_0)\tau}d\tau\) in each ordering. Separation removes all local contact terms from the comparison.

With \(X=(\tau,\mathbf x-\mathbf y)\), \(I_{ab}=\delta_{ab}-2X_aX_b/X^2\), the Euclidean Dirac vacuum has
\[
 \langle T_{ab}(X)T_{cd}(0)\rangle_c =
 \frac{C_T}{(X^2)^4}\left[\frac{I_{ac}I_{bd}+I_{ad}I_{bc}}2-
 \frac{\delta_{ab}\delta_{cd}}4\right].
\]
For one four-component Dirac field in this normalization \(C_T=2/\pi^4\). The trace structure, spin count and the microscopic speed fix the amplitudes. [Osborn and Petkou](https://arxiv.org/abs/hep-th/9307010)

The measured operator after release is the original stress. Set \(r=|\mathbf x-\mathbf y|\), \(\hat{\mathbf r}=(\mathbf x-\mathbf y)/r\), and \(k=(1,\mathbf n)\) with \(|\mathbf n|=1\). At \(t=0\) time reversal makes the momentum density vanish. Under Wick rotation \(T^M_{00}=-T^E_{\tau\tau}\) and \(T^M_{ij}=T^E_{ij}\). The kernel for \(T_{kk}\) is therefore \(C_T\) times the integral of
\[
 \frac{(r^2-\tau^2)^2-4(\mathbf n\cdot\hat{\mathbf r})^2 r^2\tau^2}
 {(r^2+\tau^2)^6}.
\]
The three even moments after setting \(\tau=rt\) are \(63\pi/256,7\pi/256,3\pi/256\) for \(t^0,t^2,t^4\). They give
\[
 \dot T_{00}(\mathbf x)=\frac{\pi C_T}{8}\int\frac{f(\mathbf y)}{r^7}\,d^3y,\qquad
 \dot T_{kk}(\mathbf x)=\frac{\pi C_T}{64}
 \int\frac{[13-7(\mathbf n\cdot\hat{\mathbf r})^2]\,f(\mathbf y)}{r^7}\,d^3y .
\]
Both are strictly positive outside any nonzero nonnegative source. The spatial tensor from the same calculation is \(\pi C_T(5\delta_{ij}-7\hat r_i\hat r_j)/(64r^7)\) per source volume. It is conserved off the source and its trace equals the energy response. This checks the relative Wick-rotation sign.

By the vacuum first law, the local null-cut kernel consequently gives a **nonzero statistical focusing response on each of two neighboring null pencils**, even if their rays miss the source. In particular the first state variation of the vacuum modular response is additive over their disjoint transverse supports. On this branch the two optical pencils have the same evolution in the two matter preparations. A seam correction that vanishes for true vacuum-null sewing cannot restore the equality by cancellation between these independently varied pencils. This implication uses the continuum null-plane vacuum modular generator; the stress measurements below are independent of that formula. [Casini, Testé and Torroba](https://arxiv.org/abs/1703.10656)

## A nonzero integrated completion with both affine ambiguities removed

There is also a test at one fixed plane that needs no second derivative or assignment of lattice entropy to a single generator. Let the compact source lie strictly inside \(M\). Purity gives \(S_M=S_{\bar M}\) for the regulated preparations. The flat Lorentzian vacuum half-space modular Hamiltonian on the complement gives
\[
 \dot C_M=-2\pi\int_{z<0}(-z)\dot T_{00}(\mathbf x)\,d^3x
         =-\frac{\pi^3 C_T}{120}\int_{y_z>0}\frac{f(\mathbf y)}{y_z^3}\,d^3y .
\]
To integrate, first use \(\int d^2x_\perp(|x_\perp|^2+b^2)^{-7/2}=2\pi/(5b^5)\), then \(\int_0^\infty t/(d+t)^5\,dt=1/(12d^3)\). Every observation point in the intermediate integral is outside the source. For positive \(f\) the completion decreases. This concerns the area *difference* between the prepared and reference optical screens at fixed launch labels; that difference is zero for any common aperture here. No value of a finite \(\eta\) equates the two. The statement is about this physical branch and this class of sources. [Half-space boost generator and conformal vacua](https://arxiv.org/abs/1102.0440)

The continuum expressions concern separated-point, first-order observables. The finite-lattice energy-constrained optimization is differentiated **before** sending the cutoff to zero. A suddenly released, time-independent lapse can have ultraviolet-sensitive preparation energy at second order. We make no assertion about the absolute conditional von Neumann entropy of continuum local algebras or an unrestricted, fixed finite excess-energy optimization there. For a spacetime-smeared matter probe supported strictly inside the wedge, a smooth time profile filters high pair energies. Separated-point response is continuous as its temporal width decreases below the source–receiver distance.

## An addition-only packet in the optical limit

The optical counterexample for a smooth source also admits a test without summing the addition and removal amplitudes. In the flat Dirac branch, let a positive-energy launch packet have momentum support \(|p|\ge K\). The derivative of the occupied projector applied to that packet has the momentum kernel
\[
 \frac{|p|-|q|}{2(|p|+|q|)}\,
 \widetilde f(q-p)\,P_-(q)P_+(p)
\]
from positive \(p\) to negative \(q\), with the usual Fourier measure. For \(|q-p|<K/2\), one power of \(|q-p|/K\) follows from the energy difference and another from \(P_-(p)P_+(p)=0\) and smoothness of the angular Dirac projector. For larger transfers the product of these bounded factors is also bounded by a constant times \(|q-p|^2/K^2\). Young's convolution inequality therefore gives
\[
 \|\dot P\,P_+\mathbf1_{|p|\ge K}\|
 \ \le\ \frac{\mathrm{const.}}{K^2}\int\frac{d^3Q}{(2\pi)^3}|Q|^2|\widetilde f(Q)|.
\]
At zero bias the selected vacuum accepts this positive-band packet with probability one. Hence the perturbed **normalized added-particle** profile has a derivative bounded in norm by the same order after any fixed time of native propagation. Expectations of bounded, finite-aperture position readouts follow the same bound when the detection probability stays positive. Take the short-wavelength ray limit for fixed neighboring launch labels before shrinking their separation. In the continuum window \(1/\ell_f\ll K\ll1/a_{\rm lat}\), the optical response from Pauli blocking then vanishes while the separated half-space response to the same smooth \(f\) stays finite. This estimate uses the flat Dirac branch, the specified energy source and an aperture away from a caustic. Individual finite-band addition-only readouts can and do change.

## Two independent numerical checks

**Local stress.** The calculation sums occupied–empty transitions in all three momentum directions. The local null-stress meter reads the symmetric sum of local energy and directional Dirac stress \(-\alpha_j p^{\rm lat}_j\), with \(p^{\rm lat}_j=\sin k_j\prod_{i\ne j}\cos k_i\). This is the symmetric lattice derivative on the four original ports; its continuum velocity and spin normalization are fixed. Wilson corrections and other stress improvements at finite spacing can affect short separations. We compare a source and receiver each integrated over one primitive cell; hence the continuum reference contains \(v_0^2\). The Euclidean-time quadrature was checked against an unfactorized, exact two-momentum sum on a small box. For box side 144 at separation 24, the measured null-to-continuum ratios are **0.9613** along the displacement and **0.9239** perpendicular to it. At separation four on the same lattice even the signs differ from the continuum kernel. The data include every even separation from four to one quarter of each box. Spatial cutoff and finite periodic volume both enter these numbers. [Three-dimensional stress solver](wilson_stress.py) · [Data, including directions and resolution](wilson_stress.json)

**Completion from regional covariances.** An independent calculation traces the native negative-energy projector onto an entire half-torus, forms the modular logarithm, and contracts it with the exact ground-state projector derivative. A reflection and swap reduction sums all transverse momenta of the connected crystal. Only the response *kernel* is translation invariant. The perturbation is a **local point energy source**, and transverse averaging is exact at first order for the complete slab. The script includes two centered finite-bias entropy checks and the uniform-clock sum rule. It reads no stress output or continuum boost formula. For a source one layer deep the lattice response can have the opposite sign from the infinite-half-space formula; the two apertures of a finite slab also affect sources deep in its center. All source depths out to the middle of the slab are archived. [Full slab-covariance solver](halfspace.py) · [All source depths](halfspace.json)

The prepared three-dimensional source provides a counterexample to unrestricted equality of completion and optical area on the sharp branch. The proof uses independently determined optical transport, quantum-state response and vacuum modular structure. It does not exclude a different three-dimensional interacting phase in which changes of matter and geometry are physically inseparable.
At cubic side 80 and distance 8.5 from the cut, the directly measured completion slope for one local energy source is \(-3.37321\times10^{-5}\) nats per unit bias. The infinite-half-space prediction, including the source cell volume, is \(-3.45543\times10^{-5}\). At distances 7.5 and 9.5 the corresponding measured slopes are \(-5.08265\times10^{-5}\) and \(-2.47754\times10^{-5}\). The source at the nearest plotted lattice depth 0.5 has a bond crossing the region boundary. Its first derivative still follows from the finite-gap energy bound, while exact finite-bias uniqueness from the single region requires the full source to be inside. The pencil calculation above determines the continuum null-cut second derivative at the release event. It makes no measurement of a complete retarded null history.
An independent real-space implementation built the full 512-dimensional Wilson matrix on a side-eight torus, biased one site's energy, and differenced the slab entropies. At three source depths the maximum absolute discrepancy with the transverse-mode calculation was \(5.14\times10^{-10}\). The positive energy-response tail outside a nonnegative source is consistent with vanishing first variation of the total original energy. Short-distance and source-supported contributions enter the latter sum. [Direct real-space calculation](direct_slab.py) · [Numerical comparison](direct_slab.json)
