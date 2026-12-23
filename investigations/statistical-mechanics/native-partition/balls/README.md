# What the region actually measures in the spatial and temporal latch ensemble

A local physical energy perturbation can change the regional matter state, the conditional completion entropy, and the area read from the same latches. The three responses are measurable here. At the thermal reference the completion slope equals the negative modular slope. Its spatial dependence differs from the volume-corrected area response. The discrepancy survives a macroscopic limit with finite integrated modular response and positive flat capacity density.

## State, comparison and sources

Take the native spinless Fock field and the two three-state latches at every vertex of an even periodic cubic lattice. The chemical potential is zero, the inverse temperature and \(\hbar\) are one. We use the Hamiltonian in the [common construction](../README.md). Here \(e_i=(1+0.30n_{b,i})(0.70+0.40n_{a,i})m_i\) is an actual onsite term. Vary \(H\) by \(+s\sum_i f_i e_i\). The bond term of the original Hamiltonian is included in the physical energy and in the Gibbs state. The retained local matter-energy readout allocates half of each incident hopping term to each endpoint. The total-energy readout adds the two latch energies. These two measured densities are archived.

Use an ordinary thermal comparison at fixed mean **original** \(H\), admitting exchange with a zero-chemical-potential bath. The unique small thermostat adjustment follows from \(d\langle H\rangle/d\beta=-{\rm Var}(H)<0\). At the reference, for either the connected lattice or its onsite limit, \(\beta'=-\partial_s\langle H\rangle/\partial_\beta\langle H\rangle\). The adjustment includes the uniform response to each localized source and uses no area data. The actual global annealed Gibbs state includes all the dark-frame sectors with their preparation probabilities. The main preparation permits exchanging their statistical weights; an explicitly frozen-record control appears below. An isolated experiment with a frozen local matter occupation at zero hopping cannot carry out this thermal comparison.

In units of the flat reference lattice spacing, take a torus of side \(16L\), spherical windows of centers \(L(0,0,0),L(1.15,0.35,-0.50),L(-1.10,0.80,0.45)\), and radii \(L(2.70,2.50,2.85)\), respectively. All three windows overlap. Sources 1–3 are Gaussian onsite energy perturbations centered at \(L(0.20,0.10,0)\), \(L(2.50,-0.40,0.10)\), and \(L(-1.45,2.05,0.50)\), with standard deviation \(0.8L\) and discrete sum one. \(B\) reads the matter occupations and their full number-preserving coherences inside its window. \(E\) contains the latches as well as the rest of the matter. There is no choice of a quadratic weighting of the matter in this prescription.

## Actual regional logarithm and the connected correction

At hopping \(t=0\) each local Hamiltonian is an 18-state matrix. At \(\beta=1\) its Gibbs trace gives \(p_m=0.3008660723,\ p_a=0.2489734812\). In particular,
\[
 K_{B,0}={\rm const}+\log[(1-p_m)/p_m]\sum_{i\in B}m_i,\qquad
 \log[(1-p_m)/p_m]=0.84317710.
\]
This formula follows from restricting the physical Gibbs state. For a fixed regional algebra \(\delta\langle K_B\rangle=\mathrm{Tr}[-\log r_B\,\delta r_B]\). The local Kubo slope of this quantity for a unit energy source is \(-0.1461498992\), and its temperature derivative is \(-0.1400347024\). The same source gives \(\partial_s p_a=-0.0065789133\). Normal, spatial and matter subsystems already interact within each cell.

The weak-hopping calculation concerns the **connected cubic lattice**. Give each hopping bond its own amplitude for purposes of expansion. A sign rotation \(c_i\mapsto-c_i\) at a site flips the sign of each incident amplitude and preserves the onsite source, rod readouts and all regional entropies. The latter holds even across a detector boundary, because that rotation is local and the matter algebra on either side is invariant. At degree two, only two occurrences of the very same bond survive. On an even cubic torus every term of odd total degree vanishes. With only one active bond the rest of the reference and perturbed Gibbs state factorize completely. Each second-order coefficient can therefore be calculated from an independent diagonalization on its two sites (324 states) and summed over the *actual* cubic edges.

For an interior bond the entropy calculation retains both endpoint matter modes. On a crossing bond it retains only the inside mode while the source can act on either endpoint. Exterior bonds have zero contribution to a fixed-temperature regional entropy. The source and temperature derivatives of the total energy include all bonds to determine the thermostat. Duhamel divided differences of the full density matrix supply the responses, retaining noncommuting latch transformations. In particular the \(01,10\) entry of the two-matter modular logarithm divided by \(t\) is approximately \(-1.15447\) at \(t=0.02\). The regional logarithm therefore acquires genuine off-diagonal hopping terms.

The reduction to single-bond coefficients is exact through \(t^2\) at finite lattice size. Their numerical evaluation uses Richardson extrapolation at bond amplitudes 0.04 and 0.02. Halving both steps changes the tabulated second-order coefficients by at most \(1.7\times10^{-8}\). In the tables at \(t=0.05\), algebraic quantities such as the thermostat are computed from their second-order input; differences caused by retaining ensuing powers are of order \(t^4\). There is no all-orders finite-\(t\) error estimate uniform in \(L\). The exact thermodynamic statement below uses \(t=0\).

## The physical conditional replica

Define the maximum over compatible extensions of the measured matter state \(r_B\) with total mean native energy fixed to \(E_0\):
\[
 S^*_{E_0}(E|B;r_B)=\max_{\sigma_B=r_B,\ \operatorname{Tr}H\sigma=E_0}\{S(\sigma)-S(r_B)\}.
\]
For a physical source-lift \(\rho_s\), its attained conditional entropy is a lower bound. \(S(\rho_0)-S(r_B)\) is an upper bound by the Gibbs variational principle. Their difference is exactly \(D(\rho_s\Vert\rho_0)\), of order \(s^2\) at a smooth faithful reference. Both derivatives equal \(-\delta\langle K_B\rangle\). This controls the optimization error through first order even if the trial lift is not the finite-source optimizer. The relative entropy here concerns the complete state; no finite-source Petz recovery or equality in data processing is presumed.

Sewing complete copies through every physical index gives the numerator of \(\mathcal Q_n={\rm Tr}\rho_{EB}^n/{\rm Tr}r_B^n\). Sewing just the regional matter indices gives its denominator. The two traces can be measured separately by cyclic permutation operators on independent preparations, with their ratio formed from those readings. Differentiating the ratio reproduces the attained conditional entropy. In a separate 4,096-cell \(t=0\) test, we evaluated the logarithms of both traces directly at \(n=1\pm0.0005\), using the complete 18 levels including both internal frame records. A source coupled equally over 33 sites, and both source signs were re-equilibrated at the original total energy. At source amplitude 0.04 the three conditional-replica slopes were \(0.140470738,\ 0.140764030,\ 0.087047479\). Their maximum-entropy first-order predictions were \(0.140470765,\ 0.140764057,\ 0.087047492\). This comparison checks the physical statistical derivative independently of the rod measurement. [Replica records and linked coefficients](regions.json)

## Fixed-volume area and curvature without fitting

The normalized spatial charge per attempted binary transfer is \(\ell=\xi/(1-p_a/2)\). Once \(\xi=1-p_a(0)/2\) is fixed, homogeneous \(\ell_0=1\) at \(t=0\). For a smooth weak source put \(u=\delta\log\ell=\delta p_a/(2-p_a)\). The isotropic ray/rod interpolation tested here has \(h_{ij}=\ell_0^2(1+2u)\delta_{ij}\). The geometry is reconstructed here from local pooled rods and the prescribed locally isotropic interpolation. A physical Lorentzian transport cone has to be checked independently.

Writing the following integrals in flat material coordinates with radius \(R\), first-order displacement of the boundary at fixed proper volume gives
\[
 \delta A|_V=\ell_0^2\left(2\int_{\partial B}u\,dA_m-\frac6R\int_B u\,dV_m\right),\qquad
 \delta R^{(3)}=-4\ell_0^{-2}\Delta u .
\]
The first expression uses the round reference sphere's constant mean curvature. The smooth source does not have to be radial. The corresponding geodesic sphere, adjusted to the same volume, has the same first area derivative. Direct integration of \(\frac12 w_B\delta R^{(3)}\) from the spatial Laplacian of the measured response field gives the opposite of the area slope within \(2\times10^{-8}\) on all 72 comparisons. Equivalently \(2\pi\delta{\cal C}_{\rm spec}=-\delta A|_V\) within this interpolated geometry. The finite-spacing input for \(u\) at weak hopping includes contributions of both the onsite source and its six translated nearest neighbors. No scalar potential is solved by imposing a curvature equation.

The independent planar port measurement supplies \(\eta_{\rm port}=(1-p_a)\log2/\ell_0^2\), equal to 0.520571914 at \(t=0\) and 0.520303816 at \(t=0.05\) through the specified order. Every ball and every source uses the same calibration for each hopping law. This coefficient measures heralded open-slot capacity. Whether it equals the conditional entropy density is the comparison being made.

**Choice of moving detector.** At each source value compare the measured matter state against its reference evaluated in the *same* moving volume-matched window. Changes in the number of material sites then cancel from the source derivative of this difference. Its first variation is the fixed-reference \(K_B\) pairing above. For an un-subtracted moving detector, advection contributes \(s_m\,\delta V_m\) to the product-state matter entropy, with \(s_m=0.61159634\) nats per material cell and \(\delta V_m=-3\int_B u\). The raw shifts are archived; at \(L=12\) the central comparison has \(+0.006350\) nats of raw entropy advection. A whole-site mask at finite spacing changes in discrete steps. The area/curvature comparison is the smooth interpolation of priced rods, and a continuous shape derivative of a lattice readout can be obtained by averaging translations of the cut or by using boundary shells coarse compared to the site. We tabulate actual fixed-reference finite-site modular sums and an explicitly identified macroscopic geometric contribution. The leading material site-selection error for a smooth density of order \(L^{-3}\) is \(O(L^{-1})\) since only \(O(L^2)\) cells meet the boundary.

## Nine comparisons and their absolute scale

The following values at \(L=12,\ t=0\) are changes per unit physical source, in nats where an entropy coefficient is present. The signed defect is \(\delta\langle K_B\rangle-2\pi\eta_{\rm port}\delta{\cal C}_{\rm spec}\). The correction from the shape-matched optimization is second order in source amplitude.

| Ball | Source | Actual \(\delta\langle K_B\rangle\) | \(\delta S^*_{E_0}\) | \(\eta_{\rm port}\delta A|_V\) | Signed defect |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | −0.143249 | +0.143249 | +0.000344 | −0.142905 |
| 1 | 2 | −0.065968 | +0.065968 | −0.000003 | −0.065971 |
| 1 | 3 | −0.064033 | +0.064033 | −0.000007 | −0.064040 |
| 2 | 1 | −0.130050 | +0.130050 | +0.000271 | −0.129780 |
| 2 | 2 | −0.107675 | +0.107675 | +0.000150 | −0.107525 |
| 2 | 3 | −0.014769 | +0.014769 | −0.000037 | −0.014805 |
| 3 | 1 | −0.129196 | +0.129196 | +0.000228 | −0.128969 |
| 3 | 2 | −0.009316 | +0.009316 | −0.000034 | −0.009349 |
| 3 | 3 | −0.135333 | +0.135333 | +0.000267 | −0.135066 |

For several comparisons any positive \(\eta\) gives a signed defect, regardless of the aperture calibration. Including the connected \(t^2\) correction at \(t=0.05\) gives the respective signed defects
\[
 \begin{pmatrix}
 -0.141044&-0.065124&-0.063219\\
 -0.128096&-0.106137&-0.014615\\
 -0.127295&-0.009225&-0.133311
 \end{pmatrix}.
\]
Even the two responses involving physical energy differ. For the first comparison \(2\pi\int_B w_B\,\delta e\,dV=-11.36722\) from the retained matter-energy readout, compared with the measured thermal modular cost \(-0.143249\). The corresponding connected values are \(-11.22649,-0.141400\) to the computed order. The quadratic weight was used solely as a prediction against the actual regional logarithm.

There is an analytical scale test. Keep each integrated source strength fixed and scale all distances, source widths and the torus size by \(L\). The thermostat is \(O(L^{-3})\). The measured \(u(x)\) is likewise \(O(L^{-3})\), giving \(\delta A|_V=O(L^{-1})\). The matter sum instead has a finite limit. For ball 1 and source 1 it approaches \(-0.14324516\) at \(t=0\). At \(L=1,3,6,12\), the actual site sums give \(-0.143514,-0.143194,-0.143254,-0.143249\) while \(\eta_{\rm port}\delta A|_V=0.004132,0.001377,0.000689,0.000344\). Changing the detector to a different fixed, finite \(\eta\) preserves this scaling conclusion. The same powers hold for the explicitly calculated second-order coefficient in hopping, since it is a finite-range sum of translates. This is the macroscopic limit of the thermal reference at fixed lattice spacing and density per proper face. It does not establish the same limiting defect in a putative quantum-critical vacuum.

## Conserved-record control

Both latches have an antisymmetric dark port label. With unitary native time evolution their local dark-sector projectors are conserved. Freeze every local two-latch sector probability at its original Gibbs value and rethermalize only the internal states within each sector. Use the source difference \(f_1-f_2\). Its zero spatial sum gives zero first slope of the total energy and of all translationally invariant conserved moments at the homogeneous reference. The thermostat and chemical-potential corrections vanish to first order; local matter exchange still uses the thermal preparation. The two-state-sector density was calculated by projecting \(e^{-H_s}\) onto each local dark-sector block and independently normalizing that block to its measured reference probability. The resulting modular and area responses are archived with no adjustment to the original port coefficient. The fixed-energy entropy bound also applies on this smaller space of admissible lifts, since the reference Gibbs state still maximizes total entropy there. This is an explicitly different preparation from annealing all sectors.

Individual dark-weight derivatives in this control were below \(4.1\times10^{-13}\). The limiting modular slopes for the three balls are \(-0.07749,-0.02242,-0.11996\), while their area contributions are \(+0.003336/L,+0.001157/L,+0.002509/L\). The persistent absolute response thus survives freezing the conserved records as well as removing the first-order global energy and number shifts.

The calculation establishes a test of the source-normalized absolute defect, the physical replica and the actual regional algebra on the common ensemble. Hopping makes the rods and the modular generator responsive to neighboring matter, yet through the controlled orders their responses retain different spatial weights. Identifying the matter logarithm with a Lorentzian-ball lapse would require a specifically different long-distance organization of this same native partition function. [Solver](regions.py) · [All sources, sizes, replica values, curvature and charge controls](regions.json)

Run \(\texttt{python -B investigations/statistical-mechanics/native-partition/balls/regions.py}\) from the workspace root with NumPy, SciPy and threadpoolctl. The optional \(\texttt{--write}\) regenerates the JSON records.

