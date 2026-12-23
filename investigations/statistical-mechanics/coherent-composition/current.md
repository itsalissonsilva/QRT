# Geometry from the currents of the occupied fermions

In this model a perturbation of the sea changes the hopping Hamiltonian of its own excitations. The calculation starts with independent bond interactions. Their long-wavelength response has a common tensor because the Fourier transform of a point-split current has a direction derivative. A finite receiver also gives a direct operational meaning to the covariance entering each hop. Both facts can be derived before comparing anything with a gravitational equation.

## Hamiltonian, vacuum and control of the approximation

The six unit material directions are \(b=(1,\pm1,0),(1,0,\pm1),(0,1,\pm1)\), divided by \(\sqrt2\). They are FCC directions. Each site has \(N\) flavors of four-component fermions. Use \(\Gamma_i=\sigma_x\otimes\sigma_i\), \(\beta=\sigma_z\otimes I\), a lattice step \(a\), and \(\hbar=1\) in the numerical work. Each Hermitian bond current has the sign convention
\[
 J^i_{xb,f}=i c_{x+ab,f}^\dagger\Gamma_i c_{x,f}+\mathrm{h.c.}
\]
The Hamiltonian is the bare sum of \(g_0 b_i J^i_{xb,f}\), the onsite mass \(m c^\dagger\beta c\), and the positive energy
\[
 \frac{\kappa}{2N}\sum_{xb,i}\left(\sum_f J^i_{xb,f}\right)^2.
\]
This interaction charges the square of each bond current independently. It is local in space, permutation invariant in flavor, and requires no common deformation of different bonds as an input.

Write \(C_{yx}=\langle c_x^\dagger c_y\rangle\) with orbital indices in the standard one-body-density order. At fixed finite material volume and cutoff, with exchangeable, initially independent flavors, the large-\(N\) equation is
\[
 i\partial_t C=[h(C),C],\quad q_{bi}=g_0 b_i+\kappa j_{bi},\qquad
 j_{bi}=2\,\mathrm{Im}\,\mathrm{tr}(\Gamma_i C_{x+ab,x}).
\]
For homogeneous states \(h(p)=2\sum_b\sin(ap\cdot b)\Gamma(q_b)+m\beta\). The even current operators of different flavors commute. Viewing the finite lattice of each flavor as one bounded quantum system, the reduced hierarchy has interactions scaled by \(1/N\). Repeated-flavor terms vanish at fixed order, and iterating the bounded hierarchy gives factorization at fixed finite time. The bounds depend on the cutoff, volume, observation time and number of tested flavors. A dilute additional particle consequently propagates by this time-ordered one-body \(h(C)\). In the stationary reference the retarded propagator is \((z-h)^{-1}\), with projectors at the actual band energies, unit total weight, and zero damping at this order. The time-dependent calculation uses its propagator directly. A stationary lifetime at finite \(N\) has not been computed.

Choose the reference velocity \(v_0=4ag=1\). The negative band \(P_-(p)\) at \(q_b=gb\) fixes \(j^{\rm vac}_{bi}=j_0 b_i\) by the cubic symmetry of the **full** vacuum. Choosing \(g_0=g-\kappa j_0\) fixes one flat band speed. Equivalently one can start with that flat hopping and write the interaction as the square of the current minus its vacuum mean. Both definitions give the same Hamiltonian up to a constant. For any trial projector or covariance, including nonuniform ones, the per-flavor mean-field energy relative to this reference is
\[
 \mathrm{Tr}\,h_{\rm vac}(C-P_-)+\frac{\kappa}{2}\sum_{xb}|j-j^{\rm vac}|^2\ \geq 0.
\]
Here the trace and current sums use matching extensive units. At finite \(N\), completing the operator square gives a lower bound from the free ground energy plus a constant. The product of filled seas attains that bound per flavor up to the \(O(1/N)\) current variances at fixed volume. These facts select a stable many-flavor vacuum. They do not make the product the exact interacting finite-\(N\) ground state.

