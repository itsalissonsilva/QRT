# A collective transition measured with quantum relationships

A chain of paired quantum registers supplies two distinct tests. Its equilibrium energy selects an attainable tradeoff between extractable entanglement and the cost of establishing a pair through a neighboring coherent port. Its long-distance interference has a true ordering transition. The tradeoff survives on both sides of the transition. Its very existence therefore cannot identify a gravitational phase. The physical quantity controlling departures from the local tradeoff can be identified independently and followed after a pulse.

## Registers, vacuum and accessible ports

Each site \(i\) has two physical qubits, \(A_i,B_i\), in the invariant subspace \(\{|00\rangle,|11\rangle\}\). The logical \(Z_i\) can be measured on either endpoint. Simultaneous \(X_{A_i}X_{B_i}\) implements the logical \(X_i\). The fixed interactions are neighboring phase alignment and local pair tunneling,

\[
H=-J\sum_i (Z_iZ_{i+1}+gX_i),\quad J>0,\quad g>0 .
\]

One can impose a positive energy penalty for a mismatched pair, or physically conserve its parity and prepare the indicated sector. We analyze its zero-temperature ground state with periodic boundary conditions, even length \(L\), and even global inversion \(\prod_i X_i\). Positive finite-volume tunnel coupling selects the symmetric vacuum. The coupling ratio \(g\) can be varied before preparation. These choices precede any readout. The Ising solution and the transition are established results; the operational tests below concern what the paired implementation measures. [Pfeuty, *The One-Dimensional Ising Model with a Transverse Field*](https://doi.org/10.1016/0003-4916(70)90270-8)

**Availability.** In the symmetric vacuum \(x=\langle X_i\rangle\). The separated dimer has physical states \(|\Phi^\pm\rangle\) with probabilities \((1\pm x)/2\). More generally its logical Bloch vector \((x_i,y_i,z_i)\) gives

\[
 Y_i=H_2((1+z_i)/2)-H_2((1+|\mathbf r_i|)/2)
\]

in distillable nats per independently supplied copy, with natural logarithms. The lower bound is hashing. The separable state obtained by dephasing the dimer in its physical paired basis has relative entropy to the dimer, in the order \(D(\rho\Vert\rho_{\rm diag})\), equal to that same difference. This upper bounds two-way distillation and gives equality. With a known joint dimer and that physical bipartition, its conditional entropy is \(-Y_i\). Summing separately tagged dimer yields defines a physical ledger; a joint optimization over all registers can exploit their correlations and has its own answer. [Devetak and Winter, hashing bound](https://arxiv.org/abs/quant-ph/0306078)

**Coherent composition.** A balanced path superposition undergoes a controlled logical \(Z_i\) on one arm and \(Z_j\) on the other. These are local coherent queries of the paired registers, with gate duration fast relative to the chain or with its evolution paused during readout. The two arms have fixed, calibrated gain. The joint return to the bright output has amplitude operator \((Z_i+e^{i\phi}Z_j)/2\). A phase scan has fringe \(\langle Z_i Z_j\rangle=b_{ij}\); the phase zero is fixed by the apparatus before changing \(g\). Each arm alone acts with unit transmission. The path interference detects the sign comparison even in the symmetric Gibbs or vacuum state with \(\langle Z_i\rangle=0\).

**Acquisition.** Send one half of a locally prepared Bell pair as the internal qubit through this instrument. The path queries leave its data unchanged. The bright receiver gets the qubit with probability \(p_{ij}=(1+b_{ij})/2\); the dark port is an inaccessible heralded loss. For this port with feedback and independent renewal, the optimal charge is \(a_{ij}=1/p_{ij}\) attempts per new ebit. Keeping successes attains it, and each success transfers at most one qubit across the communication cut while failures convey only a flag. The port users have access to the input, bright output and herald. They cannot redirect the dark output or consume the preexisting dimer bank instead of using the port. The entanglement yield is measured in a *separate* task on copies of the same state. This three-readout construction keeps stock entanglement distinct from a channel generating new output. Charging for fresh many-body states, or repeatedly interrogating one unrenewed bank with its measurement backaction, changes the cost.

## A vacuum-calibrated statistical frontier and its local dynamics

Write \(b=\langle Z_iZ_{i+1}\rangle\), \(a_i=a_{i,i+1}\), \(A=\operatorname{atanh}(x)\). At the homogeneous vacuum, differentiating the two *independent* operational tasks gives

\[
 \delta Y_i=A\,\delta x_i,\qquad \delta a_i=-2\,\delta b_i/(1+b)^2 .
\]

The entropy calculation allows tangents that introduce both \(y_i\) and \(z_i\). The ground-state energy supplies a supporting plane on the *actually attainable joint expectations* \((b_i,x_i)\): \(\sum_i (b_i+gx_i)\le -E_0/J\) for every state. Every smooth two-sided compatible state variation through that ground state has \(\delta E=0\), including arbitrary weak, charge-preserving unitary pulses. No condition involving the observed yields or prices selects the sources. Consequently

\[
\boxed{\sum_i\delta Y_i=K\sum_i\delta a_i,\qquad
 K=\frac{(1+b)^2}{2g}\operatorname{atanh}(x).}
\]

This is a physical response law with a vacuum normalization and a native conserved budget. Both \(x\) and \(b\) can be calibrated before any pulse. At the self-dual point \(g=1\), the finite even-ring solution gives \(x=b\), so a dimer's upper Bell probability and the nearest-neighbor bright probability agree exactly. In the thermodynamic limit both are \((1+2/\pi)/2\). The linear frontier persists away from self-duality, with \(x\) and \(b\) generally unequal. Even a passive Gibbs state has \(\delta E=0\) under unitary perturbations, although changes of temperature need not preserve energy. The vacuum frontier compares a sum of tagged yields to a sum of port charges; neither expression measures the area of a transported screen. Even its sign depends on which physical port is provided.

For an interval \(I=[l,r]\) allocate \(e_i=-J(Z_iZ_{i+1}+gX_i)\). The internal and cut bonds are thereby counted once with a specified boundary convention. Write \(j_i=i[e_{i-1},e_i]=-2J^2g Z_{i-1}Y_i^{\rm Pauli}\) for the incoming energy current (\(\hbar=1\)). The exact continuity equation is \(\dot e_i=j_i-j_{i+1}\). At first variation,

\[
 \delta Y_I-K\delta a_I=-\frac{A}{Jg}\,\delta E_I,\qquad
 \partial_t(\delta Y_I-K\delta a_I)
 =\frac{A}{Jg}(\delta j_{r+1}-\delta j_l).
\]

These formulas distinguish a globally stationary first-order budget from a local redistribution. They are predictions for a physically identifiable material response. A full-spin calculation on eight dimers used two spatially inhomogeneous signed pulse sequences, including parity-changing components, with every coefficient held fixed across \(g=0.7,1,1.3\). At \(g=1,t=0.45/J\), the first pulse gave an interval defect \(0.125943\) and a derivative \(0.671611J\) on sites \(1,2,3\). The independent current prediction was \(0.671612J\). The full-ring defect was below \(1.2\times10^{-7}\) across the tested histories and the largest current residual was \(2.3\times10^{-6}J\) at the recorded finite-difference steps. This defect is a difference of **material resource readouts**. No null gravitational defect has been measured here. [Individual pulses and predictions](ordering.json)

The second variation tests vacuum stability. Let \(Q_{Y,i}=(\delta x_i)^2/(1-x^2)+(A/x)(\delta y_i)^2+(A/x-1)(\delta z_i)^2\) and \(Q_{a,i}=4(\delta b_i)^2/(1+b)^3\). These are the Hessians of the measured functions on their Bloch and fringe data. For an initially unitary pulse with first generator \(G\), the corrected curvature is

\[
 \left[\sum_i(Y_i-K a_i)\right]''-\sum_i(Q_{Y,i}-KQ_{a,i})
 =-\frac{A}{Jg}E''
 =-\frac{2A}{Jg}\sum_n(E_n-E_0)|\langle n|G|0\rangle|^2\le 0 .
\]

This sign follows from the state selection and the explicitly subtracted measurement curvatures. At \(g=1\) one signed pulse gave \(-5.2084980\) from the physical dimer entropies and port probabilities and \(-5.2084979\) from the independent excitation spectrum. The pulse is reversible. The result does not identify irreversible entropy production, or the shear term in optical focusing.

## Collective ordering, finite-size scaling and crossover

The fermionization of this fixed dynamics gives one-particle energies \(2Je(k)\), \(e(k)=\sqrt{1+g^2-2g\cos k}\), with \(k=(2l+1)\pi/L\) in the even vacuum. In these Pauli conventions,

\[
 x=L^{-1}\sum_k(g-\cos k)/e(k),\qquad
 b_{i,i+r}=\det_{s,t=0}^{r-1}D_{s-t},\quad
 D_d=L^{-1}\sum_k[\cos(dk)-g\cos((d+1)k)]/e(k).
\]

The gap of the even transverse mixing readout is \(4J\min_k e(k)\). A single-quasiparticle mass and the exponentially small ordered parity-doublet splitting are different energy scales. The thermodynamic exact solution gives \(\lim_{r\to\infty}b_{i,i+r}=(1-g^2)^{1/4}\) for \(g<1\), exponential decay for \(g>1\), and the power \(r^{-1/4}\) at criticality. The divergence of the correlation length and the independent closing of the gap identify a zero-temperature quantum transition. A single finite-ring probability is smooth. [Exact Ising solution](https://doi.org/10.1016/0003-4916(70)90270-8)

| \(g\) | Antipodal visibility, \(L=16\) | Antipodal visibility, \(L=128\) | \(L=128\) bright-port charge | \(L=128\) local distillable nats |
|---|---:|---:|---:|---:|
| 0.7 | 0.844272 | 0.845070 | 1.083970 | 0.072788 |
| 1 | 0.429186 | 0.255296 | 1.593250 | 0.219213 |
| 1.3 | 0.057637 | \(<1.1\times10^{-8}\) | 2.000000 | 0.401688 |

Between sizes 256 and 512 the parameter-free doubling exponents are \(0.2499983\) for the critical antipodal fringe and \(0.9999932\) for the pair gap. To vary microscopic dynamics, we also used alternating native bond energies \(J_1=0.5,J_2=2\), with uniform pair-tunneling energy \(h\). In a doubled cell the hopping Majorana matrix has diagonal \(h\) and off-diagonal entries \(-J_1,-J_2 e^{ik_{\rm cell}}\). The independently determined zero of its determinant gives \(h^2=J_1J_2\), while the slope of its small singular value gives \(v=4J_1J_2/(J_1+J_2)\) in site units. The full finite-matrix polar correlations give fringe exponent \(0.2499812\) from \(128,256\) and velocity \(1.59997\), compared with the prediction \(1.6\). These two Hamiltonians belong to the same Ising critical class for the observed ordering; they have different speeds. At the commuting endpoint \(g=0\), thermal domain walls give \(b_{i,i+r}=\tanh(J/T)^r\) on the infinite chain. A long low-temperature plateau in a finite sample there can be a crossover. [Alternating-chain primary results](https://doi.org/10.1103/PhysRevB.66.144401)

## A second prediction away from equilibrium

Switch off a short uniform pulse \(-J\,\delta g(t)\sum_i X_i\), choosing unit integrated source in linear response. In the symmetric ground state \(\delta Y_i=A\delta\langle X_i\rangle\) also during the subsequent release. For \(J=\hbar=1\), the causal response at \(t>0\) is

\[
 \chi_Y(t)=A\,\frac{8}{L}\sum_{0<k<\pi}
       \frac{\sin^2k}{e(k)^2}\sin[4e(k)t].
\]

The native current-free uniform drive couples to \((k,-k)\) pairs, with squared matrix element \(4\sin^2k/e(k)^2\). Thus the threshold and the time dependence are fixed by the chain. Direct logical many-body release under small positive and negative pulses on eight sites, followed by a physical two-qubit partial trace, agrees with this yield kernel within \(6.5\times10^{-10}\) at the tested points.

At criticality \(x\to2/\pi\). Near \(k=0\) the integrand weight tends to one and \(4e(k)\sim4k\). Integration of this endpoint of the retarded sine transform gives

\[
 \chi_Y(t)=\frac{\operatorname{atanh}(2/\pi)}{\pi t}+O(t^{-3/2}),
 \qquad
 \frac{\partial Y_i}{\partial g}\bigg|_{g=1}
   =\frac{\operatorname{atanh}(2/\pi)}{\pi}\log L+O(1).
\]

The thermodynamic limit precedes the long-time limit. The upper band edge supplies the oscillatory \(t^{-3/2}\) correction. The static result follows independently from \(\partial_g x=L^{-1}\sum\sin^2 k/e(k)^3\). The predicted coefficient is \(0.2395184\) in the specified units. The last size doubling gives \(0.2395063\) for the static coefficient. At \(t=256\) a \(65{,}536\)-mode ring gives \(t\chi_Y(t)=0.2366273\) directly, or \(0.2396192\) after averaging the kernel over one upper-edge period fixed by the band. The complete unsmoothed and smoothed checks are archived. This is algebraic memory of an operational yield in an isolated system; inserting a relaxation time would miss it. The critical residue and its different measured exponents do not produce a Lorentzian tensor or a common vacuum entropy per optical area.

The experiment demonstrates collective organization of coherent comparisons and their operational charge, a separate nonanalytic availability susceptibility, and a native first-order resource frontier with a measurable budget current. A conclusive test of gravitational phase selection must identify a similarly independent regional budget and flux for the complete transported observer algebra and show how its response pairs with independently priced proper area at fixed volume. The present one-dimensional registers do not supply that identification. [Runnable calculation](ordering.py) · [Complete numerical record](ordering.json)
