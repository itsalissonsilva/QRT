# Fixed volume from memory capacity and area from accessible transport

A bulk quantum memory and a directional aperture make separate predictions in a thermal sector of a common propagation geometry. Optimizing the bulk memory at fixed information and energy sets a **minimum proper volume**. An independently calibrated receiver counts incoming entropy at a rate proportional to its **proper area**, including under shear. In a slowly varying ultrastatic geometry the two operations can be combined on a curved ball. This gives a statistical fixed-volume curvature response for that particular receiver task. The predicted area coefficient goes to zero in the vacuum limit.

## A resource frontier selects volume

Consider a resolved untilted, massless fermionic cone in three dimensions. A clock fixes its frequency scale. Let \(E(k)=|Fk|\) in calibrated speed-one units, where the columns of \(F\) are measured from the actual transmission generators. Here \(F\) is invertible, each component of \(k\) refers to a material coordinate, and \(g^{-1}=F^T F\) is reconstructed independently from six dispersion readings. The reference geometry can come from the common-frame constructions in the preceding investigation. Finite anisotropic deformations there give the optical Gram exactly within the protected band and the inverse-gain rod Gram to first order. Spatially isotropic gains avoid their finite-strain discrepancy. [Common-frame construction and limits](../../QRT_coherent_quantum_composition/current.md)

Use a large periodic cavity, a clock temperature \(T\) and zero chemical potential. Energies are excitation energies above the independently measured ground level of each specimen. The number of positive-energy species, including any accessible particle or hole branches, is \(g_d\). The storage account has noiseless mode access, enough time to address the permitted energy and charge sectors, and a mean stored-energy budget. With \(k_B=\hbar=c_{\rm ref}=1\), direct state counting gives

\[
\log Z=g_d V_{\rm mat}\!\int\!\frac{d^3k}{(2\pi)^3}\log(1+e^{-\beta|Fk|})
 = a_F V\beta^{-3},\qquad
a_F=\frac{7\pi^2g_d}{720},\qquad V=\frac{V_{\rm mat}}{|\det F|}.
\]

The last equality for \(V\) also follows from the independently reconstructed Gram. Changing variables \(p=Fk\) in the integral explains the agreement. A microscopic relationship count was never assigned a volume. Boundary, ultraviolet, mass, extra-band and finite-size effects can alter the formula. In an ultrastatic smooth texture the leading local density of states replaces \(V\) here by \(\int_B \sqrt{\det g}\,d^3x\). This requires \(1/T\) to lie well above the microscopic cutoff in length and well below the curvature and aperture scales.

