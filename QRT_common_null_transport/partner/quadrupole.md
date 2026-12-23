# An energy quadrupole from mirror-symmetric relationships

The two-mode construction has nonzero optical and completion responses but no response of its original symmetric local energy. A mirror-symmetric elementary relationship produces one additional constructive result: ordinary energy, weighted with the physical distance from a cut, has the same *whole source-profile dependence* as the modular response. The proportionality constant is a separate, spectroscopically identifiable parameter.

## A physical three-end relationship

On each BCC port orientation \(e\), replace a two-ended relationship by an independent three-ended oscillator group centered at each station \(x\). Its middle oscillator is \(a\), its tips \(b_\pm\) are located at \(x\pm a_{\rm lat}e\). Write \(b_s=(b_++b_-)/\sqrt2\). The **original Hamiltonian**, applicable before applying the matter bias and when measuring the physical clock, is
\[
 H=\omega_a n_a+\omega_b(n_++n_-)+\gamma(ab_s+a^\dagger b_s^\dagger).
\]
A central matter endpoint detuning \(-s f_{xe}n_a\) prepares the ground state. Put \(\bar\omega=(\omega_a+\omega_b)/2\), \(\mu=(\omega_b-\omega_a)/2\). Require \(\gamma^2<\omega_b(\omega_a-s f_{xe})\). The dark tip combination stays in vacuum, while the bright combination and the center are two-mode squeezed. Write \(n=\sinh^2r,\ \kappa=\sqrt{n(n+1)}\), where \(\tanh2r=2\gamma/(2\bar\omega-s f_{xe})\). Each isolated tip has mean occupation \(n/2\), a geometric marginal, and entropy \(h(n/2)\). The pair of center and opposite tip has the same entropy by purity. The response is induced by a physical matter-only drive, while original-energy/entropy optimization uses the same zero-carrier preparation protocol as for the two-ended bonds. [Preparation and detector details](README.md)

Each physical BCC edge between neighboring centers \(i,j\) has two adjacent trimer arms. Define the relative coordinate on the \(i\) arm as \(Q_i=(q_{a_i}-q_{b_i\ {\rm at}\ j})/\sqrt2\), and analogously \(Q_j\) on the oppositely directed \(j\) arm. Couple the same native carrier hopping to \([(Q_i-Q_j)/\sqrt2]^2\), the squared difference between the collective endpoint displacements on the two sites. The two arm coordinates are independent Gaussians in the prepared zero-carrier ground state. A direct covariance calculation gives
\[
 u(n)=\langle Q_i^2\rangle
    =\tfrac12+\tfrac34 n+\sqrt{n(n+1)}/\sqrt2,\quad
 u_{ij}=[u(n_i)+u(n_j)]/2 .
\]
The original raw short-pulse meter gives \(\sqrt3 u_{ij}\) and the weak elastic propagation amplitude gives \(u_{ij}\), as before. At an axial planar cut between consecutive layers 0 and 1, each crossing link has one trimer centered in each bordering layer contributing exactly one tip entropy. Suppressing the independent port sum, their contribution to the completion per unit flat proper area is
\[
 c_e=-\frac{\rho_0}{2}h'(n_0/2)(\dot n_0^{\,e}+\dot n_1^{\,e}).
\]
Here \(n_0\) in \(h'\) denotes the common reference occupation; the indices on dotted quantities label the two layers. For smooth plane-parallel biases the inverse-gain BCC screen and the parallel rays of the two-ended experiment give
\[
 \frac{\delta a}{a_0}
 =-\frac{u'(n_0)}{4u(n_0)}\sum_e(\dot n_0^{\,e}+\dot n_1^{\,e}),\qquad
 \eta_{\rm tri}=2\rho_0\,\frac{u(n_0)}{u'(n_0)}\,\log(1+2/n_0).
\]
Finite-cutoff midpoint sampling is specified in the companion calculation. This coefficient is fixed by the flat trimer spectrum and differs from that of the two-ended bond.

## An independent original-energy measurement

Physically clock the onsite energies at their respective positions and divide each center–tip interaction equally between its two endpoints. At the original ground state the center has energy expectation \(\omega_a n-\gamma\kappa\), and each tip has \((\omega_b n-\gamma\kappa)/2\). Ground stationarity gives \(\gamma\,d\kappa/dn=\bar\omega\) at the reference. Thus the *original* local energy changes in any selected trimer by
\[
 (\delta h_-,\delta h_a,\delta h_+)
 =\mu\,\delta n\,(\tfrac12,-1,\tfrac12).
\]
Both the total energy slope and the first moment vanish. The second moment is nonzero. This quadrupole follows from reflection symmetry and redistribution between different-frequency endpoints. It contains no long-range mechanical coupling. Summing the actually overlapping energy readouts from neighboring centers gives the exact lattice identity
\[
 \delta h(x)=\frac{\mu}{2}\sum_e
 [\dot n_{x-a_{\rm lat}e,e}-2\dot n_{x,e}+\dot n_{x+a_{\rm lat}e,e}].
\]
In an axial layered preparation this is a second difference in the same coordinate in which the optical and entropy profiles are measured. The stress calculation for a full Lorentzian vacuum would additionally require momentum and stress components and their physical conservation laws.

For a cut between layers 0 and 1, weight the measured original energy in the half-space with its actual distance from the midpoint times \(2\pi/(\hbar v_0)\), where \(v_0\) is the independently calibrated flat light speed. This defines a physical boost-clock candidate \(K_{\rm clock}\). Discrete summation by parts with compact source support gives
\[
 \sum_{j\ge1}(j-\tfrac12)\Delta^2\dot n_j=(\dot n_0+\dot n_1)/2,\qquad
 \frac{\delta\langle K_{\rm clock}\rangle}{\delta\langle K_M\rangle}
 =\frac{\pi a_{\rm lat}\mu}{\hbar v_0\log(1+2/n_0)} .
\]
The underlying equality between the two linear functionals remains valid when both vanish. It applies to all translated cuts and signed, independently specified port profiles. This calculation actually measures an energy gradient of a prepared medium, rather than attributing \(T_{kk}\) to an entropy second derivative. The shape match comes from a local energy quadrupole, the physical distance weights, and the shared statistical spectrum of the two bordering tips.

The normalization is independently variable. At zero bias the whole neutral squeezed doublet is unchanged when \(\mu\) changes with \(\bar\omega,\gamma\) fixed. The additional Hamiltonian term is \(\mu(N_b-N_a)\) up to the dark-mode convention, and annihilates every neutral squeezed state. Global charge-changing spectroscopy and the localized energy clock resolve this offset. Varying it leaves the reference local entropy, leading elastic optical geometry and flat \(\eta_{\rm tri}\) unchanged as long as the same neutral vacuum is stable. It changes the above clock ratio. Matching the actual modular generator would require the independent relation
\[
 \pi a_{\rm lat}\mu/(\hbar v_0)=\log(1+2/n_0).
\]
An actual Lorentzian KMS structure of the measured matter might relate such quantities, but this mirror-symmetric ground-state selection does not. Choosing \(\mu\) to satisfy the equation would substitute one fitted clock parameter for the missing physical explanation. Even a measured unit ratio of static profiles would require independent stress, frame and null-direction tests.

The implementation directly diagonalizes the three-oscillator quadratic form on each independently prepared trimer. It reads local energies from all onsite and paired terms before summing them with the distance weights. The covariance-derived endpoint entropies and BCC price star are evaluated independently. [Three-oscillator solver](trimer_clock.py) · [Energy curves, cut derivatives and charge-offset controls](trimer_clock.json)
