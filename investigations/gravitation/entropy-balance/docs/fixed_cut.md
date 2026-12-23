# An entropy test on one fixed material ball

An affine preparation can change the curvature and the boundary area of a ball at exactly fixed proper volume while leaving every eigenvalue of its full regional density matrix unchanged. The preparation, meter, region and two ways of realizing the variation are specified below. The geometric calculation determines its area response without using entropy. [Calculation](../code/fixed_cut.py) · [Data](../results/fixed_cut.json)

## The same stations and the same algebra

Mark a sphere \(|\mathbf x|<r_0\) in material coordinates, with \(r_0=1\) in the calculation. Place every matter mode and controller half according to its physical station. The region contains both ends of internal bonds and one end of crossing bonds. Keep the half-filled homogeneous Dirac sea in densitized material coordinates on the preparation slice. On an affine patch it is the conformal vacuum used in the [common-state construction](../../../emergent-geometry/common-state-sector/docs/affine_sector.md). Change the bond correlations so that the continuum meter reads

\[
J=A(b)+b x,\qquad h=J^{-2}\delta .
\]

Choose the uniform component \(A\) using the volume meter only. Preparing one uniform component and one gradient in the same affine gain law uses two controls that are independent of the entropy. The calibration condition is

\[
V(A,b)=\pi\!\int_{-r_0}^{r_0}\frac{r_0^2-x^2}{(A+bx)^3}dx
       =4\pi r_0^3/3 .
\]

For \(A>|b|r_0\), \(V\) decreases strictly with \(A\), from infinity at the lower endpoint to zero at infinity. Consequently \(A(b)\) exists uniquely and is smooth in the tested interval. Its slope is \(-\langle x\rangle\) with positive weight \((r_0^2-x^2)/J^4\). The sphere is a geodesic ball in every member of this constant-curvature family. Its hyperbolic center is \(x_*=-br_0^2/[A+\sqrt{A^2-b^2r_0^2}]\) and its proper radius is \(\operatorname{artanh}(br_0/A)/b\). The center thus moves relative to the marked stations. This comparison applies to a materially tracked boundary. A prescription that holds a chosen central worldline fixed selects different boundaries in general.

There are independent geometric checks on this family. The two-sphere area from the price metric and the vacuum modular lapse in physical normal-time units are

\[
\mathcal A=\frac{4\pi r_0^2}{A^2-b^2r_0^2},
\qquad
w_B=\frac{r_0^2-|\mathbf x|^2}{2r_0 J}.
\]

The vacuum modular weight reduces to that of the ordinary material-coordinate ball on multiplying by \(J\). For the physical spatial metric it obeys the full adjoint equation with \(\lambda=2A/r_0\) and outward normal derivative \(-1\). Differentiation and quadrature give

\[
\mathcal R^{(3)}=-6b^2,\qquad
\int_B w_B\,dV=\frac{\pi}{4r_0}\int_{-r_0}^{r_0}
           \frac{(r_0^2-x^2)^2}{J^4}\,dx,\qquad
\frac{d\mathcal A}{db}=6b\int_Bw_B\,dV .
\]

At \(b=0.12\), the calibrated \(A=1.00574937052\) gives \(V=4\pi/3\), \(dV/db=0\) to roundoff and \(d\mathcal R^{(3)}/db=-1.44\). The curvature integral predicts \(d\mathcal A/db=0.6017022394\), while direct centered differences of the area give \(0.6017022393\). At the flat reference the first derivatives with respect to \(b\) both vanish. There the area excess begins at \(4\pi r_0^4 b^2/5\). The nonzero first-order test above is made at the curved reference.

## Entropy measured directly from the preparation

In the sharp branch the state factors across the Dirac field and controller sectors on this slice. Within each sector there are correlations across the boundary. Splitting the region by stations and tracing its exterior gives

\[
S_{\rm full}(B)=S_{\rm Dirac}(B)+N_{\rm cross}(B)\log D .
\]

Here \(D\) is the dimension of one endpoint register (including phase and amplitude), and every sharp offset has the same Schmidt vector. Its other end is changed by a local cyclic shift. Products of these translations factor across the material bipartition. Internal pairs stay pure, cut halves stay maximally mixed, and all eigenvalues of the full regional state are the same for every \(b\). The Dirac term is independently constant because its covariance and station set are unchanged. Consequently \(dS_{\rm ctrl}/db=dS_{\rm full}/db=0\). The same argument covers empty diagnostic flavours in pure product states. Any positive preassigned geometric entropy density predicts a nonzero change at \(b=0.12\).

For a regulator check, we counted native crossing edges of three finite BCC material balls and computed the entropy directly from the restricted filled-band covariance. The example endpoint dimension \(D=32\times257\) illustrates only the entropy count; its finite amplitude resolution is handled separately below.

| Period, physical box side 8 | Sites | Cut bonds | Fixed \(S_{\rm Dirac}\), nats | Fixed \(S_{\rm full}\), nats |
|---:|---:|---:|---:|---:|
| 24 | 27 | 104 | 27.344391 | 964.884837 |
| 32 | 59 | 152 | 42.817295 | 1413.068717 |
| 48 | 229 | 440 | 120.372138 | 4086.889413 |

