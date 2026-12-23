# What fixes the reciprocal curvature susceptibility?

The relational equation constrains a **static ratio for physical energy**. A vacuum reduced state determines its own modular generator. It does not in general determine the inverse excitation gaps or matrix elements of the relationship-to-energy vertex. We give an exact condition for this distinction to disappear and two tests using existing QRT Hamiltonians. All numerical examples use \(\hbar=1\).

## A necessary and sufficient source condition

Consider a finite regulator, a unique ground state \(|0\rangle\) in the physically selected sector, a finite gap, and ordinary perturbations \(H\mapsto H-sO_a\). The regional reference is fixed when taking a modular expectation. On that sector let \(K\) be the pullback of its logarithm, and \(A',V'\) the Hermitian gradients of the independently measured area and volume at that state. They may include motion of a detector. An explicit source dependence of the meter or of a constraint must be differentiated separately; the theorem below assumes these explicit terms vanish. A support regulator or differentiability on invariant supports is required for a singular reference. Let \(P_\perp=I-|0\rangle\langle0|\) within this sector and \(G=P_\perp(H-E_0)^{-1}P_\perp\) denote the reduced inverse. Direct first-order eigenvector perturbation gives a positive semidefinite real bilinear form
\[
 C(F,O)=2\,{\rm Re}\langle0|F G O|0\rangle,\qquad
 C(F,F)=0\quad\Longleftrightarrow\quad P_\perp F|0\rangle=0 .
\]
Let \(X=K+\eta A'\) and \({\cal U}\) be the real linear span of the independently available sources. The balance holds on **every** source in \({\cal U}\) with \(\delta V=C(V',O)=0\) iff the two linear functionals satisfy \(C(X,\cdot)=\lambda C(V',\cdot)\) on \({\cal U}\) for some real \(\lambda\). If the volume functional vanishes there, the condition is \(C(X,\cdot)=0\). This follows by taking the annihilator of the kernel of a scalar linear functional. For a native conjugate volume knob \(V'\) with positive susceptibility, \(\lambda=C(X,V')/C(V',V')\).

**Source-span test.** Write \(F=X-\lambda V'\). In general the condition is real orthogonality of \(G^{1/2}P_\perp F|0\rangle\) to \(G^{1/2}P_\perp{\cal U}|0\rangle\). If \(P_\perp F|0\rangle\) is in the real span of the available source vectors, this is equivalent to
\[
 (F-\langle F\rangle)|0\rangle=0 .
\]
Indeed \(C(F,F)\) is then a linear combination of the tested susceptibilities. Conversely the operator-vector condition implies zero slope for every source. The quantitative inequality, when \({\rm Var}_0 F>0\), is
\[
 C(F,F)\ \ge\
 \frac{2({\rm Var}_0 F)^2}{\langle0|F(H-E_0)F|0\rangle}.
\]
It follows by Cauchy–Schwarz applied to the spectral measure of \(P_\perp F|0\rangle\). The bound is on the response to the indicated linear combination. The individual source amplitudes should be reported when using it to bound a specific experiment. These arguments use virtual equilibrium preparations, with zero time derivative in each source's ground state.

This gives two useful predictions. If the gradient annihilates the ground state up to its normalization and volume component, **every** local parent Hamiltonian selecting that state satisfies the same first-order identity for these readouts. If it fails the source-span test, changing inverse gaps while keeping the state and sources cannot make every response cancel, although an individual susceptibility can change sign or magnitude. When the source set is incomplete, orthogonality only to the tested tangent vectors is the appropriate statement. No source or conservation law is inserted to repair a residual. In a pure bipartition \((K_B-K_{\bar B})|0\rangle=0\) follows from the Schmidt decomposition on the supports. It determines a complementary logarithm. An identification of \(-K_{\bar B}\) with the measured area gradient modulo volume and constants would be a further physical result.

At finite temperature in a fixed physical sector, a faithful Gibbs state gives an even stronger version for a sufficiently rich span of Gibbs sources. In its eigenbasis the Kubo–Mori quadratic form of a centered \(F\) is \(\sum_{mn}L(p_m,p_n)|F_{mn}|^2\), where \(L(x,y)=\int_0^1x^s y^{1-s}ds>0\). The kernel consists precisely of constants before centering. If the centered projected balance gradient lies in the linear span of those source operators, compensation across every volume-preserving perturbation requires \(K+\eta A'-\lambda V'=cI\) on the tested sector. This operator identity is stronger than agreement of expectations in a particular equilibrium state.

### Numerical check on the interacting counting strip

We retained the legal interface words, the neutral matter records, the independent triangular area \(a_0=\sqrt3\), and local port fields of the [completion-count model](../../statistical-origin/counting/README.md). A port excitation and a tile exchange the same conserved assembly charge. For fixed word activity \(z\), the connected positive parent selects amplitudes \(z^{k(w)/2}\) where \(k(w)\) counts flavor ones. Multiplying all tip-exchange projectors by an arbitrary positive rate preserves the **exact** ground state, every regional completion, the full instrument distribution at the reference, and its spectral areas. The other native move rates remain fixed. For each bias we computed \(\eta\) from two independently held flat strips of lengths 64 and 65 by their actual Schmidt entropies.

We used three matter ports and total charge eight. The source catalogue consists of the three port occupancy fields and the joint occupancy projectors of their pairs and triple. All are on the same three-port cluster. They span the diagonal functions of the measured matter ports. \(K_D\) and the strip area gradient lie in this span modulo the identity, by the physical charge relation. No three-volume is assigned to this open strip. For a single ordinary onsite bias \(-s n_1\), diagonalizing the full Hamiltonian independently at both signs of \(s\) checks the inverse-gap result. With \(z=2\) we obtain:

| Tip rate | Ground-state variance of \(K_D+\eta A\) | Mod. slope | \(\eta\,\delta A\) | Defect, nats per source unit |
|---:|---:|---:|---:|---:|
| 0.65 | 0.035595 | +0.971111 | −0.647221 | +0.323890 |
| 1.30 | 0.035595 | +0.666930 | −0.444396 | +0.222534 |
| 2.60 | 0.035595 | +0.509655 | −0.339521 | +0.170134 |

The measured \(C(F,F)\) decreases from 0.168060 to 0.061542 across the three parents and remains above its computed lower bound in each. For \(z=1\) the variance on the same small geometry is \(1.48\times10^{-7}\). The small residual in that case agrees with the known finite-word-count correction. The Gibbs reference, its modular derivatives, and the statistical weight of a flavor must not be inferred by fitting these responses. [Source operators, independent diagonalizations and spectral bound](virtual.py) · [All 42 local source responses](virtual.json)

## An energy partition that can be tested independently of the rod

The earlier [paired occupied Wilson Hamiltonian](../../statistical-origin/reciprocity/README.md) has chiral grading \(h=\left(\begin{smallmatrix}0&D\\D^\dagger&0\end{smallmatrix}\right)\). It includes a complex boson on the minus subspace with squared frequencies \(D^\dagger D\). At a frozen relationship profile the fermion is half-filled and the companion is in its oscillator ground state. The earlier static cancellation of their **global** vacuum energies is strengthened by a local identity with a specified energy instrument.

Put the fermion's onsite Wilson term at its own station and share its hopping energy equally between endpoints. Its local expectation is \({\rm tr}_x\{h,C\}/2\), where \(C\) is the occupied projector. Assign the companion's kinetic energy \(|\pi_x|^2\) and its physical squared interaction \(|(D\phi)_x|^2\) to the station supporting the corresponding output. Their sum over stations gives the actual microscopic Hamiltonian. For every nonsingular frozen profile,
\[
 \begin{aligned}
 e^f_x&=-\tfrac12{\rm tr}_x[(DD^\dagger)^{1/2}+(D^\dagger D)^{1/2}],\\
 e^{b,{\rm kin}}_x&=\tfrac12{\rm tr}_x(D^\dagger D)^{1/2},\qquad
 e^{b,{\rm pot}}_x=\tfrac12{\rm tr}_x(DD^\dagger)^{1/2}.
 \end{aligned}
\]
In the first line the traceless local chiral off-diagonal part of \(hC=(h-|h|)/2\) has disappeared. In the last line \(D(D^\dagger D)^{-1/2}D^\dagger=(DD^\dagger)^{1/2}\). Thus the total matter vacuum energy at each station vanishes even when its separate contributions vary. We measured all terms on the complete period-six BCC graph with twists removing zeros, on homogeneous, sinusoidal and random profiles; the largest absolute onsite sum was \(1.60\times10^{-14}\). Energy densities may admit spatial-divergence improvements. This instrument is fixed by the stated local Hamiltonian partition; equality with the improved relativistic stress operator in a ball does not follow from the calculation.

## A common vacuum and distinct reciprocal normalizations

Use two physical flavors, each accompanied by its chiral bosonic partner. Let the midpoint port multiplier be the endpoint average of \(1+g_a\sin u_x\). Both species see the same flat vacuum gain. Equal \(g_a\) also gives the same linearized propagation gain under distortion. A flavor-blind transduction admits both outputs with equal weights, measuring the RMS of their transfer amplitudes. To first order at \(u=0\) its gain vertex is \(g_r=(g_1+g_2)/2\). The oscillator spring is \(\kappa\sum_{\langle xy\rangle}(u_x-u_y)^2/2\), with its spatial mean set by the boundary. The reference uses the same reciprocal interacting model, regulated at fixed graph size and positive minimum matter frequency. In the leading large-inertia Born–Oppenheimer limit, locally rescaling \(u\) by \(M^{1/4}\) keeps its reference vacuum covariance finite. Both paired matter vacua factor from the acoustic vacuum at this order. The finite regulated matter ground state varies smoothly with \(u\), and vacuum wavepacket widths are \(O(M^{-1/4})\). Born–Huang and finite-inertia terms are not included. This order of limits is needed before taking the infinite-volume or dilute-response limit.

**Normalization obstruction in this class.** At fixed \(\kappa,M\), changing a gain vertex \(g_a\) leaves the leading rescaled **entire ground state**, its completion operators from the same ground-state selection, its flat entropies at every aperture, the flat spectral rods, and the frozen zero-background matter spectrum unchanged. The reference sound speed is also unchanged in this comparison. In contrast the static energy-to-rod susceptibility depends on both the readout and the source vertex. To see this, prepare a small occupation of a pair of degenerate positive Wilson waves separated by \(k\). Their superposition has a harmonic in the physical energy density. Take the contrast of its two translates to remove the uniform load. Equivalently the boundary fixes the zero mode. Degenerate first-order perturbation selects the lower energy standing-wave branch in a small specified cosine distortion. The density is a virtual occupation control, with no driving frequency. The \(n\)-site real-space check sums the original edge Hamiltonian over an actual twisted finite sample.

For BCC site volume four, the harmonic force on the spring is \(4 g_a\delta\rho_{\rm gain}\) per material station, where \(\rho_{\rm gain}\) assigns half of **each full edge term** to each endpoint. The independently measured physical density \(\rho_{\rm phys}\) assigns the onsite part to that station. Their Fourier vertices need not agree on the lattice. The previous paragraph makes the excess fermions the entire first-order matter energy for the physical partition, including changes of the frozen vacua. For the tested long-wavelength excitations \(\delta\rho_{\rm gain}/\delta\rho_{\rm phys}\to1\); it is checked directly below. With \(\ell(k)=2\sum_{d\in {\cal D}}[1-\cos(k\cdot d)]\to4|k|^2\), static force minimization gives \(\delta u=-4g_a\delta\rho_{\rm gain}/(\kappa\ell)\). The positive elastic energy ensures stability at nonzero momentum. The exact leading fixed-background reservoir dynamics has neither a postulated curvature term nor a subtraction fitted to this experiment.

The four calibrated inverse port prices are reconstructed into their full Gram metric \(h=E^T L^2E/4,\ L={\rm diag}(r)-rr^T/\sum r,\ r_d=1/J_d\). The crest Fourier coefficient of its derivative is
\[
\frac{\delta h}{g_r\delta u}
=-\frac12 E^T\,{\rm diag}\!\left(\frac{1+\cos(k\cdot d)}2\right)E .
\]
We also difference the nonlinear price service directly. The linearized curvature is \( |k|^2{\rm tr}(\delta h)-k_i k_j\delta h_{ij}\). In the infrared this gives
\[
 \boxed{\lim_{k\to0}\frac{\delta R^{(3)}}{\delta\rho_{{\rm phys},a}}
 =\frac{4g_rg_a}{\kappa},\qquad Z_a=\frac{g_rg_a}{\kappa}.}
\]
The stress harmonic can be expressed through \(E_p\langle p+k|e^{ikX}|p\rangle\) for degenerate free bands. For the gain vertex the difference comes from a diagonal Wilson term with symbol proportional to \(\sum_d [1-\cos(k\cdot d)]\beta\). It is \(O(k^2)\), compared with the tested \(O(|k|)\) energy harmonic. Each probe has a transverse momentum component, so its leading massless interference energy does not vanish. This establishes that the difference disappears for these probes. It would be unsafe to divide by a helicity-forbidden stress harmonic.

| Period | [100] curvature/energy | [110] curvature/energy | [001] curvature/energy |
|---:|---:|---:|---:|
| 8 | 0.88474 | 1.34655 | 0.88175 |
| 16 | 0.97076 | 1.08601 | 0.97005 |
| 64 | 0.99816 | 1.00533 | 0.99812 |
| 256 | 0.99989 | 1.00033 | 0.99988 |

Here \(g_1=g_2=\kappa=1/4\). The twists of the transverse wave vectors differ across orientations. Period eight direct real-space spinors reproduce the two independently evaluated energy vertices. The [110] gain-to-physical-energy ratio at period eight is 1.24740, explaining why treating the two definitions as identical would mask a finite-resolution effect. At period 256 it is 1.00028. Repeating the infrared comparison for independent changes of the microscopic law gives:

| Vertices, spring | Scalar curvature per physical energy for species 1 | For species 2 |
|---|---:|---:|
| \((1/4,1/4),\ \kappa=1/4\) | 1 | 1 |
| \((1/8,1/8),\ \kappa=1/4\) | 1/4 | 1/4 |
| \((1/4,1/4),\ \kappa=1/2\) | 1/2 | 1/2 |
| \((1/8,3/8),\ \kappa=1/4\) | 1/2 | 3/2 |

The first two lines preserve flavor universality, the physical time unit and the complete leading vacuum, yet their static residues differ by four. The last line has different matter cones on distorted backgrounds and is a species control; it cannot supply one perturbed geometry. The acoustic and matter sectors do not have a demonstrated common curved Lorentzian dynamics in the adiabatic limit. The conclusion concerns which **static** datum is missing from this vacuum. It does not exclude an additional quantum symmetry in a fully relativistic phase. [Site energies, priced geometries and standing waves](energy.py) · [Raw measurements for all models](energy.json)

## Independent flat calibration, aperture and the absolute infrared test

The full-minus-matter information on the two separated flat slabs reduces in this leading product vacuum to the half mutual information of the acoustic oscillators. The fermions **and** the companion bosons belong to the matter subtraction. We calculated Gaussian entropies from the restricted covariance of the entire three-dimensional acoustic vacuum via transverse Fourier modes. A constant rescaling of the oscillator position and momentum preserves every regional entropy. The flat information is thus also insensitive to a change in overall stiffness in this Gaussian sector. All values are per unit proper area in reference lattice units.

| Width | Proper gap | \(\eta\) |
|---:|---:|---:|
| 2 | 4 | 0.000113236 |
| 4 | 4 | 0.000137030 |
| 8 | 4 | 0.000154083 |
| 8 | 8 | 0.000035191 |

Even within one microscopic system, an aperture-independent \(\eta Z=\pi/\hbar\) on a nonzero source requires all the chosen calibrations of \(\eta\) to agree if \(Z\) is intrinsic to that system. These aperture measurements disprove that stronger statement at finite resolution. A distinguished operational prescription or a demonstrated controlled renormalized limit could still select a physical coefficient.

For the shared-lapse conformal stress **comparator**, choose radius \(R=1/|k|\) and fix the signed harmonic \(\delta\rho_{\rm phys}=R^{-4}\cos(k\cdot x)\). The integrated modular energy is \(2\pi\int_B w\,\delta\rho=4.89809138\) nats, independent of \(R\). The standard fixed-volume scalar formula is \(\delta A=-\frac12\int_B w\,\delta R^{(3)}\). At width and gap four, equal vertices \(1/4\) and spring \(1/4\), the limiting \(\eta Z=0.0000342575\); the required value is \(\pi\). The original-equation **comparator** consequently approaches \(+4.89803797\) nats without dividing by area or the number of sites. The incident standing-wave density and its uniform load are adjusted by the occupation amplitude and translate contrast as above. This is an absolute long-wavelength check of the scalar-channel necessary condition. We did **not** infer the full modular response of the deformed regional quantum vacuum from local zero energy. Stress improvements, regulator-dependent regional modular contact terms, finite-inertia dressing, and the order of limits would all enter that stronger identification. The earlier actual small-ball measurement explicitly included both matter logarithms and also found a nonzero defect. [Earlier independent finite-ball modular slopes](../../statistical-origin/reciprocity/paired_ball.json)

## Which response has been measured?

Static ground-state susceptibilities involve one inverse energy denominator. The ground-state vector fidelity metric involves two. The finite-temperature Gibbs response is a Kubo–Mori covariance (times the inverse temperature for energy-unit sources); equal-time covariances coincide only under additional commutation conditions. The entropy Hessian contains derivatives of the regional logarithm. A physical retarded response carries the excitation frequencies and their spectral weights, and its zero-frequency limit requires attention to contacts and the order of limits in gapless matter. A strictly harmonic medium, for example, has an inverse spring kernel at \(\omega=0\), while its retarded denominator retains \(-M(\omega+i0)^2\). None of these facts equates the static residue to the flat detector information. [Kubo's original linear-response theory](https://doi.org/10.1143/JPSJ.12.570)

From the extracted workspace root run

~~~powershell
python -B investigations/statistical-mechanics/completion/normalization/virtual.py
python -B investigations/statistical-mechanics/completion/normalization/energy.py
~~~
