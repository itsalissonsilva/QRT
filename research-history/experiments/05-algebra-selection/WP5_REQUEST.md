# WP5 — Dynamical Selection of Quantum Relational Algebras, Emergent Spacetime and Induced Gravity

## 1. Research context

Continue the research programme *From the Asymptotic Spectrum of Tensors to Emergent Spacetime*, building on the original proposal and all WP1–WP4 reports.

Read the existing reports, particularly:

- `WP4A_quantum_relational_foundations.md`
- `WP4B_emergent_locality_time_spacetime.md`
- `WP4C_spectral_invariants_geometric_gravity.md`
- `WP4D_modular_thermodynamic_gravity.md`
- `WP4E_unification_and_synthesis.md`

Inspect the existing mathematical results, code and numerical experiments before proceeding. Preserve previous work and avoid unnecessarily reproducing completed calculations.

WP4 established a provisional fundamental quantum relational structure,

\[
\mathfrak Q=
(\mathcal A,\omega,\mathcal T,\circ;
\mathscr R,\mathscr I),
\]

where:

- \(\mathcal A\) is an observable algebra.
- \(\omega\) is a quantum state.
- \(\mathcal T\) is a family of admissible quantum transformations.
- \(\circ\) denotes their composition.
- \(\mathscr R\) is a distinguished family of accessible subalgebras.
- \(\mathscr I\) represents the physically meaningful relationships between these subalgebras.

The major unresolved foundational question is:

**What physical principle selects the family of accessible algebras and their relationships?**

WP4 demonstrated that an abstract algebra and state are insufficient to determine a physically meaningful subsystem decomposition. It also established that modular reconstruction requires special algebraic relationships, such as half-sided modular inclusions, which do not follow automatically from quantum positivity, passivity or relative entropy.

We now introduce a new candidate mechanism: generalized environment-induced superselection, incorporating pointer states, stable observable algebras, Quantum Darwinism and quantum error correction.

The central hypothesis is that physically meaningful quantum subsystems and their relationships emerge through dynamical stability, distinguishability, information preservation and recoverability.

Investigate this hypothesis rigorously. Do not assume that it is correct.

---

# 2. Central research architecture

WP5 should investigate the following proposed chain:

\[
\begin{aligned}
&\text{Quantum relational dynamics}\\
&\downarrow\\
&\text{Dynamically selected observable algebras}\\
&\downarrow\\
&\text{Operational accessibility and relational structure}\\
&\downarrow\\
&\text{Modular compatibility and causal geometry}\\
&\downarrow\\
&\text{Emergent Lorentzian spacetime}\\
&\downarrow\\
&\text{Quantum effective action and gravitational entropy}\\
&\downarrow\\
&\text{Effective gravitational dynamics}.
\end{aligned}
\]

Each arrow represents a separate research hypothesis requiring mathematical justification or independent numerical evidence.

The objective is not to establish superficial analogies between these frameworks. It is to determine whether they can arise from a common microscopic quantum theory.

Retain the two complementary gravitational routes established in WP3 and WP4:

- The geometric route, involving curvature valuations, effective actions and discrete gravitational dynamics.
- The quantum-thermodynamic route, involving modular structure, entanglement, replica entropy and thermodynamic equilibrium.

Their independent agreement remains one of our strongest proposed consistency tests.

---

# WP5A — Generalized einselection and the emergence of quantum subsystems

## A1. Literature and mathematical foundations

Investigate the precise mathematical mechanisms underlying:

- Environment-induced decoherence.
- Zurek's einselection and predictability sieve.
- Pointer states and pointer observables.
- Quantum Darwinism.
- Strong Quantum Darwinism.
- Spectrum broadcast structures.
- Decoherence-free subspaces.
- Noiseless subsystems.
- Fixed-point algebras of quantum channels.
- Operator-algebra quantum error correction.
- Information-disturbance theorems.
- Quantum recoverability and Petz recovery.
- Quantum Markov structures.
- Quantum reference frames.
- Entanglement-induced and dynamical subsystem selection.
- Algebraic coarse-graining and conditional expectations.

Give particular attention to approaches that do not require a preferred tensor-product decomposition at the outset.

Study whether existing results already establish a sufficiently general mechanism for selecting physically meaningful observable algebras.

Read primary mathematical statements and their hypotheses. Distinguish established results from extensions proposed within this programme.

## A2. Generalize pointer states to pointer algebras

Conventional decoherence theory typically begins with

\[
\mathcal H=\mathcal H_S\otimes\mathcal H_E.
\]

This presents a foundational problem for our programme because the system-environment distinction already supplies a subsystem decomposition.

Our objective is to investigate whether the decomposition itself can emerge.

