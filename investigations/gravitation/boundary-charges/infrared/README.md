# The scalar response of an ordered shared frame on the BCC lattice

A single site rotor supplies the relative phase on all eight incident bonds. In its ordered vacuum, a charge-neutral matter excitation changes the gain on distant bonds. At large separation the leading static response falls as \(r^{-7}\). Its integral is finite in three spatial dimensions. The infrared curvature residue vanishes. The frame and the Dirac band also have independently determined, unequal propagation speeds in this regime.

## The microscopic Hamiltonian and its ordered vacuum

In units with conventional lattice half-spacing and \(\hbar\) equal to one, take the four outward tetrahedral ports \(d=(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)\). The primitive cell has material volume 4. The shared-frame version of the native Hamiltonian is
\[
H=\sum_x \frac{L_x^2}{2I}+\sum_{x,d}(1+g C_{x,d})h_{x,d},
\qquad C_{x,d}=\cos(\theta_{x+d}-\theta_x).
\]
Here \(h_{x,d}\) is the unit-gain four-component Wilson bond Hamiltonian with Wilson coefficient \(1/2\), including its share of the onsite counterterm. Both negative-energy bands are filled. Their eigenstates are independent of a uniform positive gain. Translation and tetrahedral symmetry give the energy per undirected bond,
\[
\langle h_{x,d}\rangle=-v,\qquad
v=\tfrac12\langle E(k)\rangle_{\rm BZ}=0.394256013 .
\]
The primitive-zone quadrature uses three independent port phases and fixes the fourth to their negative sum.

To first order in \(g\), the filled sea generates \(-V\sum C_{x,d}\), \(V=gv>0\). Its classical minimum aligns neighboring frames. At alignment the hopping modulation begins at second order in the phase displacement, so this spring is also the Hessian of the clamped sea energy. A common phase translation costs no energy. The finite torus calculation removes only the global mode in total frame charge zero. The harmonic ground state for the remaining modes gives
\[
D(k)=\sum_d4\sin^2(kd/2),\quad
\omega_k=\sqrt{V/I}\sqrt{D(k)},\quad
w=\langle(\Delta_d\theta)^2\rangle
=\frac{\langle\sqrt D\rangle}{8\sqrt{IV}} .
\]
Here \(kd=k\cdot d\). We choose \(g=0.08\) and \(\sqrt{IV}=8\) to work in the weak-angle regime. This sets \(I=2029.13836\). The largest grid gives \(w\simeq0.04336\), \(\langle C\rangle=e^{-w/2}=0.97855611\). The RMS spectral gain \(J_s=[1+2g e^{-w/2}+g^2(1+e^{-2w})/2]^{1/2}=1.07828716\) and coherent propagation gain \(J_m=1+g e^{-w/2}=1.07828449\) retain their native definitions. Numerical results below concern this Gaussian vacuum and the stated probes. Compact-rotor interactions, higher-order sea feedback and the microscopic thermodynamic phase diagram remain outside this calculation.

## A stationary physical matter source

The frame coupling is \(g\,\delta\langle h_{x,d}\rangle C_{x,d}\). The Wilson fermions can produce the axis profile at fixed total number. Choose \(k_\pm=(\pm q/2,2q,0)\). They have equal energies and can share antiperiodic boundary conditions on the primitive torus. Put \(P_\sigma(k)=(1+\sigma h(k)/E(k))/2\). For each internal basis spinor \(s\), add a small weight in the coherent orbital with components \(P_+(k_+)s\) and \(P_+(k_-)s\) on their respective momenta. Remove the analogous negative-band orbital with equal weight. Summing unnormalized orbital projectors over \(s\) gives a legitimate dilute covariance perturbation of the sea. Each added or removed orbital is stationary in its band.

The off-diagonal covariance block \(D_q=P_+(k_+)P_+(k_-)-P_-(k_+)P_-(k_-)\) is traceless. The Fourier amplitude of the number density therefore vanishes. The bond vertex is
\[
h_d(k_0,q)=-\frac{\alpha\cdot d}{4}\sin(k_0d)
+\frac{\beta_D}{8}[\cos(qd/2)-\cos(k_0d)],\qquad k_0=(0,2q,0).
\]
Here \(\beta_D\) is the Wilson mass matrix. For \(q=2\pi/96\), all four \({\rm Re}\,{\rm tr}(h_dD_q)=0.12673203\) per unit occupation amplitude, and \(\|h(k_+)D_q-D_qh(k_-)\|_F<2\times10^{-17}\). The occupation and volume normalization cancels in the gain-to-energy ratio. There is also a uniform energy shift. Momentum sectors separate at linear order. This preparation supplies incident stress in the uniform band. A fully dressed stationary particle–hole state was not assumed.

