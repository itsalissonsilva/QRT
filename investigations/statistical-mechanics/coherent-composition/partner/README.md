# Reading the exterior partner through coherent transmission

A charge-conserving matter pulse changes both polar factors of the exterior correlation \(X\) in a finite interacting electron island. A retarded transfer measurement on that island reads \(X\) itself at a delay fixed by its charging energy. At its vacuum, the first entropy change can be recovered from that measurement with no loaded-state calibration. The exact dynamical solution also distinguishes a change in pole residue from a change in propagation speed.

## A fixed interacting Hamiltonian and an autonomous release

Let \(P_{ij}=\langle a_j^\dagger a_i\rangle\), \(E\) select the inside orbitals, and \(X=(1-E)PE=WH\). In units \(\hbar=1\) use the constant-capacitance island

\[
  \mathcal H=d\Gamma(h)+\tfrac U2(N-r)^2,\qquad U>0 .
\]

The hopping matrix \(h\), gate setting \(r\), contact operators and charging energy stay fixed across preparations. Choose an integer-\(r\) ground sector and prepare an arbitrary state \(\rho_s\) in that sector. A matter pulse may change the occupations and coherences and may drive the state away from a Slater determinant. Define the ordered anticommutator \(A_{ij}(t;s)=\langle\{a_i(t),a_j^\dagger(0)\}\rangle_s\). The retarded Green matrix is \(-i\theta(t)A(t;s)\).

The one-body evolution supplies the matrix \(e^{-iht}\). Between injection and retrieval the particle and hole histories visit charge sectors \(r+1\) and \(r-1\), each costing \(U/2\). Their Wightman terms have opposite frequency signs. Adding the two terms gives the full released response

\[
 A(t;s)=e^{-iht}\left[e^{-iUt/2}(I-P_s)+e^{iUt/2}P_s\right].
\]

Thus an arbitrary preparation in the charge sector changes the causal transfer matrix by \(2i\sin(Ut/2)e^{-iht}\delta P\). This response occurs with autonomous evolution. For a readout in the original orbital frame, reverse the sign of the one-body hopping halfway through the measurement, retaining \(U\) in both halves. The two Hamiltonians commute. At \(t_*=\pi/U\) the echoed anticommutator is \(i(2P_s-I)\). In particular

\[
 (1-E) A_{\rm echo}(t_*;s)E=2iX_s .
\]

The echo is an active readout with a phase reference and a time fixed by an independent charging measurement. Both its positive singular factor and its partial isometry are those of the prepared bank, up to the known gain and phase. For arbitrary delay an independent measurement of the one-body orbital evolution also allows deconvolution. Squaring the modulus of a retarded susceptibility is an inferred intensity. A heralded quantum channel with the same matrix is described below.

This example also gives \(M^{(1)}=i\partial_t A(0^+)=h+U(I/2-P_s)\), hence \(\delta M^{(1)}_{\rm out,in}=-U\delta X\). For a general normal-ordered density interaction \(\frac12\sum_{ij}V_{ij}:n_in_j:\) with real symmetric \(V\), \(n_i=\sum_a a_{ia}^\dagger a_{ia}\), the CAR commutator gives

\[
 M^{(1)}_{ia,jb}=h_{ia,jb}
 +\delta_{ij}\delta_{ab}\sum_\ell V_{i\ell}\langle n_\ell\rangle
 -V_{ij}\langle a_{jb}^\dagger a_{ia}\rangle .
\]

One-body offsets from different conventions for the on-site interaction belong to \(h\). The all-delay solution of the island goes beyond this moment: its frequency support consists of \(\epsilon_\alpha(h)\pm U/2\). Preparation changes residues and can open a previously dark line. Its allowed frequencies are fixed. For a nonstationary preparation this is the transform in delay at the specified release time. For every charge-preserving observable \(O\), \([N,O]=0\) also gives \(O(t)=e^{itd\Gamma(h)}Oe^{-itd\Gamma(h)}\). In a finite Dirac-lattice extension of this island a neutral probe retains the free propagation cone, even while the charge-addition and removal transfer changes. The global charging energy is nonlocal for charged fields. The island cannot supply a local relativistic optical law by taking its number of orbitals to infinity.