## How a matter pulse selects the full hopping block

The incoming pulse at a selected material valley has directional vertex \(O_u=(u\cdot d)\Gamma(u)\), where \(d(p)=2g\sum_b b\sin(ap\cdot b)\). Its real outgoing quadrature has tangent \(\delta C=(P_+ O_u P_-+\mathrm{h.c.})/2\). This is tangent to a genuine unitary rotation of a filled sea; the conjugate quadrature supplies a sine time dependence after release. The nearest-neighbor kinetic vertex is local. The valley and Fourier packet also require momentum and frequency selection. For example the companion full-zone experiment multiplies by a common smooth radial window in the marked valley, a spatially extended preparation which can be approximated by a finite aperture. An unfiltered monochromatic drive on the whole lattice can excite additional valleys. The physical direction of the drive is rotated before any price or metric is calculated.

For any such low-momentum tangent, the Fourier formula for each actual current and its expansion give
\[
 \delta j_{bi}=2\langle\sin(ap\cdot b)\,\mathrm{tr}(\Gamma_i\delta C(p))\rangle_p
     =2aD_{ij}b_j+O(a^3\langle |p|^3\|\delta C\|\rangle),\quad
 D_{ij}=\langle p_j\,\mathrm{tr}(\Gamma_i\delta C(p))\rangle_p .
\]
This estimate is an absolute bound, including when a particular leading component vanishes. For the outgoing free tangent, \(\delta q_b=\kappa\delta j_b+O(\kappa^2)\) at fixed regulator and fixed time. Thus a common frame \(I+2\kappa a D/g\) emerges to leading order. For a general pulse the antisymmetric piece is an overall internal rotation. The symmetric part changes the Clifford anticommutators, the singular values of hoppings and the independently measured dispersion. The map on projected hoppings need not preserve Clifford products. The many-body evolution itself is unitary.

## Which part of the physical receiver drives the hop?

Let \(R\) include \(x\) and exclude \(y=x+ab\). With \(X_R=(1-R)CR=W_R H_R\), the **physical hopping on that same boundary** obeys
\[
 q_{bi}=g_0 b_i+2\kappa\,\mathrm{Im}\,\mathrm{tr}\{\Gamma_i[W_RH_R]_{yx}\}.
\]
The identity follows from the Hamiltonian and holds throughout the many-flavor evolution for accessible one-body blocks. It makes a direct connection between the two polar decompositions. Only their indicated current contraction enters the hop. The polar factors of \(i\Gamma(q_b)\) are \(i\Gamma(\widehat q_b)\) and \(|q_b|I\). For a pure Gaussian sea, \(H_R^2=C_R(1-C_R)\), \(C_R=RCR\) on the receiver. A linked measurement of both complex amplitude and probability can determine \(X_R\) on its support. The separate charging-contact result provides a physical readout under its stated access conditions. [Exterior contact protocols](partner/README.md)

We evaluated \(\delta X_R=(\delta W_R)H_R+W_R\delta H_R\) on the actual FCC state for a pure \(xz\) drive. The test constructs the blocks by Fourier summation over the sea. It obtains \(\delta H_R\) by solving the differentiated square-root equation and independently computes each crossing current from the momentum integral. At \(26^3\) material cells the norms below aggregate the measured outgoing bond components from \(x=0\). The three cuts keep their physical labels.

| Receiver \(R\) | \(\|\delta H_R\|_F\) | Current from \(W_R\delta H_R\) | Total current variation | \(\delta S_R\), nats per unit source |
|---|---:|---:|---:|---:|
| One site | \(<10^{-20}\) | \(<10^{-20}\) | 0.001603 | 0 by reflection |
| Pair in direction \((x+z)/\sqrt2\) | 0.00007859 | 0.00013773 | 0.001383 | \(+0.00043276\) |
| Pair in direction \((x-z)/\sqrt2\) | 0.00007859 | 0.00013773 | 0.001383 | \(-0.00043276\) |

