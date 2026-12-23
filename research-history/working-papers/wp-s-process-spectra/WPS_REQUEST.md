# WP-S — The Intrinsic Spectrum of Quantum Relational Processes

## 1. Research mandate

Conduct an independent parallel investigation within the research programme *From the Asymptotic Spectrum of Tensors to Emergent Spacetime*.

WP7 is currently consolidating the foundations of quantum relational theory into a submission manuscript, with operational locality through quantum information flow as its principal contribution.

Your objective is to investigate whether the original asymptotic spectrum of tensors can be reconnected to this emerging theory through a mathematically rigorous and physically meaningful construction.

Do not interrupt or redirect WP7. The foundational manuscript must remain logically independent of this investigation unless a genuine connection is established.

The central research question is:

**Can the algebraic and operational structure of quantum relational processes naturally generate an asymptotic spectrum whose invariants encode emergent geometry?**

A positive answer would reconnect the current quantum relational framework to the original motivation of the research programme.

A negative answer would establish that the spectral and relational investigations should remain independent.

---

# 2. Recover the research context

Read the original proposal and the relevant completed reports:

- `emergent_spacetime_research_proposal.md`
- `WP1_Experiment1_report.md`
- `WP2_comparative_report.md`
- `WP3B_spectral_actions_discrete_gravity.md`
- `WP4A_quantum_relational_foundations.md`
- `WP4C_spectral_invariants_geometric_gravity.md`
- `WP4E_unification_and_synthesis.md`
- `WP5F_graded_spectral_invariants.md`
- `WP5G_integrated_foundational_synthesis.md`
- `WP6A_quantitative_equilibrium_obstruction.md`
- `WP6B_quantum_information_flow_dynamical_locality.md`
- `WP6C_vacuum_correlations_recoverability_locality.md`
- `WP6D_modular_and_alternative_spacetime_reconstruction.md`
- `WP6G_foundational_synthesis.md`

Read the WP7 instructions and any available provisional foundational definitions.

Read the OpenAI paper *Euclidean Geometry in the Asymptotic Spectrum of Tensors* in full, including its precise spectral axioms, compatibility conditions, curvature theorems and Euclidean price construction.

Source:

https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf

Inspect previous mathematical derivations and experiments before introducing new models.

---

# 3. The fundamental problem

The provisional quantum relational framework has the form

\[
\mathfrak Q_{\mathrm{op}}
=
(\mathcal A,\omega,\mathcal T,\circ,\mathcal C),
\]

where:

- \(\mathcal A\) is an observable algebra.
- \(\omega\) is a quantum state.
- \(\mathcal T\) is a family of admissible quantum transformations.
- \(\circ\) represents composition.
- \(\mathcal C\) describes operational capabilities, intervention constraints and physical resources.

The theory seeks to characterize physically meaningful observable structures and their relationships through quantum information flow.

For example, WP6B constructs accessible observable algebras from a quantum process

\[
W_T=U_T\cdots U_1
\]

and retained output interfaces \(I\):

\[
\mathcal A_I
=
W_T^\dagger
\left(
B(\mathcal H_{Q_I})\otimes I
\right)
W_T.
\]

These algebras possess consistent inclusion, intersection and composition relationships.

The original spectral programme, by contrast, begins with tensors and spectral points satisfying

\[
F(T\otimes U)=F(T)F(U),
\]

\[
F(T\oplus U)=F(T)+F(U),
\]

and

\[
T\preceq U
\implies
F(T)\leq F(U).
\]

The OpenAI construction establishes compatible geometric prices satisfying

\[
P(\Delta_{ij}(2))=\|x_i-x_j\|,
\]

and

\[
P(\Delta_S(q))
=
V_1(\operatorname{conv}S)\log_2q.
\]

But the geometric placements are supplied to that construction.

Our original objective was to reverse the logical direction:

\[
\text{Quantum dynamics}
\longrightarrow
\text{Spectral structure}
\longrightarrow
\text{Geometry}.
\]

The new investigation should revisit this objective using the more physically grounded quantum relational framework.

---

# WP-S1 — Identify the correct quantum relational resource object

## S1.1. Do not assume the resource is a quantum state

Previous investigations concentrated heavily on tensors interpreted as instantaneous quantum states.