Begin instead with an abstract observable algebra \(\mathcal A\), a state \(\omega\), and admissible quantum transformations \(\mathcal T\), without privileging a spatial graph or tensor factorization.

For a quantum channel \(\Phi\), investigate the Heisenberg-picture fixed-point structure

\[
\mathcal A_{\mathrm{stable}}
=
\{O\in\mathcal A:
\Phi^\dagger(O)=O\}.
\]

For a quantum dynamical semigroup with generator \(\mathcal L\), investigate

\[
\mathcal A_{\mathrm{stable}}
=
\ker\mathcal L^\dagger.
\]

Establish the precise assumptions under which these sets form observable algebras under ordinary operator multiplication.

Distinguish among:

1. Fixed observables.
2. Conserved quantities.
3. Decoherence-free algebras.
4. Noiseless subsystems.
5. Multiplicative domains.
6. Recoverable algebras.
7. Approximately stable and metastable observable sectors.

A conserved observable is not necessarily an operationally accessible pointer observable. A fixed-point space is not automatically an algebra without additional conditions.

Investigate whether a suitable noncommutative generalization of einselection can be formulated.

## A3. Separate classical records from stable quantum information

Ordinary einselection often selects a commutative algebra of classical records.

However, our eventual spacetime reconstruction requires noncommutative quantum observable algebras with nontrivial modular structure.

Investigate the coexistence of:

- A commutative classical record sector.
- Noncommutative protected quantum sectors.
- Dynamically unstable degrees of freedom.

For finite-dimensional examples, consider decompositions of the form

\[
\mathcal H
\simeq
\bigoplus_\alpha
\left(
\mathcal H_{\alpha,L}
\otimes
\mathcal H_{\alpha,R}
\right),
\]

with a stable algebra of the form

\[
\mathcal A_{\mathrm{stable}}
\simeq
\bigoplus_\alpha
\left(
\mathcal B(\mathcal H_{\alpha,L})
\otimes I_{\alpha,R}
\right).
\]

Interpret the centre of the algebra as a potential classical record sector and the matrix factors as protected quantum degrees of freedom.

Determine whether this decomposition follows from the dynamics in the models studied, rather than being inserted beforehand.

Investigate the physical relationship between classical objectivity and the emergence of quantum locality.

A purely commutative pointer algebra has trivial intrinsic modular automorphisms and cannot by itself supply the desired modular spacetime reconstruction.

## A4. Approximate stability and scale-dependent algebras

Exact fixed-point algebras may be too restrictive, especially for interacting or generic quantum dynamics.

Investigate approximately preserved observables through quantities such as

\[
\epsilon_{\mathrm{stab}}(O;\Phi)
=
\|\Phi^\dagger(O)-O\|.
\]

Consider appropriate norms, including state-dependent norms and operational distinguishability measures.

For a family of transformations, investigate a collective stability functional.

Study whether slow modes of the dynamical generator can define approximately closed observable algebras at different timescales.

A low-eigenvalue subspace of a generator is not automatically an approximate algebra. Test closure under multiplication and adjoints, approximate commutants and operational recoverability.

Investigate whether coarse-graining or metastability naturally produces a hierarchy

\[
\mathcal A_{\ell_1},
\mathcal A_{\ell_2},
\ldots
\]

of effective observable structures.

Determine whether any inclusions among these algebras are dynamically selected.

Distinguish preservation of an algebra from pointwise preservation of every observable. The former permits nontrivial internal dynamics and may be more physically appropriate for emergent quantum subsystems.

## A5. Avoid circular subsystem selection

The admissible transformations themselves can encode the desired subsystem decomposition.

For example, beginning with independent local dephasing channels on a known qubit lattice and recovering that lattice would demonstrate reconstruction, not emergence.

Likewise, choosing a system-environment interaction already presupposes a particular split.

Investigate different levels of background independence:

1. A known decomposition hidden from the reconstruction algorithm.
2. A decomposition encoded indirectly in admissible transformations.
3. A dynamically selected decomposition arising from globally specified quantum interactions.
4. A decomposition selected from operational relationships without a privileged microscopic tensor-product structure.

Explicitly state which level each experiment achieves.

A globally scrambled model is a useful covariance and reconstruction control, but it does not establish spontaneous emergence if the original local structure survives in the conjugated dynamics.

The long-term target is level 4.

---

# WP5B — Quantum Darwinism, recoverability and emergent relational structure

## B1. Derive operational accessibility

Generalized einselection may select stable observable algebras, but our foundational structure also requires meaningful relationships between them.

Investigate whether operational accessibility can be quantified through:

- Redundant information records.
- Independent distinguishability.
- Information transmission.
- Quantum recoverability.
- Conditional independence.
- Operational signalling.
- Stability under perturbations.
- Compatibility of measurement and control procedures.

Quantum Darwinism provides a natural candidate mechanism for classical accessibility.

Consider an idealized branching state

\[
|\Psi\rangle=
\sum_i c_i|s_i\rangle
\bigotimes_{k=1}^{N}|e_i^{(k)}\rangle.
\]

Investigate which information about the pointer sector is independently accessible through different environmental fragments.

However, do not assume the fragment decomposition is fundamental. Determine whether an analogous redundancy criterion can be formulated using accessible subalgebras or independently specified operational channels.

Distinguish total mutual information from independently accessible classical information.

Investigate Strong Quantum Darwinism and spectrum broadcast structures to avoid interpreting arbitrary mutual-information plateaus as objective records.

## B2. Recoverability and genuinely quantum relationships

Classical information can be redundantly broadcast, while arbitrary quantum information cannot.

Therefore, Quantum Darwinism alone may not recover the noncommutative algebraic structure required for quantum spacetime.

Investigate whether quantum error correction and recoverability supply a complementary mechanism.

For a quantum channel \(\mathcal N\), seek observable algebras \(\mathcal B\) admitting recovery maps \(\mathcal R\) such that

\[
(\mathcal R\circ\mathcal N)^\dagger(O)
\simeq O,
\qquad O\in\mathcal B.
\]

Use operationally meaningful approximation criteria.

Investigate the relation between algebraic recoverability and conditional mutual information,

\[
I(A:C|B)
=
S(AB)+S(BC)-S(B)-S(ABC).
\]

Study whether approximately Markovian structures select effective neighbourhoods or intermediate observable sectors.

Respect the distinction between reconstructing classical records and reconstructing noncommutative quantum information. Apparent redundancy of quantum information must be compatible with no-cloning and no-broadcasting constraints.

## B3. Reconstruct the family of accessible algebras

Attempt to derive

\[
\mathscr R=
\{\mathcal A_1,\mathcal A_2,\ldots\}
\]

from stability, accessibility and recoverability criteria.

Then investigate whether the relational data

\[
\mathscr I
\]

can be reconstructed from:

- Algebra inclusion.
- Algebra intersection.
- Commutation and approximate commutation.
- Conditional expectations.
- Operational independence.
- Recoverability.
- Mutual information.
- Operational signalling.
- Modular compatibility.

Do not automatically equate any one of these relationships with physical distance.

In particular:

- Commutativity alone does not establish spacelike separation.
- Statistical independence alone does not establish geometric separation.
- Correlation alone does not establish causal influence.
- Recoverability alone does not determine a spatial metric.

Determine which combinations of relations provide the strongest candidate for emergent locality.

## B4. Compare candidate selection principles

Compare at least the following mechanisms:

| Principle | Candidate selected structure |
|---|---|
| Einselection | Stable classical observables |
| Noncommutative dynamical stability | Protected observable algebras |
| Quantum Darwinism | Redundantly accessible records |
| Quantum error correction | Recoverable quantum information |
| Quantum Markov structure | Conditional independence and relational neighbourhoods |
| Dynamical autonomy | Approximately independent effective subsystems |
| Modular compatibility | Candidate relativistic algebraic relations |

Investigate whether these principles are independent, complementary or different manifestations of a more fundamental operational criterion.

Do not combine them into a weighted objective function with arbitrary coefficients merely to produce the desired geometry.

If a variational selection functional is proposed, justify its terms physically and mathematically.

## B5. Computational experiments

Construct several small, decisive experiments using abstract finite-dimensional observable algebras.

Include:

1. Global random quantum channels.
2. Channels possessing known noiseless subsystems.
3. Globally conjugated local decoherence models.
4. Collective environments and interactions.
5. Competing decoherence mechanisms.
6. Dynamics with metastable quantum sectors.
7. Quantum error-correcting models.
8. Models with known geometric locality as positive controls.
9. Models with no meaningful locality as negative controls.

Investigate whether the reconstructed algebras are:

- Nontrivial.
- Noncommutative where required.
- Stable across perturbations.
- Operationally distinguishable.
- Approximately closed under algebraic operations.
- Compatible with independent subsystem preparation.
- Robust against changes in microscopic representation.

Compare reconstructed relations against hidden structures where available, while clearly distinguishing hidden-geometry reconstruction from genuine emergence.

Do not treat a successful graph visualization as evidence of physical locality.

---

# WP5C — From dynamically selected algebras to modular spacetime

This is the central foundational consistency test of WP5.

WP4 established that suitable modular inclusions can generate spacetime symmetries, but it did not derive the required algebraic incidence.

