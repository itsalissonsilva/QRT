# Shared-link service prices and the local tetrahedral obstruction

**[D/L/R/O]** These proofs apply to the [frozen v1 architecture](../FROZEN_MODEL_v1.md). They separate an actual reliable service, a genuine tensor-spectral completion of its generator prices, Euclidean reconstruction from pairs, and the stronger all-subset intrinsic-volume identification. No gravitational or entropy equilibrium premise enters. The only physical model is the frozen controlled fermion incidence complex. The regular tetrahedron below is an analytic normalization control.

## S1. The native arm instrument and its price

**[D/R]** Fix a measured controller record \(z_v=\pm1\). Write \(g_v=\pi/4+z_v/20\), \(\tau=\hbar=1\). With other arms switched off, each rail's one-particle hopping Hamiltonian is \(g_v\sigma_x\) on sender/receiver positions. Thus for an arbitrary dual-rail logical state \(|\psi\rangle\),
\[
U_v|\psi\rangle_s|{\rm vac}\rangle_r
=\cos(g_v)|\psi\rangle_s|{\rm vac}\rangle_r
-i\sin(g_v)|{\rm vac}\rangle_s|\psi\rangle_r .
\tag{S1}
\]
The same formula holds when the logical qubit is entangled with a local reference. Receiver-number measurement has success probability
\[
p_v=\sin^2g_v=\frac{1+z_v\sin(1/10)}2,
\qquad r_v=p_v^{-1}>0,
\tag{S2}
\]
independent of the logical state. A local phase correction removes \(-i\). The prescribed failure discard/reset leaves an orthogonal erasure flag; it is not a postselected successful state with unaccounted failures.

**[P/R]** The instrument requires the declared controller measurement/clamp, cancellation of transverse driving during the attempt, local reset and isolation of the selected arm. These are actual interventions on the same hardware as autonomous matter hopping. Work, controller measurement and reset costs are outside the *attempted logical-qubit transfer* budget. This budget is independently specified, not a claim to minimize all physical expenditure. Every attempt is charged; free local operations and classical messages do not create shared entanglement. Unmeasured coherent accumulation is not an admissible free shortcut within this instrument.

**[P/R/O]** The price is a reset/preparation service on that hardware. Its ready communication carriers and separated ancillary memories contain no free shared entanglement, including no entanglement harvested from the interacting Gibbs preparation. The calibration initializes its communicating modes and does not offer the undisturbed equilibrium state as a freely distillable input. Without that ready-state/no-free-entanglement condition the converse would be a different assisted task. The frozen instrument's fresh preparations and charging convention are read in this explicit sense; this is not a change to the Hamiltonian or frozen reference. Accordingly S3 is not the communication cost of an undisturbed Gibbs state, and common hardware alone does not establish equality of its calibration geometry with equilibrium modular geometry.

**[D/L] Lemma S1 (reliable star-label price).** For a cell's four terminal parties, initially without shared entanglement, the asymptotic expected attempted-transfer cost of a coherent shared \(q\)-label on \(S\) is
\[
P_T(S;q)=
\begin{cases}
0,& |S|=1,\\
\displaystyle\sum_{v\in S}r_v\log_2q,&|S|\ge2.
\end{cases}
\tag{S3}
\]
The hub is an internal laboratory; it is not a free quantum connection between distinct terminals.

*Proof.* Across the singleton terminal cut \(v\), a successful use can convey at most one logical qubit and a failed flagged erasure conveys no quantum system. Equivalently, simulate a successful branch by one Bell pair and teleportation and a failed branch locally. Entanglement monotonicity under local operations and classical communication bounds the average entanglement gain by \(p_v\) per attempt. The \(n\)-copy label target has \(n\log_2q\) ebits across every selected terminal cut. The standard asymptotically reliable formulation gives a sublinear error term; hence
\[
p_v\,\mathbb E N_v\ge n\log_2q-o(n).
\]
This is the familiar two-way erasure-capacity converse, applicable adaptively by the branch simulation. Arms are distinct and each attempt is charged to exactly one terminal cut, so summing gives the lower bound in S3. It is not a sum over arbitrary overlapping network cuts.