This led to substantial obstacles, including amplitude blindness and incompatibility with continuously varying physical preparation costs.

Investigate whether the appropriate resource object is instead:

- A quantum channel.
- A quantum instrument.
- A quantum transformation.
- A composable quantum process.
- An operationally accessible observable algebra.
- A process tensor or quantum comb.
- A quantum causal history.
- An equivalence class of operational processes.
- A relational system equipped with preparation and readout interfaces.
- A state–process pair.
- A state together with a family of accessible algebras.

Determine which objects naturally retain the physically relevant information in the quantum relational theory.

In particular, investigate whether the object must contain both the underlying quantum process and its operational context.

Two mathematically identical channels may represent different physical resources if their admissible implementations, interfaces or intervention capabilities differ.

Conversely, distinct computational decompositions may represent the same operational process.

The spectral construction should respect the correct physical equivalence relation.

## S1.2. Compare candidate resource theories

Investigate the existing literature on:

- Strassen's asymptotic spectrum.
- Asymptotic spectra of entanglement transformations.
- Jensen–Vrana LOCC spectral points.
- Quantum channel resource theories.
- Resource theories of quantum processes.
- Quantum network resource theories.
- Resource theories of communication.
- Quantum superchannels.
- Quantum combs and process tensors.
- Categorical resource theories.
- Ordered semirings and asymptotic conversion.
- Fritz's resource-theoretic frameworks.
- Asymptotic spectra of graphs and quantum graphs.
- Noncommutative graphs and quantum zero-error information theory.
- Quantum information geometry.
- Modular and relative-entropy invariants.

Pay particular attention to constructions that already generalize Strassen's machinery beyond tensors.

Determine whether an existing resource theory provides the mathematical structure we need before inventing a new one.

For each candidate, identify its objects, free transformations, composition laws, equivalences, normalization and asymptotic conversion rates.

---

# WP-S2 — Construct an intrinsic asymptotic spectrum of quantum relations

## S2.1. Define the physical preorder

The resource ordering should arise from the admissible quantum relational transformations.

Investigate a relation of the form

\[
X\preceq_{\mathfrak Q}Y
\]

meaning that the operational resource \(X\) can be obtained from \(Y\) using a physically specified class of admissible transformations.

Possible candidates include:

- Deterministic quantum conversion.
- Probabilistic conversion with success probabilities retained.
- Approximate conversion.
- Vanishing-error asymptotic conversion.
- Resource-bounded simulation.
- Conversion through admissible superchannels.
- Operationally equivalent implementations.
- Recovery of accessible observable structures.
- Conversion preserving specified causal or information-flow relationships.

Do not automatically adopt unrestricted local linear restrictions.

WP1 and WP4 established that this preorder discards physically relevant amplitude and probability information.

The chosen preorder must have an independent operational justification.

Establish whether it is reflexive, transitive and compatible with the proposed composition operations.

## S2.2. Independent composition

Determine the physical meaning of independent resource composition,

\[
X\boxtimes Y.
\]

Candidates include tensor products, independent parallel processes, categorical monoidal products and other physically motivated composition laws.

Investigate when these operations are well defined for resources with overlapping interfaces or correlated states.

Do not assume that independent physical composition is equivalent to arbitrary tensor factorization.

The operation must be consistent with the operational framework established in WP7.

## S2.3. Alternatives and direct sums

Determine whether a natural operation

\[
X\boxplus Y
\]

represents alternatives, branching processes, classical flags, superselection sectors or another physically meaningful form of composition.

Investigate the distinction between:

- Classical probabilistic mixtures.
- Coherent alternatives.
- Orthogonal direct sums.
- Classical control of quantum transformations.
- Mutually exclusive operational resources.

The direct-sum axiom is one of the principal obstacles to extending Strassen's spectrum physically.

Normalized states are not closed under ordinary direct sums, while probabilistically normalized alternatives carry explicit weights.

Do not impose unweighted additivity unless the chosen objects and physical interpretation justify it.

## S2.4. Establish the algebraic structure

Determine whether the resource objects form:

- A preordered commutative semiring.
- An ordered monoid.
- A resource category.
- A graded semiring.
- A semiring of equivalence classes.
- A more general compositional structure.