## Static scalar response

Let \(\delta e\) be the change in bare energy on each of four bonds. The quadratic expansion of the physical source changes the spring by \(\delta V=-g\,\delta e\). Reflection \(\theta\mapsto-\theta\) forbids a one-phonon matrix element of \(C\) in the aligned vacuum. The susceptibility of the four-port average of \(1-(\Delta_d\theta)^2/2\) to a common spring perturbation at bond midpoints is
\[
\chi_2(q)=\frac1{16I^2N}\sum_k
\frac{\big|\sum_d4\sin(kd/2)\sin[(q-k)d/2]\big|^2}
{\omega_k\omega_{q-k}(\omega_k+\omega_{q-k})},
\quad
\chi_2(0)=\frac{\langle\sqrt D\rangle}{32\sqrt I\,V^{3/2}} .
\]
The projection removes uniform phase modes on both internal lines. The material wavevector converts to \(q_p=J_sq\), and energy per proper volume is \(\delta\rho=J_s^3J_m(4/4)\delta e\). Define \(Z=-q_p^2\delta\log J_s/\delta\rho\).

| Sites | Axis \(q\) | \(\chi_2(q)\) | \(Z(q)\), quadratic source and Gaussian RMS meter |
|---:|---:|---:|---:|
| \(12^3\) | 0.52360 | 0.320273 | \(4.37260\times10^{-4}\) |
| \(24^3\) | 0.26180 | 0.337553 | \(1.15213\times10^{-4}\) |
| \(48^3\) | 0.13090 | 0.342098 | \(2.91911\times10^{-5}\) |
| \(96^3\) | 0.06545 | 0.343253 | \(7.32241\times10^{-6}\) |

At \(96^3\) the uniform derivative gives \(\chi_2(0)=0.34364021\). The last lattice doubling reduces \(Z\) by a factor of 3.98654. A diagonal scalar probe gives \(\chi_2=0.342483\) at \(|q|=0.11336\). Finite differences of real-space inhomogeneous spring matrices on \(6^3\) sites independently verify the momentum sum, cosine mean and log-RMS response to a spring change. The maximum relative difference is \(6.75\times10^{-9}\).

### Exact cosine source and receiver in the harmonic state

Let \(X_e=\Delta_e\theta\) and \(G_{ef}(\tau)=\langle X_e(\tau)X_f(0)\rangle\). The connected Gaussian correlation is
\[
\langle\cos(mX_e(\tau))\cos(X_f(0))\rangle_c
=e^{-(m^2+1)w/2}[\cosh(mG_{ef})-1],\qquad |G_{ef}|\le w .
\]
Both \(m=1\) and \(m=2\) enter the RMS price. Define \(a_m=m^2 e^{-(m^2+1)w/2}\) and \(b_m=[\sinh(mw/2)/(mw/2)]^2-1\). Positivity of \(G_{ef}^2\) and the triangle inequality on its Fourier phases give, at every momentum,
\[
|\chi_{m1}(q)-a_m\chi_2(q)|\le a_m b_m\chi_2(0).
\]
All native scalar susceptibilities therefore remain bounded as \(q\to0\). For the native cosine source, \(-\delta\log J_s/\delta e=g[g\chi_{11}+g^2\chi_{21}/4]/J_s^2\). Direct real-space imaginary-time integration of both exact cosine correlations on a \(4^3\) torus places all three tested momenta inside their analytic bounds. The archive gives enclosures of the fully nonlinear-source \(Z(q)\) on the larger grids. Thus \(Z_{\rm stat}=0\) for the complete cosine source and readout in the harmonic vacuum.

With the full cosine load and full RMS readout the Gaussian enclosure is \(2.85597\times10^{-5}\le Z\le2.85705\times10^{-5}\) at \(48^3\) and \(7.16403\times10^{-6}\le Z\le7.16675\times10^{-6}\) at \(96^3\).

