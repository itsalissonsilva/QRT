# WP6 — Quantum Information Flow, Dynamical Locality and Emergent Lorentzian Spacetime

## 1. Research context

Continue the research programme *From the Asymptotic Spectrum of Tensors to Emergent Spacetime*, building on the original proposal and all WP1–WP5 reports.

Read the WP5 reports in full, particularly:

- `WP5A_generalized_einselection_pointer_algebras.md`
- `WP5B_quantum_darwinism_relational_structure.md`
- `WP5C_dynamical_algebras_modular_spacetime.md`
- `WP5D_quantum_relational_induced_gravity.md`
- `WP5E_microscopic_replica_gravitational_thermodynamics.md`
- `WP5F_graded_spectral_invariants.md`
- `WP5G_integrated_foundational_synthesis.md`

Inspect the associated code, mathematical derivations and numerical results in `experiment5/`.

Preserve completed investigations. Do not restart the programme or unnecessarily reproduce established benchmarks.

Our fundamental objective remains the construction of a physically motivated quantum relational theory from which subsystems, locality, causal structure, physical time and gravitational dynamics can emerge.

The provisional fundamental structure is

\[
\mathfrak Q=
(\mathcal A,\omega,\mathcal T,\circ;
\mathscr R,\mathscr I),
\]

with the long-term objective of reducing it to

\[
\mathfrak Q_0=
(\mathcal A,\omega,\mathcal T,\circ),
\]

where the accessible observable algebras \(\mathscr R\) and their physical relationships \(\mathscr I\) are dynamically derived.

WP5 demonstrated that generalized einselection can select noncommutative protected observable algebras, and that these can coexist with classical records and nontrivial internal quantum dynamics.

However, exact equilibrium-preserving algebraic selection encounters a fundamental obstruction when combined with modular spacetime reconstruction.

WP6 should investigate what this obstruction reveals about the physical nature of relativistic locality.

---

# 2. Central conceptual hypothesis

The previous work packages were largely motivated by the idea that physically meaningful quantum subsystems arise through the preservation of information.

We now consider a complementary possibility:

**Classical objectivity emerges through the stability and redundant accessibility of information, while spacetime locality emerges through the organization, transmission and dynamical accessibility of quantum information.**

Under this hypothesis, relativistic local algebras need not behave like isolated, perfectly protected quantum subsystems.

Instead, they may arise as overlapping, nested and dynamically related algebras within a globally correlated quantum state.

Investigate whether this distinction provides a physically motivated route around the WP5 obstruction.

Do not assume the hypothesis is correct.

Maintain several alternative routes until their mathematical consistency and physical consequences have been compared.

---

# WP6A — Quantitative foundations of the equilibrium-projection obstruction

## A1. Audit and contextualize the WP5 theorem

WP5C established the following result.

Let

\[
\mathcal N\subseteq\mathcal M
\]

be von Neumann algebras, with a conditional expectation

\[
E:\mathcal M\rightarrow\mathcal N
\]

preserving the reference state,

\[
\omega\circ E=\omega.
\]

Suppose the reference vector \(\Omega\) is separating for \(\mathcal M\) and cyclic for \(\mathcal N\).

Then

\[
\mathcal N=\mathcal M.
\]

Consequently, a proper common-standard modular inclusion cannot arise through exact state-preserving conditional expectation.

Independently verify the proof, its hypotheses and its relationship to Takesaki's conditional-expectation theorem.

Investigate the established operator-algebra literature before claiming historical novelty.

Distinguish carefully between:

- Conditional expectations.
- Generalized conditional expectations.
- Petz recovery maps.
- Completely positive projections.
- State-preserving coarse-graining.
- Correctable observable algebras.
- Approximate recovery.
- Modular invariance.

Do not apply the theorem to maps that do not satisfy its hypotheses.

## A2. Develop a quantitative obstruction

Investigate approximate equilibrium preservation,

\[
\|\omega\circ E_\epsilon-\omega\|
\leq\epsilon,
\]

where \(E_\epsilon\) is initially assumed to be an exact conditional expectation.

