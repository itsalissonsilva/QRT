# Spatial curvature from an initially hidden pair correlation

At a fixed Hamiltonian, two Gaussian preparations of the same crystal give identical initial edge prices, regional states and energy densities. Free evolution of a single cross-site correlation produces opposite signs of spatial Regge curvature at the origin. The measured regional modular operator and entropy also change. A symmetry of the same readout lets us turn off the entire price response while retaining the statistical response.

## Preparation

Use the periodic cubic oscillator crystal and the heralded resource service of the [original microscopic specification](../../../gravitation/weak-field/docs/specification.md). We use lattice and time units \(a=\hbar=M=K=1\), spring \(\kappa=1/4\). The source and clock occupations are initially zero. The Bell dimers and other spectator sectors have the same state in all preparations. Only the oscillators evolve in the preparation sector, with

\[
H=\tfrac12\sum_i(P_i^2+X_i^2)+\tfrac{\kappa}{2}\sum_{\langle ij\rangle}(X_i-X_j)^2 .
\]

Give every site mean \(X=m=0.4\), mean \(P=0\), and centered covariance \(vI_2\), \(v=0.75\). Put \(a=(0,0,0)\), \(b=(1,0,0)\). The only initial off-site covariances are \(\mathrm{cov}(X_a,P_b)=\mathrm{cov}(P_a,X_b)=q\). Compare \(q=-0.45,0,+0.45\). At either nonzero endpoint the pair has two symplectic eigenvalues \(\sqrt{v^2-q^2}=0.60\). Its minimum partially transposed symplectic eigenvalue is \(v-|q|=0.30<1/2\). Both endpoints are entangled to the same degree. Initial local energy density is 1.3925 at every site, since the Hamiltonian contains no mixed \(XP\) terms. Total energy stays equal. Its local distribution can evolve. The uniform displacement makes the odd price observable sensitive to changes in variance without imposing a spatial profile. [Gaussian partial-transpose criterion](https://arxiv.org/abs/quant-ph/9909044)

The region consists of the 27 oscillator sites in \([-2,0]\times[-1,1]\times[-1,1]\). It contains only the first member of the pair. Thus its initial density matrix is identical for all three preparations. We keep these degrees of freedom fixed at each readout. This is a material region with one boundary crossing the pair. A reselected ball of fixed proper radius would be a different experiment.

## From the evolved covariance to measured edges

Let \(\Omega^2=I+\kappa(-\Delta_{\rm lat})\), \(C=\cos(\Omega t)\) and \(B=\sin(\Omega t)/\Omega\). Propagating the initial data gives

\[
\mathrm{var}_q X_i(t)=\mathrm{var}_0 X_i(t)+2q(C_{ia}B_{ib}+B_{ia}C_{ib}),\qquad
s_i=\langle\sin X_i\rangle_q=e^{-\mathrm{var}_q X_i/2}\sin(m\cos t).
\]

The success probability on an edge crossing \(d\) axes is \(p_{ij}=[1+(s_i+s_j)/8]/(2\sqrt d)\). The mean cost on fresh independent preparations is \(\ell_{ij}=1/(2p_{ij})\). These are predictions for repeated measurements of a fixed quantum instrument, calculated from its Born probabilities. We use the same edges on both sides of every shared triangular face. Six tetrahedra per cube give internal dihedral angles and deficits \(\epsilon_e=2\pi-\sum_{\tau\supset e}\theta_{\tau,e}\). With barycentric vertex volume \(V_i\) we report \(R_i=V_i^{-1}\sum_{e\ni i}\ell_e\epsilon_e\). All tetrahedra passed the volume and triangular-face tests. The existing local spectral construction can realize the pair lengths on these simplices with calibration. This instrument measures a heralded pair service. A tensor spectral evaluation for every multipartite task on the crystal has yet to be derived. [Reconstruction code](../../../gravitation/weak-field/code/geometry.py)

## Regional modular data

For regional phase-space covariance \(V\) and canonical symplectic form \(J\), the Hermitian matrix \(A=V^{1/2}(iJ)V^{1/2}\) has eigenvalues \(\pm\nu_j\). In the convention of vacuum variance \(1/2\) the normalized quadratic modular Hamiltonian is

\[
\begin{aligned}
K_B&=\tfrac12(\hat r-\bar r)^T G(\hat r-\bar r)+\log Z ,\\
G&=V^{-1/2}f(A)V^{-1/2},\qquad
 f(x)=|x|\log[(|x|+1/2)/(|x|-1/2)],\\
\log Z&=\tfrac12\sum_j\log(\nu_j^2-1/4),\qquad
 S_B=\tfrac12\operatorname{tr}(GV)+\log Z .
\end{aligned}
\]

The sign preparations have identical phase-space means at each time. We give the Frobenius norm of the **quadratic coefficient difference** \(\Delta G\), which changes modular flow. The additive normalization is in the data. Spectator contributions cancel in entropy and modular differences on their common support. [Gaussian Gibbs matrix relation](https://arxiv.org/abs/1507.01941)

| At \(t=1\), \(24^3\) sites | \(q=-0.45\) | \(q=0\) | \(q=+0.45\) |
|---|---:|---:|---:|
| Success probability, edge \(ab\) | 0.523185 | 0.522665 | 0.522156 |
| Mean billed length, edge \(ab\) | 0.955685 | 0.956636 | 0.957568 |
| Regge scalar at \(a\) | −0.021696 | 0 to roundoff | +0.021167 |
| Coupled clock first moment at \(a\) | 1.046370 | 1.045329 | 1.044312 |
| Independent clock rate | 1 | 1 | 1 |
| Regional oscillator entropy (nats) | 17.341282 | 17.403552 | 17.448764 |

Between the two signed preparations, \(\Delta S_B=0.10748147\) nats, \(\|\Delta G\|_F=1.323914\), and \(D(\rho_+\Vert\rho_-)=0.0380203\) nats. The modular coefficient change is 6.40% of its reference norm. The same differences in \(R_a\) and \(S_B\) recur to \(2\times10^{-14}\) on boxes of side 12, 18 and 24 at the same spacing. An independent dense exponential of the full \(4^3\) Hamiltonian evolution reproduces the restricted covariance to \(4.3\times10^{-15}\). An independent embedding of the tetrahedra around \(a\) recovers its signed scalar values within \(5\times10^{-15}\). Changing box size tests wraparound at this time, with microscopic resolution held fixed.

At \(q=0\) the entropy derivative from the actual reference modular Hamiltonian is \(\partial_q S_B=\operatorname{tr}(G_0\,\partial_q V)/2=0.11756839\) nats. The two-sided secant at \(|q|=0.015\) gives 0.11757041. The Regge derivative there is approximately \(0.04762052\) in lattice units. All the small-step preparations \((|q|\le0.12)\) are separable across the chosen pair. Correlation orientation suffices to produce the leading effect. These measurements leave open what would require quantum entanglement specifically. [Raw time, size and amplitude controls](../results/correlation_pulse.json)

## Equal geometry and different modular states

At \(t=\pi/2\), \(\sin(m\cos t)=0\). Every edge price and both clock rates agree **exactly** between the preparations. Every Regge area, volume and curvature constructed from those edges is therefore identical. Nevertheless \(\Delta S_B=0.08916808\) nats and \(\|\Delta G\|_F=0.991522\). In an independent control with \(m=0\) the same symmetry applies at every time, and the \(t=1\) entropy and modular coefficient differences retain their full values. The two mean displacements differ across controls by a common regional Weyl displacement, which preserves the regional spectrum. The odd readout explains these findings without a fit.

The full matrices give a direct test of a candidate scalar lapse on the native energy. A scalar weighting of this oscillator Hamiltonian has onsite \(PP\) and onsite or nearest-neighbour \(XX\) terms. It gives zero \(XX\) coupling between sites \((0,0,0)\) and \((-2,0,0)\) for every possible choice of weights. The measured change there is \(+0.0071654\) at \(t=1\). Across all matrix entries outside the allowed support, the norm is 19.95% of \(\|\Delta G\|_F\). At \(t=\pi/2\) that lower bound reaches 86.80%. Even allowing arbitrary quadratic couplings on all native bonds leaves measured elements between sites separated by more than one bond. These finite-spacing tests use the same canonical coordinates in each preparation. [Scalar-lapse test and separated matrix elements](pulse_lapse_test.md) · [Archived matrices and fields](../results/pulse_fields.npz)

## Propagation and clocks

The oscillator impulse kernel is the c-number \(B_{ij}(t)\), independent of \(q\). A second propagation standard in this *same hardware* is the independent Weyl band \(h(k)=\sum_i\sigma_i\sin k_i\). Its low-momentum cone is fixed in the material coordinates and the uncoupled clock has unit gap. The coupled Ramsey clock instead reads the first spectral moment \(N_i=1+s_i/4\). These two clocks, agreeing up to a fixed reference calibration, give different **changes** as \(q\) varies.

There is a further differential test using the coupled clock alone. If \(\ell_{ab}\) gives spatial length and \(N_{ab}=(N_a+N_b)/2\) gives the lapse with zero shift, the instantaneous predicted coordinate speed on this axial edge scales as \(N_{ab}/\ell_{ab}\). It goes from 1.094889 to 1.090588 under the sign reversal. Any constant calibration of the speed cancels in the ratio. The Weyl propagation operator is identical in both preparations. A light cone alone permits an arbitrary metric conformal factor, but the independent unit clock fixes that factor in a continuum metric interpretation at rest. These are tests of the specified clocks, lattice rods and signal band. The pulse is microscopic in width, and the ratio is an edge prediction. A continuum geometry, a measured wavepacket flight time through this pulse, and a shared modular lapse would each require further evidence. [Implementation and checks](../code/correlation_pulse.py)
