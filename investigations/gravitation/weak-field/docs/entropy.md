# Statistical normalization and the area variation

The physical reference cut has entropy **67.0731814144 nats** and area **96**. In the units fixed by the reference spatial service and clock, its ratio gives the candidate \(\eta_{\rm cut}=0.698678973067\) and \(G_{\rm cut}=0.357818124829\). The same system admits a uniform deformation for which the operational area changes and the regional entropy is constant. Thus the ratio is an independently measured *reference cut ratio*. Its interpretation as a physical generalized-entropy coefficient fails a separate first-variation test. It is still a well-defined numerical input for the frozen external gravity comparison. [Reference results](../results/entropy.json)

## State, algebra and units

Each site carries a canonical link-control coordinate and momentum \([X_i,P_j]=i\delta_{ij}\). The reference oscillator state is the ground state of
\[
H_X=\sum_i \frac{P_i^2}{2M}+\frac K2\sum_i X_i^2+
\frac{\kappa}{2}\sum_{\langle ij\rangle_{\rm axial}}(X_i-X_j)^2 .
\]
There is one additional pair of distinguishable spin-\(\tfrac12\) endpoint registers on each undirected axial bond. Its Hamiltonian is \(1-|\psi^-\rangle\langle\psi^-|\) in reference energy units, with singlet ground state and triplet gap 1. The reference matter occupation is the vacuum. The complete state is a tensor product across the oscillator, singlet-bond and matter sectors. The singlets provide an explicit material contribution to regional entanglement. Geometry, propagation and source forces do not couple to their spins in this model.

The regional algebra includes the matter and oscillator observables at each selected vertex and its endpoint spins, including the halves of bonds that cross the boundary. Ancillas freshly prepared to run a communication trial are external apparatus. The entropy is the von Neumann entropy of this regional restriction in nats. We use \(\hbar=1\), clock units of the specified Hamiltonian and \(c=1\) from the independent propagation calibration. At \(a=1\), the flat reference assigns length 1 to a Cartesian nearest-neighbour edge. Regional boundaries are the exterior faces of the union of dual cubes around the selected vertices. A \(4^3\) block then has 96 cut axial bonds and area \(96a^2\). For the digitized ball below, area means the exposed dual-cell area, not the continuum area of an interpolated sphere.

## Independent calculation

The periodic normal modes have
\[
D(k)=K+4\kappa\sum_\mu\sin^2(k_\mu a/2),\quad
\omega(k)=\sqrt{D(k)/M},\quad
Q(k)=\frac{1}{2M\omega(k)},\quad P(k)=\frac{M\omega(k)}2 .
\]
Inverse Fourier transforms give \(\langle X_iX_j\rangle\) and \(\langle P_iP_j\rangle\). Restrict both matrices to the same site set \(B\). If \(n_j+\tfrac12\) are the positive square roots of the eigenvalues of \(Q_B P_B\), then
\[
S(B)=\sum_j[(1+n_j)\log(1+n_j)-n_j\log n_j]
       +N_{\partial B}\log2 .
\]
For the \(4^3\) block on \(24^3\) sites at \(M=K=1\), \(\kappa=1/4\), the oscillator term is 0.531052080644 and the singlet term is 66.542129333755. The local variance is \(\langle X_i^2\rangle=0.324290376190\). Independent parity-sector and direct dense calculations of the oscillator entropy differ by \(1.8\times10^{-14}\) nats. A small-system check using the region and its complement agrees to \(9.8\times10^{-14}\) nats. Setting \(\kappa=0\) gives zero oscillator entropy. [Implementation](../code/entropy.py)

| Reference region at \(a=1\) | Vertex count | Cut area | Oscillator entropy | Total \(S/A\) |
|---|---:|---:|---:|---:|
| Cube, side 2 | 8 | 24 | 0.124159 | 0.698320 |
| Cube, side 4 | 64 | 96 | 0.531052 | 0.698679 |
| Cube, side 6 | 216 | 216 | 1.225894 | 0.698823 |
| Box, sides 2, 4, 8 | 64 | 112 | 0.618524 | 0.698670 |
| Box rotated to 2, 8, 4 | 64 | 112 | 0.618524 | 0.698670 |
| Digitized ball, radius 3 | 123 | 174 | 0.918455 | 0.698426 |

The near-constant ratio in this table largely measures the number of severed singlets. Restricting to oscillator and matter observables removes the spin contribution and gives \(S/A=0.005531792507\) on the reference block. Changing the singlet gap to any positive value leaves the zero-temperature ratio invariant. Adding a second independent singlet species would add \(\ln2/a^2\) to the ratio while preserving the oscillator Hamiltonian, the communication probabilities and the matter-to-control force. These changes exhibit the role of the algebra and the boundary field content.