We now investigate whether the selection mechanisms of WP5A and WP5B can provide that missing structure.

## C1. Modular data of selected observable algebras

Given dynamically selected observable algebras and an appropriate common state, construct their modular structures.

For a standard von Neumann algebra-state pair, investigate

\[
\sigma_t^\omega(O)
=
\Delta_\omega^{it}
O
\Delta_\omega^{-it}.
\]

In finite-dimensional faithful-state realizations, use the appropriate density-matrix modular evolution.

Establish:

- Whether the selected algebras admit suitable common standard states.
- Whether cyclicity and separating properties hold.
- Whether the relevant modular operators are well defined.
- Whether inclusions and intersections are physically meaningful.
- Whether the chosen regulator preserves the relationships being investigated.

Do not use eigenvalue clipping as a substitute for establishing mathematical standardness.

## C2. Emergence of half-sided modular order

Investigate whether dynamically selected algebras

\[
\mathcal N\subset\mathcal M
\]

can satisfy a half-sided modular condition such as

\[
\Delta_{\mathcal M}^{it}
\mathcal N
\Delta_{\mathcal M}^{-it}
\subseteq
\mathcal N,
\qquad t\leq0,
\]

under the appropriate sign conventions.

If this condition holds in a suitable continuum representation, investigate the positive generator

\[
P=
\frac{1}{2\pi}
\overline{
\log\Delta_{\mathcal N}
-
\log\Delta_{\mathcal M}
}.
\]

The central question is whether the modular condition follows from dynamical selection, stability, recoverability or an independently motivated information-flow principle.

Do not include half-sidedness in the selection objective and then claim to have derived it.

Investigate the relationship between:

- Irreversible information loss.
- Monotonicity of relative entropy.
- Quantum Markov structure.
- Dynamical semigroup inclusions.
- Modular inclusions.
- Positive generators.
- Emergent temporal orientation.

These notions are not automatically equivalent.

In particular, ordinary decoherence-induced irreversibility is not necessarily the same as Lorentzian causal orientation.

## C3. The finite-dimensional obstruction

Respect the WP4 no-go theorem:

\[
\Delta^{it}P\Delta^{-it}
=
e^{-2\pi t}P
\]

with bounded \(P\) forces \(P=0\).

Therefore, nontrivial exact half-sided modular reconstruction cannot be demonstrated using bounded finite-dimensional generators alone.

Finite simulations should investigate controlled approximations, scaling limits and convergence on explicitly defined domains.

For candidate families, test:

- Approximate half-sided preservation.
- Nontriviality of the candidate generator.
- Positivity in the appropriate limit.
- Lie-algebra residuals.
- Finite modular covariance.
- Dependence on regulator and projection.
- Convergence with increasing system size.

A fitted coefficient approaching its theoretical value is insufficient if the full algebraic residual remains finite.

## C4. Beyond a single light ray

If a promising modular inclusion is obtained, investigate multiple compatible algebraic configurations.

The target is reconstruction of increasingly rich symmetry groups:

\[
\operatorname{Aff}(\mathbb R),
\]

\[
ISO^+(1,1),
\]

\[
SO^\uparrow(1,2),
\]

and ultimately appropriate four-dimensional Poincaré structure.

Study the precise reconstruction theorems involving modular inclusions and intersections, including the outstanding Kähler–Wiesbrock primary-source verification.

Investigate whether different dynamically selected algebraic relationships can supply independent null directions, translations and boosts.

Test the full relevant cross-relations, rather than only individual propagation velocities.

Do not introduce lightlike coordinates before deriving the relevant algebraic generators unless explicitly working with a calibrated benchmark.

## C5. Selection versus reconstruction

Distinguish three different achievements:

1. Reconstructing spacetime symmetries from algebraic relationships known to encode them.
2. Dynamically selecting algebraic relationships that independently satisfy spacetime reconstruction hypotheses.
3. Deriving the selection mechanism and its appropriate continuum limit from fundamental quantum relational principles.

The first is an established mathematical research direction.

The second would be an important new result for our programme.

The third is the long-term foundational objective.

Determine exactly which level the WP5 models attain.

---

# WP5D — From quantum relational dynamics to induced gravity

Retain the geometric route to gravitation, but investigate whether gravitational actions can arise from quantum fluctuations rather than from an externally imposed curvature functional.

## D1. Literature and physical foundations

Investigate:

- Sakharov's induced gravity.
- Quantum effective actions in curved spacetime.
- Heat-kernel methods.
- Seeley–DeWitt coefficients.
- Entanglement entropy and renormalization of Newton's constant.
- The species problem.
- Nonminimal matter coupling.
- Gauge-field contact terms and edge modes.
- Spectral action principles.
- Modular theory and noncommutative geometry.
- Emergent gravity from collective quantum dynamics.