For any stored state \(\rho\), relative entropy makes \(S(\rho)\leq\beta E+\log Z\). Equality holds at the Gibbs state. Differentiation gives \(E=3a_FVT^4,\ S=4a_FVT^3\). A reliably stored maximally mixed logical register of dimension \(\exp I\) needs entropy capacity at least \(I\) nats when its purification is preserved. Conversely the typical occupation subspace of repeated Gibbs preparations attains that logarithmic dimension per specimen, at the specified mean energy up to a subextensive window. An arbitrary isometry into the accessible typical subspace and its inverse give storage and retrieval. Only logarithmic dimension per independent specimen enters; coding copies do not multiply the spatial density. Exact superselection rules require working inside accessible sectors; neutral particle–hole pairing or projection onto a typical conserved total charge can retain the bulk rate when the entropy loss is subextensive. Restricted gates or stricter per-codeword energy bounds require a new attainability analysis. [Quantum compression theorem](https://doi.org/10.1103/PhysRevA.51.2738)

Consequently a family of such memories capable of storing \(I\) at mean energy at most \(E\) obeys

\[
  V\ \geq\ V_{\min}(I,E)=\frac{27 I^4}{256\,a_F E^3}.
\]

Varying a physically adjustable cavity boundary allows this optimum in the continuum, large-volume limit. This answers three distinct fixed-volume questions.

* A geometrical comparison can move the boundary until rod and cone readings give equal volumes.
* A physical optimization can move it until the same energy and information budgets are just saturated. At equal budgets the optimized specimens have equal volume. On a two-sided differentiable family feasible at the saturated reference the first-order volume change vanishes, since \(V_\min\) is a lower bound. A nonsaturating protocol has slack.
* Free evolution with an exchanging medium need not preserve either the excitation energy in this sector or its efficient memory capacity. No general volume conservation follows. Energy changes associated with preparing the underlying medium, erasing information or moving an aperture must be accounted for separately.

At a finite regulator the exact identity between a reference \(\tau_0\) in equilibrium and an arbitrary \(\rho'\), with both partition functions evaluated at the same \(\beta\), is
\[
\log Z'-\log Z_0=\Delta S-\beta\Delta E+D(\rho'\Vert\tau').
\]
The energies refer to the respective Hamiltonians, and the identity applies on a common Hilbert space or with a specified changing-mode embedding. It shows why a reversible iso-energy comparison out of an efficient reference can keep volume fixed to first order. If \(\Delta S=\Delta E=0\), a positive relative-entropy cost permits larger volume at higher order in the leading bulk theory. A finite five-mode unitary/spectral-change experiment verifies the identity directly. It does not assume that the example's energy change vanishes. Maximum entropy at fixed energy alone grows with volume and cannot select a finite unconstrained container.

## A separate aperture measures the cofactor of the frame

An open, unit-transmission aperture accepts modes with positive group velocity through it. In a stationary scattering basis, wave packets during a long fixed clock interval \(\Delta t\) have phase-space count \(g_d A_{\rm mat}\Delta t\,(v(k)\cdot n)_+\,d^3k/(2\pi)^3\), where \(n\) is the unit material normal and \(v=F^T\widehat p\). A large aperture suppresses diffraction and the time resolution must separate successive incoming modes. In the thermodynamic, ballistic limit each incoming Gibbs mode carries entropy \(s(f)=-f\log f-(1-f)\log(1-f)\), \(f=(1+e^{|p|/T})^{-1}\). One may define the modes as long scattering packets narrow in energy and then take the packet and time-resolution limits. This is the one-way traffic of a thermal stream; the net flux between equal reservoirs is zero. [Quantum entropy flow in propagation channels](https://doi.org/10.1088/0305-4470/16/10/012)

For a compatible iid source of these incoming modes and independent receiver memory, with a reference purifying the source, the state-merging cost in nats is their conditional entropy, hence their ordinary entropy. All incoming reference correlations of this source must be preserved. Which system owns the purifier matters. If the receiving laboratory holds the full purifications, the same mode occupations can instead give a negative conditional entropy and an entanglement yield. A large physical receiver containing other observable fields can have a different completion problem.

The change of variables and the hemisphere integral \(\int d\Omega (\widehat p\cdot n)_+=\pi\) give
\[
 \frac{C_{\rm in}}{\Delta t}=
 \frac{s_{\rm bulk}(T)}4\,
 A_{\rm mat}\frac{|Fn|}{|\det F|}
 =\frac{s_{\rm bulk}(T)}4\,A_{\rm proper},\qquad
 s_{\rm bulk}(T)=4a_F T^3.
\]
The flux coefficient can be measured by flat thermometry and bulk compression without measuring a deformed surface. The determinant and the projected velocity are independent factors of the actual counting integral. Their product equals the geometric area factor \(\sqrt{\det g}\sqrt{n^Tg^{-1}n}\). This result is local for an ultrastatic equilibrium preparation at uniform physical temperature. Varying the clock lapse can alter the locally measured temperature. Repeated crossings must be handled using the actual channel histories; summing both orientations of an interior interface would double-count resources in a global exterior account.

For \(g=I+h\) define \(X\) through \(\delta C_{\rm in}(n)/(\eta_\Delta A_0)=n^TXn\) at fixed temperature and fixed material aperture, with \(\eta_\Delta=\Delta t\,s_{\rm bulk}/4\). Then
\[
 X=\tfrac12[(\mathrm{tr}\,h)I-h],\qquad h=X_0-2X_2 .
\]
Here \(X_0=(\mathrm{tr}\,X)I/3\), and \(X_2\) is traceless. The inverse relation has scalar-to-traceless gain ratio \(-1/2\). The sign comes from counting the transverse channels and the area per crossing in three spatial dimensions. This cross-observable response is compatible with positive thermal susceptibilities. To use it for gravity one would still have to show that \(X\) is sourced by the physical null-vacuum modular stress, at the specified frequency and with a state-independent normalization. Thermal occupations, cavity energy storage and the mode-selection boundary alone give no such Ward identity or \(1/\omega^2\) law.

## Numerical test on independent orientations

The test uses a fixed family of previously studied physical spin operations. An incident port with bare matrix \(i\Gamma(b)\) has a direct path and a second path bracketed by one of seven orbital-controlled spin rotations. One is transparent and the other six have \(R_a=2u_au_a^T-I\) for FCC axes \(u_a\). For the selected flavor-mean or protected preparations the actual port vectors are \(q_b=b+\lambda\sum_a p_a R_a b\), where \(R_0=I\). The conditional matrices stay fixed throughout, with \(\lambda=0.4\) for this thermal control. Three homogeneous populations are prepared independently of the detector. For a stationary realization, store the labels in conserved occupation registers and let the hop read them nondestructively, with many copies per port. This holds the prepared frame during interrogation. The original mobile orbital with a mixing Hamiltonian would instead require its self-consistent stationary populations or a suitable time-scale separation. The medium's autonomous response to creating a thermal pulse has not been simulated here. The limiting generator \(\sum_b \Gamma(q_b) b\cdot k/2\) follows from its native hopping. Separate six-direction band energies reconstruct the inverse Gram. [Operational derivation of the port algebra](../../QRT_coherent_quantum_composition/medium/README.md)

We summed the actual energy and group velocity in a periodic material box with antiperiodic momentum offsets and a cube cutoff, across nine material normals and the three stationary settings. The aperture receives no per-orientation calibration. At grids \(28^3,56^3,112^3\), the largest relative errors in the predicted directional flux over all settings were \(0.04246,0.01102,0.00280\). The hard positive-velocity selection converges more slowly than the bulk state count. On the largest grid the inferred calorimetric volume agreed with the dispersion volume within \(3.4\times10^{-5}\) across the settings. For the loaded setting, the measured dispersion volume per material volume was \(0.80915\); in the redistributed setting it was \(1.00481\). These values refer to the thermal continuum cone in finite boxes; an all-band finite-spacing lattice and finite-aperture diffraction are additional corrections. [Numerical protocol](aperture.py) · [All numerical data](aperture.json)

## A geodesic ball with a statistical boundary criterion

Make the six nontransparent populations equal and prepare a small spherically symmetric change of the transparent population. Use an ordinary Gaussian orbital bias \(s\,u(r)\), \(u=e^{-r^2/(2L^2)}\), with baseline statistical odds one to three. The transparent fraction is \(p_0=(1+3e^{-s u})^{-1}\). For fixed microscopic rotations the isotropic band speed follows from the actual orbital mixture,
\[
 J(r)=1+\lambda[p_0-(1-p_0)/3],\qquad
 |q_b|=J,\qquad g_{ij}=J^{-2}\delta_{ij}.
\]
This is a prepared static medium, with the propagation phase held stationary over interrogation. Both the locally priced simplices and optical distances measure this isotropic Gram at the level of the controlled port limit. A weak tagged, thermally occupied cone supplies statistical readings without changing the background appreciably. For the radial loading, coordinate spheres centered at the origin are geodesic spheres on the smooth branch. One can adjust the radius of the receiver while keeping the source profile fixed.

At each trial material radius the code computes the total occupied entropy and energy by direct integration over material momenta and material coordinates, using \(E(r,k)=J(r)|k|\). It chooses the radius at which the **original stored entropy budget** is recovered. Energy is checked after this selection. At uniform \(T\), \(E/S=3T/4\) for the ideal continuum gas. The two budgets are therefore thermodynamically linked, and the flux and geometric comparisons are independent of the radius-selection data. The incoming flux at the selected radius uses the physical velocity \(J(r)\widehat k\). The comparator is the area \(4\pi r^2/J(r)^2\) assembled from the independent local rods.

At a flat reference of proper radius \(R\), \(\dot J=\lambda u/4\), \(\dot R^{(3)}=4\nabla^2\dot J\), and \(w_B=(R^2-r^2)/(2R)\). Thus the separate, linearized curvature prediction for the **actual thermal aperture information** is
\[
 \frac{\dot C_{\rm in}}{\eta_\Delta}=
 \dot A\big|_V=-\frac12\int_B w_B\,\dot R^{(3)}\,d^3x.
\]
The code checks this prediction with a released-band local density of states and numerical central differences of the occupied-mode sums, a boundary chosen by the accessible entropy budget, and an independent integral of the analytic Laplacian of the prepared profile. The finite-aperture test is a leading phase-space calculation with \(R=60,\ L=47,\ T=0.8\). In area units the curvature prediction was \(1673.8434\). Reducing the drive step from \(0.08\) to \(0.01\) brought the flux slope from \(1673.3618\) to \(1673.8359\). The finest relative difference was \(4.5\times10^{-6}\); halving the step reduced it by a factor of four. This is convergence of the numerical derivative within the leading theory. A full interacting curved-region density matrix, vacuum entanglement, wave corrections, diffraction and storage backreaction are outside this calculation. Subleading curvature-dependent spectral terms would modify both statistical readouts. This experiment associates a statistical response with curvature through an actual fixed-volume resource comparison. It has a timelike aperture, finite temperature and a chosen clock window. It does not measure the vacuum modular Hamiltonian of a diamond.

## Native loss of a directional excess and its second variation

Angular equilibrium underlying the aperture result has a direct test. Within each energy shell let one of the physically interchangeable pairs of directional modes undergo a fermionic SWAP during independent Poisson events of rate \(\nu/r\) per unordered pair of \(r\) modes. The channel is random unitary; which swap occurred is discarded by this observer. It preserves particle number and energy. In the diagonal occupation sector its generator gives exactly
\[
  \partial_t\langle n_i\rangle=-\nu(\langle n_i\rangle-\bar n).
\]
On each fixed occupation-number shell the process is irreducible on the bit strings, with uniform stationary distribution. It need not equilibrate radial occupation or erase arbitrary quantum coherences. Rate \(\nu\) can be measured from actual routing events. A continuously arriving probe samples the state just after redistribution, in a short outgoing ballistic segment. This process is an explicit physical rule in mode space; local microscopic collisions would need their own derivation of its angular rates.

For a small quadrupolar occupation bias \(\delta f(E,u)=b(E)u^TQ u\), \(\mathrm{tr}\,Q=0\), the aperture entropy excess to first order acquires the factor \(e^{-\nu t}\). The normalized angular factor is
\[
 \frac1\pi\int_{S^2}(u\cdot n)_+\, u^TQ u\,d\Omega=\frac14\,n^TQn .
\]
Both follow from the actual mode permutation and hemisphere acceptance. Gradients of the entropy of a product receiver at the reference depend only on the single-mode occupations, so correlations formed at first order pose no factorization assumption for this derivative. For this source the global energy and entropy have zero first derivative. The regional flux excess can nevertheless have either sign while the cone is stationary. This is a material diagnostic with its own independently calibrated time law.

On a reference iid shell of occupation \(f\), prepare a product perturbation with initial mode slopes \(b_i,\ \sum b_i=0\). In the diagonal state basis the tangent has likelihood score \(\sum_i (n_i-f)b_i/[f(1-f)]\). It is an eigenfunction of the swap generator with eigenvalue \(-\nu\). The relative-entropy Hessian, which equals the commuting Bogoliubov–Kubo–Mori cost, is consequently \(e^{-2\nu t}\sum_i b_i^2/[f(1-f)]\). The full 256-state probability process for eight degenerate directions verifies both laws. At the independently set \(\nu=0.73,\ t=1\) the tilted entropy slopes are \(+0.24775,-0.24775\), \(0.48191\) of the initial magnitude; the quadratic cost is \(0.23224\) of its initial value. Keeping the routing record permits reversal. Genuine irreversibility here concerns the specified discarded records, not a reversible optical shear by itself. The vacuum limit \(f\to0\) is singular for this Hessian.

The bulk optimization, aperture contraction, radial curvature response and relaxation arise without prescribing a gravitational force. Their finite thermal coefficient \(\eta_\Delta\) scales as \(\Delta t\,T^3\). It vanishes for an empty incoming sector at zero temperature. No finite area coefficient of a Lorentzian null vacuum, conserved full-stress response, physical sewing across null cuts or gravitational equilibrium phase follows by taking that limit.

There is no positive-temperature singularity of the ideal cone partition function in this regime. Changing \(T\) changes the transport coefficient smoothly. Angular mixing restores an equilibrated state within the same thermal regime. Neither change establishes a thermodynamic transition to a gravitational phase.
