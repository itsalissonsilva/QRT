# WP17C — Modular generators and boundary gluing

28 November 2026. **Physical gluing can identify observable algebras and match charges without identifying modular generators or cancelling entropy variations. Conversely, a central area term can control an entropy derivative while generating no observable flow. The connected interface must therefore pass separate geometric, algebraic, dynamical and statistical tests.**

This report supplies exact distinctions and finite proofs. The principal interface uses literal shared quantum buses and a physical legal-word subsystem; its numerical regional tests belong to G/H. Relativistic localization is an independent WP-M input. We do not reconstruct a causal net by relabelling these finite modular matrices.

## C1. Seven objects that must not be conflated

| Object | Definition and representation | What follows, and what does not |
|---|---|---|
| State modular Hamiltonian K_σ | −logσ on the support of a density relative to a declared trace | Entropy first-law gradient; depends on populations, conditional states and trace |
| Standard modular operator Δ_σ | L_σ R_σ^−1 in Hilbert–Schmidt standard form | Positive operator on an operator Hilbert space; not σ and not K_σ |
| Standard modular generator −logΔ_σ | L_Kσ−R_Kσ | Implements the same algebra automorphism by a left–right difference; annihilates the standard reference vector |
| Central sector contribution | A function of accessible superselection labels | Changes entropy responses when populations move; its commutator on that algebra vanishes |
| Physical generator Q or H | Generator of an independently specified phase action or clock evolution | May be conserved and measurable; need not equal any reference modular generator |
| Matching/Gauss constraint | Condition on physical states or reduction of a gauge action | Restricts allowed sectors; does not choose their probabilities |
| Gravitational boost charge | Generator of an actual gravitational corner/Lorentz action with fixed normalization | Requires supplied gravitational phase space or a derivation of it; internal U(1) is insufficient |

For σ>0, let ℋ_std=M_d with ⟨X,Y⟩=Tr X†Y and Ω_σ=σ^1/2. Direct multiplication gives

\[
\Delta_\sigma X=\sigma X\sigma^{-1},\qquad
-\log\Delta_\sigma=L_{K_\sigma}-R_{K_\sigma},
\quad (-\log\Delta_\sigma)\Omega_\sigma=0.
\tag{C1}
\]

The last equality holds for every faithful σ. It is not a geometry–matter entropy-equilibrium equation. The right action represents the commutant in standard form, not a second independently supplied physical matter system. For an actual bipartite product reference, its state modular Hamiltonian is a **sum**, K_G⊗I+I⊗K_M. A standard left–right difference cannot be substituted for this physical sum.

In a type-III local algebra there is generally no trace-class regional density matrix and no local operator −logρ_R. The full standard modular generator can still exist. A formal integral of a weighted stress tensor requires its own domain/renormalization interpretation; its first-law pairing is not automatically a sharp local self-adjoint charge. No continuum entropy or additive-constant limit follows from a finite matrix calculation.

## C2. Sector weights are invisible to intrinsic central flow

On a direct-sum algebra 𝒜=⊕_z M_dz, write a faithful state as σ=⊕_z p_z α_z, with Tr α_z=1 and ordinary direct-sum trace. Then

\[
K_\sigma|_z=-\log p_z\,I-\log\alpha_z.
\tag{C2}
\]

The first term is central. It contributes −Σ_z log p_z dp_z to dS but cancels from σ^{it}Aσ^−it within each block. If α_z=I_dz/d_z, the block modular flow is entirely trivial although

\[
K_z=(-\log p_z+\log d_z)I
\tag{C3}
\]

can have a nonconstant area response. Thus modular automorphisms on this algebra cannot recover central populations. Charged inter-sector operations require an enlarged field/process algebra or an actual reference resource; one must not infer their accessibility from the direct-sum notation.

For an extended-edge prescription adding a maximally mixed multiplicity m_z, the entropy includes Σp_z log m_z. That term is a physical entropy only for the declared extension/trace. An algebraic sector entropy, an extended-Hilbert entropy and a bank's full entanglement entropy need not coincide. WP17's selected entropy belongs to its actual accessible interface subsystem; the fixed calibration hardware does not silently supply extra thermal multiplicities.