For the upper bound, independently distribute heralded Bell pairs from the hub to each selected terminal. A successful pair costs \(1/p_v\) attempts in expectation. The hub prepares the desired \(q^n\)-valued shared label locally in \(|S|\) registers, then teleports each register using \(\lceil n\log_2q\rceil\) Bell pairs. The expected cost divided by \(n\) converges to S3. For \(q=2^m\), the expected cost is exactly \(m\sum r_v\) per label. Singleton labels are local product states. The protocol keeps Bell-pair successes rather than repeatedly sending an entire unprotected multipartite state. This proves the claim. \(\square\)

**[L]** Bennett–DiVincenzo–Smolin, Eq. (2) and its simulation argument, give \(Q_2=1-\epsilon=p_v\) for the quantum erasure channel. This imported capacity statement concerns reliable quantum transmission assisted by two-way classical communication, not ordinary stochastic tensor restriction. [Primary paper](https://arxiv.org/html/quant-ph/9701015v2).

## S2. Genuine completion, and exactly what is selected

**[D/P]** Let \(\mathcal S_T\) be the complex four-party tensor semiring with ordinary local restriction, direct sum and tensor product. Nonzero local linear filters are physically available with nonzero heralded probability, after rescaling their Kraus operators. Encoded registers use temporal copies of the same dual-rail hardware. This tensor resource theory is distinct from the attempt-counting service. Ordinary restriction identifies different nonzero success amplitudes; S3 retains them through the separately measured \(r_v\).

Put \(s_T=\sum_{v\in T}r_v\), \(\mu_v=r_v/s_T\), \(c_T=\xi s_T\), with frozen \(\xi=1\). The singleton quantum functional can be expressed as
\[
\log_2F_T(t)=\sup_{g_v\in{\rm GL}}
\sum_{v\in T}\mu_v\,S_2\!\left(\rho_v\!\left(
\frac{(\bigotimes_vg_v)t}{\|(\bigotimes_vg_v)t\|}\right)\right),
\tag{S4}
\]
for \(t\ne0\), and \(F_T(0)=0\). Closure of the orbit may equivalently be used with the supremum.

**[L]** The fact that S4 is a normalized monotone semiring homomorphism over complex tensors is the singleton quantum-functional theorem of Christandl–Vrana–Zuiddam. It is also contained in the later noncrossing theorem of Vrana–Zuiddam, Theorems 1.8–1.9. We import the full theorem, not merely monotonicity of marginal entropy. [Original construction](https://arxiv.org/pdf/1709.07851), [noncrossing extension](https://arxiv.org/html/2611.34664v1).

**[D] Lemma S2 (all shared-label values).** For \(|S|\ge2\),
\[
F_T(D_S(q))=q^{\sum_{v\in S}\mu_v},
\qquad c_T\log_2F_T(D_S(q))=\xi P_T(S;q).
\tag{S5}
\]
A singleton has value one.

*Proof.* Every selected singleton marginal of the normalized shared label is maximally mixed on \(q\) dimensions; the other parties are pure. These marginals attain the entropy bound imposed by their flattening ranks. Local filtering cannot increase those ranks. Therefore the lower value at the displayed representative and the rank upper bound coincide in S4. For a product of shared labels the marginal spectra remain flat with the product ranks; the same proof applies. Genuine additivity and multiplicativity then determine every polynomial in these generators. \(\square\)

**[D/O]** S5 establishes a genuine completion and an independently measured agreement on these generators. It does not prove that attempt cost on arbitrary tensors equals \(c_T\log_2F_T\). In particular a coherent direct sum is not a freely available classical mixture. The full inherited polynomial-order criterion from Final Theorem I is satisfied here because the imported full point already exists; no finite collection of checked inequalities replaces that criterion.

**[D] Lemma S3 (full normalized face agreement).** For a face \(U\subset T\), define \(s_U=\sum_{v\in U}r_v\) and \(e_{UT}=s_U/s_T\). Padding a tensor \(t\) on \(U\) by product factors gives
\[
F_T(\iota t)=F_U(t)^{e_{UT}},
\quad \mu_v^{\,U}=r_v/s_U,
\quad c_U=c_Te_{UT}=\xi s_U .
\tag{S6}
\]
This equality holds for every tensor on \(U\), not only wires.

*Proof.* Unused padded parties remain pure throughout the local filtering orbit, and their entropy terms in S4 vanish. The remaining weighted optimization is precisely \(e_{UT}\) times the optimization with normalized face weights. Exponentiating proves S6. The physical shared face uses the same terminal modes and the same three controllers on both sides, so its \(r_v\), normalized weights and scale agree. Nested exponent products telescope: \((s_W/s_U)(s_U/s_T)=s_W/s_T\). Thus every scale cycle has product one. Padding itself is not additive, so the exponent is essential. \(\square\)

**[R/D]** Literal sharing of modes supplies actual overlap algebras; the protocol restricts to individual local laboratories. This does not make all joint operations on a shared face free or identify an independently standard regional modular representation with a common-standard inclusion.

## S3. Local Euclidean reconstruction and the exact obstruction

**[D]** Pair prices are
\[
\ell_{ij}=\xi(r_i+r_j).
\tag{S7}
\]
Every face triple obeys the triangle inequality strictly and has
\[
V_1(\triangle ijk)=\tfrac12(\ell_{ij}+\ell_{ik}+\ell_{jk})
=\xi(r_i+r_j+r_k).
\tag{S8}
\]
The six lengths describe a nondegenerate tetrahedron if and only if its three-dimensional Gram matrix
\[
G_{ij}=\tfrac12(\ell_{0i}^2+\ell_{0j}^2-\ell_{ij}^2),\quad i,j=1,2,3
\tag{S9}
\]
is positive definite, with \(\ell_{ii}=0\). Its volume is \(\sqrt{\det G}/6\). Positive \(r_i\) alone does not guarantee this: \((1,10,10,10)\) is a mathematical countercontrol. Every frozen record does satisfy the Gram condition.

**[D/O] Theorem S4 (strict star–tetrahedron discrepancy).** Let \(r_0,\ldots,r_3>0\), \(\xi>0\), and suppose S7 is the edge metric of a nondegenerate Euclidean tetrahedron \(T\). Let \(\Omega_i>0\) be its interior solid angle at vertex \(i\). Then
\[
\boxed{\quad
\xi\sum_i r_i-V_1(T)
=\frac{\xi}{2\pi}\sum_i r_i\Omega_i>0 .
\quad}
\tag{S10}
\]
Consequently no common positive calibration can identify the independently measured prices of *all* shared labels with the Euclidean \(V_1\) values of that tetrahedron. Pairs and triples already fix the metric and its scale. The failure occurs inside one cell and for every nondegenerate choice of the positive arm costs.

*Proof.* If \(\theta_{ij}\) is the interior dihedral angle at edge \(ij\), the normal-cone/Steiner formula is
\[
V_1(T)=\frac1{2\pi}\sum_{i<j}\ell_{ij}(\pi-\theta_{ij}).
\tag{S11}
\]
For completeness, the radius-\(t\) normal wedge at an edge has area \((\pi-\theta_{ij})t^2/2\); multiplying by edge length and comparing the coefficient of \(\pi t^2V_1\) in the three-dimensional parallel-body polynomial gives S11. This fixes the normalization independently of mean-width conventions.

Intersect the tangent cone at vertex \(i\) with the unit sphere. Its spherical triangle has interior angles \(\theta_{ij}\), \(j\ne i\), and area \(\Omega_i\). The spherical excess formula gives
\[
\sum_{j\ne i}\theta_{ij}=\pi+\Omega_i,
\qquad
\sum_{j\ne i}(\pi-\theta_{ij})=2\pi-\Omega_i.
\tag{S12}
\]
This formula follows by counting three pairs of lunes: their areas sum to \(4\sum\theta_{ij}\), while their overlap multiplicities give \(4\pi+4\Omega_i\). Substitute S7 into S11, group the two endpoint contributions of each edge, and use S12:
\[
V_1(T)=\frac{\xi}{2\pi}\sum_i r_i(2\pi-\Omega_i)
=\xi\sum_i r_i-\frac{\xi}{2\pi}\sum_i r_i\Omega_i.
\]
Nondegeneracy gives each tangent cone positive spherical area, so the final sum is strictly positive. A common scale multiplies both sides and cannot remove it. \(\square\)

**[L]** The normal-cone formula is standard intrinsic-volume geometry; see Tropp, §8.3, Definition 8.3.3 and the Steiner proof. Girard's spherical-excess identity is also classical; an explicit lune proof is independently available from Vanderbei. S10 is the application needed for this service architecture, with no historical-priority claim. [Tropp's notes](https://tropp.caltech.edu/notes/Tro18-Lectures-Convex-LN.pdf), [Girard proof](https://vanderbei.princeton.edu/WebGL/GirardThmProof.html).

**[D] Exact regular control.** For all \(r_i=r\), the edge is \(2\xi r\), the Gram matrix is \(2\xi^2r^2(I+J)\), and \(\det G=32\xi^6r^6\). Thus
\[
V=\frac{2\sqrt2}{3}\xi^3r^3,\quad
\theta=\arccos(1/3),\quad
V_1=\frac{6\xi r}{\pi}(\pi-\theta),\quad
\Omega=3\theta-\pi.
\tag{S13}
\]
The service is \(4\xi r\), whereas \(V_1\approx3.64904\,\xi r\). The gap is \(\xi r(6\theta/\pi-2)>0\), proved exactly from \(1/3<1/2\), hence \(\theta>\pi/3\). Numerical evaluation only illustrates this exact strict inequality.

**[O] Scope.** This is not emptiness of the genuine star fiber: S4–S5 explicitly provide that fiber. Nor does it forbid a Euclidean Gram metric, a different Euclidean spectral point with the same pair lengths, or arbitrary four-party physical networks. It excludes equality of the specified *complete service prescription* with the Euclidean simplex prescription. A collective hyperedge preparation capability could change the service; it would require an independently specified physical operation, accounting and converse, not replacement of the four-label price by the desired width. No such repair is inserted.

## S4. Consequence for the glued three-dimensional valuation

**[D/R]** The frozen complex has five vertices, ten edges, nine distinct faces and three tetrahedra. The internal faces are \(012,013,014\). The boundary faces are \(023,123,034,134,024,124\). Only \(01\) is an interior edge; its link is the triangle \(2\!-\!3\!-\!4\!-\!2\). Every boundary edge has interval link. Thus the ordinary bulk/boundary Regge formulas apply. These statements concern the intrinsic simplicial complex; no global Euclidean embedding is required.

For each record define
\[
\mathcal V_{\rm geom}
=\sum_T V_1(T)-\sum_f V_1(f)+\sum_e\ell_e,\qquad
Q_{\rm bulk}=\ell_{01}\left(2\pi-\sum_{T\supset01}\theta_{01,T}\right),
\]
\[
Q_{\partial}=\sum_{e\subset\partial K}\ell_e
\left(\pi-\sum_{T\supset e}\theta_{e,T}\right).
\tag{S14}
\]
The usual local normal-cone calculation gives
\[
2\pi\mathcal V_{\rm geom}=Q_{\rm bulk}+Q_{\partial}.
\tag{S15}
\]
At an edge with \(t\) incident tetrahedra and \(f\) incident triangles, the coefficient is \(2\pi-\pi(f-t)-\sum\theta\). Its link has Euler characteristic \(f-t\), equal to zero for the interior cycle and one for a boundary interval. This proves S15 and identifies exactly which link hypothesis is used.

**[D/O] Corollary S5 (service contamination).** Replace each term of the alternating valuation by its independently measured shared-label price, and call the result \(\mathcal V_{\rm service}\). Then
\[
\mathcal V_{\rm service}
=\mathcal V_{\rm geom}+\sum_T\Delta_T,
\qquad
\Delta_T=\frac{\xi}{2\pi}\sum_{i\in T}r_i\Omega_{i,T}>0.
\tag{S16}
\]
In particular,
\[
\mathcal V_{\rm service}-\frac{Q_{\partial}}{2\pi}
=\frac{Q_{\rm bulk}}{2\pi}+\sum_T\Delta_T.
\tag{S17}
\]
*Proof.* Pair and triangle prices equal their \(V_1\) values by S7–S8. Each tetrahedron differs by S10. Subtraction gives S16, and S15 gives S17. \(\square\)

The positive correction is already present before gluing. Correct boundary subtraction does not remove it. It is not a scalar-curvature convention, a missing factor \(2\pi\), a physical volume, or a new gravitational charge. Nor is it the old global four-point obstruction: all claims here concern three-dimensional cells with admissible genuine local points.

## S4a. Global Bell-pair cost on the same hardware

**[D/R] Theorem S6 (global pair service).** Fix one of the frozen controller records and retain the native measured/reset arm instrument, its attempted-use currency and its ready-state/no-free-entanglement convention. Permit routing and adaptive protocols through all three hubs and all five vertex laboratories. Then the reliable cost of one Bell pair between any distinct vertex terminals \(i,j\) is exactly
\[
C_{\rm global}^{\,z}(i,j)=r_i(z_i)+r_j(z_j).
\tag{S19}
\]
This is a theorem about these pair tasks, not an assertion about all global multipartite resources or unrestricted autonomous Hamiltonian communication.

*Lower bound.* Put the entire terminal-\(i\) laboratory, including its local memories and retained classical record, on one side of a bipartition, and all other laboratories on the other. Every physical arm incident to \(i\) crosses this cut; every other arm stays on its opposite side. Conditional on the fixed controller outcome, each admissible crossing attempt is the same flagged qubit-erasure instrument with success \(p_i\), whichever hub is used. Let \(N_i\) be the total number of charged incident attempts. The successful-branch teleportation simulation of Lemma S1 gives
\[
p_i\,\mathbb E N_i\ge1
\]
for an exact Bell target, or \(1-o(1)\) per target in a reliable asymptotic sequence. The terminal-\(j\) cut similarly gives \(p_j\mathbb E N_j\ge1\).

No physical arm joins two vertex terminals: each joins one vertex to a hub. Therefore the attempts counted in \(N_i\) and \(N_j\) are disjoint, and \(N_{\rm total}\ge N_i+N_j\). Multiplying by the reciprocal successes and adding yields the lower bound \(r_i+r_j\). Ancillary routes can add operations but cannot make one charged arm cross both singleton cuts. No sum over arbitrary overlapping network cuts is used.

*Upper bound.* Every vertex pair belongs to at least one common cell. The following independently visible incidence table lists a usable hub:

| Terminal pair | Common hub |
|---|---:|
| 01, 02, 03, 12, 13, 23 | 5 |
| 04, 14, 34 | 6 |
| 24 | 7 |

At that hub distribute one heralded Bell pair on each of the two arms, retaining successful pairs in local memories. Their expected attempt costs are \(r_i,r_j\). A local Bell measurement at the hub and classical corrections leave a Bell pair between the terminals. Thus the lower bound is attained. Equivalently the hub can teleport the two parts of a locally prepared target after establishing the pairs. \(\square\)

**[D/P] Multiple-arm and conditioning audit.** Shared controllers do not weaken the lower bound: within a retained record the coupling of every arm at terminal \(i\) is the same fixed scalar \(g_i(z_i)\). For an adaptive sequence, the conditional success expectation of each admissible incident attempt is \(p_i\), so \(\mathbb E(\hbox{successful incident attempts})=p_i\mathbb E N_i\) whenever the expected charged count is finite. This follows by summing conditional expectations; unconditional independence of all protocol choices is unnecessary. Simultaneous uses, if implemented as independent native instruments, are charged separately. Coherent multi-arm evolution is not a native reset attempt.

The theorem conditions on the same prepared/retained record throughout its calibration task. Allowing a controller to change and selecting more favorable outcomes during a protocol would be a different state-conditioned task, with its own measured prices and overhead; it is not a way to apply the fixed-\(z\) formula to an unrecorded process. Likewise free entanglement distilled from the Gibbs carriers or uncharged autonomous transport would change the assisted service. The theorem makes neither of those identifications.

**[D/O] What the comparison establishes.** For every frozen record and all ten terminal pairs, global native pair cost equals the local priced edge length and hence that segment's intrinsic \(V_1\). Opening the other cells therefore creates no cheaper pair service. This does not establish that all continuous points of the glued intrinsic length space have those operational distances; it also does not determine arbitrary global shared-label costs. In particular it does not repair the four-label discrepancy S10 or the alternating-valuation discrepancy S16. No global tensor-spectral point is claimed from this Bell-pair table.

The incidence table is an exact ten-pair enumeration; together with the analytic cut argument it covers all 32 records and indeed every positive arm-success assignment with this incidence. It requires no additional numerical checks, so the existing reproduction count remains 553.

## S5. What deformation is physically available

**[D/R]** Each frozen controller record determines a branch of the measured service and the associated pair-Gram quantities. The operators
\[
\widehat V=\sum_z V(z)|z\rangle\langle z|\otimes I_M,\quad
\widehat A=\sum_z A(z)|z\rangle\langle z|\otimes I_M,\quad
\widehat Q=\sum_z Q_{\rm bulk}(z)|z\rangle\langle z|\otimes I_M
\tag{S18}
\]
are recorded observables on the one-particle equilibrium sector. They are not defined by entropy or by solving an equilibrium equation. Their number of constituents is fixed. Because the transverse controller drive is present, they need not commute with the interacting Hamiltonian.

**[D/O]** Continuous nearby density matrices can change expectations of S18 while keeping expected volume fixed. This is an integrable mixture/coherence preparation statement in the declared quantum model. It is not a continuous sharp-edge classical geometry: each \(z\) is discrete, and a coherent state has no unique classical tetrahedron without a separate prescription. Pooling the channels before computing their reciprocal cost gives \(1/\mathbb E p_v\), whereas branch averaging gives \(\mathbb E(1/p_v)\). The nonlinear Gram observables cannot silently be interchanged with either operation.

The complete fixed-energy/fixed-volume tangent and actual same-reference state paths are analyzed in [report 03](../WPX_03_dynamical_curvature_and_fixed_volume.md) and the statistical certificate. Their existence cannot erase S10 or turn S18 into an independently established spectral–modular metric. No physical radial ruler, ball modular lapse or weighted spectral-curvature operator is supplied by the finite incidence data.

The full constrained preparation capability is a supplied assumption of frozen §8. Positivity of an affine path proves its admissibility within that domain, not controllability of that path by the native hopping pulse set.

## S6. Reproduction and proof boundaries

**[N]** [reproduce_geometry.py](../code/reproduce_geometry.py) verifies the frozen specification hash, all 32 records, 96 cell Grams, all overlap metrics, two independent solid-angle formulas, face areas by cross products and Heron's formula, both forms of volume, valid links, S10, S15 and S17. It writes only [geometry_reproduction.json](../data/geometry_reproduction.json). Check names are unique; exact, numerical and provenance checks are identified individually. The exact regular certificate uses rational cosine ordering rather than treating floating-point positivity as a proof.

**[D/L/O]** The proofs establish: a scoped native reliable service; its genuine singleton-functional completion; full normalized agreement on shared faces; an everywhere strict local obstruction to its complete Euclidean tetrahedral identification; and the consequent defect in the alternating curvature valuation. They do not assert a full characterization of the tensor spectrum, uniqueness of all spectral extensions, a higher-dimensional continuum, relativistic modular localization, or a universal obstruction to quantum relational geometry.
