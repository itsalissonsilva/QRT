# The native clock equation and the static response of the cubic docking ensemble

The temporal register participates in the transfer matrix, and its normal vertex carries the energy of the transported particles. The same calculation yields a finite restoring force on the register. Both effects can be measured independently. In the stable finite-temperature phase at weak nonzero hopping, ordinary physical matter-energy perturbations give a finite long-wavelength deformation. Their gravitational pole residue is zero even though the density of compatible registers is positive.

## One transfer matrix, independent physical clock changes

Work at inverse temperature one on the periodic cubic lattice, initially in finite volume, with one spinless matter orbital and two three-state latches per site. Write \(|+\rangle,|-\rangle\) for the bright and dark open frames and \(|c\rangle\) for a closed port. Each dark state remains in the physical trace. On latch \(r=a,b\) write \(n_r=|c\rangle\langle c|,\ X_r=|c\rangle\langle+|+\mathrm{h.c.}\), \(Z_r=|c\rangle\langle c|-|+\rangle\langle+|\). Let \(m_i\) measure matter occupation, \(T_{ij}=c_i^\dagger c_j+c_j^\dagger c_i\), \(N_i=1+0.30 n_{b,i}\), \(g_i=1+0.40n_{a,i}\), and \(E_i=(0.70+0.40 n_{a,i})m_i\). The specified microscopic Hamiltonian is
\[
 H=\sum_i(0.35n_{a,i}+0.55n_{b,i}-0.40X_{a,i}-0.30X_{b,i})+H_m,\qquad
 H_m=\sum_i N_i E_i-\frac t2\sum_{\langle ij\rangle}(N_i g_i+N_j g_j)T_{ij}.
\]
Time parameters, lengths and \(\hbar\) are in the units of the native experiment. The temporal cost reader returns \(N=1\) or \(1.30\) per reference tick, conditional on the frame. The spatial pooled reader has length \(1/(1-\langle n_a\rangle/2)\). With lengths normalized to their reference, the scalar deformations are \(j=-\delta\langle n_a\rangle/(2-\langle n_a\rangle_0)\) and \(\nu=\delta\log\langle N\rangle\).

The transfer operator \(T(\tau)=e^{-\tau H}\) glues by summing over the complete intermediate frame and fermion basis. For example, where the matter occupation is zero and \(t=0\), a temporal latch has matrix elements \(\langle c|T(d\tau)|+\rangle=0.30\,d\tau+O(d\tau^2)\), \(\langle c|T(d\tau)|c\rangle=1-0.55\,d\tau+O(d\tau^2)\). Its open dark frame supplies an independent diagonal weight. Fixed-cost histories therefore carry transition amplitudes, energy weights and frame multiplicities. An ordinary field conjugate to \(n_{b,i}\) alters their distribution. The static susceptibility of \(n_b\) to \(+s n_b\) is −0.16651845 in an isolated cell. The joint spatial/temporal susceptibility matrix is nonsingular, allowing the spatial readout to be kept fixed while changing the clock locally. The positive definite transfer gives real-time unitary evolution \(e^{-iuH}\). Assigning a relativistic boost or common light cone needs an additional spectral experiment. This native model has a material rest frame.

## The exact physical normal vertex and its stationarity identity

Clamping the temporal choices while varying their continuous cost in the matter term gives
\[
 V_i=E_i-\frac t2 g_i\sum_{j\sim i}T_{ij},\qquad
 \sum_i N_i V_i=H_m .
\]
Thus the local logarithmic rate couples to a valid allocation of physical retained matter energy. Relative to assigning half the bond energy to each endpoint, the allocation differs by a bond divergence. The two assignments have identical spatial sum. The coherent material clock has its own energy, which must be included in a measurement of the *total* generator.