Establish under which assumptions integrating out quantum degrees of freedom generates an Einstein–Hilbert term.

Distinguish inducing a curvature term on an already supplied metric from deriving the existence and dynamics of that metric itself.

## D2. Derive effective dynamical operators

Investigate whether the fundamental quantum relational structure and its selected algebras naturally define effective operators, such as:

- Quantum dynamical generators.
- Dirichlet forms.
- Modular Hamiltonians.
- Graph or algebraic Laplacians.
- Effective fluctuation operators.
- Dirac-type operators.
- Collective propagation operators.

Do not assume that a modular Hamiltonian is automatically a physical Hamiltonian or a Dirac operator.

Investigate whether a common physical structure relates these operators.

If selected relational structures define a candidate geometry, determine whether independent quantum excitations probe the same geometry.

Where a controlled continuum limit exists, seek an effective operator of the form

\[
L_g=-\nabla_g^2+m^2+\xi R+\cdots.
\]

The geometric interpretation of \(L_g\) must follow from the relational model or be clearly identified as an externally supplied benchmark.

## D3. Induced effective action

For a specified Gaussian fluctuation measure, investigate

\[
I_{\mathrm{eff}}
=
I_{\mathrm{bare}}
+
\frac12\operatorname{Tr}\log L_g.
\]

For fermions, gauge fields or interacting theories, use the appropriate determinant, measure and correction terms.

Study the heat-kernel expansion

\[
\operatorname{Tr}e^{-sL_g}
\sim
\frac{1}{(4\pi s)^{d/2}}
\sum_k a_k s^k.
\]

Where appropriate, identify the induced curvature contribution

\[
I_{\mathrm{eff}}
\supset
-\frac{1}{16\pi G_{\mathrm{ind}}}
\int d^dx\sqrt g\,R.
\]

Track:

- Regulator dependence.
- Matter species.
- Mass thresholds.
- Nonminimal couplings.
- Boundary contributions.
- Sign conventions.
- Cosmological terms.
- Higher-curvature corrections.
- Renormalization conditions.
- The distinction between induced and bare gravitational couplings.

A curvature term obtained from a conventional field theory on a prescribed background is a benchmark, not a derivation of emergent gravity.

## D4. Transfer the induced-gravity construction to relational models

After establishing a calibrated induced-gravity benchmark, investigate whether the same procedure can be applied to a model whose relational structure is dynamically selected through WP5A–C.

Derive as much of the effective fluctuation operator as possible from the underlying quantum dynamics.

Where no justified continuum geometry exists, investigate operator and graph heat traces without prematurely interpreting their coefficients as spacetime curvature.

Compare the resulting spectral quantities with the independent modular and causal geometry.

The decisive objective is to determine whether the same quantum relationships select both the observable algebraic structure and the effective operators responsible for collective gravitational dynamics.

---

# WP5E — Microscopic replica consistency and gravitational thermodynamics

This package connects the induced geometric action to independently calculated quantum entropy.

## E1. Revisit the WP4 replica result

WP4 established the exact geometric correspondence

\[
I_E(n)-nI_E(1)
=
(n-1)\frac{v_\Sigma}{4G},
\]

where \(v_\Sigma\) is the appropriate codimension-two hinge measure.

Consequently,

\[
S_{\mathrm{geom}}
=
\left.
(n\partial_n-1)I_E(n)
\right|_{n=1}
=
\frac{v_\Sigma}{4G}.
\]

The result applies to the specified Euclidean replica construction.

It does not identify the geometric entropy with the von Neumann entropy of an independently specified microscopic quantum state.

WP5 must address this missing microscopic dictionary.

## E2. Use a common microscopic quantum measure

Construct at least one explicit quantum model in which the following quantities are obtained from the same specified microscopic data:

1. The quantum state.
2. The observable algebra or accessible subsystem structure.
3. Modular operators.
4. Effective fluctuation operators.
5. Quantum effective action.
6. Microscopic replica partition functions.
7. Entanglement and relative entropy.

For a normalized density operator,

\[
Z_n=\operatorname{Tr}\rho^n.
\]

The replica construction involves cyclic gluing:

\[
Z_n
=
\operatorname{Tr}
\left(
\rho^{\otimes n}V_{\mathrm{cycle}}
\right).
\]

Derive the corresponding geometric replica response from the same quantum measure wherever possible.

Do not independently choose an effective action and an entropy formula and then calibrate them to agree.

## E3. Compare gravitational and entanglement couplings

Investigate whether the coupling inferred from the effective curvature action,

\[
G_{\mathrm{action}},
\]

agrees with the coefficient inferred from the quantum replica entropy,