The one-site scalar entropy has zero shear derivative by cubic reflection. Its positive polar variation vanishes for this homogeneous pulse. Its partner orientation alone carries the current change. On the tilted pairs the positive part participates, and the entropy resolves the sign of the tilt. The displayed norms of the two contributions need not add. A third two-site orientation has zero entropy slope within \(10^{-18}\) even though its restricted covariance changes. The restricted entropy was checked by differentiating *exactly pure* finite-amplitude rotations and by the regional modular logarithm. An explicit contraction over all exterior modes verifies \(\delta(X^\dagger X)=\delta C_R-\{C_R,\delta C_R\}\). Varying the grid from \(16^3\) to \(26^3\) changes the nonzero entropy slope from \(0.00041674\) to \(0.00043276\); the quoted digits describe the finite system. For a specified pure complementary bank the yield is \(S_R\). The optimized completion of a larger feasible family and the moving null receiver are distinct experiments. [Calculation](release.py) · [Covariance and release data](release.json)

## Prices, bands and moving clocks

During a tagged-carrier interrogation the interaction on an isolated bond is \(i\Gamma(q_b)\), a scalar times a unitary. Fast endpoint controls reduce it to the same gate at every port. Homogeneity of its optimized asymptotic Bell-generation rate in the interaction time gives \(B_*|q_b|\), where \(B_*\) is one independently calibrated flat-gate rate. Charge the sum of active bond times, allow ordinary entanglement-assisted cyclic codes with returned finite inventory, and use the same established nested-cut bound and attainable swapping construction. In a neighborhood of equal gains each tetrahedral edge is strictly shorter than any detour. Polarization of its six actual inverse-gain prices therefore gives the local Gram. These are stationary large-bath rates, or local generator prices measured on synchronized repetitions of a released preparation with fixed carrier access. The cost of preparing fresh backgrounds belongs in a separate supply ledger. A single rapidly evolving finite bath with unrestricted use of all other flavors has a different optimization problem. [Acquisition tariff and cut proof](../resource-acquisition/transport/README.md)

Independently, the cone of the released generator is determined by \(V=2a\sum_b q_b b^\mathsf T\), or from direct diagonalization of \(h(k)\) at six wave vectors. Since \(\sum_b bb^\mathsf T=2I\), the two reconstructions have first variations
\[
 b^\mathsf T h_{\rm price} b=-2\,\delta|q_b|/g,\qquad
 h_{\rm pole}=\delta[(V^\mathsf T V)^{-1}]
 =-\frac{4\kappa a}{g}\,\mathrm{sym}\,D=h_{\rm price}.
\]
This gives \(\delta\widehat q_b=-\tfrac12(I-bb^\mathsf T)h_{\rm price}b\) in the common nonrotating frame. The calculation measures the actual currents first. The least-squares common-frame fit in the records diagnoses residuals; it never sets the hopping matrices. Eigenvalue measurements also check the finite-wave-vector dispersion separately from its analytical slope.

For \(m=0.2,\ \kappa=0.015\), three frequencies exceed the pair threshold, \(\omega=0.5,0.6,0.8\). Six rotated kinetic sources, their isotropic combination, pure \(xz\), and a signed mixture are used at every spacing. The maximum relative discrepancies between the two strain matrices over all sources and frequencies are \(1.74\,10^{-3},1.07\,10^{-4},6.68\,10^{-6},2.35\,10^{-9}\) at \(a=0.8,0.2,0.05,0.001\), respectively. The leading discretization error is quadratic in source momentum times spacing. The radial density of states is divided out identically from every response at each frequency. The absolute strain per normalized shell goes as \(a^2\) at fixed microscopic \(\kappa\); this refinement measures relative agreement, without giving a finite continuum gravitational coupling. [Shell experiment](current.py) · [Six-direction data](current.json)