There is a variation internal to the ensemble without clamping any cost. Put \(Y_b=-i(|c\rangle\langle+|-|+\rangle\langle c|)\). In a Gibbs state or a stationary eigenstate, cyclicity gives
\[
 0=\langle i[H,Y_{b,i}]\rangle
 =\langle (0.55+0.30V_i) X_{b,i}+0.60 Z_{b,i}\rangle.
\]
The microscopic equations \([n_b,Y_b]=-iX_b\), \([X_b,Y_b]=2iZ_b\) give this result directly and keep the nonuniform preparation intact. The stationarity is under unitary frame rotations. Equivalently Gibbs free energy is minimized at the measured density matrix, and the free energy for fixed local mean clock has its own positive Hessian there. These statements concern a material coordinate with inertia, a two-level mixing matrix element and a frame multiplicity.

At \(t=0\) the matter term in the last equation is \(+0.0117594503\) and the two material terms sum to \(-0.0117594503\). An onsite source \(+s e_i,\ e_i=N_i E_i\) changes the vertex as well as the state. Differentiating stationarity gives a contact \(+0.30\langle E_i X_{b,i}\rangle\), equal to \(+0.0117594503\) at this reference. The slope of the original stationarity observable is \(-0.0117594503\). The calculation also checks the contact on an actual connected dimer. A matter energy appears in the microscopic normal balance, but the independent material terms and coherence observable remain in it. Relabeling \(N_i\) as a multiplier would lose these measured contributions.

## Measuring the reciprocal response and the spatial-gradient coefficients

For \(H+sO\), the static response of a fixed observable \(A\) at \(\beta=1\) is
\[
 \partial_s\langle A\rangle=\langle A\rangle\langle O\rangle-
 \sum_{u,v}\frac{p_u-p_v}{E_v-E_u}A_{uv}O_{vu},
\]
with the continuous value on degenerate eigenvalues. The response of the isolated-cell closed spatial probability to \(+s e\) is \(-0.0065789133\); the retained energy changes by \(-0.1533549152\). The reverse energy response to a spatial-latch field is the same mixed derivative. At \(t=0.05\) a local energy source at the other end of a native dimer changes the rod latch by \(-1.05614\,10^{-5}\). Direct rediagonalization at opposite source signs agrees with the independent Kubo derivative. The connected response uses no externally adjusted rod history.

Let \(C_1\) be a single-site susceptibility, \(C_{2,s}\) the endpoint self-response and \(C_{2,n}\) the other-end response of a dimer. Through order \(t^2\), the complete infinite cubic answer is
\[
 C(k)=C_1+6(C_{2,s}-C_1)+2\sum_{\alpha=1}^3\cos k_\alpha\, C_{2,n}+O(t^4).
\]
An onsite trace vanishes for a single hop, and at second order each fermion path must return across the same edge. The sign of \(t\) is reversed by the sublattice sign transformation even with local diagonal sources. Hence the omitted terms begin at fourth order, at fixed temperature on the bipartite lattice. Bond readouts and bond sources include half their coefficient at each measured endpoint. The reported finite-\(t\) estimates retain each single-bond answer exactly and omit clusters of two or more distinct bonds. No numerical bound on those higher-order terms at \(t=0.05\) is claimed.

At \(t=0.001\), for an onsite energy source the resulting estimates are

| \(k_x\), \(k_y=k_z=0\) | \(j'/\rho'\), retained physical energy | \(-\widehat k^2 j'/\rho'\) |
|---|---:|---:|
| 0.2 | −0.02450033 | 0.000976751 |
| 0.1 | −0.02450033 | 0.000244799 |
| 0.05 | −0.02450033 | 0.000061238 |

Here \(\widehat k^2=4\sum_\alpha\sin^2(k_\alpha/2)\). A source on the full retained energy density gives \(j'/\rho'=-0.02449954\) at \(k=0\). A chemical field on occupation instead gives \(+0.04999644\) there when the response is divided by the change in the same physical energy. The raw results include another orientation, the bare energy, the total energy including latches, and both endpoint allocations. A fixed-mean-total-energy thermostat alters the spatial zero mode; nonzero Fourier modes retain the quoted responses in the uniform reference. [Native traces and sources](normal.py) · [Raw static responses](results.json)