For \(x\in\mathcal M\) and \(y\in\mathcal N\), investigate the bound

\[
\left|
\langle y\Omega,(x-E_\epsilon(x))\Omega\rangle
\right|
\leq
\epsilon\|y\|\|x\|.
\]

Verify its normalization and functional-norm assumptions.

Use it to investigate quantitative trade-offs among:

- Approximate state preservation.
- Properness of the algebra inclusion.
- Approximate cyclicity.
- Operator norms of state-generating observables.
- Operational preparation probability.
- Energy and resource constraints.

For example, let

\[
z=x-E_\epsilon(x)
\]

and suppose \(y\Omega\) approximates \(z\Omega\). Investigate bounds of the form

\[
\|z\Omega\|^2
\leq
\epsilon\|y\|\|x\|
+
\|z\Omega-y\Omega\|\|z\Omega\|.
\]

Determine whether these bounds force the resources required for approximate cyclicity to diverge as equilibrium preservation becomes exact.

Extend the analysis to maps that only approximately satisfy projection or bimodule properties. Identify the additional error terms rather than assuming the exact proof continues unchanged.

The objective is to transform the WP5 qualitative obstruction into an operationally meaningful quantitative constraint.

## A3. Investigate whether the obstruction survives continuum limits

Consider sequences

\[
(\mathcal M_L,\mathcal N_L,\omega_L,E_L)
\]

with increasing microscopic system size.

Investigate whether a proper common-standard inclusion can emerge even when the finite systems admit approximate or exact state-preserving projections.

Distinguish:

- Norm convergence.
- Strong operator convergence.
- Ultraweak convergence.
- State convergence.
- Convergence of GNS representations.
- Convergence on energy-bounded domains.
- Thermodynamic and scaling limits.

In particular, investigate under which conditions a family of finite conditional expectations necessarily induces a normal state-preserving conditional expectation in the limit.

For a fixed inclusion, examine whether compactness of the relevant maps implies that arbitrarily small state-preservation errors produce an exact limiting expectation.

If so, determine which assumptions must fail for a nontrivial half-sided modular inclusion to emerge.

Possible escape mechanisms include loss of normality, changing representations, nonuniform recovery costs, failure of the projection property, and singular continuum limits.

Do not describe any of these as a successful escape until an explicit construction or theorem demonstrates it.

## A4. Physical interpretation

Investigate whether the obstruction reflects a fundamental distinction between:

1. Subsystems selected by environmental isolation and equilibrium stability.
2. Local observable algebras embedded in globally entangled relativistic states.

Study whether relativistic locality requires precisely the correlations discarded by exact equilibrium projection.

The intended outcome of WP6A is a mathematically precise characterization of which forms of subsystem selection are compatible with nontrivial modular spacetime reconstruction.

---

# WP6B — Quantum information flow and dynamical selection of locality

This should be the principal constructive investigation of WP6.

## B1. Replace static selection with dynamical relations

Instead of defining physically meaningful algebras exclusively as fixed or recoverable sectors, investigate families of algebras related by quantum information flow.

Consider

\[
\alpha_s:\mathcal M\rightarrow\mathcal M,
\qquad s\geq0,
\]

where the maps form a semigroup,

\[
\alpha_{s+t}=\alpha_s\circ\alpha_t.
\]

Investigate the physical significance of proper one-sided inclusions,

\[
\alpha_s(\mathcal M)\subsetneq\mathcal M.
\]

The central question is whether these inclusions can arise from physically motivated information transmission, accessibility restrictions or irreversible loss of operational access.

Do not interpret the parameter \(s\) as spacetime time or distance before establishing its physical meaning.

Distinguish a one-sided quantum endomorphism from a dissipative quantum channel. They have different algebraic and physical properties.

## B2. Relevant mathematical frameworks

Investigate the precise results available in:

- Quantum dynamical endomorphism semigroups.
- \(E_0\)-semigroups and CP-semigroup dilations.
- Arveson product systems.
- Minimal unitary and endomorphic dilations.
- Quantum stochastic processes.
- Quantum input-output theory.
- Repeated-interaction and collision models.
- Quantum causal histories.
- Quantum Markov processes.
- Operator-algebraic approaches to irreversible dynamics.
- Modular inclusions and Borchers triples.
- Algebraic scattering theory.
- Quantum information-theoretic approaches to causality.

