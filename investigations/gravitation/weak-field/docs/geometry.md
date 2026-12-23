# WP-A. Spatial rods, curvature, clocks and propagation

The spatial measurement in this model is the cost of a specified heralded quantum transmission. The same controlled variables enter a Ramsey clock. A separate itinerant probe tests whether the resulting rods and clocks describe propagation. All calibration and code checks in this document use flat fields, a uniform imposed displacement, or prescribed sinusoidal fields chosen independently of the principal source. [Frozen parameters](../protocol.json) · [Reconstruction](../code/geometry.py) · [Calibration measurements](../data/geometry_controls.json)

## Measured lengths

For a direct arm between sites $i,j$ separated by a positive Cartesian step $d$ with components zero or one, write $s_i=\langle\sin X_i\rangle$. Its transmitted qubit is heralded with probability
\[
p_{ij}=\frac{1+\nu(s_i+s_j)/2}{2\sqrt{\sum_\mu d_\mu}}.
\]
A conditional erasure channel implements this instrument. Its success effect is the positive operator $[1+\nu(\sin X_i+\sin X_j)/2]/(2\sqrt{\sum_\mu d_\mu})$. A fresh reference or perturbed sample is prepared for each attempt. This specifies the ensemble and avoids bias from reusing a sample after heralding. The qubit and flag are read at the destination. Sending half a Bell pair costs one attempted transfer, with mean total cost $1/p_{ij}$ per delivered pair. One conversion of attempts to physical length, $\ell_{ij}=a/(2p_{ij})$, sets the reference axial rod to $a$. The same rule then assigns face and body diagonals $\sqrt{2}a$ and $\sqrt{3}a$. The built-in arm factors and the fixed pulse protocol are apparatus inputs.

Each elementary cube contains six tetrahedra. For every permutation of the axes the tetrahedron follows the three successive unit steps from one corner of a cube to its opposite corner. Shared edges refer to the same apparatus. If $u_0,\ldots,u_3$ are a tetrahedron's vertices, its local metric is the measured Gram matrix
\[
G_{ij}=\tfrac12(\ell_{0i}^2+\ell_{0j}^2-\ell_{ij}^2),\qquad i,j=1,2,3 .
\]
Positive definiteness gives a Euclidean realization of the six lengths, unique up to rigid motion. The programme's Euclidean spectral construction thus supplies a mathematical local representation of those pair prices after calibration. Operationally this experiment prices repeated direct-arm delivery. Deriving one genuine spectral point that also prices arbitrary multiparty resources, with the same calibration under unrestricted operations, remains open. The same distinction occurred in the earlier tetrahedral service. [Manuscript metric and spectrum hypotheses](../../../../manuscripts/geometry-of-relationships/source/sections/s3_geometry.tex) · [Earlier service](../../../../research-history/working-papers/wp-x-common-realization/FROZEN_MODEL_v1.md)

## Regge measurements

Each tetrahedron has volume $\sqrt{\det G}/6$ and gives a quarter of it to each vertex. Triangular face areas are computed from their three edge lengths. Each axis-aligned measurement face consists of two such triangles. For an edge $e$, we project the other two tetrahedral vertices orthogonally to $e$ and determine their included angle. Summing these interior dihedral angles over its incident tetrahedra gives $\epsilon_e=2\pi-\sum_{T\supset e}\theta_{e,T}$. The site-centred scalar curvature satisfies
\[
V_i R_i=\sum_{e\ni i} \ell_e\epsilon_e,\qquad
\sum_i V_i R_i=2\sum_e\ell_e\epsilon_e .
\]
All operations above use the measured edge fields. In particular, no Poisson kernel, microscopic susceptibility or continuum conformal formula is passed to the curvature reconstruction. The program checks strict triangular nondegeneracy and the tetrahedral Gram determinant.

With six axial rods incident at $i$, define the finite-resolution spatial potential by
\[
\Psi_{\rm rods}(i)=\tfrac12\left[1-\tfrac16\sum_{e\parallel {\rm axes},\,e\ni i}(\ell_e/a)^2\right].
\]
This measures the isotropic part of the spatial metric in the lattice coordinates. The full simplicial metric and curvature remain available when a scalar potential does not describe the geometry. Response comparisons take differences with the appropriate same-ensemble reference. In the weak, smooth limit $\Psi_{\rm rods}=\nu s+O(s^2,a^2\partial^2 s)$ around $s=0$, and the spatial scalar curvature of a conformal perturbation is $4\nabla^2\Psi$ at first order.

