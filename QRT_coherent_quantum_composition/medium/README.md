# A reciprocal quantum orbital produces the common frame

A local spin rotation, an ordinary orbital multiplet and a carrier hopping gate suffice to produce a common matrix acting on *all* transmission directions. Its linearized price, low-energy propagation and clock geometries agree including on shear. The result is a weak-probe, many-flavor material realization. It gives a particularly stringent test of dynamics: a stable gapped orbital responds with a shear sign opposite to that required by positive gravitational entropy. Both conclusions follow from the same physical interaction.

## A microscopic interaction, chosen before the deformation

Use the six unoriented FCC nearest displacements \(b\in\{(1,\pm1,0),(1,0,\pm1),(0,1,\pm1)\}/\sqrt2\). Material unit lengths in these coordinates fix the translations. A carrier has orbital and spin indices with \(\Gamma_j=\tau_x\otimes\sigma_j\) and \(\Gamma_0=\tau_z\otimes I\). Write \(\Gamma(v)=v_j\Gamma_j\). An unpolarized port in direction \(b\) has hopping block \(ig\Gamma(b)\); the sign convention on directed edges is chosen to give a positive sine dispersion.

At each station an additional quantum relationship has seven internal states. They can be realized on the logical subspace \(|a_L\rangle=|a\rangle_A|a\rangle_E\) of a local dimer; levels outside the paired subspace can have an ordinary excitation penalty. \(P_a=|a_L\rangle\langle a_L|\). One orbital is transparent. Each of the other six represents an equivalent scattering axis \(u_a\) in the FCC orbit. Passage through this path brackets the spin-dependent hop by the *same physical involution on either side*, \(J_0=I\), \(J_a=I\otimes \sigma(u_a)\). Such conditional rotations act coherently and reversibly. Pauli multiplication, not a desired metric, gives

\[
 J_a\Gamma(b)J_a^\dagger=\Gamma(R_a b),\qquad
 R_0=I,\qquad R_a=2u_a u_a^\mathsf T-I.
\]

The native molecule mixes the states with \(H_o=\Delta(I-|+\rangle\langle+|)\), \(|+\rangle=7^{-1/2}\sum_a |a_L\rangle\). Its populations are not conserved selectors. The additional hopping path reads this orbital without dephasing it. Take \(N\) molecular copies and \(N\) itinerant flavors on each station and set \(\bar P_{xa}=N^{-1}\sum_\nu P_{xa}^{(\nu)}\). With \(K_{xb,\nu}(U)\) the Hermitian fermion bilinear of a directed hop with forward orbital matrix \(igU\) and its Hermitian conjugate, the microscopic terms are

\[
 \sum_{xb\nu}K_{xb,\nu}(\Gamma(b))+
 \frac{\lambda}{2}\sum_{xb\nu a}(\bar P_{xa}+\bar P_{x+b,a})
 K_{xb,\nu}(J_a\Gamma(b)J_a^\dagger)
 +\sum_{x\nu}\big[H_o^{x\nu}+m\,c_{x\nu}^\dagger\Gamma_0c_{x\nu}\big].
\]

These are finite-range spatial interactions. Parallel screening paths in an aperture couple to the mean orbital occupancy; the \(1/N\) scaling keeps the interaction extensive for large flavor number. This is a specified material law, with no imposed evolution equation for its internal directions. Removing the common orbital, projecting along unrelated spin axes on arrival, or allowing independent internal rotations on each bond changes it. The three original spatial translations, the local Clifford operators and the orbital transition amplitudes are microscopic inputs.

At fixed finite spatial regulator this is a bounded quantum mean-field problem in flavor space. For factorized, exchangeable copies and bounded observation time, the limiting reduced equations replace flavor averages by their expectations. One justification is to regard an entire regulated array as one copy; its pair interaction is bounded and has coefficient \(1/N\). In the equations for \(j\)-copy marginals the omitted repeated-copy terms then have norm \(O(j^2/N)\). Iterating the bounded hierarchy on short time intervals and continuing gives the factorized solution for each fixed \(j,t\). The estimate is not uniform in the spatial volume, indefinitely long times, or probe fraction. In this limit a factorized molecule/carrier reference remains a product between its two kinds of subsystems, evolving in each other's mean fields. The microscopic dimer can itself be entangled across \(A,E\). [Quantum mean-field hierarchy](https://doi.org/10.1103/RevModPhys.52.569)

