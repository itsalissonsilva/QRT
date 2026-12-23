# WP17D — Connected genuine spectral geometry

28 November 2026. **The frozen shared-bus interface has a genuine, physically glued local spectral atlas and an independently reconstructed variable area. It also supplies an explicit obstruction to extending all of its network communication prices to one global ordinary spectral point.** Both statements concern the same hardware and calibration. The first does not evade the second by changing a tariff.

The positive geometry is a connected open two-dimensional strip. Its recorded area equals the independently defined assembly number times a geometrically calculated tile area. It has no enclosed three-volume. The conditional tetrahedral calculation below is an analytic geometry control, not another developed physical realization or a gravitational volume claim.

The physical model is fixed in [v1](MODEL_SPEC_v1.md) and [v2](MODEL_SPEC_v2.md). V2 is principal; the sole physical comparison v1 changes matter capacity and leaves every result in this report unchanged. `P` denotes a proof given here, `L` an imported theorem, `N` an executable finite check, and `A` an explicit physical premise. No priority claim is made.

## D1. The resource service and its physical scope

Every active tile has one hub and three terminal vertex buses. An arm is an ideal heralded quantum transport channel with success probability one. One transmitted logical qubit costs one attempted arm use; classical communication and local preparation, storage and operations are free within the declared service. The resource starts without entanglement between distinct laboratories. Hub memories can prepare multipartite signal states locally. Finite experiments use finite signal memories; the asymptotic task allows increasing memory and block length.

The same fixed calibration converts one arm-use unit into length ξ, with ξ=1 in the frozen model. It is never adjusted to entropy, state multiplicity, a thermodynamic potential or a desired Newton coefficient. Occupation, flavor and docking are independently accessible interface variables. Their statistical trace is not the trace of all disposable probe ancillas. Geometry is calibrated on each recorded, fixed hardware sector; consumable probes and environments begin in their stipulated ready states.

**Service scope matters.** “All network paths” below means all hub-arm transport paths, local bus operations and free classical side communication in this specified service. It does not mean every conceivable process of the enlarged interface–matter theory. Probe registers are not freely converted into separately controlled matter or assembly fields. V2's matter hopping is therefore not an uncharged alternative probe channel. Adding such an interface would change the operational preorder and require a new capacity calculation. The construction supplies a genuine spectral completion of a declared geometric resource sector, not a classification of all physical operations.

Local buses can be realized as a vacuum plus a dual-rail logical register, with charge-preserving swaps implementing transport. On the invariant one-excitation sector, a coherent two-component logical state is routed without loss. The code checks those swaps and their number conservation. The independent assembly U(1) of the statistical model counts occupied tiles, not these expendable calibration quanta.

### Exact local service prices

For a subset S of at least two terminals in one tile, let D_S(q) be a q-valued shared-label resource, with trivial factors at the other terminal. Its logarithmic reliable preparation cost is

\[
C_f(D_S(q))=|S|\log_2q,\qquad C_f(D_{\{i\}}(q))=0. \tag{D.1}
\]

For the upper bound, the hub prepares the shared-label state locally and sends one register to each selected terminal, using asymptotic qubit block coding if q is not a power of two. For the lower bound, each selected terminal has log₂q entanglement with the other terminals. A transmitted qubit can increase bipartite entanglement across that terminal cut by at most one bit. Every arm crosses at most one of these selected terminal cuts. Summing the cuts gives (D.1). The ideal state has the exact bound; for reliable vanishing-error preparation the entanglement lower bound is log₂q−o(log q), yielding the same asymptotic rate. Free measurement branches do not create entanglement on average, and success probability cannot be discarded in this service.

The argument remains valid when other tiles are available: every hub–vertex arm crosses at most one selected terminal cut, while the chosen tile already attains the bound. Thus all three edges and the triple price of a local chart survive access to the rest of the hub-arm network. This does not imply that every pair of vertices in different charts has its intrinsic atlas distance as service cost.

## D2. Genuine spectral completion, not a cut-rank surrogate