### Long-distance transmission and a twisted control

For a site-centered scalar, average all eight incident ports and give the source its factor of four per primitive cell. The long-distance phase propagator is \(G_\theta(r,\tau)=A/(r^2+c_r^2\tau^2)\), \(A=4/(4\pi^2 I c_r)\), \(c_r=2\sqrt{V/I}\). The scalar gain starts as \(1-|\nabla\theta|^2/2\). The absolute static coefficient for the quadratic vertices follows by differentiation and time integration,
\[
\chi_2(r)\sim 2\int_{-\infty}^\infty d\tau\sum_{ij}
[\partial_i\partial_j G_\theta(r,\tau)]^2
=\frac{43\pi A^2}{2c_r}\,r^{-7}.
\]
The cell volume is included in \(A\). The full cosine pair multiplies the leading tail by \(e^{-w}\). For the quadratic vertices the predicted coefficient is 0.34351093. On the \(72^3\) torus, \(r^7\chi_2(r)\) reaches 0.9355, 0.9598 and 0.9798 of the prediction at \(r=12,16,24\). Doubling the imaginary-time integration order changes these results by at most \(1.4\times10^{-7}\) relatively. Shared frames transmit gain changes algebraically, with an infrared-finite integrated scalar response.

A selected uniform twist \(\theta_x=Qx_1+\phi_x\), maintained by winding boundary conditions, restores a one-phonon matrix element. Its harmonic contribution is
\[
\chi_1(q)=\frac{\big|\sum_d\sin(Qd_1)\,2\sin(qd/2)\big|^2}
{4V\sum_d\cos(Qd_1)\,4\sin^2(qd/2)} .
\]
With \(Q=\pi/8\), probes along \(x,y,(x+y)\) give 5.02569, 0 and 2.51284. The derivative in the vertex cancels the Goldstone pole. This control uses a current-carrying background. The aligned vacuum supplies the main result.

## Observer normalization

The ordered expansion gives \(c_r=0.00788512\) for a frame wave and \(c_m=J_m=1.07828449\) for the massless Wilson fermion, in common laboratory units. At leading order the flat continuum contains a free Goldstone and a massless Dirac field. The leading residual interaction involves at least two frame derivatives and fermionic operators and is omitted in the product fixed-point calculation.

Each relativistic vacuum sector \(s\) has flat half-space generator \(K_s=(2\pi/\hbar c_s)\int_{x>0}x\,T^{s}_{00}\,d^3x\) with energy measured in laboratory time. Equal energies placed at the same material distance from the cut have modular slopes in ratio \(c_m/c_r=136.7493\) for frame versus matter. Starting from rest, the sector boosts of rapidity 0.5 give laboratory velocities 0.00364385 and 0.498294. These are continuum boost predictions from the two dispersions. A direct interacting tilted-ball modular calculation remains open. The half-space result follows by vacuum Euclidean rotation in rescaled time \(c_s\tau\). [Casini, Huerta and Myers](https://arxiv.org/abs/1102.0440).

The ratio is parametrically small in the controlled weak-angle regime, \(c_r/c_m=2gv/[J_m\sqrt{IV}]\). Equating these speeds at \(g=0.08\) would require extrapolating to \(\sqrt{IV}\) near 0.06, outside this expansion. Equality in other phases is an independent question. For any finite \(\eta\), the computed scalar residue also rules out \(\eta Z=\pi/\hbar\) in this ordered sector.

Using a single observer defined by matter rods and clocks gives a direct kinematic comparison. For \(v=c_r/2\), the observer sees the matter cone at \(c_m\) in either direction. The measured frame velocities along the boost axis are \((\pm c_r-v)/(1\mp v c_r/c_m^2)\), with magnitudes 0.003943 and 0.011827. Both sectors admit a timelike observer at this velocity. The asymmetry follows from the two laboratory dispersions, with no change of time units between sectors.

## Reproduction

From the workspace root run **python investigations/gravitation/boundary-charges/infrared/frame_response.py**. It needs NumPy, SciPy and threadpoolctl. It regenerates [the numerical archive](frame_response.json), with matter-source checks, finite differences, full cosine integrals, spatial transmission and cone comparisons. The program stops if the cross-checks fail.