For each framework, identify which temporal orientation, subsystem interfaces, independent-composition structures and causal relationships are already assumed.

A unitary dilation of a channel does not automatically derive a physically preferred environment.

A one-sided shift does not automatically derive Lorentzian spacetime.

A semigroup parameter is not automatically emergent physical time.

## B3. Operational selection of nested observable algebras

Investigate whether nested algebras can be selected through independently defined operational criteria.

For example, define candidate algebras associated with the information accessible under specified classes of interventions, preparation resources or observation windows.

A possible structure is

\[
\mathcal A_{\lambda_1}
\subseteq
\mathcal A_{\lambda_2}
\subseteq
\cdots,
\]

where \(\lambda\) initially represents an operational resource scale rather than a geometric coordinate.

Investigate whether their inclusions and intersections arise naturally from:

- Increasing observation capabilities.
- Restricted intervention histories.
- Information propagation.
- Recoverability under changing noise.
- Operational distinguishability.
- Causal influence.
- Resource-bounded preparation.

Verify that the selected objects are genuine algebras or controlled approximations to algebras.

An arbitrary linear span of accessible observables need not be closed under multiplication.

Investigate whether the resulting family admits nontrivial internal evolution while remaining operationally identifiable.

## B4. Concrete microscopic candidates

Construct and compare a small number of explicit models.

Suggested candidates include:

1. A repeated-interaction quantum process with an independently motivated memory structure.
2. A CP-semigroup with a minimal endomorphic dilation.
3. A globally specified quantum dynamics from which accessible operator algebras are reconstructed using intervention histories.
4. An infinite or scaling-limit quantum system supporting nontrivial one-sided information flow.
5. The WP5 collective-noise model as a negative control.

These are suggested realizations, not an exhaustive or mandatory list. Prefer a better-supported mathematical framework if identified through the literature.

For every model, determine:

- What is supplied microscopically.
- What is selected dynamically.
- Whether the selected algebra family is nontrivial.
- Whether the relationships are invariant under changes of representation.
- Whether physical accessibility is independently justified.
- Whether the continuum limit is controllable.
- Whether geometric relationships were encoded indirectly in the microscopic construction.

Use globally conjugated models as reconstruction controls, not as evidence of spontaneous locality.

Generic channels and reversible systems without spatial structure should provide negative controls.

## B5. Information flow versus equilibrium preservation

Investigate whether the physically relevant selection mechanism is better characterized by preservation of information, transmission of information, or a combination of both.

In particular, investigate whether a quantum subsystem can remain identifiable without possessing a state-preserving conditional expectation from the larger algebra.

Determine whether accessibility and stability can be formulated without requiring complete removal of correlations with the remaining degrees of freedom.

The desired outcome is at least one physically motivated family of quantum observable algebras whose dynamical relationships are not reducible to the obstructed equilibrium-projection mechanism.

---

# WP6C — Vacuum correlations, approximate recoverability and algebraic locality

## C1. Reeh–Schlieder and the nature of relativistic locality

Investigate the implications of the Reeh–Schlieder theorem for our selection problem.

For suitable local observable algebras in relativistic quantum field theory,

\[
\overline{\mathcal A(O)\Omega}
=
\mathcal H.
\]

This property distinguishes relativistic local algebras from ordinary isolated finite-dimensional subsystems.

Investigate:

- Cyclicity and separation.
- Vacuum entanglement.
- Local preparation.
- Postselected versus deterministic operations.
- Preparation probability.
- Energy-constrained operational accessibility.
- The absence of superluminal signalling.

Determine whether common cyclicity is physically compatible with operational locality because the resources necessary for arbitrary state preparation are constrained.

Do not interpret Reeh–Schlieder cyclicity as unrestricted physical access to every state.

The objective is to understand whether globally distributed quantum correlations are essential to the emergence of relativistic locality.

## C2. The split property

Investigate the split property in algebraic quantum field theory.