A second readout propagates the positive-band wave packets of the tagged clock through the released sine quadrature for half a period. The unperturbed clock gap, the spatial displacements and the accumulated interferometric phase are measured separately. For momentum \(k\), the proper-time increment is \([-\arg\mathcal A-k\cdot\Delta x]/m_{\rm clock}\), with phase unwrapped against the reference; \(\mathcal A\) is the return amplitude in the incoming spin doublet. The sign convention is \(U=\exp(-iht)\). Seven velocity directions determine a symmetric Gram from phase and displacement alone. In detail, with \(r_0=\sqrt{1-v_0^2}\) and \(f(t)=\sin\omega t\), the measured quadratic reading is
\[
 v_0^\mathsf T h_{\rm clock}v_0=
    \frac{-2r_0\,\delta\tau-2v_0\cdot\delta\Delta x}{\int f(t)dt}.
\]
Here \(v_0\) denotes each clock's unperturbed group velocity in flat speed-one units. The implementation directly differentiates time-ordered spinor propagation at zero drive. It tests the same mass \(0.2\) as the matter, two alternative rest gaps \(5,14\), two momentum-to-mass ratios, and all nine source combinations on the same leading, single-valley history at \(\omega=0.6\). The largest relative difference from the separately polarized price Gram was \(2.8\,10^{-6}\). The price and band checks in the shell calculation use centered divided differences in hopping space, as does a second direct finite-amplitude interferometer check. Their large source-unit step sizes condition numerics on very small induced hoppings; they do not represent large physical pulses. Separate differentiation of the time-ordered transfer avoids that rescaling altogether. The full-zone feedback run below has its own broadband initial state. The numerical tolerances do not cover \(1/N\), omitted interaction orders, loss of phase coherence in a finite material, or uncontrolled changes of aperture. [Time-ordered clock calculation](clocks.py) · [Integrated phases and reconstructed Grams](clocks.json)

For a finite common deformation \(q_b=gFb\), put \(A=F^\mathsf TF\). Squared priced lengths and propagation lengths along \(b\) are \(1/(b^\mathsf TAb)\) and \(b^\mathsf TA^{-1}b\). Cauchy–Schwarz bounds the second below by the first, with equality exactly on eigendirections. Equality on all six FCC directions forces \(A\) scalar. The difference starts at second order about the isotropic reference. The price equality proved above is infinitesimal; the graph also retains its distinct long-distance path metric.

## Released susceptibility and held-out tensor equation

At zero spatial Fourier momentum the full-band retarded susceptibility of the negative sea has kernel
\[
 \Pi_{bi,cj}(z)=\left\langle
 4\sin(ap\cdot b)\sin(ap\cdot c)\, 2(\delta_{ij}-d_i d_j/E^2)
 \left[\frac1{z-2E}-\frac1{z+2E}\right]\right\rangle_p .
\]
The self-consistent response to a released seed current is \(\delta q=\kappa(I-\kappa\Pi)^{-1}\delta j_{\rm free}\). All eighteen bond components enter. A time-domain check instead evolves the matter polarization \(s_p=\mathrm{tr}(\Gamma\,\delta C_p)\) by
\[
 \ddot s_p+4E_p^2s_p=-4E_p P_p\sum_b 2\sin(ap\cdot b)\,\delta q_b,\quad
 P_p=2(I-d_pd_p^\mathsf T/E_p^2).
\]
For \(m>0\), \(E_p P_p\) is positive definite. Rescaling by its square root makes the squared-frequency operator \(4E_p^2\) plus a positive Gram of the bond vertices for \(\kappa>0\). Every homogeneous linearized squared frequency is at least \(4m^2\). Thus a gapless homogeneous deformation cannot be inferred from the reciprocal current feedback. For the \(26^3\) full-zone check at \(a=0.8\) the smallest singular value of \(I-\kappa\Pi(0)\) is 1.00216. In a source-free time evolution on \(16^3\) cells the feedback changed the current trajectory by up to \(0.05684\) of its initial norm at the sampled times. Halving the time step changed the result by \(2.91\,10^{-5}\) in the same units.