Establish precisely which hypotheses of Strassen's asymptotic spectrum theorem are satisfied.

If the original theorem does not apply, investigate whether a suitable existing generalization does.

Do not call an arbitrary collection of monotones an asymptotic spectrum without specifying its mathematical meaning.

## S2.5. Define candidate spectral points

Where justified, define an intrinsic spectrum

\[
\operatorname{Spec}(\mathfrak Q)
=
\left\{
F:
F(X\boxtimes Y)=F(X)F(Y),
\;
F(X\boxplus Y)=F(X)+F(Y),
\;
X\preceq_{\mathfrak Q}Y\Rightarrow F(X)\leq F(Y)
\right\}.
\]

The notation is provisional.

Investigate:

- Existence of nontrivial spectral points.
- Normalization.
- Separation of operational equivalence classes.
- Sensitivity to probabilities.
- Sensitivity to quantum coherence.
- Stability under approximation.
- Compatibility with independent process composition.
- Asymptotic conversion duality.
- Representation invariance.

Construct explicit nontrivial examples or establish a rigorous obstruction.

---

# WP-S3 — Recover the original tensor spectrum as a restricted sector

An especially attractive possibility is that Strassen's tensor spectrum is not the complete physical spectrum, but a restricted algebraic sector of a richer quantum relational resource theory.

Investigate whether there exists a mathematically meaningful map

\[
\mathcal F:
\mathsf{QRel}
\longrightarrow
\mathsf{TensorRes},
\]

where \(\mathsf{QRel}\) represents quantum relational resources and \(\mathsf{TensorRes}\) represents the tensor restriction framework.

Determine whether this map can be understood as forgetting:

- Norms and success probabilities.
- Inner-product information.
- Physical time.
- Operational implementation costs.
- State preparation constraints.
- Admissible interventions.
- Certain amplitude and phase information.

Investigate whether it preserves the relevant composition and ordering structures.

Do not assume that forgetting information automatically defines a functor compatible with the resource operations.

Seek a diagram of the form

\[
\begin{aligned}
&\text{Quantum relational resources}\\
&\downarrow\quad\text{forgetful or limiting construction}\\
&\text{Tensor restriction resources}\\
&\downarrow\\
&\text{Strassen spectral points}.
\end{aligned}
\]

Determine under which restrictions a physical spectral invariant reduces to an existing tensor spectral point.

In particular, investigate whether the amplitude-insensitive limit of a physically richer spectrum can recover the original construction.

Study the Jensen–Vrana parameter \(\alpha\), success-probability-sensitive spectra and related limits.

A successful correspondence would establish that the original spectrum arises as an algebraic approximation, quotient or limit of the more fundamental quantum relational theory.

This would constitute a meaningful reconnection even if emergent spacetime is not yet obtained.

---

# WP-S4 — Connect spectral invariants to operational locality

## S4.1. The principal bridge

The quantum relational theory characterizes locality through accessible observable structures and information flow.

Investigate whether spectral invariants can be associated with relationships between such structures.

For accessible algebras

\[
\mathcal A_I,\mathcal A_J,
\]

consider operational resources describing the transmission, transformation or recovery of quantum information between them.

Denote a generic relational resource by

\[
R_{I\to J}.
\]

Investigate whether a spectral point can assign a meaningful invariant to this resource,

\[
F(R_{I\to J}).
\]

The associated logarithmic quantity

\[
P_F(I,J)=\log F(R_{I\to J})
\]

may be a candidate relational price, but its interpretation must be derived.

Do not assume that it is a distance.

In particular, determine whether it is sensitive to direction, operational restrictions, correlations and the distinction between physical transmission and computational decomposition.

## S4.2. Composition through intermediate interfaces

For three accessible structures, investigate the physical composition

\[
R_{I\to J}\circ R_{J\to K}.
\]

Determine whether the resulting resource ordering implies a composition inequality involving spectral prices.

A possible target is

\[
P(I,K)
\leq
P(I,J)+P(J,K).
\]

Do not impose this inequality by defining the price as a shortest-path distance.

The question is whether the inequality follows from physical process composition and a justified spectral structure.

Investigate:

- Directed operational distances.
- Pseudometrics.
- Asymmetric costs.
- Causal orders.
- Quotient geometries.
- Finsler-like structures.
- Lorentzian time-separation functions.

The correct emergent geometry need not be Euclidean.

## S4.3. Distinguish spatial and causal resources

The original OpenAI spectral prices are nonnegative and satisfy Euclidean or CAT(0)-related geometric constraints.

Physical spacetime requires causal orientation and potentially indefinite Lorentzian intervals.

Investigate whether different spectral structures characterize:

1. Spatial separation.
2. Directed information transmission.
3. Causal accessibility.
4. Proper-time-like quantities.
5. Operational resource costs.

It may be necessary to derive causal order from process composition and spatial geometry from a separate spectral invariant.

Do not attempt to obtain a Lorentzian interval by arbitrarily changing the sign of a nonnegative Euclidean spectral price.

Investigate whether a causal or ordered spectral theory could provide a mathematically appropriate generalization.

A nonnegative resource cost and a Lorentzian time-separation function obey different composition properties. The latter may satisfy a reverse triangle inequality along causal paths.

Determine whether this difference has a natural operational origin.

## S4.4. Auxiliary geometry as an alternative

If spectral prices cannot directly represent physical spacetime geometry, investigate whether they naturally describe:

- A space of quantum processes.
- A space of operational capabilities.
- A resource configuration space.
- A space of observable algebras.
- A space of quantum histories.
- A space of admissible transformations.

Physical geometry might then arise through a quotient, projection, coarse-graining or another independently justified construction.

The auxiliary geometry must be selected by the physical quantum relational data rather than externally supplied.

A purely formal quotient of a preselected Euclidean space is insufficient.

---

# WP-S5 — Test the Euclidean spectral predictions independently

The original spectral construction makes stronger predictions than simply producing a metric.

A convincing connection to the quantum relational theory should reproduce at least some of these nontrivial predictions without imposing them.

## S5.1. Binary resource prices

Define an elementary operational shared-label or quantum communication resource between two accessible algebras.

Investigate whether its spectral price can define a meaningful relational separation,

\[
d_F(i,j)=P_F(\Delta_{ij}(2)).
\]

Determine whether the resulting object satisfies the necessary metric or pseudometric properties.

Test Euclidean embeddability and the appropriate spectral four-point constraints.

Do not define the elementary resource price using an externally supplied spatial distance.

## S5.2. Multipartite resource predictions

After reconstructing a candidate geometry from binary resources, independently calculate spectral invariants associated with multipartite shared-label resources.

The principal Euclidean prediction is

\[
P_F(\Delta_S(q))
=
V_1(\operatorname{conv}S)\log_2q.
\]

Test the following configurations:

- Three sites.
- Four coplanar sites in convex position.
- An equilateral triangle plus an interior site.
- A regular tetrahedron.
- Higher-dimensional configurations where appropriate.

Give particular attention to the interior-site prediction,

\[
P_F(\Delta_{ABC}(2))
=
P_F(\Delta_{ABCD}(2)),
\]

when \(D\) lies inside the independently reconstructed convex hull of \(A,B,C\).

WP1 established that ordinary bipartite network preparation costs generally fail this prediction.

Do not repeat that model unless used as a negative control.

The new investigation should determine whether information-flow resources, collective processes, operational equivalences or a richer spectral theory can reproduce the prediction for an independently motivated reason.

## S5.3. Distinguish physical costs from spectral certificates

WP1 identified an alternative interpretation of spectral prices as dual certificates or shadow prices of resource conversion problems.

Investigate whether the quantum relational theory naturally supplies an optimization problem whose dual variables form geometric spectral invariants.

This may be more appropriate than identifying spectral prices directly with preparation costs.

Determine whether a particular spectral point is physically selected through:

- Optimal conversion rates.
- Extremality.
- Operational stability.
- A variational principle.
- A thermodynamic limit.
- A universal property.
- A duality theorem.

The existence of a mathematical family of spectral points does not explain why one particular geometry is physically realized.

The selection of a physically relevant spectral point is therefore an important part of this investigation.

---

# WP-S6 — State sensitivity and the quantum information sector

## S6.1. Address the filtering obstruction

The original restriction-invariant tensor spectrum cannot distinguish normalized bipartite states in the same invertible filtering orbit.