For suitable nested local algebras, one has

\[
\mathcal A(O_1)
\subset
\mathcal F
\subset
\mathcal A(O_2),
\]

where \(\mathcal F\) is a type-I factor.

Study how this permits operational subsystem independence without replacing the underlying type-III local algebra structure.

Investigate:

- Split inclusions.
- Modular nuclearity.
- Phase-space conditions.
- Statistical independence.
- Approximate tensor factorization.
- Vacuum correlations across separating regions.
- Entropy and relative entropy associated with split inclusions.

Distinguish the existence of a split inclusion from the existence of a vacuum-preserving conditional expectation.

The former must not be assumed to provide the latter.

Investigate whether generalized einselection could select effective type-I operational interfaces while the underlying relativistic algebras retain their nontrivial modular relationships.

This may provide a way to reinterpret pointer algebras as effective observable structures rather than the fundamental local algebras of spacetime.

## C3. Approximate quantum recovery without equilibrium projection

Investigate whether local quantum information can be recoverable without requiring exact state-preserving projection onto a proper common-standard algebra.

Consider:

- Approximate quantum error correction.
- Rotated Petz recovery.
- State-dependent recovery.
- Energy-constrained recovery.
- Overlapping recoverable algebras.
- Quantum Markov approximations.
- Complementary recovery.
- Conditional independence.

Establish which recovery maps are genuine conditional expectations and which are not.

Investigate whether approximate recoverability selects relationships more consistent with relativistic local nets than exact noiseless-subsystem selection.

Do not infer spacelike separation from recoverability or conditional independence alone.

## C4. Compare alternative locality principles

Investigate at least three candidate principles:

**Stability principle:** physically meaningful observables persist under the admissible dynamics.

**Accessibility principle:** physically meaningful observables are those that can be prepared, distinguished or recovered through independently justified operational procedures.

**Information-flow principle:** locality is determined by the structure of possible influence and information transmission between observable algebras.

Determine whether these principles are complementary, logically independent or manifestations of a more fundamental physical principle.

Seek precise mathematical statements rather than an arbitrarily weighted combination of informational measures.

---

# WP6D — Modular compatibility and Lorentzian spacetime reconstruction

WP6D is the decisive test of the preceding selection mechanisms.

## D1. Common standardness

For every promising algebra family obtained in WP6B or WP6C, investigate whether a suitable common state and representation exist.

Require, where relevant,

\[
\overline{\mathcal N\Omega}
=
\overline{\mathcal M\Omega}
=
\mathcal H,
\]

together with the necessary separating properties.

Distinguish:

- Intrinsic modular operators of individual algebras.
- Modular operators acting in one common standard representation.
- Approximate finite-regulator constructions.
- Genuine infinite-dimensional standardness.

Do not subtract modular logarithms belonging to unrelated GNS spaces.

Do not use eigenvalue clipping, arbitrary embeddings or fitted modular matrices to conceal failures of standardness.

## D2. Derive or test half-sided modular order

Investigate whether the dynamically selected inclusion

\[
\mathcal N\subset\mathcal M
\]

satisfies

\[
\Delta_{\mathcal M}^{it}
\mathcal N
\Delta_{\mathcal M}^{-it}
\subseteq\mathcal N,
\qquad t\leq0.
\]

If the required hypotheses hold, investigate the resulting positive generator

\[
P=
\frac1{2\pi}
\overline{
\log\Delta_{\mathcal N}
-
\log\Delta_{\mathcal M}
}.
\]

The central question is whether half-sided modular ordering follows from the independently specified information-flow mechanism.

Do not explicitly impose half-sided modular covariance in the selection procedure and then claim it has emerged.

It is legitimate to construct known half-sided modular examples as calibration models, provided their role is clearly distinguished from an independently selected construction.

Investigate whether information-flow irreversibility, relative-entropy monotonicity, modular ordering and positive generators can be linked through a physically motivated theorem.

If no such theorem follows, identify the additional independent principle required.

## D3. Use one relativistic quantum field theory as a calibration

Choose a well-understood relativistic field theory, preferably a free massive or massless model with explicit modular localization.