## C3. A hierarchy of physical gluing data

Equal numbers are the weakest gluing condition. The following successive questions are distinct.

1. Do two faces carry equal scalar areas or representation labels?
2. Do their full intrinsic edge lengths, orientations and calibrations agree on the overlap?
3. Are the overlap observables the same physical operators, or related by a specified faithful transition map?
4. Does an actual docking/isometry/reduction preserve those observables and the relevant states?
5. Do restrictions of one common parent reference agree on every shared algebra?
6. Are the regional modular actions compatible with the desired inclusions, or do their completion/correlation terms obstruct that compatibility?
7. Does the actual Hamiltonian conserve the regional charges or produce boundary flux?

None of 1–5 automatically supplies 6 or 7. WP12 already found that matching a spin representation, its area and even a flat interface Schmidt spectrum does not match the complete shape of a face. Its singlet-gluing isometry preserves the declared Hilbert-space symplectic form but leaves many shape variables invisible to that Schmidt spectrum. Those results remain limitations of spectral input, not reasons to discard actual quantum gluing.

The current connected strip meets the hardware overlap requirement by using the **same two vertex buses** for adjacent tiles. Its shared edge hardware algebra is a literal full matrix algebra on those buses, not two independently counted copies. A new tile appends fresh hardware while preserving the old buses. Preserving this algebra does not grant free joint operations on the two distinct buses: the service's free operations act at individual buses/hubs, with nonlocal gates charged through transport. Physical docking, access and signal transport are specified in the model and tested geometrically in D. This supplies connected interface composition without asserting a global Euclidean tensor-spectral completion. The constrained statistical word code has a separate algebra issue, addressed next; a full hardware overlap must not conceal it.

### C3a. A physical extension channel is not automatically a local code algebra

Let V embed the legal-word space into the five physical qutrit slots, and let P=VV†. The literal restriction

\[
\Phi_R(\rho)=\operatorname{Tr}_{\bar R}V\rho V^\dagger
\tag{C3a}
\]

is a well-defined CPTP channel to the ambient regional slot factor. Its Heisenberg adjoint a↦V†(a⊗I)V is unital completely positive, but in general **not multiplicative**. Thus P(B(ℋ_R)⊗I)P must not automatically be called an algebra. For example, take the two-qubit code excluding |11⟩ and a=X⊗I. Then (PaP)²|01⟩=0 whereas Pa²P|01⟩=|01⟩. Products of compressed observables do not reproduce compressed products.

One legitimate local observable algebra is the constraint-preserving algebra

\[
\mathcal A_R^{\rm pres}=
\{a\in B(\mathcal H_R):[a\otimes I,P]=0\},
\tag{C3b}
\]

represented on the code, with its representation kernel removed. Another legitimate prescription is the declared ambient extension and its entropy S(Φ_Rρ). These are distinct prescriptions and can have different centers and entropy values. Readout POVMs obtained by compression remain meaningful without making their entire operator system an algebra; implementations and any excursions outside the exact interlock sector must be specified physically.

The regional density-matrix calculations in G use (C3a). Faithfulness of σ on the code is sufficient for their supported first law: the support of Φ_Rσ contains the image support of every Φ_Rρ, since σ≥cI_code for some c>0. Consequently every supported parent tangent has its image inside that fixed regional support. This does not make the reference faithful on the entire ambient qutrit factor. An independently established seam-block algebra can be analyzed separately. If its comparison is a trace-self-adjoint dephasing E preserving the diagonal K_R, then Tr K_R E(X)=Tr K_R X, so the first-law gradient agrees even though the entropy away from the reference or higher responses may differ. That statement is conditional on identifying the actual algebra and map; it is not a proof that every compressed code system has such an algebra.

## C4. Why copying an edge basis does not glue its quantum algebra

**Proposition C.1.** Let V:ℋ_E→ℋ_L⊗ℋ_R be an isometry and suppose commuting left and right representations π_L,π_R both reproduce every input edge operator on its image:

\[
\pi_L(a)V=Va,\qquad \pi_R(a)V=Va
\quad(a\in M_d).
\tag{C4}
\]