There is a separate test of the term linear in scalar curvature. Perform the local Legendre transform of \(\log Z\) with respect to the two direct latch fields. At the native reference its static Hessian in the variables \((j,\nu)\) is the inverse of the Kubo susceptibility transformed to those variables. To predict its gradient coefficient, take the two-hop curvature of the **microscopic bond trace** first. For a bond hopping vertex \(L=\partial_t H_{ij}\), the coefficient of \(t^2\) in the clamped-source \(\log Z_{ij}\) is \(\tfrac12\sum_{uv}(p_u-p_v)|L_{uv}|^2/(E_v-E_u)\) on the product of the two independent onsite source ensembles. The first hopping derivative is zero. One endpoint field derivative at each end gives the leading nearest-neighbor Kubo susceptibility. Matrix inversion then gives
\[
 \Gamma^{(2)}(k)-\Gamma^{(2)}(0)
 =\widehat k^2t^2
 \begin{pmatrix} -0.01432185 & 0.00563387\\
                   0.00563387 & 0.01640391\end{pmatrix}
 +O(t^4\widehat k^2),
\]
at small momentum, with fixed reference units. The last displayed digits come from centered onsite source steps 0.004 and 0.008. Absolute changes on halving the step were below \(2.5\,10^{-8}\). Independent finite-\(t\) dimer traces reproduce this leading matrix. The two eigenvalues of the uniform Hessian are approximately \(17.11\) and \(75.77\) at \(t=0.001\) in the one-bond approximation.

For comparison, on a static time-symmetric slice without boundary the covariant integral \(\int\sqrt g R^{(4)}\) reduces to \(\int N\sqrt h R^{(3)}\). With \(h=e^{-2j}\delta,\ N=1+\nu\), integration by parts gives its quadratic gradient terms \(2(\nabla j)^2-4\nabla j\cdot\nabla\nu\). A single coefficient for this invariant would require \(D_{\nu\nu}=0,\ D_{j\nu}=-D_{jj}\) in the Hessian. The native trace instead yields a positive clock-gradient term and fails the second test as well. These data allow several independent terms consistent with cubic symmetry. They do not isolate an unambiguous \(b\) from their sum. The uniform positive cost dominates the negative spatial gradient entry at sufficiently long wavelength. A gravitational conformal instability or Einstein saddle cannot be inferred from the sign of that entry.

## Excluding a hidden static pole on the connected weak-hopping phase

This statement goes beyond truncating the one-bond expansion. For the unperturbed product \(H_0=\sum_i H_{\mathrm{loc},i}\), expand the full quantum trace in time-ordered insertions of the actual hopping. The bond norm is at most \(v=1.82 |t|\). Schatten Hölder bounds each term after division by the product partition function by the product of the inserted norms: choose the Schatten exponent of each free propagation \(e^{-sH_0}\) to be \(\beta/s\). Operators on disjoint sites commute in these even fermionic traces and the uncoupled Gibbs trace factorizes. Sorting a support into connected edge sets gives a polymer activity bounded by \((e^{\beta v}-1)^m\) for a connected set of \(m\) edges. This factor sums repetitions with their factorials.