\[
G_{\mathrm{entropy}}.
\]

The target is

\[
G_{\mathrm{action}}
=
G_{\mathrm{entropy}},
\]

after consistent regulation and renormalization.

Test this correspondence across:

- Different quantum states.
- Different regions.
- Different matter species.
- Different mass scales.
- Different regulators.
- Minimal and nonminimal couplings.
- Different coarse-graining scales.

Account for known discrepancies involving contact terms, edge degrees of freedom and generalized entropy.

Do not assume that the ordinary von Neumann entropy of matter always equals the gravitational entropy contribution.

Determine the precise entropy quantity that participates in the proposed correspondence.

## E4. Beyond the area law

A single agreement with an area coefficient is insufficient to establish gravitational consistency.

Investigate stronger state-dependent comparisons involving relative entropy,

\[
D(\rho\|\sigma)
=
\Delta\langle K_\sigma\rangle
-
\Delta S.
\]

Study its second variation, including the Bogoliubov–Kubo–Mori metric.

Investigate whether quantum relative entropy corresponds to geometric canonical energy in an appropriate regime.

Use established holographic results as benchmarks, but do not assume a holographic dictionary in our relational models.

Compare:

- First-order quantum entropy variations.
- Modular energy variations.
- Second-order relative entropy.
- Effective action variations.
- Geometric response to matter.
- Stability of the inferred effective gravitational coupling.

The objective is a state-sensitive action–entropy correspondence, not merely agreement of classical geometric scaling.

## E5. Relate the results to gravitational thermodynamics

Investigate which ingredients of Jacobson's gravitational thermodynamics can emerge from the common microscopic model:

- Local equilibrium.
- Geometric modular flow.
- A physically calibrated temperature.
- Local causal horizons.
- Independently defined matter stress-energy.
- Universal entropy density.
- The Clausius relation.
- Entanglement equilibrium.

The entanglement first law alone does not establish these ingredients.

If a sufficiently universal Lorentzian geometry emerges, investigate whether the effective action and thermodynamic route lead to compatible gravitational equations.

The long-term target remains

\[
G_{\mu\nu}+\Lambda g_{\mu\nu}
=
8\pi G_{\mathrm{eff}}T_{\mu\nu},
\]

or a justified alternative gravitational effective theory.

Do not force agreement with general relativity if the microscopic theory predicts something different.

---

# WP5F — Spectral geometry as a secondary mathematical investigation

Preserve the promising mathematical results of the previous work packages without making them the dominant research direction.

## F1. Graded quantum spectral invariants

WP4C established that the Wills generating function

\[
\mathcal W_t(K)
=
\sum_{k=0}^d V_k(K)t^k
\]

satisfies

\[
\mathcal W_t(K\times L)
=
\mathcal W_t(K)\mathcal W_t(L).
\]

The induced composition law is

\[
V_k(K\times L)
=
\sum_{i+j=k}V_i(K)V_j(L).
\]

Investigate whether a graded invariant of quantum relational processes can naturally reproduce this structure.

Consider whether dynamically selected observable algebras, independent quantum sectors or operational composition supply an appropriate mathematical interpretation.

Establish the candidate quantum composition law, preorder, normalization and positivity conditions before assigning geometric meanings.

Do not assume that Cartesian products of convex bodies automatically represent tensor products of quantum resources.

## F2. State sensitivity

WP4 established that restriction-invariant bipartite spectral quantities cannot distinguish normalized quantum states belonging to the same invertible local filtering orbit.

Consequently, existing Strassen spectral data cannot reproduce general physical entanglement entropy.

Investigate whether an augmented invariant containing modular or operational information can retain useful spectral composition properties while remaining sensitive to amplitudes, probabilities and interference.

Consider whether the original tensor spectrum represents only a combinatorial or algebraic sector of a richer state-sensitive theory.

## F3. Relationship to induced gravity

Investigate whether graded intrinsic-volume quantities and heat-kernel curvature coefficients can be understood as distinct invariants of the same underlying quantum relational structure.

Do not conflate the asymptotic spectrum of tensors with the eigenvalue spectrum of a physical operator.

A shared appearance of classical geometric invariants is not by itself evidence of a deeper quantum correspondence.

If no natural quantum extension emerges, retain the existing spectral Regge identities as useful mathematical representations and explicitly deprioritize their role in the microscopic gravitational theory.

---

# WP5G — Integrated synthesis and foundational selection

## G1. Identify the most successful microscopic model

The previous work packages explored multiple independent frameworks. WP5 should attempt to integrate the surviving mechanisms into at least one explicit common model.

The ideal model should provide:

- Quantum states and admissible transformations.
- Dynamically selected observable algebras.
- Operationally meaningful algebraic relationships.
- Noncommutative protected quantum sectors.
- Modular structures.
- Effective causal and collective dynamics.
- State-sensitive replica quantities.
- A justified route toward an effective geometric action.

Do not claim that a single model realizes the complete programme if different steps were demonstrated using unrelated examples.

Benchmarks from separate theories remain useful, but the main research objective is to determine whether the mechanisms coexist.

## G2. Investigate compatibility and possible tensions

In particular, investigate whether:

- Decoherence selects classical records while destroying the quantum correlations needed for modular reconstruction.
- Strong dynamical stability freezes degrees of freedom necessary for propagation.
- Quantum error correction preserves quantum information while obscuring operational accessibility.
- Exact recoverability and generic thermalization coexist in appropriate sectors.
- Modular compatibility survives realistic perturbations.
- Induced gravitational dynamics respects the selected relational structures.
- The different quantum sectors acquire a common effective spacetime geometry.

These may be essential physical constraints rather than technical inconveniences.

A viable theory must balance information preservation, nontrivial quantum dynamics, classical accessibility and relativistic causal structure.

## G3. Reassess the fundamental quantum relational structure

Determine whether the proposed structure

\[
\mathfrak Q=
(\mathcal A,\omega,\mathcal T,\circ;
\mathscr R,\mathscr I)
\]

can now be reduced to

\[
\mathfrak Q_0=
(\mathcal A,\omega,\mathcal T,\circ),
\]

with \(\mathscr R\) and \(\mathscr I\) derived through physically motivated dynamical selection.

If not, identify which additional structures remain indispensable.

Investigate whether even the admissible transformation family \(\mathcal T\) can be selected through more primitive physical consistency principles.

Avoid an infinite regress in which every proposed selection mechanism merely relocates the desired structure into a new assumed input.

The central question remains whether the geometry is genuinely emergent or encoded in the operational framework.

## G4. Revise the foundational axioms

Produce an updated proposed axiom system.

For every axiom, specify:

- Its physical motivation.
- Its mathematical formulation.
- Its relationship to the other axioms.
- Which previous negative results constrain it.
- Which structures follow from it.
- Which geometric or temporal properties it implicitly assumes.
- Whether it can be relaxed or derived.

Do not claim logical minimality unless it is demonstrated.

Determine whether generalized einselection is:

1. A fundamental physical principle.
2. An emergent property of more primitive quantum dynamics.
3. A useful effective selection mechanism.
4. Insufficient for the foundational task.

The result should follow from the investigation rather than be decided in advance.

---

# 3. Decisive research milestones

## M1 — Noncommutative subsystem selection

Demonstrate a mathematically meaningful selection mechanism producing nontrivial stable or recoverable observable algebras without a privileged spatial decomposition.

## M2 — Operational relational reconstruction

Derive meaningful relationships between selected algebras through independently defined stability, information accessibility, recoverability or signalling.

## M3 — Modular compatibility

Determine whether the selected algebraic relationships approach nontrivial modular inclusion or intersection structures under a controlled limit.

This is the strongest test of the pointer-algebra hypothesis.

## M4 — Common effective geometry

Investigate whether modular generators, collective excitations and operational causal relationships define compatible Lorentzian geometric structures.

## M5 — Quantum-induced curvature action

Obtain a justified effective fluctuation operator and investigate whether its quantum effective action contains an appropriate curvature contribution.

## M6 — Microscopic replica consistency

Calculate effective-action and entropy variations from the same regulated quantum theory.

Investigate whether their geometric contributions and gravitational coupling agree.

## M7 — Integrated foundational model

Identify a single microscopic model combining as many of the preceding milestones as possible, with every remaining assumption explicitly identified.

A rigorous obstruction to any milestone is a valuable result.

---

# 4. Methodological requirements

For every substantial result, distinguish:

- Established literature.
- Independently verified theorem.
- Original mathematical proof.
- Proof sketch.
- Numerical observation.
- Conjecture.
- Physical interpretation.
- Explicit assumption.

Maintain the distinction between:

- Reconstruction and genuine emergence.
- Classical records and noncommutative quantum information.
- Exact and approximate observable algebras.
- Stability and absence of dynamics.
- Operational signalling and computational dependency.
- Modular time and calibrated physical time.
- Affine symmetry and full Lorentzian spacetime.
- Geometric curvature identities and physical gravitational actions.
- Geometric replica entropy and microscopic quantum entropy.
- Induced curvature terms and emergent gravitational dynamics.

Use positive and negative controls.

Audit inherited claims before relying on them.

Report uncertainties, finite-size limitations and regulator dependence.

