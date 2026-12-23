# Modular compatibility and virtual exchange on overlapping regions

A connected spin Hamiltonian gives an exact statistical exchange for neighboring regions of its singlet vacuum. A virtual source changes both terms. The entropy carried by the rotationally invariant observables changes by the opposite of the change in the mean logarithmic dimension of their spin representation. The vacuum selects the measure on representations. A separately calibrated spin-flux meter gives a different response.

## What follows from overlap consistency

For two windows \(AB,BC\) in a faithful, finite-dimensional Markov reference \(\sigma\), strong subadditivity is saturated. Writing \(K_U=-\log\sigma_U\) and embedding each regional operator in \(ABC\), one obtains
\[
K_{AB}+K_{BC}-K_B-K_{ABC}=0 .
\]
Tracing this identity against a two-sided virtual tangent gives an inclusion–exclusion law for the modular expectations. At finite displacement it gives \(D_{ABC}+D_B-D_{AB}-D_{BC}=I_\rho(A:C\mid B)\), where the four relative entropies use the corresponding reductions of \(\rho,\sigma\). If independently measured geometric responses obey the same inclusion–exclusion law, then the difference of matter and geometric responses obeys that law. Its value on an individual window is still free. For example, a nonzero response proportional to the number of sites in each window satisfies inclusion–exclusion identically. [Markov structure theorem](https://arxiv.org/abs/quant-ph/0304007)

For the cuts covered by the vacuum null-plane theorem, individual horizon generators carry local stress weights. At each transverse position two cut heights have the same unordered pair of values as their minimum and maximum. The four weighted integrals therefore obey the Markov relation. This compares physical stress responses across shapes. A fixed Minkowski null plane has transverse area element \(d^{d-2}y\) for all its cuts, independently of a change in the matter state. A response of the geometry to that state would be further physical information. A half-sided modular inclusion under its standardness and domain hypotheses supplies a positive translation generator and constrained modular commutators. Proper common-standard inclusions of this kind cannot arise from strictly nested finite-dimensional algebras with a common cyclic separating vector, by the dimensions of their cyclic orbits. The finite calculation below tests regional reductions and recovery. [Null-plane vacuum modular Hamiltonians](https://arxiv.org/abs/1703.10656) · [Half-sided modular inclusions](https://arxiv.org/abs/math/0412061)

## A symmetry-selected regional reference

Take the rotationally invariant measurements on a region \(U\) of spin-\(1/2\) systems, with no external orientation frame supplied to this observer. These are all scalar operators, including spin couplings, multiplicity matrices, and the central projectors onto total spin \(j\). If a complete preparation is a singlet, its regional density operator commutes with every rotation. Schur's lemma gives
\[
\mathcal H_U=\bigoplus_j \mathcal M_j\otimes V_j,\qquad
\rho_U=\bigoplus_j q_j\otimes I_{d_j}/d_j,\qquad d_j=2j+1.
\]
Here \(q=\bigoplus_jq_j\) is normalized in the sum of the ordinary multiplicity-space traces and \(p_j=\operatorname{tr}q_j\). Measuring the spin sector and erasing the magnetic index gives \(q\). Appending the known mixed representation in each sector recovers \(\rho_U\). The same channel works for every invariant preparation. Thus for any two faithful invariant states the relative entropies agree, and their relative modular cocycles obey
\[
 \rho_U^{it}\sigma_U^{-it}=\bigoplus_j(q_{\rho,j}^{it}q_{\sigma,j}^{-it})\otimes I_{d_j}.
\]
The fixed sector factors cancel from the comparison of states, while the ordinary regional logarithm retains the central observable \(Z_U=\sum_j\log d_j\,P_j\). Hence \(K_U=\iota(K_{\rm inv})+Z_U\) and \(S(\rho_U)=S(q)+\langle Z_U\rangle\), where \(\iota\) embeds each multiplicity block. Counting the magnetic multiplicity in the algebra trace instead would move this term into the definition of its entropy. The physical observer here has global rotation symmetry and invariant probes. Gauge theories require their own gluing prescription. [Gauge representation entropy](https://arxiv.org/abs/1109.0036) · [Operator-algebra error correction](https://arxiv.org/abs/1607.03901)

If \(\sigma_U=I/\dim\mathcal H_U\) for each region in a cover, all these regions simultaneously satisfy
\[
\Delta S_{\rm inv}+\Delta\langle Z_U\rangle
=-D(q_\rho\Vert q_\sigma),\qquad
\delta\langle K_{\rm inv}\rangle=-\delta\langle Z_U\rangle .
\]
The first statement holds for finite changes. The second holds for every differentiable invariant preparation about the reference. Sector populations may vary freely. Exact regional recovery gives the entropy decomposition. The tracial physical marginal of the ground state makes its sum stationary.

This reference also exposes a limitation of demanding stationarity on *all* symmetric states. At a faithful invariant \(\sigma_U\), suppose the available tangents span every trace-zero invariant Hermitian matrix. Then one available linear combination is \(K_U-(\operatorname{tr}K_U/\dim\mathcal H_U)I\). Its expectation against \(K_U\) is the squared Hilbert–Schmidt norm of that combination. Stationarity on this entire space therefore forces \(K_U\) to be scalar. At the ladder reference \(K_{\rm inv}\) is itself central in the scalar algebra, although its eigenvalue depends on \(j\). A change in sector populations gives the nonzero modular *expectation* below. The corresponding reference modular automorphism acts trivially on invariant observables. A nontrivial curved modular flow requires a different realization, or a physically smaller space of equilibrium tangents. Fixing a different list of charges by hand would leave that space unexplained.

## Interacting singlet ladder

Let \(s_i,\bar s_i\) be the upper and lower spins of rung \(i\), \(T_i=s_i+\bar s_i\), and \(P_i=T_i^2/2\) the triplet projector. On a periodic ladder take
\[
H_0=\sum_i P_i+\kappa\sum_i T_i\cdot T_{i+1},\qquad 0<\kappa<1/2 .
\]
All bonds between neighboring rungs are present. The product of rung singlets is annihilated term by term. The bound \(T_i\cdot T_{i+1}\ge -(P_i+P_{i+1})\) gives \(H_0\ge(1-2\kappa)\sum_iP_i\), proving uniqueness and a system-size-independent lower bound on the gap. Every window of the upper leg is tracial because its spins have singlet partners on the lower leg. This result holds simultaneously on overlapping windows and throughout this interval of rung interactions.

A correlated representative of the same gapped phase is obtained by applying two layers of nearest-neighbor SU(2)-invariant exchange gates to the lower leg and conjugating the Hamiltonian by the circuit. The interactions have finite range and the vacuum now has correlations between rungs. At exchange angle \(0.63\), neighboring rungs have \(0.424699\) nats of mutual information on the four-rung specimen. All upper-leg reductions and responses to upper-leg sources agree by partial-trace invariance. This construction is exactly related to the singlet product by a finite-depth circuit. Generic deformations of the reference can change the leg's Schmidt spectrum.

For the numerical check, use \(\kappa=0.18\) and four rungs. Define \(h_i=s_i\cdot s_{i+1}\) and compare the ground states of \(H_0+tV\) for two independent scalar sources, \(V_1=\sum_i h_i\) and \(V_2=h_0h_2+h_1h_3\). Derivatives are taken at \(t=0\). These virtual sources are specified by spin couplings. The solver diagonalizes the full reference Hamiltonian, differentiates its isolated ground vector using the excited-state resolvent, and checks the slopes by independently diagonalizing at positive and negative sources. The four windows are \(012,123,12,0123\). The measured many-body gap is \(1\) in rung-exchange units.

| Window and source | \(\delta\langle K_{\rm inv}\rangle\) | \(\delta\langle Z_U\rangle\) | \(\delta\langle\sqrt{T_U^2}\rangle\) | Flux comparator residual |
|---|---:|---:|---:|---:|
| \(012,\ V_1\) | +0.21132536 | −0.21132536 | −0.32636167 | −0.04220420 |
| \(123,\ V_1\) | +0.21132536 | −0.21132536 | −0.32636167 | −0.04220420 |
| \(12,\ V_1\) | +0.25120708 | −0.25120708 | −0.32337200 | 0 |
| \(0123,\ V_1\) | +0.36214578 | −0.36214578 | −0.61012256 | −0.11181951 |
| \(0123,\ V_2\) | −0.04105905 | +0.04105905 | +0.04365816 | −0.00714381 |

Here \(T_U=\sum_{i\in U}s_i\). The last column is \(\delta\langle K_{\rm inv}\rangle+\alpha\,\delta\langle\sqrt{T_U^2}\rangle\). The two-spin calibrator has sectors \(j=0,1\). Their independently known readings give \(\alpha=\log 3/\sqrt2\) when the spin-flux norm is scaled to the representation count on this calibrator. On four spins the two sources give different ratios \(\delta\langle Z_U\rangle/\delta\langle\sqrt{T_U^2}\rangle\), even allowing an arbitrary common scale. The flux is an independently measurable Casimir. Interpreting it as proper area would require a separate distance construction.

The full upper-leg reference is Markov on the tested overlaps. At \(t=0.031\), \(I(0:3\mid12)\) is \(1.36918\times10^{-4}\) nats for leg exchange and \(1.93166\times10^{-5}\) for the four-spin source. Relative entropy before and after eliminating each region's magnetic index still agrees to numerical precision. Sector centers commute within their own regional algebra. On the joint upper leg, \(\|[Z_{012},Z_{123}]\|=0.15099182\), and \(\|Z_{012}+Z_{123}-Z_{12}-Z_{0123}\|=1.38629436\). Thus exact statistical exchange on all four windows leaves open the compatibility of the prospective geometric observables themselves. Equality as operators with commuting classical area functions on the full leg would contradict the first measurement. Agreement of selected low-energy expectation values is a weaker condition.

## What this supplies to the relational equation

This gives a physical route to a nonzero virtual exchange at a ground-state reference. For gravity, the invariant algebra here would have to coincide operationally with the designated matter algebra. Its central response would have to equal \(\eta_\epsilon\delta A\) for areas obtained from shared spectral rods at fixed proper volume. The proper-distance detector excess information \(E_\epsilon\) of the BCC experiments has not been identified with \(Z_U\). The ladder has a gap and no constructed three-dimensional Lorentzian ball.

The interface block identity already appears in WP16. The explicit connected vacuum, virtual sources, comparison across overlaps, and held-out flux comparison test how that identity can acquire an extremum and where its geometrical interpretation requires more evidence. The earlier WP17 experiments specify different regional charges and seam conditions. [WP16 interface analysis](../../../../research-history/working-papers/wp16-spectral-area/WP16A_physical_geometric_entropy.md) · [WP17 connected regional construction](../../../../research-history/working-papers/wp17-boundary-charges/WP17H_common_connected_boundary_realization.md)

From the workspace root run the following with NumPy, SciPy and threadpoolctl.

~~~powershell
python -B investigations/statistical-mechanics/statistical-origin/modular/ladder.py
~~~

The script recomputes the regional spectra, virtual responses, relative-entropy equalities and the circuit check. [Solver](ladder.py) · [Numerical results](results.json)
