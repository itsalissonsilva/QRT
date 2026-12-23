# A partition function for assemblies of priced quantum relationships

Three calculations connect different steps of the proposed mechanism. A finite equilibrium ensemble exhibits reciprocal response between local matter energy and the curvature carried by a physical exchange of triangles. A sequence of clamped, positively curved assemblies gives the leading curvature coefficient of a Gaussian completion trace. An exact sewing identity turns that term of the partition function into an area term with a fixed coefficient. Obtaining gravitational equilibrium also requires a physical local variation of the lapse in the ensemble. The finite model has a thermal redistribution of connectivity and no such local lapse saddle.

## 1. A reversible exchange changes the geometry used by the same matter trace

A triangle is a hub with three quantum erasure ports. Port \(i\) succeeds with probability \(1/r_i\) in transmitting a qubit, with heralded retries. Distributing a shared bit to \(i,j\) costs \(r_i+r_j\) attempts. Independent Bell distribution attains this cost and the two terminal entanglement cuts bound it below. The weighted singleton quantum functional provides a genuine spectral point on the local tensor semiring. Its price multiplied by the fixed local calibration gives \(\ell_{ij}=\xi(r_i+r_j)\). The arbitrary overall length unit \(\xi\) is common to all assemblies. Only this designated cell service is priced. Bypasses using other cells constitute a different service. Identical edge prices on incident triangles give the intrinsic geometry. [QRT operational reconstruction](../../../../manuscripts/geometry-of-relationships/source/sections/s3_geometry.tex) · [Quantum functionals](https://arxiv.org/abs/1709.07851)

Take a triangulated periodic two-dimensional sheet, extrude it by identical unit intervals along a third periodic direction, and allow one square of the triangular *combinatorics* to exchange its diagonal throughout this short third direction. All physical triangle edge lengths are one in this test. Both options use the same number of triangles of the same type. Each flip changes the sixfold coordination of two endpoints to five and of the two opposite endpoints to seven. A mark on a vertical edge through an original diagonal endpoint measures a deficit \(D\) of 0 or \(+\pi/3\) by the angles of the assembled triangles. The total proper three-volume is identical. The four defects sum to zero as required by the periodic sheet topology.

Place one harmonic field on the connected assembly with canonical coordinates at its junctions. On a spatial sector \(t\) its Hamiltonian in mass-normalized canonical coordinates is
\[
 H_t=\tfrac12 P^TP+\tfrac12Q^T\big[M_t^{-1/2}L_tM_t^{-1/2}+m^2 I\big]Q.
\]
Each triangle contributes one third of its area to the junction volume and \(\tfrac12\cot\theta\) to the conductance of the edge opposite \(\theta\). This is the kinetic energy of the linear continuation of junction amplitudes on the *measured* triangle. Vertical bonds use the actual local dual area and unit height. This is a specified matter composition law. It can be implemented from the three lengths and makes the same incidence switch change the matter spectrum and the geometry. Set \(m=0.45\), \(\hbar=1\). A local energy \(h_i\) gets its onsite kinetic and mass terms and half the energy of each incident bond. It sums to \(H_t\) over the sites.

The assembly register is an annealed, distinguishable two-state choice with equal a priori weight. A reversible contact with a bath allows exchange of the two alternatives with detailed balance. We calculate the exact equilibrium trace of this classical–quantum system. There is no curvature potential or spring. The source \(+s h_i\) couples to matter energy, and \(+uD\) is an external conjugate probe used solely for the reverse measurement. The common partition function and its ordinary mixed derivative are
\[
 Z(s,u)=\sum_{t=0,1}e^{-\beta u D_t}\operatorname{Tr}e^{-\beta(H_t+s h_{i,t})},\qquad
 \partial_s\langle D\rangle=\partial_u\langle h_i\rangle
 =-\beta\,{\rm Cov}_t(D_t,\langle h_i\rangle_t).
\]
The equality is exact even though \(h_{i,t}\) and \(H_t\) can fail to commute. Trace cyclicity evaluates a first source derivative in each block. Each finite difference was taken by rediagonalizing the perturbed Hamiltonian or recomputing the perturbed partition weights.

| Lattice and source | \(\partial_s\langle D\rangle\) | \(\partial_u\langle h_i\rangle\) |
|---|---:|---:|
| \(5\times5\times3\), original diagonal endpoint, \(\beta=1.6\) | 0.0200865420 | 0.0200865421 |
| \(7\times7\times3\), same endpoint | 0.0201684211 | 0.0201684207 |
| \(7\times7\times3\), opposite type of endpoint | −0.0199790445 | −0.0199790447 |
| \(7\times7\times3\), remote site \((3,3,0)\) | −0.0000021168 | −0.0000021170 |
| \(7\times7\times3\), original endpoint, \(\beta=3.2\) | 0.0374570639 | 0.0374570640 |

The common native measure selects flip probability 0.498707 at \(7\times7\times3,\ \beta=1.6\). The marked site's energies in the two assemblies are 1.281157 and 1.233008, respectively. A local energy bias redistributes the assemblies and hence their measured curvature. This is a finite-temperature static response. The flip register remains classical, its motion is equilibrated by the bath, and no tensor or scalar gravitational pole has been measured.

Regional sewing is independently computable in this example. If the detector resolves the shared switch and the oscillator sites of a window \(B\), then
\[
 {\rm Tr}\,\rho_B^n=\sum_t p_t^n\,{\rm Tr}\,\rho_{B,t}^n,\qquad
 S_B=H(p)+\sum_t p_t S(\rho_{B,t}).
\]
We measured \(S(\rho_{B,t})\) from the symplectic occupations of the restricted actual thermal covariance. For a four-site material window at the \(7\times7\times3\) reference, the full entropy is 1.54924037 nats, of which 0.69314384 records the switch. Under the above local energy source the regional slope is −0.23672575 from the conditional states and the record together. A separate finite difference in replica order and source gives −0.23672575. The six-site window gives −0.25218318. The source changes the record contribution by \(+9.96\times10^{-5}\) in both windows. These are physical entropies on nested, marked oscillator windows. The volumes quoted above refer to the full assembly. We use neither the marked entropy nor the volume preservation of the complete system as a substitute for a proper-ball equilibrium test. [Measurements](assembly.json) · [Oscillator and source calculation](assembly.py)

## 2. An induced curvature coefficient from independently priced cells

Previous QRT work checked the determinant on a supplied smooth geometry. Here a more direct calibration constructs the geometry and the kinetic matrix from the *same finite list of port operations*. Fix only the combinatorics of an icosahedron and split every face into \(m^2\) triangles. Neighboring triangles share their ports' calibrated lengths. To prepare a family of uniformly small deficits, choose the positive \(r_i\) by solving
\[
 2\pi-\sum_{f\ni i}\theta_{if}=4\pi/N_v,\qquad \ell_{ij}=r_i+r_j .
\]
Overall rescaling makes the smallest inverse success probability equal to one. This is a clamped curvature experiment. The curvature profile is deliberately prepared while the scalar thermal kernel is predicted by the matter composition law. The positions of a Euclidean icosahedron are used only to generate its initial incidence list. No embedded chord lengths enter the energy, curvature, or area measurement.

The price-derived area and angle weights give the lumped mass \(M\) and the stiffness \(L\) of Section 1. Diagonalize \(D=M^{-1/2}LM^{-1/2}\), let \(R_A^2=A/(4\pi)\), and take the trace of \(\exp(-x R_A^2 D)\). After subtracting the flat extensive term \(1/x\), a minimal smooth scalar predicts \(\int R\,dA/(24\pi)=1/3\) at order \(x^0\) on the sphere. The integrated scalar curvature is \(8\pi\) directly from the deficits. Multiplication by a flat two-dimensional heat factor \(A_\parallel/(4\pi s)\) yields the corresponding four-dimensional local coefficient on the product, up to finite-size corrections to that factor. This product construction tests one curvature invariant on a clamped family.

| Vertices | Largest individual deficit | \(R_A^2\lambda_1\) | Trace less volume at \(x=0.19\) |
|---:|---:|---:|---:|
| 162 | 0.07757 | 1.9622 | 0.77061 |
| 642 | 0.01957 | 1.9904 | 0.43949 |
| 1,442 | 0.00871 | 1.9957 | 0.38705 |
| 2,562 | 0.00490 | 1.9976 | 0.36917 |
| 4,002 | 0.00314 | 1.9985 | 0.36097 |

At four diffusion times \(x=0.14,0.19,0.24,0.29\), first extrapolate the last four refinements quadratically in \(m^{-2}\) and then take the constant of a quadratic in \(x\). This gives **0.33366**, against the predicted **0.33333**. A linear extrapolation on the last two refinements gives **0.33225**. Including the coarsest lattice in the quadratic extrapolation gives **0.33942**. This spread quantifies sensitivity to finite mesh and time over the tested range, without furnishing a rigorous continuum error bound. Success probabilities, times, eigenvalue truncation bounds and unsmoothed traces are archived. No value of \(\eta\) or of a Newton coupling enters this calculation. [Measurements](heat.json) · [Native spectral calculation](heat.py) · [Prior supplied-background audit](../../../../research-history/working-papers/wp13-modular-equilibrium/WP13I_induced_gravity_and_consistency.md)

## 3. The exact area insertion produced by sewing priced simplices

Let a closed codimension-two subcomplex \(\Sigma\) bound an orientable cut in a four-dimensional piecewise-flat assembly. Glue \(n\) copies cyclically on that cut, with ordinary manifold normal links and the same intrinsic face data. The areas of all triangles follow from the Gram matrices of their measured lengths. Define the integrated scalar curvature by the Regge expression \({\cal R}(K)=2\sum_h A_h\delta_h\). Hinges away from the branch have \(n\) separate stars. At each hinge of \(\Sigma\) there is one normal star containing \(n\) copies of the angular fan. Therefore \(\delta_h^{(n)}=n\delta_h+2\pi(1-n)\). Direct addition gives the finite-spacing identity
\[
 {\cal R}(K_n)-n{\cal R}(K_1)=4\pi(1-n)A_{\rm spec}(\Sigma).
\]
This holds at every positive integer \(n\). It also holds under differentiation in any continuous admissible price variation. Replicating the local fan has produced an area that was independently measurable before replication. On an ordinary unbranched complex the Euclidean Schläfli identity gives \(\delta{\cal R}=2\sum_h\delta_h\,dA_h\). Thus both variations of this term have determinate operational meanings. When a local effective action contains \(-b{\cal R}\), its replica derivative gives \(4\pi b A\). The linear-deficit continuation of the local action implements this last derivative. The full matter trace selects its continuation through the spectrum of its density operator. An integer gluing identity by itself does not prove that the whole statistical action equals its term linear in curvature. [Continuum conical geometry](https://arxiv.org/abs/hep-th/9501127)

The code constructs the boundary of a 5-simplex from six unequal calibrated port costs. Local 4-simplices use one star with five terminals each. Shared distances agree. It cuts along a tetrahedron and identifies the correct simplices and hinges sheet by sheet on two, three and four copies. For three sheets the sewn curvature excess is −252.3776751096. Independent Heron/Gram areas give the same number. Under a simultaneous change of the six independent inverse success rates, the sewn excess has slope −8.2471486216, against −8.2471486219 from the price-derived area variation. Hinge equivalences, normal angles and ordinary unbranched Schläfli derivatives are checked directly. This is a Euclidean geometry test. It does not identify these six parameters with the equilibrium variables of the thermal flip experiment. [Actual cover construction](branched.py) · [Measured deficits and areas](branched.json)

## 4. When the same partition function fixes the scalar normalization

Consider an annealed sum over allowed relational assemblies \(C\), with their operationally reconstructed metrics \(g(C)\), native weights \(d\mu(C)\) and a matter trace. There is no separate integral over an independently prescribed gravitational field. The coefficient of each term in the long-distance \(-\log Z\) includes *all* assembly multiplicities and measure factors. The following are sufficient hypotheses, with concrete tests in the preceding sections for parts of them.

1. The macroscopic assembly has a smooth four-dimensional, local covariant limit, including a physical Lorentzian continuation with a common speed. At two derivatives its dimensionless Euclidean action for shell modes takes the form \(-b\int\sqrt g\,R\), with \(b>0\), besides the cosmological term and appropriate boundary terms. Higher derivatives, anisotropic elastic terms, running and nonlocal terms must be negligible on the scales compared. Covariance plus a metric as the only slow geometric variable selects this scalar at two derivatives. Positivity and the absence of competing slow modes are substantive.
2. The density regulator, microscopic measure and physical regional sewing are common to ordinary and replicated assemblies. The UV entropy observable counts precisely the modes integrated out in \(b\), including any physically defined surface contributions. A large saddle can be used in the replica derivative if its continuation is regular and replica symmetric at \(n=1\). Its first-order displacement then has zero contribution by stationarity, with fixed boundary data.
3. The assembly sum admits independent local *normal* variations near the reference. For a smooth macroscopic saddle the stationarity in these directions is the lapse equation, with the physical energy of the retained excitations on the right. The fixed-volume tangent is about a momentarily time-symmetric slice of a locally flat vacuum (or the background-subtracted maximally symmetric version). Source contributions from the measure and cosmological term must be treated in the same saddle. The retained conformal matter has the vacuum local ball modular generator.

For instance, the minimal scalar kernel on these priced triangles is a possible source of \(b\). In four Euclidean dimensions a covariant proper-time window \(\ell^2<s<L^2\) gives
\[
 W_{\rm fast}=-\tfrac12\int_{\ell^2}^{L^2}\frac{ds}{s}{\rm Tr}\,e^{-sD},
 \qquad b_{\rm scalar}=\frac1{192\pi^2}
 \int_{\ell^2}^{L^2}s^{-2}e^{-sm^2}\,ds .
\]
The tested smooth heat coefficient fixes this expression on the specified product calibration under that regulator. It does not derive a proper-time cutoff from the triangle instrument. On a full saddle satisfying the hypotheses, the physical Einstein coefficient in the continued action is \(\hbar b\), so \(G^{-1}=16\pi\hbar b\). A local time-normal variation gives \(\delta R^{(3)}=16\pi G\,\delta\rho\). In the QRT scalar sector \(h_{ij}=(1-2j)\delta_{ij}\), \(\delta R^{(3)}=4\nabla^2j\), so \(j(k)=-4\pi G\,\delta\rho(k)/k^2\). The result of the two partition derivatives is therefore
\[
 \eta_{\rm replica}=4\pi b,\qquad Z_{\rm stat}=4\pi G=\frac1{4\hbar b},
 \qquad \eta_{\rm replica}Z_{\rm stat}=\frac{\pi}{\hbar}.
\]
No spring, absolute cutoff or entropy coefficient has to be fitted to obtain this product. The individual quantities depend on those microscopic data. Positivity is important for the interpreted entropy density and inverse response. The \(b=0\) case supplies no two-derivative gravitational pole. [Proper-time and replica coupling in one measure](https://arxiv.org/abs/hep-th/9506066) · [Induced-gravity rationale](https://arxiv.org/abs/gr-qc/9404039)

The same local normal equation explains the regional lapse under these hypotheses. At a conformal-vacuum reference \(K_B=(2\pi/\hbar)\int_B w_B T_{00}\,dV+\mathrm{const}\) with \(w_B=(R_B^2-r^2)/(2R_B)\). The fixed-volume curvature variation of that independently identified ball is \(\delta A|_V=-\tfrac12\int_B w_B\,\delta R^{(3)}\,dV\). Substitution gives the compensation for every ball at this order. A compact smooth energy bump in overlapping balls receives a different integral of \(w_B\) for each center and radius. The sole \(b\) cancels pointwise before either weight is chosen. This is a conditional common-lapse derivation. The massive finite-temperature oscillator experiments do not test this conformal vacuum prediction. [Vacuum-ball modular generator](https://arxiv.org/abs/1102.0440) · [Fixed-volume modular argument](https://arxiv.org/abs/1505.04753)

## 5. What must be measured before identifying the completion entropy

The exact tracial completion theorem is about a maximization over physically allowed extensions. A Gibbs trace, an ordinary matter restriction and a replica trace of a full assembly need not implement this same optimization. At the faithful tracial reference and on smoothly liftable variations it gives \(\delta S_{\max}=-\delta\langle K_B\rangle\). Combining that theorem with the conditional common-saddle result identifies \(\delta S_{\max}=\eta_{\rm replica}\,\delta A|_V\) **only where the state, regional algebra and physically accessible tangents coincide**. An ordinary thermal assembly has just displayed both a switching entropy and an intrasector response. These terms can be measured. Their exclusion would require an independently justified conditioning operation. A physical microcanonical shell offers a tracial input, but proving local equivalence to the vacuum, compatible gluing after projection and the proper-area response of its optimized extensions are additional requirements.

Two microscopic tests distinguish the common-saddle interpretation.

- **Normal response.** Varying some price parameters need only impose a projected equation \(Dg(C)^*{\cal E}=0\). The price Jacobian must span the normal variations that measure physical \(T_{nn}\). One elementary local test is available. For a 4-simplex whose base tetrahedron has side \(a\), an equidistant apex has height \(H=(\ell^2-3a^2/8)^{1/2}\). Changing only the apex arm in its equal-base star varies \(H\) with \(\partial H/\partial\ell=\ell/H\) and leaves the base lengths fixed. A full assembly must allow such a variation with all incidences across neighboring cells compatible. Showing it on one simplex does not demonstrate independent lapse sources at all sites, a stable saddle, or general covariance. The discrete flip supplies equilibrium reciprocity and only one collective variation. These are physically different conditions.
- **Statistical density and measure.** At finite cutoff the scalar loop coefficient and measured entanglement depend on how the lattice implements a fixed *proper* resolution during a geometric change. With nonminimal coupling \(\xi R\), the smooth scalar coefficient picks up \(1-6\xi\). On a planar cut the matter von Neumann entropy alone still has the minimal area coefficient, while the conical derivative includes the contact contribution. Gauge variables require an explicit surface algebra. Assembly degeneracy can induce additional curvature or edge terms. All such terms must be calculated with the actual sewing prescription. UV modes counted in \(b\) must be excluded from the separately retained matter entropy. An apparent equality between a conical derivative and action coefficients cannot validate an independently unmeasured \(S_{\max}\). [Contact terms and entropy](https://arxiv.org/abs/1502.03758)

A further slab calculation determines exactly what happens when the simplices are glued. Keeping both spatial slices fixed freezes all singleton star arms. A dedicated physical pair port on each edge instead provides 64 independent strut variations on 1,536 glued 4-simplices, with simultaneous genuine spectral extension of each cell's measured pair prices. This establishes normal source accessibility at fixed spatial rods for that extended service. Whether those variations are integrated with the needed statistical weight remains open. [Glued slab proof, operational scope and checks](normal.md)

These conditions identify a constructive target. The incidence of physically priced cells already determines a reciprocity coefficient, their scalar completion trace produces the curvature invariant on a clamped family, and sewing turns that invariant into the correct spectral-area insertion. A flat or curved Lorentzian assembly phase in which the same statistical sum enforces local lapse stationarity and realizes the optimized completion measurement remains to be exhibited.

Each script runs read-only by default. Run \(\texttt{python -B}\) followed by the path to [assembly.py](assembly.py), [heat.py](heat.py), or [branched.py](branched.py). The optional \(\texttt{--write}\) argument regenerates the corresponding JSON with NumPy, SciPy and threadpoolctl.