Do not optimize a model against the desired geometric outcome and then use the same outcome as independent evidence.

Preserve unsuccessful approaches and explain what they rule out.

Do not repeat the previous pattern of spending most of the work package on the easiest numerical framework while neglecting the foundational questions.

---

# 5. Priority and resource allocation

The highest priorities are:

1. Generalized einselection and noncommutative observable-algebra selection.
2. Operational relationships derived through Quantum Darwinism and quantum recoverability.
3. Compatibility of dynamically selected algebras with modular reconstruction.
4. A common microscopic induced-gravity and replica calculation.
5. Integration of the foundational and gravitational mechanisms.
6. Graded spectral invariants as a secondary mathematical direction.

Prioritize analytical results and small, discriminating experiments.

Use established quantum field theories as calibrated benchmarks for modular reconstruction and induced gravity.

Do not spend substantial resources searching arbitrary hypergraph rewriting rules or extending fixed XXZ simulations unless a clearly identified theoretical question requires them.

The programme is no longer primarily about Wolfram-type computational substrates. It is about physically motivated quantum relational structures.

---

# 6. Expected deliverables

Produce:

**`WP5A_generalized_einselection_pointer_algebras.md`**

Mathematical foundations, stable and recoverable algebras, subsystem-selection principles and precise no-go results.

**`WP5B_quantum_darwinism_relational_structure.md`**

Operational accessibility, redundant records, quantum recoverability, relational reconstruction and comparative experiments.

**`WP5C_dynamical_algebras_modular_spacetime.md`**

Modular compatibility of selected algebras, controlled scaling limits, symmetry reconstruction and outstanding mathematical obstructions.

**`WP5D_quantum_relational_induced_gravity.md`**

Effective dynamical operators, quantum fluctuation measures, heat-kernel expansions, induced curvature terms and physical limitations.

**`WP5E_microscopic_replica_gravitational_thermodynamics.md`**

Common microscopic replica constructions, action–entropy comparisons, relative entropy and gravitational coupling.

**`WP5F_graded_spectral_invariants.md`**

Candidate graded spectral structures, composition laws, state sensitivity and their possible relationship to induced gravity.

**`WP5G_integrated_foundational_synthesis.md`**

Unified candidate microscopic model, revised foundational axioms, consistency milestones and subsequent research priorities.

Store reproducible scripts, numerical data, figures, symbolic calculations and regression tests in `experiment5/`.

Maintain an updated research log and interim results document throughout the investigation so that work can be resumed without repeating completed investigations.

The final executive summary should contain:

1. The strongest candidate subsystem-selection principle.
2. Whether pointer algebras emerge without a prescribed system-environment decomposition.
3. Whether operational relationships are independently derived.
4. Whether noncommutative quantum information survives the selection process.
5. Whether modular compatibility emerges naturally.
6. The status of Lorentzian spacetime reconstruction.
7. The strongest induced-gravity and replica results.
8. The relationship between spectral geometry and the common microscopic theory.
9. The strongest negative results and remaining assumptions.
10. The most promising integrated microscopic model and a justified recommendation for WP6.

---

# 7. Central research questions

**Q1.** Can physically accessible observable algebras be dynamically selected through a noncommutative generalization of einselection?

**Q2.** Can Quantum Darwinism, quantum error correction and recoverability explain the relationships between emergent quantum subsystems without presupposing spatial locality?

**Q3.** Do the selected algebraic relationships naturally produce the modular inclusions and intersections needed for Lorentzian spacetime reconstruction?

**Q4.** Can the same quantum relational dynamics generate effective operators whose fluctuations induce gravitational curvature terms?

**Q5.** Can geometric actions and quantum replica entropy arise from the same microscopic measure, with a common renormalized gravitational coupling?

**Q6.** Is the existing asymptotic spectrum of tensors an essential ingredient of this theory, an auxiliary mathematical invariant, or a restricted sector of a richer quantum spectral structure?

**Q7.** Can the quantum relational theory explain both the emergence of classical objective records and the emergence of spacetime locality through a common selection mechanism?

---

# 8. Guiding hypothesis

The fundamental structure of reality may not consist of objects situated in space and evolving in time.

Instead, physically meaningful objects, subsystems and observable relationships may be dynamically selected from a more fundamental quantum relational structure.

Stable classical information may give rise to objective records, protected quantum information may define accessible noncommutative algebras, and their modular relationships may provide the algebraic foundations of spacetime.

Gravitational dynamics may then emerge through the collective quantum fluctuations and thermodynamic properties of those same structures.

The objective of WP5 is to determine whether this proposed connection is mathematically and physically viable.

**Quantum relations are the starting point. Subsystems, locality, classical reality, spacetime and gravity are the structures to be explained.**