We separately imposed an *exact finite spatial volume* using the piecewise cell measure \(4a^3\sum_{i\in B}\sqrt{\det h_i}\), where \(a=8/P\) and \(h_i\) is the actual four-forward-port Gram of the prior cut meter for the measured midpoint gains. Each grid holds its own flat volume fixed with the same lab sites. Solving for \(A\) at \(b=0.12\) gives 1.00580590, 1.00518817 and 1.00589110 respectively. These values differ from the continuum calibration because the cells have finite extent and their union is a digitized sphere. No equality of different volume prescriptions at finite spacing is necessary for the entropy invariance. The positive continuum curvature and area derivative uses the smooth rod geometry. [Prior native rod construction](../../../emergent-geometry/curved-geometry/docs/curved_rods.md)

## Accessible state changes and energy

**Sharp discrete records.** Distinct ideal offsets yield proper finite differences and identical entropies. They are discrete. In particular, two distinct internal Bell records have orthogonal pure supports. Inserting a logarithm of the unperturbed density into a fixed-algebra relative entropy can then give infinity. One cannot obtain a differentiable density path of distinct, exactly sharp labels at fixed finite register dimension. The entropy identity here follows by partial trace or Schmidt equivalence. Increasing the gain resolution approximates the smooth family of measured metrics. In the prescribed discrete clock the aligned phase can be set at a maximum of its cosine on the readout slice (or a symmetric pair of adjacent midpoints); in the continuous sharp limit each such reference has zero extrinsic curvature at that slice.

**Smooth fixed-law implementation.** The [bounded-below autonomous rotor](../../../emergent-geometry/common-state-sector/docs/autonomous_rotor.md) also permits an ordinary differentiable preparation at each finite cutoff. Keep \(u_e=1\) and \(g=1/4\). Use a packet on each bond

\[
|\phi\rangle=\sum_k f_k e^{-ik\phi}|-k,k\rangle,\qquad
 f_k\propto\exp[-k^2/(4I)] .
\]

The momentum now has mean zero and width \(\sqrt I\). At preparation the wavefunction in relative angle is real and time symmetric. A change of \(\phi\) acts unitarily at the right endpoint. Each cut bond contributes the same Shannon entropy of \(f_k^2\) at every angle. Every finite-\(I\) regional entropy is constant on the entire preparation path, including on a curve where different bonds use different angles. One must retain the variance of the angle when calibrating the native short-pulse meter. Write \(z=\cos\phi\) and \(\mu_j=\sum_k f_{k+j}f_k\). Then the squared gain from the actual onset of native transfer is

\[
J_{\rm onset}^2
=\langle(1+g\cos\hat\theta)^2\rangle
=1+2g\mu_1z+g^2[(1-\mu_2)/2+\mu_2z^2] .
\]

On the tested subinterval this map is strictly monotone, so each bond angle can be obtained from its target using **only** this calibration. For \(I=4,16,64,256,1024\) the computed gains match their prescribed values to \(1.2\times10^{-16}\) on the four sampled reference ports. Their largest RMS fluctuation drops from 0.06059 to 0.00390. The kinetic energy is independent of every angle, and the first time derivative of the clock gain at the preparation slice vanishes for these zero-current packets.

At finite \(I\) the packet has a spread in gains, so a deterministic common modular–Lorentzian history is only approximate. At fixed graph and over any fixed observation interval the high-inertia controls make this a static sharp-history limit. The free Gaussian phase overlap differs from its initial value by \(O(T^2/I)\), and the RMS deviation of \(\cos\hat\theta\) from \(\cos\phi\) is \(O((1+T)/\sqrt I)\). Duhamel's inequality for the coupling to the bounded edge matter operators gives a joint-state error bounded by a constant times \(g\,T(1+T)\sum_e\|h_e\|/\sqrt I\). This is the same argument used for the advancing controller, with packet center momentum zero giving a static target. Consequently one can prepare differentiable states with exactly constant entropy and exact specified onset gains, and approach the intended causal patch with the same Hamiltonian form. The assertion about entropy holds exactly at preparation; a uniform graph-continuum bound on finite-time recoil entropy does not follow from this estimate.

A global mean-energy constraint can be imposed on this last family. Use a translated copy of the bond pattern far from the ball and its causal collar, on the same periodic graph, with angle \(\pi-\phi_e\) on its corresponding edge. Pair all edges under this translation (take an even number of primitive periods). The homogeneous sea gives the same \(\langle h_e\rangle\) on each translated pair. The paired mean interaction gains sum to two for every preparation. The rotor kinetic marginal is identical, so the expectation of the full fixed Hamiltonian is constant. Between matched patches one can arrange a bounded continuation respecting the same pairing. This argument concerns the global energy expectation. The local stress need not be constant, and an arbitrary ground-state or thermal constraint would be a stronger restriction. The finite Floquet step by itself supplies no separately conserved continuous energy.

There is also an infinitesimal check using only a **common** phase with a fixed affine amplitude record. Set \(J=1+\beta(\phi)(\kappa+x)\), \(\beta=\sqrt 2\,0.1\cos\phi\). At \(\phi=\pi/4\), choose \(\kappa=0.07948114\) from \(\int_B(\kappa+x)J^{-4}d^3x=0\). Then \(dV/d\phi=0\), \(dR^{(3)}/d\phi=0.12\), and the predicted entropy slope divided by \(\eta\) is \(-0.04939139\). Regional entropy is still constant. This additional check uses first-order volume preservation at one reference and a phase whose freely advancing history has nonzero extrinsic curvature. The time-symmetric family above preserves proper volume throughout the comparison.