For example,

\[
|\psi_p\rangle
=
\sqrt p\,|00\rangle+
\sqrt{1-p}\,|11\rangle
\]

has constant Schmidt rank for \(0<p<1\), while its entanglement entropy varies.

Any richer physical spectral theory must explain whether and how it retains this missing information.

Investigate spectral points or generalized invariants sensitive to:

- Success probabilities.
- State normalization.
- Relative entropy.
- Quantum channel distinguishability.
- Modular spectra.
- Recoverability.
- Interference.
- Operationally observable phases.
- Physically admissible transformation costs.

Do not preserve filtering equivalence as a free reversible operation while simultaneously claiming sensitivity to quantities that vary within its orbits.

## S6.2. Revisit the graded modular-moment construction

WP5F introduced

\[
\mathcal M_\rho(t)
=
\operatorname{Tr}\rho^{1-t},
\]

with

\[
\mathcal M_{\rho\otimes\sigma}(t)
=
\mathcal M_\rho(t)\mathcal M_\sigma(t).
\]

Its expansion gives

\[
\mathcal M_\rho(t)
=
\sum_{k\geq0}c_k(\rho)t^k,
\]

where

\[
c_1(\rho)=S(\rho)
\]

and

\[
c_2(\rho)
=
\frac12\operatorname{Tr}
\left[\rho(-\log\rho)^2\right].
\]

This construction is state sensitive and possesses graded composition, but it uses a different preorder and its coefficients do not satisfy individual monotonicity under general mixing.

Investigate whether it can be generalized from individual states to relational processes or state–process pairs.

Possible directions include:

- Relative modular operators.
- Relative Rényi quantities.
- Quantum channel divergences.
- Modular response functions.
- State-dependent process partition functions.
- Operationally defined distinguishability generating functions.

Establish mathematical properties before introducing geometric interpretations.

The goal is not another abstract invariant without a connection to the relational locality framework.

## S6.3. Quantum versus classical resources

Investigate whether different spectral invariants naturally characterize:

- Classical records.
- Protected quantum information.
- Quantum communication.
- Entanglement.
- Operational accessibility.
- Process complexity.

Determine whether the original shared-label tensors correspond to a classical, coherent-classical or genuinely quantum resource within the broader theory.

This distinction may help explain why the mean-width law captures a specific sector rather than the entirety of physical quantum information.

---

# WP-S7 — Reconnect spectral geometry to gravitational actions only if justified

## S7.1. Preserve the existing Regge identities

The previous investigations established the exact three-dimensional identity

\[
\mathcal S_3
=
\sum_TP(\Delta_T)
-
\sum_FP(\Delta_F)
+
\sum_eP(\Delta_e),
\]

with

\[
2\pi\mathcal S_3
=
\sum_{e\in\mathrm{int}}l_e\epsilon_e
+
\sum_{e\in\partial}l_e\psi_e.
\]

They also established the four-dimensional classical curvature-valuation identity

\[
\mathcal S_4
=
\sum_{\sigma^4}V_2(\sigma^4)
-
\sum_{\sigma^3}V_2(\sigma^3)
+
\sum_{\sigma^2}V_2(\sigma^2).
\]

These identities currently require supplied simplicial geometry.

They are mathematically independent of the quantum relational theory.

Do not present them as derived gravitational dynamics.

## S7.2. Construct the missing physical dictionary

A genuine reconnection would require a map of the form

\[
\mathfrak Q_{\mathrm{op}}
\longrightarrow
(K,\{l_e\},\{P_\sigma\}),
\]

where:

- \(K\) is an independently selected relational or simplicial structure.
- \(l_e\) are physically motivated geometric quantities.
- \(P_\sigma\) are derived quantum relational spectral invariants.

Investigate whether the results of WP-S1–S6 supply any part of this map.

Do not introduce the simplicial geometry by hand and subsequently claim that spectral invariants derived it.

Distinguish three achievements:

1. A spectral representation of supplied geometry.
2. Geometry independently reconstructed from quantum relational invariants.
3. A gravitational action derived from the same microscopic physical structure.

Only the third would establish the desired connection to gravitational dynamics.

## S7.3. Investigate higher-dimensional valuations

Retain the homogeneity obstruction:

\[
P(\lambda x)=\lambda P(x),
\]

while the four-dimensional curvature action scales as

\[
I_{\mathrm{curv}}(\lambda x)
=
\lambda^2 I_{\mathrm{curv}}(x).
\]

The original degree-one prices cannot produce a general four-dimensional curvature action through fixed linear combinations alone.

Investigate whether the proposed intrinsic spectrum of relational processes naturally supplies higher-degree invariants.

The Wills generating function,

\[
\mathcal W_t(K)
=
\sum_kV_k(K)t^k,
\]

has the composition property

\[
\mathcal W_t(K\times L)
=
\mathcal W_t(K)\mathcal W_t(L).
\]

Determine whether this graded structure has a natural counterpart in the quantum relational resource theory.

Do not arbitrarily square a spectral price, assign an area interpretation to a modular moment or manufacture agreement through dimensional analysis.

## S7.4. Action selection

Even if geometric curvature can be represented by spectral invariants, an additional physical question remains:

Why should the corresponding functional govern quantum or gravitational dynamics?

Investigate whether a spectral functional can arise through:

- A microscopic partition function.
- A quantum effective action.
- Asymptotic conversion duality.
- Thermodynamic equilibrium.
- A variational principle derived from operational probabilities.
- Coarse-graining of relational processes.
- Quantum fluctuation determinants.

Do not identify a logarithmic resource price with a physical action merely because both are additive.

In particular, a real-time amplitude

\[
\mathcal A(\mathcal H)
\propto
e^{iS_{\mathrm{spec}}[\mathcal H]/\hbar}
\]

requires an independent physical derivation.

The direct-sum log-sum-exp identity alone does not provide a physical partition function or Born probabilities.

## S7.5. Replica consistency

If an intrinsic spectral action is successfully obtained, investigate whether it has a microscopic replica interpretation.

The desired connection is

\[
S_{\mathrm{ent}}
=
\left.
(n\partial_n-1)I_{\mathrm{eff}}(n)
\right|_{n=1}.
\]

The replica construction must involve a physically justified cyclic gluing of quantum resources or reduced states.

Independent tensor copies alone are insufficient.

Compare against the established WP4 geometric replica identity and WP5 common-measure induced-gravity benchmark.

This investigation is conditional.

Do not repeat those benchmarks unless needed to test a newly derived common microscopic theory.

---

# WP-S8 — Constructive experiments and decisive controls

Prioritize small, analytically tractable models.

## Experiment 1 — Quantum relational processes

Use the WP6 repeated-interaction framework or a suitable generalization.

Construct candidate resources associated with the accessible output-window algebras.

Investigate their resource preorder, independent composition, operational equivalence and spectral invariants.

Determine whether any meaningful spectral structure can be derived from the physical processes rather than assigned externally.

## Experiment 2 — Equivalent processes, different decompositions

Consider computationally different but operationally equivalent quantum processes, including:

- A unitary followed by its inverse.
- Alternative circuit decompositions of the same channel.
- Globally conjugated representations.
- Equivalent implementations with different inaccessible environments.

Test whether the candidate spectral invariant correctly identifies resources that are operationally equivalent.

A sum of arbitrary gate ranks or history lengths should fail this test unless implementation cost is explicitly part of the resource definition.

## Experiment 3 — State-sensitive conversion

Compare resources with identical tensor restriction classes but different normalized amplitudes, success probabilities or distinguishability.

Determine whether the proposed physical spectrum detects these differences.

Investigate how the invariant changes when the physical information is deliberately forgotten.

This provides a concrete test of whether the original tensor spectrum can emerge as a restricted sector.

## Experiment 4 — Pairwise versus multipartite geometry

If a credible relational spectral price is obtained, reconstruct geometry exclusively from binary resources.

Calculate multipartite prices independently.

Test the mean-width law, interior-site freeness and curvature-sensitive configurations.

Use the earlier bipartite network results as negative controls.

## Experiment 5 — Comparison with generic processes

Apply the same spectral construction to generic global channels, random processes and operational models without meaningful spatial locality.

Investigate whether the candidate falsely assigns low-dimensional geometry to them.

A physically meaningful spectral geometry should distinguish structured relational dynamics from generic nonlocal transformations.