In a four-orbital example we diagonalized the many-body Hamiltonian to find the charge-two ground state. A hopping-plus-density pulse acts on the same matter orbitals. Direct many-body evolution of the anticommutator at four delays agreed with the expression above to \(2.1\times10^{-15}\) in Frobenius norm. At pulse strength \(0.21\), the partial isometry changed by \(0.17663\) and the positive factor by \(0.13451\). The changed state's one-body idempotency defect was \(0.00144\). Its echoed off-diagonal transfer agreed with \(2iX_s\) to \(2.8\times10^{-16}\). [Calculation](charging.py) · [Records](charging.json)

### A strictly local contact version

For an independently active local spinless contact \(H_{ij}=U n_i n_j\), the charged probe evolves as \(a_i(t)=a_i[1+(e^{-iUt}-1)n_j]\). The operator identity

\[
 \{a_i(t),a_j^\dagger\}=(1-e^{-iUt})a_j^\dagger a_i
\]

holds on the entire Fock space, including when both sites are entangled with other matter and their local total charge fluctuates. Each edge of a disjoint matching therefore reads \(2P_{ij}\) after the same \(\pi/U\) delay. All nonedge off-diagonal retarded signals vanish in this experiment. We checked both predictions by direct many-body evolution of two simultaneous contacts on the two island preparations above. If independently available contacts connect the required orbital pairs, several matchings and a common phase reference reconstruct the corresponding cross block. The schedule measures entries seen by actual contacts. It requires extra mode transport to bring distant wavepackets to the same readout links. [Records](charging.json)

For simultaneous overlapping density interactions and zero hopping, the same CAR calculation gives a precisely specified change: the right-hand side acquires the operator \(e^{-it\sum_{\ell\ne i,j}U_{i\ell}n_\ell}\) inside its expectation. Occupations on other incident edges then dress the signal. The response depends on higher correlations unless these phases are fixed or undone. Fixed local contacts prove exact statistical transduction at finite range without preparing a projector-valued readout. Pure density evolution has no dispersing charge transport that could supply a null metric.

## What measured transfer tells us about completion

Use the preceding pure-completion hypotheses under which \(\dot C_M=-\dot S_M\). For the finite, pure Gaussian reference, write \(C=EPE\), \(\lambda_i\in(0,1)\) for its restricted occupations and \(k_i=\log[(1-\lambda_i)/\lambda_i]\). Hold fixed its physical receiver and occupation basis after pullback. For a complete matched exterior,

\[
 p_i=\langle i|X^\dagger X|i\rangle,\qquad
 \boxed{\quad \dot C_M=-\sum_i \frac{k_i}{1-2\lambda_i}\,\dot p_i .\quad}
\]