## The geometric first-variation test

Prepare a uniform coherent displacement \(X_i\mapsto X_i+d\) while holding the oscillator covariance and the spins fixed. It is a physical local unitary on each site. The product of displacements across all sites factors between \(B\) and its complement, so all reduced density matrix spectra and entropies are unchanged for every \(d\). This also holds for nonuniform displacement or momentum profiles. At the same time, \(\langle\sin X_i\rangle=e^{-Q_{00}/2}\sin d\) and the independently specified heralded service assigns every length the factor \([1+\nu e^{-Q_{00}/2}\sin d]^{-1}\). For \(\nu=0.25\), the same material region has area
\[
A_B(d)=96[1+0.25\,e^{-Q_{00}/2}\sin d]^{-2},\qquad
A'_B(0)=-40.8152514991,\qquad S'_B(0)=0 .
\]
A central area difference at \(d=\pm10^{-5}\) gives \(-40.8152514979\). The geometry remains flat under this homogeneous test, so terms linear in spacetime Ricci or Weyl curvature cannot repair its first-variation mismatch. Allowing the microscopic cutoff in *physical* length to follow the cells permits a deformation-dependent \(S/A\), at the cost of losing a constant Newton coupling under this prescription. The test is on the same freely chosen material block and physical deformation domain. A theory positing an additional fixed-volume constraint would require its own justification and its own regional variation.

Conditional on a fixed classical matter occupation pattern, a Hamiltonian source linear in \(X_i\) displaces the harmonic vacuum. The dynamical state produced from that vacuum remains a coherent displacement under a prescribed time history in each conserved branch. Each such branch has the same covariance and cut entropy. An unobserved mixture of source positions has a reduced state \(\rho_B=\sum_\lambda p_\lambda\rho_{B|\lambda}\) and adds a Holevo term to the average branch entropy, generally dependent on which matter labels are accessible in \(B\). It need not be Gaussian. A coherent source spanning both sides also calls for the full joint regional restriction. Assigning this mixing or source entanglement to geometric entropy would require an additional operational prescription. The frozen ratio uses only the zero-source reference.

## Refinement, parameters and curvature scope

At fixed physical region side 4 and periodic system side 24, set \(M_a=a^3\), \(K_a=a^3\), \(\kappa_a=a/4\). This preserves the bare homogeneous oscillation frequency and the limiting coefficient of spatial gradients in the mechanical dispersion. The regional side in sites increases from 4 to 8 to 16. The \(16^3\)-site block uses an exact decomposition into eight spatial reflection sectors. No ultraviolet extrapolation is used.

| \(a\) | \(L\) | \(\langle X^2\rangle\) | Oscillator \(S\) | Total \(S/A\) | Candidate \(G_{\rm cut}\) |
|---:|---:|---:|---:|---:|---:|
| 1 | 24 | 0.324290 | 0.531052 | 0.698679 | 0.357818 |
| 1/2 | 48 | 1.606905 | 4.989139 | 2.824559 | 0.0885094 |
| 1/4 | 96 | 6.992058 | 29.259502 | 11.395141 | 0.0219392 |

The cut ratio grows with refinement, including an exactly known \(\ln2/a^2\) from the endpoint registers. The oscillator-only ratio grows as well. Inertia at fixed stiffness is particularly instructive: \(Q_B\) scales as \(M^{-1/2}\) and \(P_B\) as \(M^{1/2}\), so the cut entropy is exactly invariant under a change of \(M\). Quadrupling \(M\) reproduced the reference oscillator entropy to \(1.6\times10^{-14}\) nats. The dynamics still contains \(M\), and the expectation of the bounded readout \(\sin X_i\) contains its variance. Scaling *all* stiffnesses by a common positive factor at fixed \(M\) likewise leaves the \(Q_BP_B\) spectrum intact while changing the absolute mechanical stiffness. Source species couplings are invisible in the reference matter vacuum. A physical generalized entropy with a universal normalization requires further microscopic input.

The model establishes no nonzero Ricci or Weyl coefficient of a generalized entropy. The original BCC Dirac Weyl logarithm, the matching-prescription dependence of its finite remainder and the conditional \(f(R)\) volume selection have separate hypotheses. Transferring those coefficients would replace the regional state and source coupling with those of another microscopic system. In particular, an absence of a cut-entropy response under available displacements is not a measurement of a universal vanishing higher-curvature gravitational coupling. [Previous microscopic entropy–dynamics audit](../../../../research-history/audits/QRT_microscopic_entropy_dynamics_audit.md)

To reproduce all entries run `python investigations/gravitation/weak-field/code/entropy.py` from the workspace root. The calculation uses no dynamical source, curvature response or fitted gravitational coupling and writes [the reference results](../results/entropy.json).