Use its known local or wedge algebras to calibrate:

- Standardness diagnostics.
- Modular inclusions.
- Split inclusions where applicable.
- Modular covariance.
- Positive generators.
- Operational locality.
- Vacuum correlation structure.
- Energy-constrained preparation.

Then perform a genuinely independent reconstruction test.

Remove the explicit geometric labels and attempt to recover the relevant algebra family using the selection principles developed in WP6B–C.

Audit which geometric information remains encoded in the field dynamics and permitted interventions.

Distinguish recovering a known local net from deriving locality in the absence of a prescribed spacetime.

## D4. Controlled continuum convergence

Respect the bounded-generator obstruction established in WP4 and WP5.

Exact nontrivial dilation covariance,

\[
\Delta^{it}P\Delta^{-it}
=
e^{-2\pi t}P,
\]

cannot hold for bounded nonzero \(P\).

Any finite-dimensional numerical study must therefore specify:

- The regulator.
- The sequence of increasing systems.
- The candidate limiting representation.
- A common domain of states or observables.
- The relevant convergence topology.
- Generator scaling.
- Quantitative residuals.
- Boundary and ultraviolet errors.
- Nontriviality of the limiting generator.

Convergence of one fitted coefficient is insufficient.

Require convergence of independently measured covariance and algebraic residuals on a declared class of physical states or observables.

## D5. Multiple modular directions

Only after identifying a credible nontrivial modular inclusion should the model be extended toward multiple compatible inclusions and intersections.

Investigate reconstruction of

\[
ISO^+(1,1),
\]

and subsequently higher-dimensional Lorentz and Poincaré symmetries.

Verify the precise cross-relations, nontrivial intersections, positivity conditions and standardness requirements.

Do not repeat calculations that merely insert known Poincaré generators into a numerical representation.

The outstanding Kähler–Wiesbrock source verification remains relevant, but it should not consume substantial resources if the present models have not passed the more elementary modular-inclusion test.

## D6. Alternative routes to Lorentzian geometry

The failure of a modular reconstruction mechanism would not imply the failure of quantum relational theory.

Maintain at least one independent nonmodular route.

Investigate alternatives involving:

- Operational causal-order reconstruction.
- Universality of low-energy propagation.
- Quantum information propagation and emergent microcausality.
- Collective effective field theories.
- Hydrodynamic Lorentzian metrics.
- Quantum causal structures.
- Algebraic locality reconstructed from intervention constraints.

Select a mathematically tractable alternative with independently motivated physical inputs.

Do not equate a finite propagation speed with Lorentz symmetry.

Require, where appropriate, common limiting velocities, boost covariance, consistent spacelike commutation, universality across excitation sectors and a controlled continuum limit.

The aim is to avoid making half-sided modular inclusion the sole possible mechanism for spacetime emergence.

---

# WP6E — Integrating pointer algebras, quantum locality and physical time

## E1. Reinterpret generalized einselection

Determine whether the results support a two-sector interpretation:

**Classical sector**

Stable pointer observables, redundantly accessible records and effective classical objectivity.

**Quantum geometric sector**

Overlapping and dynamically related observable algebras, globally correlated states, operational causal relationships and modular structure.

Investigate whether both sectors can arise from one microscopic quantum dynamics without requiring that they obey identical selection principles.

In particular, determine whether the pointer-algebra mechanism describes effective observers and classical records rather than the fundamental origin of spatial locality.

This distinction would be physically significant even if the original unified selection hypothesis fails.

## E2. Temporal structure

Investigate the relationship between:

- Decoherence-induced temporal asymmetry.
- Entropy production.
- One-sided endomorphism semigroups.
- Operational causal order.
- Modular evolution.
- Relational clock time.
- Emergent Lorentzian proper time.

These are not automatically equivalent.

Determine which notions of temporal orientation are supplied and which emerge.

Do not claim that introducing an irreversible quantum semigroup explains the origin of time.

Where a meaningful common quantum model exists, investigate whether independently defined clock observables calibrate the emergent causal or modular evolution.

Retain the WP4 and WP5 distinction between mechanism-dependent clock interactions and universal geometric proper time.