At the reference \(P^2=P\) gives \(X^\dagger X=C-C^2\). For any differentiable *two-sided* path of physical number-conserving states through this reference, \(0\le P_s\le I\) forces both diagonal blocks of \(\dot P\) in the occupied/empty split to vanish. Hence \((P_s^2-P_s)^{\boldsymbol\cdot}=0\) and the same restricted relation holds to first order. The first law of the Gaussian reference gives \(\dot S_M=\sum_i k_i\dot C_{ii}\), including a non-Gaussian tangent. The continuous score is \(2\) at \(\lambda_i=1/2\), where \(\dot p_i=0\). Outside this tangent problem, occupations alone generally cannot reconstruct the entropy of an interacting non-Gaussian state. Exactly filled or empty restricted modes require a separate endpoint analysis. [Gaussian reduced density matrix](https://arxiv.org/abs/cond-mat/0212631)

In the **same island** \(p_i\) was obtained from the squared column norm of the phase-resolved retarded echo divided by four. Its two vacuum scores were \(2.17172,\,2.71276\). With source steps \(\pm10^{-5}\), this predicted \(\dot C_M=-1.79642774333\) against \(-1.79642774343\) from full many-body reduced entropies. For this finite physical pure bank the signed completion is that of the pure compatible family or another family satisfying the stated first-law condition. An optimized family with an independently varying maximal total entropy has its additional variation. [Records](charging.json)

### A charge-exchange instrument for a general pure bank

One can access the same matrix without an island charging Hamiltonian. Take two disjoint sets of \(d_A,d_B\) fermion modes. Coherently deposit a signal particle in mode \(i\) and take one out of mode \(j\), loading and unloading a charge-matched signal ancilla. The two success branches have contractions \(a_i^\dagger/\sqrt{d_A}\) and \(a_j/\sqrt{d_B}\) at their respective ports. They admit heralded dilations with unused outcomes. Returning the bank to its actual initial pure state \(\psi\) yields a Kraus matrix on the signal

\[
  K_{ji}=\kappa\langle a_j a_i^\dagger\rangle_\psi=-\kappa X_{ji},
  \qquad \kappa=(d_A d_B)^{-1/2}.
\]

For unequal sets \(X\) here denotes their actual cross block; the entropy formula requires a complete exterior. Signal superpositions are carried in a fixed-charge qudit. Successful transfer preserves input coherences. The discarded branches, comparison copies and phase-reference ports belong in any acquisition account. A calibrated coherent bypass can measure the implementation's overall phase. Channel tomography alone leaves it undetermined. An application may only require the within-cut relative phases.

An unknown bank can be compared with \(N\) copies of its preparation using the symmetric-subspace projection. Contracting the program copies gives the pass effect \(E_N=\Pi_\psi+(I-\Pi_\psi)/(N+1)\) on the used bank. Indeed a single orthogonal defect is symmetrized over \(N+1\) orthogonal positions. Let \(\mathcal J_{\rm raw}\) be the trace-decreasing signal map when the used bank is simply discarded and \(\mathcal K(\rho)=K\rho K^\dagger\). The physical comparison map is \((N\mathcal K+\mathcal J_{\rm raw})/(N+1)\). It approaches \(\mathcal K\) with increasing copies. Two tomographic records, with and without comparison, already recover \(\mathcal K\) as a linear combination at \(N=1\); this subtraction is postprocessing, not a physical success flag. Low true return probabilities can make the conditioned finite-copy error large. Comparison of a joint bank is an additional physical operation. It does not establish a spatially local sustainable exchange channel or allow spacelike signaling. [State comparison](https://arxiv.org/abs/quant-ph/0305120)

We evaluated the full \(N=1\) symmetric projection on a six-mode Fock bank with complex orbital phases and a quartic source. The experimentally specified linear combination recovered the ideal Choi matrix within \(2\times10^{-17}\). The vacuum scores gave \(0.7445958774\) from the current transfer against \(0.7445958865\) from independent many-body entropies. [Calculation](return_transfer.py) · [Records](return_transfer.json)

## Relativistic null cut and finite resolution

For the free Dirac null flux algebra with matched partners, \(\lambda(s)=(1+e^{2\pi s})^{-1}\), \(H(s)=[2\cosh(\pi s)]^{-1}\), and \(W\) is \(i\) times reflection through the affine cut. The preceding physical instrument therefore reads the exterior correlation after an actual matter preparation. In the Mellin basis its entropy score acting on squared transfer is \(2\pi s\coth(\pi s)\). Written against \(\dot H_{ss}\), the score is \(2\pi s/\sinh(\pi s)\), since \(\dot p_s=2H(s)\dot H_{ss}\). The latter agrees with the independently derived null modular weight. Conditional on the pure-completion and null first-law hypotheses, the measured weighted response on matched cuts supplies the same \(-\delta\langle K\rangle\), hence \(c''=-(2\pi/\hbar)\delta T_{kk}\) under the null-cut hypotheses. [Prior null derivation](../../../quantum-transport/common-transport/null/README.md) · [Null modular Hamiltonian](https://arxiv.org/abs/1703.10656)

For a finite measured band \(|s|\le S\), an input filter \(h_{\min}H^{-1}\), \(h_{\min}=[2\cosh(\pi S)]^{-1}\), gives a state-independent success probability \(\kappa^2 h_{\min}^2\) for the ideal return operation and implements \(W\) on success. There is no positive uniform success probability for this filter on the entire Mellin spectrum. Finite packets require a joint input, exterior and aperture resolution, and products of cut operations require overlap of the supported spaces. A continuum entropy derivative requires vacuum subtraction and integrability. The neutral null vacuum retains its original causal propagation under state perturbations in the free model. An optical Jacobi variation must be measured separately. Neither a nonlocal return comparison nor its positive modular weight supplies a focusing equation.

## What directional vacuum measurements determine about a Dirac cone

There is a separate positive identification for a stationary homogeneous Gaussian vacuum. Work in a common translation and orbital frame, with phase-referenced cross blocks measured across enough translated spatial cuts to separate every relevant nonzero displacement. With the on-site occupation this reconstructs \(P(k)\) by Fourier transformation. A single free null sheet, where the vacuum flux covariance is ultralocal transversely, is insufficient for this spatial reconstruction.

Assume the native infrared Hamiltonian has an untilted, massless Dirac node \(h(k)=\Gamma\cdot Vk+o(|k|)\), \(V\) invertible and the Clifford basis fixed within the sample. Define \(Q=1-2P\) from the stationary vacuum. Its directional limit is \(Q(v)=\Gamma\cdot\widehat{Vv}\). In three dimensions take \(v=e_1,e_2,e_3\) and \(p=e_1+e_2+e_3\), and form \(G_{ij}=\operatorname{tr}(Q(e_i)Q(e_j))/D\) and \(u_i=\operatorname{tr}(Q(e_i)Q(p))/D\). For \(s_i=|Ve_i|\) one has \(G^{-1}u=s/|Vp|\). One physical velocity clock then fixes \(s_1\). The full inverse spatial propagation Gram follows as

\[
 (V^\mathsf TV)_{ij}=s_iG_{ij}s_j.
\]

Three independent measured directions alone allow independent positive rescalings along their three input rays; dependent rays leave unprobed input directions. Four rays with the fourth having full support in this input basis suffice for a general invertible \(V\). Equal-time projector data cannot supply the overall time scale of a massless Hamiltonian. Under a common change of Clifford basis the overlap traces are invariant.

For \(h(k)=m\Gamma_0+\Gamma\cdot f(k)\), \(f(0)=0\), with constant \(m>0\) anticommuting with the kinetic terms, the stronger identity \(\operatorname{tr}[Q(0)Q(k)]/D=m/E(k)\) determines the exact finite-momentum dispersion with one independently measured rest-frequency clock. A state under a general pulse need not remain the filled vacuum of any Hamiltonian with this symbol. A scalar tilt \(w\cdot k\,I\) can change an untilted cone's propagation while preserving the occupied projector at type-I filling; a momentum-dependent mass can spoil this finite-momentum identity. These are independently testable restrictions on any attempted inference.

We used a periodic face-centred cubic hopping symbol with four orbitals and twelve nearest-neighbour directions. The integer Cartesian grid decomposes into two identical FCC components. We tested two independently specified hopping settings and massless and massive vacua. At sizes \(12^3,24^3,48^3\) the massless four-ray prediction converged to the independent long-wave pole Gram, reaching relative Frobenius error \(0.00570\) against the analytic limiting Gram at \(48^3\). Its error against a finite-difference released-dispersion estimate on that grid was about \(0.0134\). For the constant-mass test the full finite-grid Gram inferred with a released rest clock agreed with released evolution to below \(10^{-12}\). The extraction is exact-data tomography on a Hamiltonian-generated covariance, with phase references and no shot noise. The massive clock fixes one gap and the massless clock fixes one speed for each sample. The external change between hopping settings is a test of the reconstruction theorem, independent of the matter-only source used in the island. [Calculation](vacuum_cone.py) · [Records](vacuum_cone.json)

These experiments identify two circumstances under which relational statistics determine coherent transport. The island establishes a matter-driven change in a full transfer matrix and its signed entropy response. A stationary Dirac vacuum can determine the orientation and anisotropy of a pole metric under independently checkable assumptions about its native generator. A sustainable Bell price, an actual optical-area response, and a universal stress susceptibility have yet to follow from these identifications in one Lorentzian vacuum.