There are at most \(36^m\) connected sets of \(m\) cubic edges containing a specified vertex, by encoding a canonical doubled-edge tour with \(2m\) unit steps. The vertex set of each such polymer has size at most \(m+1\). With incompatibility by common vertices, select Kotecký–Preiss weight \(a(P)=|V(P)|\) and additionally weight each edge by \(e^{0.1}\). The sum per vertex of weighted activities times \(e^{a(P)}\) is bounded by \(e x/(1-x)\) with \(x=36e^{1.1}(e^{\beta v}-1)\). At \(\beta=1,\ |t|\le0.001\) this is at most 0.667. The slack admits small marked local fields on sites or bonds. Equivalently one introduces the field operators as additional small polymer insertions and differentiates the absolutely convergent series at zero field. A mixed derivative with distant supports needs a connected aggregate spanning their separation. The exponential weight gives exponential decay of the static connected Kubo functions. In particular their Fourier transforms are analytic near \(k=0\), in the thermodynamic limit. This suffices for the stable local Gibbs phase at the stated parameters and allows changes of the couplings in an open neighborhood. [Kotecký–Preiss convergence criterion](https://doi.org/10.1007/BF01211762) · [Quantum partition expansion](https://doi.org/10.1063/5.0013689)

The physical energy denominator for a retained-energy source is bounded away from zero in this same connected region. To see this, let \(Y=\sum_iY_{b,i}\). In each finite Gibbs ensemble the energy-basis formula and Cauchy–Schwarz give the Bogoliubov bound
\[
 \chi_{AA}\,\langle[Y,[H,Y]]\rangle
 \ \ge\ |\langle i[A,Y]\rangle|^2,
 \qquad A=H_m ,
\]
where \(\chi\) has positive Kubo sign. The double commutator is bounded above per site by \(4\|H_{\rm loc}\|+48(1.82)|t|\) by expanding each local Hamiltonian term. The commutator in the numerator per site is \(0.30\langle V_i X_{b,i}\rangle\). In an isolated cell \(\langle E_iX_{b,i}\rangle=0.03919817\). To restore its six incident edges to an otherwise fully interacting lattice costs at most \(6(1.82)|t|\) in operator norm. Interpolating the local expectation by its Kubo derivative bounds its change by \(1.1\times6(1.82)|t|\), using \(\chi_{AA}\le\beta\|A\|^2\) and Cauchy–Schwarz. The remaining hopping term in \(V_iX_{b,i}\) has norm at most \(3(1.40)|t|\). Consequently \(\chi_{H_mH_m}\) per site exceeds \(4.56\,10^{-6}\) at \(|t|=0.001\), uniformly in system size. This loose bound suffices. Combining continuity at zero wave number and exact clustering shows that \(j'/\rho'\) is finite under this nontrivial physical source, hence \(Z_{\rm stat}=0\) exactly throughout this specified response test. For any finite positive independently measured \(\eta\), the scalar product is zero. No normalization of an energy slope or vanishing information density is involved.

## Vacuum and scope

For \(\mu=0,\ 6(1.82)|t|<0.70\), the full hopping obeys \(H_{\rm hop}\ge-6(1.82)|t|\sum_i m_i\). In every fixed latch configuration the one-body hopping matrix has row sum at most \(6(1.82)|t|\); second quantization preserves the stated lower bound. The other matter terms exceed \(0.70\sum_i m_i\), while the sum of latch Hamiltonians is bounded below by its product ground energy. The product latch ground state with all matter orbitals empty attains the bound and is unique. Thus the physical zero-temperature sector here cannot have a conformal matter-density response. A fixed-energy extension at precisely that lowest energy has just the single ground state. A finite-temperature modular response cannot be extrapolated to that singular limit. Other fillings require a distinct calculation.

One can investigate single-latch tuning without choosing another model. The polymer activity bound is independent of the spectra and mixing rates of all the onsite Hamiltonians. Changing either latch detuning or either native coherent mixing rate therefore leaves the static latch correlations exponentially clustered throughout the proven finite-temperature, weak-hopping domain. At zero hopping an even simpler bound is available: the onsite clock susceptibility is at most one quarter at inverse temperature one, because its occupation is a projector. A divergent clock susceptibility needs a collective intersite mechanism or a change of thermodynamic limit. Single-latch tuning cannot produce it in this domain.

The tested temporal rule couples to a valid energy vertex, and the same quantum bonds generate a curvature-sensitive gradient response. There is no microscopic symmetry in this phase making the local normal stiffness vanish or imposing the ratios of the covariant curvature functional. The Gibbs stationarity equation retains the clock's native material and coherence terms. The long-wavelength residue, effective-action tensor and vacuum bound identify independently where a gravitational phase would have to differ.

Run \(\texttt{python -B investigations/statistical-mechanics/native-partition/normal/normal.py}\) with NumPy, SciPy and threadpoolctl. This is read-only. The optional \(\texttt{--write}\) regenerates the [full archive](results.json).