## E3. Dynamic geometry

If a credible notion of quantum locality emerges, investigate whether the selected algebra family or its relational structure changes when the quantum state or admissible dynamics is perturbed.

Study

\[
\omega\longrightarrow\omega+\delta\omega,
\]

and the corresponding changes

\[
\mathscr R\longrightarrow\mathscr R+\delta\mathscr R,
\qquad
\mathscr I\longrightarrow\mathscr I+\delta\mathscr I.
\]

Determine whether these changes can be interpreted as changes in geometry rather than merely changes in information accessibility.

Do not define curvature from the desired gravitational equation.

Do not interpret a computational slowdown, noise-rate change or clock perturbation as gravitational backreaction without independent physical calibration.

---

# WP6F — Connection to induced gravity and microscopic entropy

This package is conditional on progress in the geometry-selection investigations.

WP5D and WP5E already established a common-measure scalar benchmark:

\[
\frac1{G_{\mathrm{ind}}}
=
\frac{1-6\xi}{12\pi}
J_\epsilon(m),
\]

and

\[
\frac{S_{\mathrm{cone}}}{A}
=
\frac{1-6\xi}{48\pi}
J_\epsilon(m).
\]

Thus,

\[
S_{\mathrm{cone}}
=
\frac{A}{4G_{\mathrm{ind}}}.
\]

The equality requires the appropriate generalized entropy contribution for nonminimal coupling.

These benchmark calculations should not be repeated unnecessarily.

## F1. Transfer to a surviving relational model

If WP6 establishes a credible effective geometric structure, investigate whether the same underlying quantum dynamics defines a physical fluctuation operator,

\[
L_{\mathrm{eff}},
\]

whose continuum limit admits a geometric interpretation.

Seek a relationship of the form

\[
L_{\mathrm{eff}}
\longrightarrow
-\nabla_g^2+m^2+\xi R+\cdots.
\]

The operator must be independently derived from physical propagation, fluctuations or microscopic dynamics.

Do not identify an arbitrary Lindblad generator, modular operator or thermodynamic Hessian with a spacetime Laplacian.

WP5 already demonstrated that identical equilibrium states and selected algebras can coexist with different dissipative spectra.

## F2. Common microscopic measure

Where a justified fluctuation operator exists, investigate its effective action,

\[
W_{\mathrm{eff}}
=
\frac12\operatorname{Tr}\log L_{\mathrm{eff}},
\]

with the appropriate modifications for the physical field content.

Calculate microscopic replicas using the same theory, state, accessible algebra and regulator.

Investigate whether curvature and generalized entropy arise consistently from this common measure.

Do not impose an entropy-area coefficient to match the induced action.

Distinguish the regulated induced shift in Newton's constant from a predicted finite physical gravitational coupling.

## F3. State-dependent gravitational consistency

If the preceding steps succeed, investigate whether changes in the microscopic state produce mutually compatible variations in:

- Operational geometry.
- Modular energy.
- Effective action.
- Entanglement entropy.
- Relative entropy.
- Matter stress response.

Retain the long-term comparison

\[
G_{\mathrm{action}}
=
G_{\mathrm{entropy}}
=
G_{\mathrm{response}}.
\]

Do not attempt to fit these couplings if an independently reconstructed geometry and matter-response dictionary are absent.

If WP6 does not reach a justified geometric regime, explicitly leave WP6F incomplete at the physical level rather than substituting another unrelated curved-background benchmark.

---

# WP6G — Spectral geometry and foundational synthesis

## G1. Role of the tensor spectrum

Retain the existing asymptotic tensor spectrum, spectral Regge identity and graded modular-moment invariant as mathematical resources.

However, WP5 established that no physical dictionary currently connects these constructions to dynamically selected Lorentzian geometry.

Do not allocate substantial resources to new intrinsic-volume identities or abstract graded invariants unless they address a concrete obstruction encountered in WP6.

Investigate spectral quantities only where they provide an independently justified invariant of information flow, algebraic inclusion, operational accessibility or effective geometry.

The original OpenAI spectral construction remains a possible ingredient, not a required foundation.