Work over the complex field with the ordinary fixed-party tensor semiring and tensor restriction preorder. A genuine spectral point F is normalized, restriction-monotone, additive on simultaneous direct sums and multiplicative on partywise tensor products. The physical reliable service is probability-sensitive; the ordinary tensor preorder is a distinct algebraic structure. Agreement of selected generator prices connects them without identifying their complete orders.

For the three singleton bipartitions, take weights θ=(1/3,1/3,1/3). They form a pairwise noncrossing family. The upper quantum functional F^θ is a genuine point by [Vrana–Zuiddam, Theorem 1.9](https://arxiv.org/html/2611.34664v1). The earlier singleton theorem also suffices. The point is defined on all three-party tensors, not just shared-label generators.

For D_S(q), the normalized pure state has a flat Schmidt spectrum of rank q across precisely the singleton cuts separating S. Its weighted entropy attains the weighted rank upper bound simultaneously. Therefore

\[
F^\theta(D_S(q))=q^{p_f(S)},\qquad
p_f(S)=\begin{cases}0&|S|=1,\\2/3&|S|=2,\\1&|S|=3.\end{cases} \tag{D.2}
\]

For any product of shared labels, all cut spectra remain flat. Hence, on a shared-label hypergraph monomial H and a direct sum of such monomials,

\[
F^\theta\!\left(\bigotimes_eD_{S_e}(q_e)\right)
=\prod_eq_e^{p_f(S_e)},\qquad
F^\theta\!\left(\bigoplus_jH_j\right)=\sum_jF^\theta(H_j). \tag{D.3}
\]

The raw geometric mean of cut ranks is not substituted for this last sum. Its direct-sum failure was already quantified in WP-S2. Nor do numerical probes prove genuine extendability: the imported upper-functional theorem does that work.

With physical scale λ_f=3ξ, the calibrated shared-label price is λ_f log₂F. Thus each edge has length 2ξ and the triple has first intrinsic volume 3ξ. For a Euclidean triangle V₁ is half its perimeter, so the complete shared-label generator assignment agrees with the triangle's V₁ ratios. All relevant generator data, not only its three pairwise distances, are accounted for.

For clarity, the exact inherited extension criterion remains in force. If z_S=2^{p(S)}, the assignment extends precisely when every ambient tensor restriction P(D(2))≤Q(D(2)) implies P(z)≤Q(z), for nonnegative-integer polynomials P,Q. This includes restrictions witnessing alternative presentations of the same generated element. It is the spectral extension theorem applied to the actual generated subsemiring; a cut LP or finitely many distance tests is not a sufficient replacement. Here the explicit noncrossing point proves all these inequalities at once. [WP-S2C](../WP-S2_full_asymptotic_spectrum_and_spectral_equilibrium/WPS2C_compatible_spectral_extensions.md) gives the proof and exact hypotheses.

## D3. Full normalized overlap agreement

Padding a two-party tensor T on edge e into a three-party chart is not an additive semiring homomorphism. One must normalize its restricted evaluation. Let

\[
e_f=\log_2F_f(D_e(2))=2/3,\qquad
F_{f\downarrow e}(T)=F_f(\iota_eT)^{1/e_f}. \tag{D.4}
\]

The normalized restriction is a genuine two-party spectral point. Matrix rank classifies two-party tensors under restriction, so this point is rank on every tensor, not only on Bell pairs. Consequently

\[
F_f(\iota_eT)=\operatorname{rank}(T)^{2/3},\quad
\lambda_e=\lambda_fe_f=2\xi,\quad
\lambda_f\log_2F_f(\iota_eT)=2\xi\log_2\operatorname{rank}(T). \tag{D.5}
\]

Adjacent charts have the same physical edge buses, the same matrix rank, the same exponent and the same absolute scale. Their entire normalized overlap resource valuation agrees. This is stronger than matching the area or a single capacity. The normalization proof, including direct-sum control, is in [EG §2.2](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf), and was retained in WP-S2C/E.

A singleton overlap has zero shared-label price. It is handled as a zero-diameter price sector; there is no division by zero or normalized singleton spectral point. For a higher-dimensional overlap with three or more parties, equal shared-label generators would generally not prove equality on every tensor outside their generated subsemiring. The present edge overlaps avoid that unresolved full-fiber uniqueness question.

## D4. Physical gluing and coherent access

For N≥1 define global physical vertex buses v₀,…,v_{N+1} and distinct hubs h₀,…,h_{N−1}. Hub h_i has actual transport arms to buses v_i,v_{i+1},v_{i+2}. Adjacent tiles use the same two bus factors; there are not two unknown quantum states to identify by a drawing.

Let the seam Hilbert space be H_e=H_{v_{i+1}}⊗H_{v_{i+2}}. A growth embedding appends the new vertex/hub in fixed ready states and preserves every old register:

\[
J\psi=\psi\otimes|0\rangle_{\rm new},\qquad
J^\dagger(O_e\otimes I_{\rm new})J=O_e
\quad(O_e\in\mathcal B(H_e)). \tag{D.6}
\]

This is an isometry that preserves the entire shared edge algebra. Preservation of the abstract two-bus observable algebra does **not** make every joint two-bus unitary free: service-local operations are at individual vertex buses and hubs. Products of single-bus observables span the full edge algebra; tomography and the isometry identity preserve that algebra without supplying an uncharged inter-bus quantum channel. The interface flavor interlock restricts which growth maps are physically admitted; it does not duplicate or erase the seam algebra. Shared bus access to both hubs permits quantum signaling across the joined region. The route v₀→h₀→v₁→h₁→v₃ transmits an arbitrary logical qubit through the two-face interface using four charged arms.

The finite test uses two qutrit buses on an edge, so dim H_e=9. It checks (D.6) on all 81 matrix units, and tests the coherent signal route in the exact invariant one-excitation sector. That sector calculation is not mistaken for the full local matrix algebra: the latter is checked separately through J.

A basis-copy map is not an alternative gluing of full matrix algebras. For J_c|x⟩=|xx⟩, one has J_c†(X⊗I)J_c=0 for a qubit Pauli X, whereas J_c†(X⊗X)J_c=X. Only the commuting copied label is independently present on either side. Calling it a shared full quantum register would overstate the construction. We use actual common factors instead. Regional algebras on overlapping physical regions are expected to share their common bus algebra; they need not commute on the overlap.

The counted interface Hilbert space and its embedding into five qutrit occupation/flavor slots are specified independently in the frozen model and constructed in the statistical code. Fixed ready hardware in each branch is not multiplied into the state count as additional thermal degeneracy. Conversely, the measurable flavors and the interlock are physical boundary data and must not be quotiented out as auxiliary seam labels.

## D5. A calibrated atlas theorem

**Theorem D.1 (finite calibrated simplicial atlas, P with L spectral premises).** Let K be a finite two-dimensional simplicial complex with:

1. A nondegenerate Euclidean triangle reconstructed from genuine calibrated spectral generator data on every face.
2. Shared physical edge inclusions into a common apparatus, preserving the identified edge observable algebra and its resource labels.
3. Agreement of physical edge lengths across each incidence. If uncalibrated charts are used, their positive transition scale ratios satisfy the cycle condition.
4. Agreement of normalized spectral points on each overlap whenever a full spectral atlas is claimed.

Then gluing the triangle metrics by the identified edge isometries gives a well-defined intrinsic piecewise Euclidean length metric on each connected component, and its two-dimensional area is the sum of face areas. If every edge has one or two incident faces and every vertex link is an interval or a circle, this is a surface with boundary. The construction does not assert one global ordinary spectral point, global Euclidean embeddability, an extrinsic shape, a filling, or a volume.

*Proof.* Each edge identification is an isometry, so lengths assigned to a path do not depend on which incident chart describes its shared segments. Define distance by the infimum of lengths of piecewise chart paths. A finite complex of nondegenerate compact Euclidean simplices has the corresponding quotient length metric; distinct points are separated locally in finitely many simplex neighborhoods and hence globally. Connectivity of K gives finite distances within a component. The stated link conditions give the local half-disk/disk topology. Face interiors are disjoint in the quotient and seams have two-dimensional measure zero; therefore the area measure is additive. The overlap valuation condition defines consistent prices on overlapping resource tasks. It does not manufacture values for tasks spanning charts, which is why no global spectral conclusion follows. ∎

If chart f reports raw seam length l_fe and an unknown scale ξ_f, calibration requires ξ_f l_fe=ξ_g l_ge. On a connected chart graph this admits positive ξ_f exactly when the product of the prescribed ratios around every cycle is one. Necessity follows by telescoping; sufficiency follows by choosing a root scale, propagating it along a spanning tree and using the cycle equations for remaining edges. The overall positive unit remains free until physically fixed.

Three individually genuine charts can fail this condition: take transition ratios 1,1,3/2 around a cycle. Equilateral charts with edges (2,2,2) and a valid star triangle with edges (2,3,3) can supply these seam comparisons. Their product is 3/2, so no choice of one scale per chart repairs all seams. This is a calibration obstruction, distinct from the global spectral obstruction below. An already measured common ξ forbids even the attempt to adjust these scales post hoc.

Matching areas alone is also insufficient. The triangle with star arms (1,1,2) has edges (2,3,3) and area √8. The equilateral triangle with arm t=(8/3)^{1/4} has the same area and different edge lengths. Both lie in the WP16 physical arm range [1,2]. A shared triangular face in a three-dimensional complex requires its full edge metric, not just equal area or equal state count.

## D6. The connected strip and its independent area

The coordinates

\[
x_k=(k\xi,(k\bmod2)\sqrt3\xi),\qquad
f_i=(v_i,v_{i+1},v_{i+2}) \tag{D.7}
\]

realize the already measured length 2ξ on every face edge. They are a convenient reconstruction and verification; no external spatial distances were used to price the service. In a face, the Gram matrix based at one vertex is

\[
G_f=\xi^2\begin{pmatrix}4&2\\2&4\end{pmatrix},\qquad
a_f=\tfrac12\sqrt{\det G_f}=\sqrt3\xi^2. \tag{D.8}
\]

The face is nondegenerate because det G_f=12ξ⁴>0. Consecutive faces lie on opposite sides of their common edge. Other face interiors are disjoint; their x-intervals are disjoint except for consecutive overlap windows, in which the common edge separates the two interiors. Thus the assembled surface is connected and has no area multiplicity. Alternating the face orientation gives opposite orientations along every seam.

For N≥1 the exact combinatorial audit is

\[
V=N+2,\quad E=2N+1,\quad F=N,\quad
E_{\rm int}=N-1,\quad E_\partial=N+2,\quad\chi=1. \tag{D.9}
\]

Every vertex link is an interval, hence the strip is a disk with boundary. The independent reconstruction gives

\[
\boxed{A_N=\sum_{f=1}^N a_f=\sqrt3\xi^2N.} \tag{D.10}
\]

This is the geometric area measure of a connected union, not the entropy, the sum of unglued patch labels, or the numerical value of one global tensor functional. The sum counts each face interior once; shared edges have zero area. For N=0 the interface is empty and A₀=0; no normalized spectral chart is assigned to it.

Tile occupation n_i is a physical measured observable. Reading the word branch supplies the connected surface just reconstructed. The area observable for this recorded-configuration prescription is consequently

\[
\widehat A=\sqrt3\xi^2\sum_{i=1}^L n_i
=\sqrt3\xi^2N_G,\qquad
\widehat A_R=\sqrt3\xi^2\sum_{i\in R}n_i. \tag{D.11}
\]

The second equality is a derived identity with the independently defined assembly U(1) generator. The charge was not defined by (D.11): its phase action and charged append operators were fixed before the Gram reconstruction. The physical mechanism is the identical, rigid tile phase. Distinguishable flavors alter counts without altering the tile geometry. Shape-changing constituents outside this phase can invalidate the proportionality at fixed occupation.

For a state ρ, TrρÂ is the average of the actual recorded branch areas, including states with coherences between words. The area observable is diagonal in that measurement. We do not infer that a coherent superposition has one classical strip geometry, or identify this observable with nonlinear area reconstructed from an unrecorded pooled service. Conditional geometry and the pooled channel are different measurement prescriptions, as WP16B demonstrated. The dynamical tests may now use (D.11) without fitting any entropy coefficient.

## D7. Exact operational lower bounds on the connected network

**Lemma D.2 (unit-arm pair service, P).** In a finite graph of unit-cost noiseless quantum arms, with local operations, free classical communication, local ready ancillas and no initial inter-laboratory entanglement, the asymptotic total arm-use cost per shared Bell bit between vertices s,t equals their graph distance d_G(s,t).

*Upper bound.* Prepare a Bell pair at s and send one half along a shortest path. Repeat or block-code for the desired label dimension.

*Lower bound.* Let h(v)=d_G(s,v). For k=0,…,d_G(s,t)−1 use the nested cut C_k={v:h(v)≤k}. Each separates s and t. A unit edge satisfies |h(u)−h(v)|≤1 and therefore crosses at most one such cut. A target of m Bell bits requires m entanglement across each cut. Local operations and classical communication cannot increase average bipartite entanglement; one transmitted qubit increases it by at most one bit. Summing cut requirements yields at least m d_G(s,t) arm uses. For reliable approximate outputs, entropy continuity on the m-qubit target and an entanglement monotone lower bound give m−o(m) across each of the finitely many cuts, so the same asymptotic rate follows. ∎

The converse holds for adaptive routing and entanglement distribution in this service, not just a chosen shortest-path algorithm. Expected-use formulations require reliable success or correct success-probability accounting; an arbitrarily improbable freely postselected branch is not a reliable output. The unit-success present model avoids that additional efficiency question.

For two glued tiles the graph vertices are v₀,v₁,v₂,v₃,h₀,h₁. The actual terminal pair costs are

\[
C=\begin{pmatrix}
0&2&2&4\\2&0&2&2\\2&2&0&2\\4&2&2&0
\end{pmatrix}. \tag{D.12}
\]

For v₀→v₃ the four cuts are explicitly

\[
\{v_0\},\quad\{v_0,h_0\},\quad
\{v_0,h_0,v_1,v_2\},\quad
\{v_0,h_0,v_1,v_2,h_1\}. \tag{D.13}
\]

Every arm crosses exactly one of these distance-level cuts; the four-arm route attains the bound. The code supplies analogous cut and route certificates for all six terminal pairs. This derives (D.12) from physical communication operations, rather than declaring graph distance to be an operational cost by definition.

## D8. A genuine global spectral obstruction in the same apparatus

**Imported theorem and its exact scope (L).** [OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, §2.2, Corollary 3.4, Theorem 4.3 and Eq. (4.5)](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) proves that any ordinary normalized spectral point on a finite set of parties induces a spectral pseudometric d_ab=log₂F(E_ab(2)). After the zero-distance quotient, the prices extend unchanged to a complete geodesic CAT(0) spectral space. In particular every four sites satisfy

\[
d_{AC}^2+d_{BD}^2\le
d_{AB}^2+d_{BC}^2+d_{CD}^2+d_{DA}^2. \tag{D.14}
\]

This is not merely a necessary condition for Euclidean or negative-type metrics. It applies to every genuine fixed-party point, over every field, through the spectral-space extension theorem. The non-Euclidean laminar tree examples in WP-S2 are compatible with it. A normalized restriction is essential in building the spectral space, as discussed in D3. The present four vertices have strictly positive mutual distances, so no zero-distance issue occurs.

The elementary last step in the imported argument is worth recording. If m is the midpoint of AC in the price-preserving CAT(0) extension, the squared midpoint inequality applied to B and D bounds the sum of the four side squares below by 2d(B,m)²+2d(D,m)²+d(A,C)². The triangle inequality and (x+y)²≤2x²+2y² bound d(B,D)² by the first two terms, yielding (D.14). Existence of the price-preserving extension remains an external mathematical theorem; the finite calculation does not replace its proof.

**Theorem D.3 (connected local atlas without a global network-price point, P using L).** The two-face physical apparatus has genuine local points agreeing on their full calibrated overlap resource sector, but no genuine ordinary spectral point on the four terminal parties can reproduce all its pair service costs at any common positive scale.

*Proof.* D2–D4 establish the local points and physical overlap. Suppose there were F and c>0 with C_ij=c log₂F(E_ij(2)). Use cyclic order A=v₀,B=v₁,C=v₃,D=v₂ in (D.14). The two diagonals have costs 4 and 2; all four sides have cost 2. Common scaling cancels, leaving

\[
\boxed{4^2+2^2=20>16=2^2+2^2+2^2+2^2.} \tag{D.15}
\]

This contradicts the necessary spectral inequality. No choice of a global full-party normalization, unspecified higher shared-label values, or a different member of a full spectral fiber repairs it. ∎

The contradiction has a finite robust margin. If every measured physical pair length differs from (D.12) by at most ε, the obstructing gap is at least

\[
(4-\epsilon)^2+(2-\epsilon)^2-4(2+\epsilon)^2
=4-28\epsilon-2\epsilon^2.
\]

At ε=1/10 this is exactly 59/50>0. This is an absolute-error statement at the fixed ξ=1 calibration, not a claim about arbitrary relative errors or different units.

The exact inherited polynomial-preorder criterion then implies that some polynomial tensor restriction inequality fails for any proposed completion of these binary prices. We have not extracted the potentially large explicit tensor restriction witness hidden in the imported theorem. The finite certificate is (D.15) together with its precise external dependency.

## D9. Three distinct global questions

The obstruction must not be overextended:

| Question | Result for two faces |
|---|---|
| Do the physical local charts glue on their shared full edge sector? | Yes, D3–D6 |
| Do all unrestricted hub-arm network pair costs fit a single genuine point? | No, D.15 |
| Does the reconstructed intrinsic rhombus geometry admit a Euclidean spectral family? | Existence follows from the EG Euclidean theorem; it realizes different distant-pair prices |

Indeed, the intrinsic metric on the flat two-face rhombus has d(v₀,v₃)=2√3ξ and d(v₁,v₂)=2ξ. It obeys (D.14) with equality, 12ξ²+4ξ²=16ξ². The service takes four arms and costs 4ξ between v₀ and v₃; it does not provide a direct transport channel along every intrinsic straight path in the reconstructed face interiors.

A global Euclidean spectral family for these coordinates need not restrict to the particular selected full local points on arbitrary tensors outside their generator subsemirings. EG proves a compatible existence family; local generator agreement alone does not prove full prescribed-point gluing. Our positive result is the actually constructed local atlas, whose full pairwise overlaps are fixed by bipartite rank. Our negative result concerns the definite network assignment (D.12), not all possible global spectral descriptions of the intrinsic surface.

This separates three useful mathematical objects: the service graph metric, the intrinsic length metric of the reconstructed simplicial atlas, and a possible compatible global tensor-price family. They agree on every local triangle edge and triple generator here, but are not identical globally. Physical connection does not enforce their global equality.

## D10. Area variation, rigidity and absence of volume

Area varies physically by legal append/remove processes; it is not changed by varying ξ, a tariff or a statistical degeneracy. Holding the assembly charge N_G exactly fixed freezes the area in the identical-species phase. Holding total charge N_G+N_M fixed does not: charge can transfer between matter and the interface. The common statistical model tests those actual coupled directions and their full tangent domains.

The open strip is not a closed boundary and has no independently reconstructed enclosed three-volume. The number of tiles, the number of slots, interface perimeter, matter occupation and a bulk reservoir charge are not renamed volume. Folding the strip through its seams preserves intrinsic lengths and area while changing its extrinsic configuration, but supplies no unique filling. This rules out a claimed fixed-three-volume gravitational interpretation of the present positive charge–area identity.

For an analytic control, suppose an independently specified convex Euclidean tetrahedral filling is given. Let its base be equilateral of side 2 and its apex lie a height h>0 above the base center. Its unscaled area and volume are

\[
A(h)=\sqrt3+3\sqrt{h^2+1/3},\qquad
V(h)=\frac{\sqrt3}{3}h. \tag{D.16}
\]

Fix h₀=√(8/3), choose b=3/2, and physically compare edge data scaled by t(h)=b(h₀/h)^{1/3}, without changing ξ. The reconstructed volume is the constant V₀=b³√8/3, whereas the reconstructed boundary area is

\[
A_{V_0}(h)=b^2(h_0/h)^{2/3}
\bigl[\sqrt3+3\sqrt{h^2+1/3}\bigr]. \tag{D.17}
\]

At h=h₀ the tetrahedron is regular; other positive h give different areas with four faces and the same V₀. This is an analytic statement, not only a numerical comparison: apart from the positive factor b²h₀^{2/3}h^{−5/3}, the area derivative is

\[
\frac{h^2-2/3}{\sqrt{h^2+1/3}}-\frac{2}{\sqrt3}.
\]

As a function of y=h² the first term has strictly positive derivative (y/2+2/3)/(y+1/3)^{3/2}; the expression vanishes exactly at h=h₀. Thus the area decreases before the regular shape and increases after it. For a side face with base edge B and equal lateral edges E, its local star arms are (B/2,B/2,E−B/2), all positive. At the sampled h/h₀∈{0.8,1,1.2}, those arms also lie in the WP16 service range [1,2], so each local triangular geometry has its own genuine three-party completion. Shared edge metrics agree.

This calculation shows how relaxing rigid species can destroy A∝N and how a fixed reconstructed-volume condition can leave area-changing shape directions. At the regular shape the first derivative vanishes by symmetry; away from it the fixed-volume family has nonzero area derivative. It does not construct tetrahedral bulk dynamics, identify a physical filling from a bare surface service, or provide a selected global four-party spectral point. The independently supplied convex Euclidean filling is the premise needed to call V₀ a volume. It is an analytic countercontrol, not a third physical model.

## D11. Reproducibility and exported interface

Run:

```powershell
python WP17_physical_boundary_charges_and_connected_spectral_modular_equilibrium/code/connected_geometry.py
```

The import-safe function `strip_geometry(n, xi=1)` returns the reconstructed vertices, faces, oriented faces, edges, area, topological counts and overlap data. It sums coordinate triangle areas and independently verifies the n√3ξ² identity. The statistical code can import this function without executing an experiment or writing data.

The generated [data/connected_geometry.json](data/connected_geometry.json) records 227 distinct named checks: geometry and vertex-link topology for N=0,…,12; nonoverlapping interiors; full edge normalization probes; all 81 seam matrix-unit checks grouped into one algebra check; coherent route swaps; all six cut/routing certificates; the exact 20>16 and 59/50 obstructions; scale and equal-area mismatch controls; and the conditional tetrahedral Gram/volume control. The frozen physical apparatus uses L=5; larger N in the geometry audit checks the general construction, not additional thermodynamic simulations.

No finite test purports to enumerate the asymptotic spectrum or prove an external spectral theorem. Those dependencies and the exact source-reading scope are in [spectral sources](ledgers/spectral_sources.md). The physical gluing and calibration contracts are separately recorded in [connected gluing](ledgers/connected_geometric_gluing.md) and [spectral compatibility](ledgers/spectral_compatibility.md).

The exported result for the common model is precise: a real connected interface, actual overlap registers, a genuine calibrated local atlas, the independently derived Â=√3N_G at ξ=1, and an exact counterexample to automatic global service-price spectral completion. A local gravitational volume, common relativistic vacuum, boost charge or Newton normalization is not among those exports.