---

# 4. Three levels of successful reconnection

The investigation should distinguish three levels of success.

## Level I — Algebraic reconnection

Construct a mathematically sound resource theory of quantum relational processes with a nontrivial asymptotic spectrum or a justified generalization.

Establish its precise relationship to the original tensor restriction spectrum.

This alone would be a meaningful mathematical contribution.

## Level II — Physical-geometric reconnection

Demonstrate that spectral invariants derived from operational quantum relations produce independently testable geometric structure.

Examples include metric properties, causal composition, Euclidean embeddability, multipartite mean-width laws or justified auxiliary geometries.

This would reconnect the original spectrum idea directly to the foundations of quantum relational locality.

## Level III — Gravitational reconnection

Demonstrate that the intrinsic relational spectral structure independently determines geometric curvature functionals or effective actions, with a justified physical interpretation.

A full success would relate the quantum relational framework, spectral geometry and gravitational thermodynamics through a common microscopic theory.

Do not claim Level III merely because a supplied Regge geometry admits a spectral representation.

Level I or Level II would be sufficient to justify an important follow-up manuscript.

---

# 5. Methodological requirements

The following distinctions are essential:

- Resource invariants versus physical observables.
- Spectral certificates versus operational costs.
- Parallel composition versus sequential composition.
- Classical alternatives versus quantum coherence.
- Mathematical equivalence versus physical operational equivalence.
- Tensor restriction versus physically admissible quantum transformations.
- State-sensitive invariants versus orbit invariants.
- Spectral metrics versus spacetime metrics.
- Supplied geometry versus emergent geometry.
- Curvature representations versus physical actions.
- Geometric replica entropy versus microscopic quantum entropy.

For every substantial claim, state the assumptions and quantifiers precisely.

Distinguish established literature, original proof, proof sketch, conjecture, numerical observation and physical interpretation.

Do not assume that the quantum relational framework is already fully axiomatized. Coordinate with the provisional definitions being established in WP7, but document any additional assumptions introduced by this investigation.

Do not claim novelty without a targeted comparison against established mathematical resource theories.

If an existing asymptotic spectrum already provides the desired construction, investigate its physical interpretation and geometric consequences rather than renaming it.

If no meaningful spectral structure arises, establish the obstruction as precisely as possible.

A rigorous negative result is preferable to a formally attractive but physically unjustified reconnection.

---

# 6. Priorities and stopping rules

Allocate research effort approximately as follows:

- 30%: identifying the appropriate quantum relational resource objects and physical preorder.
- 25%: establishing composition laws, spectral points and asymptotic conversion structure.
- 20%: recovering the original tensor spectrum as a restricted sector.
- 20%: connecting spectral invariants to independently defined operational locality and geometry.
- 5%: investigating gravitational extensions where justified.

These priorities may be adjusted if a specific mathematical breakthrough warrants further investigation.

Do not allow the Regge correspondence to dominate the research.

Do not spend substantial effort deriving additional classical curvature identities.

The principal missing bridge is between quantum relational processes and intrinsic spectral structures, not between intrinsic volumes and gravitational curvature.

If a candidate fails the basic algebraic requirements, record the failure and move to another candidate.

If a spectral invariant exists but fails to encode geometry, retain that distinction.

If geometric structure emerges but no physical action follows, stop at the geometric result.

The investigation should produce a focused research conclusion rather than initiate another unlimited sequence of exploratory work packages.

---

# 7. Expected deliverables

Create a separate research directory:

`spectral_reconnection/`

Preserve the existing WP7 manuscript and its files.

Produce the following reports:

## `WPS1_quantum_relational_resource_theory.md`

Candidate resource objects, operational equivalence, physical preorder, independent composition and comparison with established literature.

## `WPS2_intrinsic_asymptotic_spectrum.md`

Precise algebraic structures, spectral-point constructions, existence results, asymptotic conversion duality and mathematical obstructions.

## `WPS3_tensor_spectrum_correspondence.md`

The relationship between the proposed relational spectrum and Strassen's tensor spectrum, including forgetful maps, limiting procedures and amplitude-sensitive extensions.

## `WPS4_spectral_operational_locality.md`

The connection between spectral invariants and accessible observable algebras, information flow, relational prices, causal structure and independently tested geometry.