The leading infrared carrier momentum flux is obtained independently by inserting \(p_j\partial h_{\rm vac}/\partial p_i\) and symmetrizing, giving \(T=v_0\,\mathrm{sym}\,D\) in continuum material units. The full interacting response of stress and the modular vacuum have interaction corrections. At fixed cutoff these enter at relative \(O(\kappa)\) in the weak-coupling comparison, after the linearized hopping response is factored out. The microscopic lattice supplies neither exact boost symmetry nor a unique covariant completion of the total stress. The free relativistic stress is the zeroth-order conserved one used here. For the six sources its six-component matrix is of full rank, with smallest singular value \(0.01054\) at \(a=0.001,\omega=0.6\) in the stated normalization. A positive mass permits an independent trace preparation on these timelike shells.

In speed-one units the measured common strain obeys \(h=-\gamma T\) to leading order, \(\gamma=4\kappa a/g>0\). Consider a translated pencil of null packets of the released local symbol with a common initial covariant momentum \(n\), transported from the same affinely calibrated reference screen. The metric is homogeneous in space, and translations give connecting Jacobi fields between neighboring rays. Covariant spatial momenta are conserved; initial transverse translation vectors remain orthogonal to the ray, with fixed material coordinates. The physical area change is consequently \(d_n=(\mathrm{tr}h-n^\mathsf T h n)/2\). An affine-event displacement gives no linear area correction on the reference pencil of zero expansion. The linear Raychaudhuri equation here is \(d_n''=-\delta R_{kk}\). This is the area of this specified transported congruence. It does not assign a fixed coordinate detector the area of an arbitrary moving receiver.

Independently the continuum null-plane vacuum formula, under the completion and affine-anchor assumptions, gives \(c_n=2\pi n^\mathsf T Tn/(\hbar\omega^2)\) for the nonzero timelike Fourier component in its rest frame. Consistent units for per-flavor volume and reference aperture multiply all components by a common positive factor. The comparison is for localized incoming packets, or the nonzero-frequency kernel with boundary data fixed; an infinite homogeneous harmonic by itself has no finite integrated wedge entropy. The complete interacting FCC null modular Hamiltonian has not been calculated. [Null-plane modular Hamiltonian](https://arxiv.org/abs/1703.10656) · [Completion and aperture convention](../../quantum-transport/common-transport/null/README.md)

The common focusing law would require \(T=(\hbar\eta\omega^2/4\pi)[(\mathrm{tr}h)I-h]\). The scalar \(T=tI\) then requires \(\eta_0=-2\pi/(\hbar\gamma\omega^2)\). Any traceless stress requires \(\eta_2=+4\pi/(\hbar\gamma\omega^2)\). Pure shear is particularly informative. At \(\omega=0.6,\ a=0.001\) the two tilted modular densities have opposite signs and magnitudes \(0.22625\), and the optical area slopes have the same respective signs and magnitude \(1.556\,10^{-9}\) in the normalized shell calculation. Shear alone would therefore give a positive proportionality. The independently prepared scalar reverses its sign. The signed ratio \(\eta_0/\eta_2\) is \(-0.499999999,-0.499999997,-0.499999991\) at the three frequencies on the finest grid. These are comparisons of output slopes, with no normalization fitted to any source. **Even an arbitrary real \(\eta\) cannot satisfy both sectors.** Requiring \(\eta\) from the vacuum is stronger still. Weak regular corrections cannot repair this leading signed difference on the same branch. Static finite spatial momentum, lightlike momentum and a critical strong-coupling phase require different analyses. No Newtonian coupling or ball equilibrium follows from this material response.

There is a normalization-independent bound on this failure. Let \(z=\hbar\eta\gamma\omega^2/(4\pi)\). The ratios of predicted stress to measured stress are \(-2z\) in the trace sector and \(z\) in each traceless sector. Consequently \(\max(|1+2z|,|1-z|)\geq1\) for every real \(z\). If shear were used to determine \(\eta\), the predicted scalar stress would be \(-2\) times the measured value. This bound concerns the leading tensor comparison at one frequency. It does not require a UV-to-continuum normalization of either stress or area.