Then d=1, or the reproducible input algebra must be commutative.

**Proof.** For any a,b, commuting outputs give

\[
V[a,b]=[\pi_L(a),\pi_R(b)]V=0.
\]

The isometry is injective, so [a,b]=0. M_d is noncommutative for d>1.

The familiar map |x⟩↦|x,x⟩ copies a distinguished commuting algebra. It is a valid coherent isometry, but it does not make both output sides carry an identical full input matrix algebra. One may use such a map to match a central record, provided it is called that. The shared-bus construction instead has one physical overlap subsystem; it does not ask two independent tensor factors to reproduce the same noncommuting observables.

## C5. Matching charges do not fix the reference state

Take two finite systems with basis |q⟩ and |−q⟩, q=0,…,r−1, and impose the exact matching constraint Q_L+Q_R=0. On its physical support consider

\[
\sigma(p)=\sum_q p_q|q,-q\rangle\langle q,-q|,
\qquad p_q>0,\quad\sum_qp_q=1.
\tag{C5}
\]

Every probability vector satisfies the same charge matching. The marginals have eigenvalues p_q and their entropy sum is 2H(p). It has a nonzero first variation for generic p along allowed probability transfers, although the matched total charge is identically zero. Thus even an exact quantum matching constraint supplies neither common potentials nor marginal entropy compensation. A pure matched superposition with amplitudes √p_q gives the same marginal counterexample, though its global entropy and tangent-support analysis differ.

The constraint can be a genuine physical gauge reduction; the argument does not deny that interpretation. It isolates the missing statistical input: a Hamiltonian, reservoir, preparation or measure must select the population law. B8's common-potential theorem requires that selection independently.

## C6. Regional reductions generate real completion terms

Suppose a physical basis consists of compatible pairs (r,e), with additive charge n(r)+n(e), and the reference has weight e^−λ[n(r)+n(e)] in the actual trace. Tracing the exterior yields

\[
p_R(r)=Z^{-1}e^{-\lambda n(r)}W_R(r),\qquad
W_R(r)=\sum_{e:\,(r,e)\ {\text{legal}}}e^{-\lambda n(e)}.
\tag{C6}
\]

Hence, on the accessible support,

\[
K_R(r)=\lambda n(r)-\log W_R(r)+\log Z.
\tag{C7}
\]

The completion factor is the result of partial trace over real states. It cannot be erased by choosing a different normalization for each r. A local charge–area first law survives on a declared tangent precisely when d⟨log W_R⟩ is zero or belongs to the independently fixed constraint covectors. Fixing an actual seam/exterior sector can sometimes ensure this. Fixing every problematic population after inspecting the residual merely suppresses the question.

For v1's one-particle matter space on L sites, a region with r sites has local eigenvalues

\[
p_{R,0}=\frac{1+(L-r)e^{-\lambda}}{1+Le^{-\lambda}},\qquad
p_{R,i}=\frac{e^{-\lambda}}{1+Le^{-\lambda}}\quad(i\in R).
\tag{C8}
\]

Its excitation-versus-vacuum modular gap is λ+log[1+(L−r)e^−λ], not λ. This correction remains even though the global state has K_M=λN_M+c and the global number is conserved. It is a direct capacity effect. Independent local qubits form a physically different reservoir: their product reference has K_M,R=λN_M,R+c. The frozen [v2 specification](MODEL_SPEC_v2.md) adopts this reservoir for the principal model and retains [v1](MODEL_SPEC_v1.md) as the sole capacity comparison. The geometry's own prefix/interlock completion terms remain in either case.

For quantum noncommuting gluing, replace the scalar W_R by the actual reduced density or conditional operator. A scalar degeneracy formula is insufficient. Global stationary Gibbs form does not generally restrict to the same local Hamiltonian, and a Hamiltonian of mean force is not automatically an independent conserved regional charge.

### C6a. Exact constraint-preserving algebra for the frozen word code