## `WPS5_geometric_and_gravitational_extension.md`

Multipartite geometric predictions, auxiliary geometry, higher intrinsic volumes and any justified connection to curvature actions.

## `WPS6_synthesis_and_publication_recommendation.md`

Consolidated results, precise theorem statements, strongest negative findings, remaining assumptions and recommendations concerning integration with WP7.

Store reproducible code, data and tests in:

`spectral_reconnection/experiments/`

Maintain an updated research log and literature-verification ledger.

If sufficiently strong results are obtained, produce a self-contained LaTeX technical note suitable for eventual development into a second manuscript.

---

# 8. Relationship to the WP7 submission

WP7 is independently developing the foundational manuscript:

*Foundations of Quantum Relational Theory: Operational Locality from Quantum Information Flow.*

Do not make that manuscript dependent on an unfinished spectral conjecture.

At the conclusion of this parallel investigation, recommend one of three outcomes.

### Outcome A — Integrate into WP7

A sufficiently rigorous and direct mathematical connection has been established, strengthening the principal foundational theory without introducing unsupported assumptions.

Identify the exact results that can be incorporated.

### Outcome B — Separate companion manuscript

A meaningful relational spectrum or geometric correspondence has been obtained, but its development is sufficiently independent to warrant a separate paper.

Provide a proposed title, abstract, central theorem statements and manuscript outline.

A possible working title is:

*The Asymptotic Spectrum of Quantum Relational Processes: From Operational Locality to Spectral Geometry.*

### Outcome C — Retain as future research

No sufficiently natural or physically meaningful connection has been established.

Document the principal obstructions and formulate the remaining mathematical questions precisely.

Do not recommend including disconnected spectral or gravitational results in WP7 merely because they motivated the original programme.

---

# 9. Central research questions

Provide precise final answers to the following questions.

**Q1.** What is the appropriate resource object for an intrinsic spectrum of quantum relational theory?

**Q2.** Which physical transformation preorder and composition operations are independently justified?

**Q3.** Does the resulting resource structure admit a nontrivial asymptotic spectrum?

**Q4.** Can the original Strassen tensor spectrum be recovered as a restricted sector, quotient or limit?

**Q5.** Can the richer spectral structure retain physically relevant amplitude, probability and interference information?

**Q6.** Do spectral invariants naturally characterize the relationships between operationally accessible observable algebras?

**Q7.** Can physically defined information-flow resources produce geometric prices without externally supplied distances?

**Q8.** Do the independently derived prices reproduce the nontrivial multipartite predictions of Euclidean spectral geometry?

**Q9.** Can the resulting geometry be interpreted as physical spacetime, or only as an auxiliary resource geometry?

**Q10.** Does the construction establish a genuine connection between quantum relational theory and the spectral Regge identities?

**Q11.** Which aspects of the proposed connection are established, conditional, conjectural or obstructed?

**Q12.** Should the results be integrated into WP7, developed as a separate companion paper, or deferred?

---

# 10. Guiding scientific hypothesis

The original research programme began with the observation that algebraic rules governing tensor resources can encode Euclidean geometry.

The current quantum relational theory proposes that physically meaningful subsystems and locality arise through the organization, accessibility and transmission of quantum information.

A potential unification is that the compositional structure of those physical quantum relationships naturally admits an asymptotic spectrum, and that the geometry encoded by this spectrum reflects the underlying operational structure.

The original tensor spectrum might then appear as a restricted algebraic description of a richer physical quantum theory.

The desired logical direction is

\[
\boxed{
\begin{aligned}
&\text{Quantum relational dynamics}\\
&\downarrow\\
&\text{Operational resource structure}\\
&\downarrow\\
&\text{Intrinsic asymptotic spectrum}\\
&\downarrow\\
&\text{Relational geometric invariants}\\
&\downarrow\\
&\text{Effective geometry and, potentially, gravitation}.
\end{aligned}
}
\]

Every arrow must be independently justified.

**The objective is to discover whether the spectral structure that originally motivated our research is a natural mathematical consequence of the quantum relational theory we have subsequently developed.**

Do not force the reconnection. Establish it if it exists, delimit it if it is partial, and identify the obstruction if it fails.