## G2. Reassess the fundamental structure

Determine whether any WP6 mechanism successfully derives

\[
\mathscr R,\mathscr I
\]

from

\[
(\mathcal A,\omega,\mathcal T,\circ).
\]

If this reduction remains impossible, identify the missing information as precisely as possible.

Investigate whether the indispensable additional structure is:

- An operational intervention class.
- A notion of independent composition.
- A dynamical selection principle.
- A relational accessibility order.
- A quantum information-flow law.
- A phase-space or nuclearity condition.
- A modular compatibility condition.
- A continuum stability principle.
- Something more fundamental.

Distinguish mathematical assumptions that merely encode a desired spacetime from physically motivated principles that have independently testable consequences.

## G3. Select the surviving foundational framework

At the conclusion of WP6, compare the major candidate mechanisms:

1. Approximate einselection and metastability.
2. Dynamical information-flow selection.
3. Endomorphic quantum processes.
4. Vacuum correlation and approximate recoverability.
5. Modular reconstruction.
6. Nonmodular operational and collective spacetime reconstruction.

These mechanisms need not be mutually exclusive.

Identify which can be integrated naturally and which require incompatible physical assumptions.

The strongest candidate should be selected according to mathematical consistency, foundational economy, physical interpretation, predictive power, background independence and tractability.

Do not preserve a mechanism merely because it motivated earlier work packages.

---

# 3. Decisive acceptance criteria

WP6 should focus on the following milestones.

## M1 — Quantitative obstruction

Establish a rigorous quantitative extension of the WP5 conditional-expectation obstruction, or precisely explain why the proposed bounds do not yield a useful operational constraint.

## M2 — Non-equilibrium algebra selection

Construct an explicit quantum model that selects physically meaningful algebraic relationships without relying on exact common-state-preserving equilibrium projection.

## M3 — Operational locality

Demonstrate that the selected relationships possess an independently motivated operational interpretation.

Distinguish information accessibility, mathematical cyclicity and physical subsystem independence.

## M4 — Nontrivial modular or causal continuum structure

Produce either:

- A controlled candidate sequence approaching nontrivial common-standard modular inclusion, or
- An independently justified nonmodular route to relativistic causal geometry.

A finite algebraic fit or graph visualization is insufficient.

## M5 — Integrated microscopic model

Demonstrate how classical records, noncommutative quantum information, dynamical locality and causal structure can coexist within one specified model.

Report precisely which mechanisms are implemented and which remain hypothetical.

## M6 — Conditional gravitational transfer

If a credible geometry is obtained, investigate whether the induced-action and microscopic replica programme can be transferred to it.

If not, identify the precise blocking condition.

Failure of a milestone is a legitimate research result.

---

# 4. Research strategy and resource allocation

WP6 must be narrower and more foundational than previous work packages.

Allocate the majority of research effort to WP6A–D.

The recommended priorities are:

1. Quantitative equilibrium-projection obstruction and its continuum implications.
2. Dynamical information-flow mechanisms.
3. Reeh–Schlieder, the split property and resource-constrained operational locality.
4. Explicit common-standard or alternative causal constructions.
5. Integration of classical and quantum selection mechanisms.
6. Gravitational transfer, only when justified.
7. Spectral geometry, only when directly relevant.

Avoid:

- Arbitrary hypergraph rewriting searches.
- Larger fixed XXZ simulations.
- Repetition of established scalar heat-kernel calculations.
- Repetition of known gravitational replica identities.
- Further geometric fits to unrelated finite models.
- Attempts to manufacture half-sidedness through optimization against the desired modular relation.

Prioritize analytical arguments, counterexamples, controlled limits and small discriminating experiments.

## Decision gates

After completing the first investigation of each proposed mechanism, determine whether it provides a credible route to emergent locality.

If a mechanism fails because of a structural obstruction, do not spend the entire work package attempting incremental modifications.

Record the obstruction, investigate whether an independently motivated escape exists, and then proceed to the alternative mechanisms.

In particular, do not allow the desire to preserve modular reconstruction to obscure a potentially more fundamental nonmodular mechanism.