For this diagonal legal-word projection define E_r={e:(r,e) is a legal global word}. A local matrix unit |r⟩⟨s| commutes with P exactly when E_r=E_s: its commutator matrix elements multiply the difference of the two legal-configuration indicator functions. It follows that the represented constraint-preserving algebra, after discarding local labels with no legal completion, is

\[
\mathcal A_R^{\rm pres}\cong
\bigoplus_{E}\,B(\operatorname{span}\{|r\rangle:E_r=E\}).
\tag{C8a}
\]

This identifies the actual algebra, rather than merely noticing equal scalar completion weights. Equality of weighted sums W_R(r) alone would be insufficient because different exterior sets can have equal total weight.

For the two frozen four-slot intervals, write z=e^−λ and denote an empty slot by vac. The complete support classes are:

| Region | Physical endpoint condition | Allowed one-slot exterior configurations | Block dimension | W_R |
|---|---|---|---:|---:|
| R1={1,2,3,4} | slot4=vac | {vac} | 11 | 1 |
| R1 | slot4=flavor0 | {vac,flavor0,flavor1} | 5 | 1+2z |
| R1 | slot4=flavor1 | {vac,flavor0} | 3 | 1+z |
| R2={2,3,4,5} | slot2=vac | {vac,flavor0,flavor1} | 1 | 1+2z |
| R2 | slot2=flavor0 | {flavor0,flavor1} | 11 | 2z |
| R2 | slot2=flavor1 | {flavor0} | 7 | z |

Thus the geometry algebras are M_11⊕M_5⊕M_3 and M_1⊕M_11⊕M_7. Each acts on a 19-dimensional local support; v2's local matter factor has dimension16. Restricting the literal slot density to these algebras means pinching into the displayed blocks, with the ordinary trace on each physical local block. It is not the same as assigning an extra multiplicity equal to the number of exterior completions.

At the diagonal reference, K_R already belongs to this algebra. Trace-self-adjoint pinching therefore preserves its first-law pairing for every supported parent tangent. The extension entropy and this declared algebra entropy have the same first derivative there, but need not have the same values away from the reference. A coherent superposition of a length-four all-flavor0 prefix and the empty prefix, both with empty slot5, has zero R1 extension entropy; the constraint-preserving algebra pinches the two different completion classes and gives log2. The code verifies this distinction.

The table also proves the conditional local charge–area identity analytically: −log W_R is a function of just the physical slot4 or slot2 projectors already fixed in v2. With the regional total-charge budgets, B's annihilator theorem gives both local area first laws and compensation on the **same declared common parent domain**. It does not require fixing all sector probabilities. G additionally constructs the physical seam-block reservoir maps and positive common paths, and exhibits the failure when only regional charge budgets are retained. Unrestricted flux remains nonzero.

## C7. Algebraic overlap consistency is weaker than modular invariance

If regional states are restrictions of one parent state, they agree on literal overlap observables by construction. Nevertheless, a regional modular flow need not preserve the overlap algebra. The following elementary factor result shows how strong such a demand can be.

**Proposition C.2.** For a faithful density σ_AB on a finite full tensor factor A⊗B, its modular automorphisms preserve A⊗I for every real time if and only if σ_AB is a product state.

**Proof.** If the subalgebra is invariant, differentiating at zero gives [K_AB,a⊗I]∈A⊗I. This restricted finite-dimensional derivation is inner, so there is a Hermitian h_A such that [K_AB−h_A⊗I,a⊗I]=0 for all a. The commutant is I⊗B; hence K_AB=h_A⊗I+I⊗h_B. Exponentiation and normalization give a product. The converse follows immediately.

This statement uses a full tensor inclusion and a faithful state; it is not a theorem about every gauge inclusion, type-III net or compressed constrained code. In particular, the strip's state is not faithful on its full ambient qutrit space, and its compressed local operator system need not be an algebra. The proposition cannot be applied directly to that code by forgetting C3a. It explains why imposing exact nested modular intertwining on genuine full finite subsystem factors can force an unwanted product structure. The current strip is not required to satisfy such an overstrong condition. Its local first-law certificates concern specified physical tangents and extension channels, not an invented full modular localization theorem.

## C8. Quantum symplectic data and corner precedents