| Calibration of the reconstruction | Result |
|---|---|
| Flat torus, $a=0.8$ | Vertex volume 0.512, square face area 0.64 and maximum absolute curvature below $2.1\times10^{-14}$. |
| Uniform imposed $s=0.12$, $\nu=0.25$, $a=0.8$ | Lengths scale by $1/1.03$. Volume 0.468553, area 0.603261 and maximum absolute curvature below $1.8\times10^{-14}$. |
| Fixed box of side 12, axial $s=10^{-4}\cos(2\pi x/12)$ | Relative curvature error against the continuum first variation falls from 0.02264 to 0.00570 to 0.00143 at $a=1,1/2,1/4$. |
| Same refinement for modes $(1,1,0),(1,1,1),(1,-1,0)$ | Each error sequence agrees with the axial sequence to the displayed precision. These modes test oblique and reflected profiles on the same triangulation. |

The refinement uses central differences between positive and negative cosine fields. It tests sign, absolute normalization and convergence of the measurement algorithm against independently prescribed smooth geometries. [Geometry control code](../code/geometry_controls.py) · [Output](../data/geometry_controls.json)

## Two clock readings and a propagating signal

A localized primary clock has excitation Hamiltonian $H_{\rm clock}=\Omega_{\rm ref}(1+\nu\sin X_i)n_i$ with $\Omega_{\rm ref}=1$ in fixed physical units, including across refinements. It starts empty, so its force on the unexcited reference vanishes. Sudden weak excitation defines an absorption spectral measure. Its first moment is the energy-weighted sum over final states, equivalently $\langle b_i[H,b_i^\dagger]\rangle$ in the empty clock. The result is $\Omega_{\rm ref}(1+\nu s_i)$ including all oscillator sidebands. Relative to reference $s_u$ the measured fractional centroid shift is $\Phi_R=\nu(s_i-s_u)/(1+\nu s_u)$. A common vertex coefficient in the clock and erasure Hamiltonians is specified in advance. Agreement of their leading responses therefore checks the calibrations and is not an independent test of gravity.

A separate diagonalization using 32 oscillator levels verifies the spectral sum on a displaced single harmonic trap. At imposed centre 0.13 the measured centroid is 1.02523979 while the strongest spectral line is 1.00609558. Selecting a single peak would change the observable. At centre zero the centroid is 1 to roundoff despite the strongest line lying at 0.98095032. [Clock spectral calculation](../code/geometry_controls.py) · [Measured moments and weights](../data/geometry_controls.json)

A second local clock has Hamiltonian $\Omega_{\rm ref}n_i$, independent of $X$. Its fractional frequency shift is exactly zero. The itinerant probe is a two-component tight-binding fermion with
\[
h_p(k)=\frac{c}{a}\sum_{\mu=1}^3 \sigma_\mu\sin(k_\mu a),\qquad E_+(k)=\frac{c}{a}\sqrt{\sum_\mu\sin^2(k_\mu a)} .
\]
The near-origin cone has speed $c=1$. Other zones also have nodes. Prepared wavepackets are restricted to a neighbourhood of the specified node. At matched $|k|a=0.05$, finite-difference group velocities are 0.998750, 0.999375 and 0.999583 for axial, face-diagonal and body-diagonal propagation. In a separate real-time Fourier evolution of an axial Gaussian packet with $k_0a=0.18$ and width $13a$, the centroid traverses $48a$ in 48.824337 clock units at $a=1$. The measured speed agrees with the initial packet's band-velocity expectation to $10^{-10}$. The signal and the unmodulated clock factor from the controller Hamiltonian, so their response to the source is exactly zero in this architecture.

In a putative common static weak metric a locally null probe would have coordinate speed $c(1+\Phi+\Psi)$ at first order. In the actual probe sector $E_+(k)$ and the entire wavepacket propagator are unchanged when the controllers deform. One reference clock and length calibration makes the flat infrared cone consistent with the primary flat rods, but a spatially varying $\Phi_R+\Psi_{\rm rods}$ would predict a signal-speed change that this probe does not acquire. For that reason the sum of the two primary readings is a candidate optical prediction. The experiment does not promote it to a measured lensing potential.

## Resource protocol control

Spend two independent direct attempts per block and retain one successful delivery whenever either attempt succeeds. The fresh-copy work budget is $2/[1-(1-p_{ij})^2]$ attempts per delivered qubit. Fixing the flat axial rod to $a$ again gives $\ell^{(2)}_{ij}=3a/[4p_{ij}(2-p_{ij})]$. With identical physical Hamiltonians and the same flat state, face and body diagonals relative to the axial rod become 1.28842 and 1.51817. The resulting tetrahedra remain nondegenerate, but the flat-reference vertex scalar is $a^2R=-0.0556601$ in this service geometry. In particular, a common axial calibration cannot make both services into the propagation geometry. A response in the two-attempt protocol must be compared with its own reference. Separately, the earlier connected BCC lattice retains its $\sqrt3$ axial-to-diagonal shortest-hop discrepancy, for its original independently defined service. [Calibration results](../data/geometry_controls.json) · [BCC routing control](../../../../research-history/audits/QRT_coupled_BCC_fix_audit_2026-12-01.md)