---

# 5. Methodological requirements

For every substantial claim, distinguish:

- Established literature.
- Independently verified theorem.
- Original proof.
- Proof sketch.
- Numerical observation.
- Conjecture.
- Physical interpretation.
- Explicit assumption.

State all hypotheses and quantifiers.

Separate genuine emergence from hidden-structure reconstruction.

Audit the operational meaning of every proposed algebra.

Use independently motivated selection criteria and held-out consistency tests.

Include positive and negative controls.

Report finite-size, regulator, representation and domain limitations.

Do not interpret failure of a particular model as a universal impossibility theorem.

Do not mistake avoiding the hypotheses of a no-go theorem for constructing a successful physical theory.

Maintain a research log and an interim-results report throughout WP6.

---

# 6. Expected deliverables

Produce the following reports:

**`WP6A_quantitative_equilibrium_obstruction.md`**

Quantitative inequalities, operational trade-offs, continuum-limit conditions and the scope of the equilibrium-projection obstruction.

**`WP6B_quantum_information_flow_dynamical_locality.md`**

Quantum semigroups, endomorphic dynamics, operational selection mechanisms and explicit microscopic models.

**`WP6C_vacuum_correlations_recoverability_locality.md`**

Reeh–Schlieder, split inclusions, resource-constrained preparation, approximate recovery and the physical interpretation of algebraic locality.

**`WP6D_modular_and_alternative_spacetime_reconstruction.md`**

Common standardness, modular compatibility, controlled continuum investigations and independent nonmodular routes.

**`WP6E_classical_quantum_selection_relational_time.md`**

Integration of classical records, quantum locality, temporal structure and state-dependent geometry.

**`WP6F_gravitational_transfer.md`**

Conditional transfer of the induced-action and microscopic replica framework, or a precise statement of the unresolved prerequisites.

**`WP6G_foundational_synthesis.md`**

Integrated conclusions, revised physical principles, surviving candidate models and justified WP7 recommendations.

Store reproducible calculations, code, tests and numerical data in `experiment6/`.

The final executive summary must contain:

1. The strongest new mathematical results.
2. The quantitative implications of the equilibrium-projection obstruction.
3. The most promising dynamical locality mechanism.
4. The relationship between vacuum correlations and operational accessibility.
5. Whether a nontrivial modular or alternative causal continuum has been obtained.
6. Which structures remain assumed.
7. Whether classical objectivity and spacetime locality require different selection principles.
8. The status of the common microscopic gravitational framework.
9. The strongest negative results.
10. A focused recommendation for the subsequent research programme.

---

# 7. Central research questions

**Q1.** Does approximate equilibrium selection admit a controlled continuum limit with proper common-standard modular inclusions?

**Q2.** Can quantum information flow dynamically select nested and overlapping observable algebras without an externally supplied spatial structure?

**Q3.** Can vacuum-like quantum correlations and operational resource constraints jointly explain relativistic locality?

**Q4.** Are generalized einselection and modular reconstruction complementary mechanisms operating at different physical levels?

**Q5.** Can the selected relational algebras naturally generate Lorentzian spacetime symmetries, or is a different mechanism required?

**Q6.** Can classical records, persistent quantum information and nontrivial causal propagation coexist in a single fundamental quantum relational model?

**Q7.** Can the resulting quantum geometry eventually provide the physical operators and microscopic measure required by the induced-action and gravitational entropy correspondence?

---

# 8. Guiding philosophy

We should no longer assume that the fundamental constituents of spacetime are quantum subsystems that become increasingly isolated and stable.

Relativistic locality may instead arise through constrained access to a globally correlated quantum reality, in which the relationships between observable algebras are selected by the dynamics of information itself.

Classical objects may emerge because certain information survives and becomes redundantly recorded.

Spacetime may emerge because quantum information propagates, becomes accessible and is organized according to universal relational laws.

Gravitation may emerge from the collective dynamics and thermodynamics of those relationships.

These are hypotheses to be investigated, not conclusions to be protected.

**The objective of WP6 is to identify the physical principle that turns quantum relationships into spacetime locality.**