For a normalized pure-state family the physical Fubini–Study form, with the WP12 convention, is Ω=2ħ Im⟨dψ_⊥,dψ_⊥⟩. It produces a moment map for a specified unitary action. It need not descend through an ordinary asymptotic tensor spectrum. In the explicit GHZ family the entire ordinary spectral profile is constant while Ω=ħ dp∧dφ; therefore reconstructing that profile cannot determine the physical Poisson brackets. Supplementary phases, probes and transition maps are genuine new input.

The gravitational corner papers give stronger structures **after** specifying gravitational phase space. Their boost–area potential and metric Casimir are useful conditional precedents, already scoped in B8. They do not turn the material assembly's internal phase into an extrinsic boost angle.

[Kabel–Brukner–Wieland, §4, (71)–(80)](https://arxiv.org/pdf/2302.11629) construct boundary reference variables and relational constraints in linearized gravity. The text explicitly identifies a formal inner-product issue and a possible finite-distance constraint-algebra obstruction before its asymptotic treatment. This supports treating boundary reference frames, constraint closure and physical Hilbert space as separate tasks. It does not supply a complete nongravitational derivation for WP17.

The charge-matching/symplectic-reduction precedent in [Donnelly–Freidel, (2.46), (2.52)–(2.55)](https://arxiv.org/pdf/1601.04744) concerns a supplied gauge phase space and physical singlet gluing. Equations C5–C7 are our direct finite arguments showing why an additional statistical reference is still necessary. Matching charge, matching full edge algebra and matching shape remain separate obligations.

## C9. Physical modular action and relativistic boosts

If K_σ=λN+c on a full finite process algebra, then

\[
\sigma_t^\sigma(A)=\sigma^{it}A\sigma^{-it}
=e^{-it\lambda N}Ae^{it\lambda N}.
\tag{C9}
\]

This identifies the modular action with a rescaled **independently defined internal phase action**, on the stated algebra and reference. It can be trivial on its neutral subalgebra. It gives neither a light cone nor a geometric boost.

The [Bisognano–Wichmann scalar-field theorem](https://doi.org/10.1063/1.522605) concerns a relativistic field with a Poincaré representation, spectrum condition, locality and vacuum. Its wedge modular identification exploits those supplied structures. Mere faithfulness of a finite density supplies none of them. Bianchi's boost–area relation is separately a gravitational representation result, as B8 explains; combining the two precedents without a common microscopic theory does not derive a gravitational entropy coefficient.

For integration with WP-M the missing inputs are a common physical net and operational localization, actual algebra embeddings and duality conventions, a selected reference, controlled modular/relative-modular convergence on appropriate domains, and a common physical clock/stress normalization. The strip's algebra, charge and entropy are available as conditional ingredients. They are not evidence that these additional inputs have been recovered.

## C10. Consequence for the connected realization

The principal test must use the actual reduced states of the same parent, its literal shared buses, and the same parent perturbations on overlapping intervals. It must retain central populations, legal-completion factors, correlation operators and any derivative of the physical comparison. The Hamiltonian then supplies an independent check: i[H,Q_R]/ħ is the flux operator, whose nonzero matrix elements are not removed by a zero expectation in a stationary reference.

Before evaluating local residuals, v2 declares the common parent preparation domain at fixed global Q and H, regional charges for R1={1,2,3,4} and R2={2,3,4,5}, and the actual occupation/flavor projectors at seam slots 1,2,4,5. These are preparation conditions, not conservation claims under the hopping Hamiltonian. Slot 3 remains available for nontrivial charge exchange. G/H test the complete tangent annihilator and whether multiple positive directions survive; their resulting certificate applies to this intersection domain. The unrestricted regional controls remain part of the audit.

A positive result on an independently specified seam-conditioned or isolated exchange family is meaningful if the corresponding preparations remain positive, the extension preserves the common reference on its declared domain, and area and matter entropy both respond. It must be labelled with that domain. An unrestricted region theorem, a bank-entanglement identity, a reconstructed enclosing volume and a relativistic gravitational conclusion require additional arguments. These distinctions prevent a physically useful connected statistical result from being inflated into a modular spacetime reconstruction.