In the homogeneous sector, let \(p_a=\langle P_a\rangle\). Variation of the displayed Hamiltonian gives the simultaneous equations

\[
 F=I+\lambda\sum_a p_aR_a,\qquad q_b=g F b,\qquad
 H_c(k)=\Gamma(Fs(k))+m\Gamma_0,\qquad
 s(k)=2g\sum_b b\sin(k\cdot b),
\]
\[
 i\partial_t\varrho_o=[H_o+\lambda\sum_a k_aP_a,\varrho_o],
 \qquad k_a=\langle c^\dagger\Gamma(R_as)c\rangle_{\rm band},\qquad
 i\partial_t C(k)=[H_c(k),C(k)] .
\]

Here \(k_a\) is per flavor and station and the momentum sum is normalized over the material Brillouin zone. The last two equations exhibit recoil. The force on the orbital is the actual carrier kinetic expectation, fixed by differentiating the interaction that carries the particles. No feedback law based on a metric readout, a specified matter stress, or an entropy is supplied. The common \(F\) results because the *same conditional spin operation is applied to different bare port operators*. The underlying unital map preserves Hermiticity and positivity (the extra path normalized by its scalar weight); it need not be an algebra automorphism or a spatially varying unitary gauge transformation. The conditional operations preserve inner products on the joint supported Hilbert space. Their projection changes \(\{\Gamma(Fb),\Gamma(Fb')\}\) and therefore the propagating geometry.

## Vacuum organization and a physical matter source

Take the negative band filled at a fixed fermion number, with a positive gap \(m\). In a uniform Hartree reference diagonalize \(H_o+\lambda\operatorname{diag}k_a\) to select the molecular ground state. Refill the negative band with its resulting \(F\), and iterate. At zero coupling the vacuum is a nondegenerate molecular product and filled sea at a finite regulator. For sufficiently weak coupling the symmetric homogeneous branch continues by ordinary gapped perturbation theory. Cubic symmetry enforces \(p_1=\cdots=p_6\) and \(F=fI\) on that branch. The numerical calculation checks the self-consistent branch and its molecular excitation gaps. It does not certify the full nonperturbative thermodynamic phase diagram. Possible spatially nonuniform instabilities outside the weak branch and finite-flavor lifetimes require separate controls.

For the archived parameters \(g=100,\lambda=0.001,\Delta=1,m=0.020\), a symmetric 1,000-point momentum quadrature of the sea gives \(p_0=0.58290319\), \(p_a=0.06951613\) for the six nontransparent orbitals. This is a finite-cutoff material calculation. Completing the Brillouin-zone integral to arbitrary precision is not needed for the structural identities or the sign test. The two different molecular gaps are \(0.70968\) and \(1.27082\). Scalar and spin-two response scales are physically distinct.

Drive **only the carriers** by a weak directional current pulse with vertex \((u\cdot s)\Gamma(u)\). It consists of existing hopping bilinears with physically chosen orbital weights; it is switched off before the response experiment. The two independent drive phases can produce a vacuum/particle–hole coherence of either sign. Six real axes \(x,y,z,(x+y)/\sqrt2,(x+z)/\sqrt2,(y+z)/\sqrt2\) are available. A smooth envelope chooses a narrow timelike band; the reported coefficients use the standard local plane-wave shell in the rest frame, rather than evolving finite-duration preparation apparatus. With \(p=f s\), \(E=\omega/2\), and \(|p|^2=E^2-m^2\), the spin trace is

\[
 \operatorname{Re}\operatorname{tr}[P_-\Gamma(a)P_+\Gamma(b)]
      =2[a\cdot b-(p\cdot a)(p\cdot b)/E^2].
\]

The script integrates this formula with the native current source, independently obtaining the symmetric carrier stress \(T\) from \(f\,\operatorname{sym}\,\delta\langle c^\dagger\Gamma_i s_j c\rangle\) and the forces \(\delta k_a\) from the orbital vertices. This \(T\) is the kinetic stress of the infrared quasirelativistic matter about the homogeneous reference, in the source convention common to both branches; the shell population and \((|p|/f)^2\) have been divided out. Its relation to the *incoming* force is \(\delta k_a^{\rm in}=(R_a:T)/f\). The scalar and all five traceless stresses are independent at the three frequencies checked. The calculation does not define a microscopic covariant total stress tensor for the gapped material. The orbital Hamiltonian, finite lattice and interaction stress corrections preclude assuming exact relativistic modular covariance for the complete material.

If \(|0\rangle,|r\rangle\) diagonalize the reference molecular Hamiltonian and \(\Delta_r=E_r-E_0>0\), put \(z_{ar}=\langle0|P_a|r\rangle\) in the real basis. Its retarded susceptibility is

\[
 \chi_{ab}(\omega)=\sum_{r>0}
 \frac{2\Delta_r z_{ar}z_{br}}{(\omega+i0)^2-\Delta_r^2}.
\]

The two powers of \(\lambda\) have distinct origins:
\[
 \delta p=\lambda\chi\,\delta k^{\rm in}+\cdots,\qquad
 \delta F=\lambda\sum_a\delta p_aR_a .
\]
With the self-consistent background retained, this is the leading nonzero response to the **incoming** carrier coherence. The exact linear Hartree equations would replace \(\delta k^{\rm in}\) by \(\delta k^{\rm in}+\lambda\chi_{\rm band}\delta p\). Thus the omitted relative feedback is \(O(\lambda^2\|\chi\chi_{\rm band}\|)\) when small away from resonances; the causal continuum band has a particle–hole cut. A claim arbitrarily near a collective pole would require solving the full frequency-dependent coupled problem. Choice of returning an undisturbed medium in a price test does not turn this force off during the physical preparation.

A release check starts with a matter coherence oscillating as \(\cos\omega t\), the source off after \(t=0\), and no independent molecular displacement or velocity. For each native molecular mode the population response per unit \(\lambda\) contains
\[
 \frac{-2\Delta_r(z_r\cdot\delta k^{\rm in})}{\Delta_r^2-\omega^2}
       [\cos\omega t-\cos\Delta_r t]\,z_r .
\]
The free molecular ringing is fixed by the physical initial conditions. This is an autonomous response of the original Hamiltonian. A direct integration gives a nonzero largest population change per \(\lambda\) of \(0.13924\), with maximum discrepancy \(5.1\,10^{-11}\) from the convolution. The sustained monochromatic response refers to the Fourier component at \(\omega\); it does not discard the ringing in a time-domain initial-value problem.

## Common acquisition, pole and clock tensors

On an isolated homogeneous port the forward hopping is \(ig\Gamma(Fb)\), a positive scalar \(g|Fb|\) times a spin-orbital unitary. Its ancillary-assisted Bell-generation rate per charged bond time is \(\beta_* g|Fb|\) in the account with fast free local orbital control, with an orientation-independent \(\beta_*>0\). The proof needs no numerical value for \(\beta_*\): unitary equivalence at the terminals and the rescaling of Hamiltonian time give the relative rates. The canonical hopping gate is entangling and has finite capacity in finite local dimension. With summed active bond times and buffered inter-terminal Bell demands, the shortest-path converse follows by integrating the cut-inventory bound over level sets of terminal distance, and swapping attains it. A direct nearest link is strictly optimal near the reference. The normalized price along \(b\) is therefore \(f/|Fb|\). This price uses the full gate actually experienced by the dilute carrier probes. Access to independently freeze or reprogram molecular orbitals during purchasing gives a different service. [Earlier operational price proof](../../QRT_acquisition_yield/transport/README.md)

For a stationary homogeneous preparation these are sustainable long-run prices in the limiting medium. The probe fraction must vanish, with a controlled return of the molecular state; a single finite reservoir cannot serve a finite-density extraction forever at this price. A retarded perturbation of the reference is nonstationary. Its *local* time-resolved Bell rate refers to dilute probes on identically prepared copies, or to fast local adjustment of the capacity protocol on a slowly changing medium. In that approximation the attainable integrated rate on a given link is \(\int \beta_*g|F(t)b|\,dt\). It does not identify an arbitrary long-time average of prices with the instantaneous inverse of a time-dependent rate. Access to state-preserving, unlimited-time, single-copy prices for a freely decohering finite-flavor material has not been shown.

The true Clifford dispersion has unitary spectral evolution and sharp projectors on a homogeneous stationary band in the mean-field limit:
\[
 E_\pm(k)=\pm\sqrt{m^2+|Fs(k)|^2}.
\]
Finite-flavor scattering or fast source changes can broaden modes. At a chosen node the long-wavelength velocity matrix is \(4gF\), since \(\sum_b bb^\mathsf T=2I\). Other lattice nodes do not change this local result. In the vacuum-normalized time coordinate the metric derived from the massless pole is \(G_{\rm pole}=f^2(F^\mathsf T F)^{-1}\). For any perturbed molecular population, price and pole give, independently,
\[
 b^\mathsf T h_{\rm price}b=-2\,b^\mathsf T\delta F\,b/f,
 \qquad h_{\rm pole}=-2\operatorname{sym}\delta F/f .
\]
The six priced squared lengths determine \(h\) uniquely. Hence
\[
 h_{\rm price}=h_{\rm pole}=h,\qquad
 \delta g_b/g_b=-b^\mathsf T h b/2,\qquad
 \delta d_b=-(I-bb^\mathsf T)hb/2 .
\]
Here \(g_b=g|Fb|\), \(d_b=Fb/|Fb|\). The individual-direction identity uses the symmetric orbit in this model; a common infinitesimal internal rotation would have no metric effect. The preparation has supplied no \(h\). The result comes from applying the fixed physical conjugation channel to different carrier operators, then computing both operational readings.

A massive clock band with separately measured rest gap \(\mu\) has proper-phase rate \([E(k)-k\cdot v]/\mu\), \(v=\nabla_k E\). The solver reconstructs a Gram from that clock alone by solving \(1-([E-k\cdot v]/\mu)^2=(v/4gf)^\mathsf T G_{\rm clock}(v/4gf)\) on ten oblique velocities. It repeats with gaps \(0.81\) and \(1.31\). The pole estimator instead diagonalizes the massless Hamiltonian at six wave vectors; the price estimator polarizes six inverse-gain lengths. All source signs are fixed by the incoming matter pulse.

At \(\omega=0.12\), the tests include the isotropic combination, two diagonal traceless combinations, three independent shears and a signed mixture. At material wave number \(0.0015\) the maximum component errors relative to \(h/\lambda^2\) across those seven inputs were \(4.3\,10^{-11}\) for prices, \(2.7\,10^{-7}\) for the pole, and \(2.5\,10^{-7}\) for either clock. The powers of \(\lambda\) are stripped from *all* numerical directions for numerical conditioning. The error figures measure differentiation and band-dispersion errors on the local frozen symbol; they do not bound adiabatic, many-flavor, finite-capacity-code, or weak-feedback errors. A dynamical clock reading along a moving congruence requires a slowly varying texture on the interrogation scale, in particular \(\omega,\Delta_{\rm ringing}\ll E_{\rm probe}\ll\) the carrier bandwidth for a run retaining molecular ringing. One can also spectrally isolate the slow component. The archive varies wavelength in the frozen-symbol readout rather than propagating a time-resolved clock through every transient.

There is an exact nonlinear qualification often missed in an affine argument. Put \(A=F^\mathsf T F/f^2\), \(b\) unit. The squared price is \(1/(b^\mathsf T A b)\), whereas the squared pole length in the same direction is \(b^\mathsf T A^{-1}b\). Cauchy–Schwarz makes the latter larger, with equality precisely for an eigendirection. All six agree at finite strain only when \(A\) is scalar in this FCC construction. Their small-strain difference starts with \(\|(I-bb^\mathsf T)(A-I)b\|^2\). A separate, truly stationary self-consistency check loads particle and hole occupations \(0.4(\hat s\cdot (x+z)/\sqrt2)^2\) in the bands and solves for the molecular ground state. The selected charge density remains unchanged, and the orbital populations become anisotropic. The two squared readings differ by \(6.22\,10^{-10}\) on four edges, and agree on eigendirections. This is a weak finite deformation selected by a stationary many-flavor occupation distribution. Its preparation is a change of matter occupation, not a two-sided infinitesimal pure-vacuum completion test. The stationary state can be described as an adiabatically loaded Hartree ensemble; the numerical computation solves its steady equations rather than simulating the loading protocol.

## What the statistical measurement selects

The joint quantum dimer has Schmidt **probabilities \(p_a\)**. For an unrestricted pair of endpoint banks with a known molecular labeling, the state carries \(S_o=-\sum_a p_a\log p_a\) extractable nats per copy at the pure reference. A nondemolition readout of the labeled joint occupations distinguishes all six independent frame tangents: on \(\sum_a\delta p_a=0\), the map \(\delta p\mapsto\sum_a\delta p_aR_a\) into symmetric matrices is injective, as the six quadratic forms in the FCC directions are independent and their sum fixes the trace. At the cubic reference five shear directions can change the joint occupation record while leaving its *scalar entropy* stationary. Sorting a spectrum without the physical orbital labels would also discard directional information. Real coherent spin routes associate each label to its port operator. This is statistical selection of coherent response within this material. It does not establish that an arbitrary state spectrum or a terminal price table determines the controlled implementations in other systems.

The stated dimer information is neither the Dirac matter receiver's modular Hamiltonian nor an area density on a null screen. In particular at \(\omega=0.12\) a pure \(xz\) matter drive produced \(T_{xz}=0.2149102\), \(h_{xz}/\lambda^2=+0.1896200\), and molecular entropy slope zero to numerical accuracy. For the two tilted null directions the common local optical area slopes per \(\lambda^2\) are \(-0.0948100,+0.0948100\). In the homogeneous time-dependent, geometric-optics limit the connecting vectors of the initially parallel, equal-momentum null pencil are spatial translations; transverse covariant momenta stay perpendicular to those vectors. Their Gram is the common metric on the translations. An affine-event shift multiplies zero reference expansion. Thus this particular optical-area conclusion is justified at first order without identifying Eulerian equal-time areas on an arbitrary moving screen. Spatially varying beams, caustics, detector-algebra motion and the actual completion of that null receiver are different questions.

## Held-out stress test

Let \({\cal R}\delta p=\sum_a R_a\delta p_a\). On the incoming relativistic carrier sector the pressure compliance is
\[
 h=-\frac{2\lambda^2}{f^2}{\cal R}\chi(\omega){\cal R}^{*}T+\cdots .
\]
Below the first molecular transition, \(-\chi\) is positive, strictly so on the independent biased occupations. The scaled stress-to-strain map consequently has six positive eigenvalues. At \(\omega=0.12\) the diagonal traceless eigenvalue is \(+0.44116\), the off-diagonal value \(+0.88232\), and the scalar value \(+7.51699\), in units of \(h/\lambda^2\) per shell stress. All remain positive at \(0.06\) and \(0.24\); their values change dispersively with the two material gaps. The degeneracies follow from cubic symmetry. No gravitational normalization entered any of these eigenvalues.

In contrast the proposed timelike law for any single finite \(\eta\) requires
\[
 h=\frac{4\pi}{\hbar\eta\omega^2}
    [(\operatorname{tr}T)I/2-T].
\]
It has opposite trace and traceless signs. For positive \(\eta\), \(T_{xz}>0\) requires \(h_{xz}<0\) and opposite tilted signs from those actually calculated. Even a negative fitted coefficient cannot fix both sectors. The magnitude and frequency also have no universal \(1/\omega^2\) law here. This is a leading weak-coupling sign test using the independent *carrier* stress and the candidate relativistic null modular formula. It requires neither fitting \(\eta\) nor substituting the dimer entropy for the matter modular response. It does not compute the full interacting matter-plus-orbital modular logarithm, or prove the exact continuum modular formula for this nonrelativistic material. Rather, already in the controlled carrier limit this proposed physical mechanism fails a necessary signed tensor comparison. Coupling to a passive gapped coordinate by the same conjugate stress that reads its deformation gives a positive compliance; altering numerical orbital energies cannot convert it to the required indefinite map throughout this subgap regime.

The statistically determined common frame therefore has real first-order optical and clock consequences, produced by a propagating matter preparation and reciprocal dynamics. Its dynamic normalization is an ordinary material susceptibility. A native microscopic mechanism relating the *actual null receiver's* completion to an independently common optical area and producing the required tensor response is still open. [Numerical code](orbital.py) · [Complete numerical records](orbital.json)
