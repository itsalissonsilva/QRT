# WP-S2 — Geometry, Multipartite Structure and Variational Principles in the Asymptotic Spectrum of Tensors

## A return to Strassen's formalism as a possible foundation for quantum relational geometry and gravitation

# 1. Research mandate

Continue the research programme *From the Asymptotic Spectrum of Tensors to Emergent Spacetime* through a dedicated mathematical investigation of Strassen's asymptotic spectrum.

WP-S2 should proceed independently of WP11, while maintaining compatibility with the complete quantum relational framework developed in WP1–WP11.

The original motivation for the research programme was the discovery that compatible spectral price systems encode Euclidean geometry.

Subsequent work established several important limitations of identifying individual spectral evaluations directly with physical distances, times, entropies and gravitational actions.

However, these limitations do not exhaust the mathematical potential of the asymptotic spectrum.

Our investigations have concentrated heavily on flattening ranks, bipartite Rényi quantities, operational influence and geometric cut averages.

The genuinely multipartite structure of the spectrum, the classification of compatible spectral points, the geometry of the spectrum itself and its underlying variational principles remain substantially unexplored.

**The principal objective of WP-S2 is to determine whether the asymptotic spectrum, considered as a complete mathematical structure rather than a collection of individual resource monotones, provides a deeper foundation for emergent geometry and gravitational dynamics.**

Investigate the possibility that physical geometry arises through the selection, compatibility, collective behavior and equilibrium of spectral relationships.

Do not assume that spectral geometry is merely auxiliary to operational quantum geometry.

Equally, do not assume that the original spectrum necessarily contains sufficient information to reconstruct physical spacetime.

Establish which possibilities survive rigorous mathematical analysis.

---

# 2. Recover the original mathematical programme

Read the original preprint:

**Euclidean Geometry in the Asymptotic Spectrum of Tensors**

Read the primary sources on:

- Strassen's asymptotic spectrum of tensors.
- Asymptotic restriction and asymptotic rank.
- Christandl–Vrana–Zuiddam quantum functionals.
- Support functionals.
- Entanglement polytopes and tensor scaling.
- Jensen–Vrana asymptotic LOCC transformations.
- Perry–Vrana–Werner asymptotic relative submajorization.
- Abstract preordered semirings and spectral extension theorems.
- Asymptotic spectra involving degenerations, catalytic transformations and approximate conversion.

Recover the relevant results from WP1–WP11 and the original WP-S investigation.

Particularly:

- `WP1_Experiment1_report.md`
- `WP2_comparative_report.md`
- `WP3B_spectral_actions_discrete_gravity.md`
- `WP4C_spectral_invariants_geometric_gravity.md`
- `WP5F_graded_spectral_invariants.md`
- The complete WP-S mathematical reports.
- `WP8_relational_resource_spectrum.md`
- `WP9A_exact_spectral_correspondence.md`
- `WP9B_multipartite_information_structure.md`
- `WP9C_operational_cuts_and_spectral_geometry.md`
- `WP9D_spectral_regge_curvature.md`
- `WP9E_higher_intrinsic_volumes_and_gravity.md`
- The WP10 and WP11 geometric, modular and gravitational reports.

Use these documents as the research baseline.

Do not unnecessarily reproduce established results.

Identify mathematical questions that were abandoned or deprioritized before being thoroughly resolved.

---

# WP-S2A — Reassess the original Strassen obstructions

## A1. Recover the complete mathematical structure

Let \(\mathcal S_k\) denote the relevant preordered tensor semiring.

A spectral point is a normalized monotone semiring homomorphism

\[
F:\mathcal S_k\longrightarrow\mathbb R_{\geq0},
\]

satisfying

\[
F(T\oplus U)=F(T)+F(U),
\]

\[
F(T\otimes U)=F(T)F(U),
\]

and

\[
T\geq U
\Longrightarrow
F(T)\geq F(U).
\]

Recover the exact assumptions under which asymptotic spectral duality holds.

Investigate the implications of treating the entire spectrum

\[
\Delta(\mathcal S_k)
\]

as the fundamental mathematical object.

In particular, distinguish:

- An individual spectral point.
- The evaluation map on the entire spectrum.
- The space of spectral points.
- Spectral restrictions to subsemirings.
- Compatible families of spectral points.
- Extremal evaluations governing resource conversion.

Determine which of these objects is most appropriate for a physical relational theory.

## A2. Revisit amplitude blindness

WP1 established that invertible local filtering can identify states with different amplitudes under ordinary tensor restriction.

For example,

\[
|\psi_\epsilon\rangle
=
\sqrt{1-\epsilon^2}|00\rangle+
\epsilon|11\rangle
\]

is restriction-equivalent to a Bell state for every nonzero \(\epsilon\) with both Schmidt coefficients nonzero.

Consequently, every ordinary Strassen spectral point assigns the same evaluation to these tensors.

WP1 also established the fixed-format analytic-trajectory supremum obstruction.

Audit the exact scope of both results.

Do not interpret the latter as a general theorem that every spectral evaluation is pointwise constant along arbitrary analytic trajectories.

Investigate whether the obstruction can be avoided through:

1. Probability-sensitive transformation preorders.
2. Unnormalized quantum states.
3. Operationally constrained local restrictions.
4. Energy or success-probability budgets.
5. Approximate asymptotic transformations.
6. Families of tensors with growing format.
7. State-dependent spectral selection based on additional operational data.
8. Spectral invariants of complete processes rather than instantaneous states.

A state-dependent selection rule cannot recover amplitude information from the restriction class alone.

Identify precisely which additional physical data are necessary.

## A3. Revisit the CAT(0) obstruction

The original compatible spectral wire metrics satisfy restrictive nonpositive-curvature conditions.

Determine the exact scope of the geometric theorem.

Investigate whether this restricts:

- Global intrinsic physical geometry.
- Local simplex geometry.
- Auxiliary configuration spaces.
- Quotient spaces.
- Spaces of observable algebras.
- Local spectral systems with nontrivial transition data.

A globally nonpositively curved spectral space may still supply auxiliary data for a curved physical quotient or a locally glued geometry.

Recover the WP2 quotient construction and determine whether it can be developed more systematically.

## A4. Revisit the homogeneity obstruction

The existing geometric prices are homogeneous of degree one:

\[
P(T;\lambda x)=\lambda P(T;x).
\]

The four-dimensional Regge action is homogeneous of degree two:

\[
\mathcal R_4(\lambda x)
=
\lambda^2\mathcal R_4(x).
\]

Thus fixed linear combinations of the original prices cannot reproduce a nonzero four-dimensional curvature functional on every scale.

Investigate whether this obstruction is avoidable without losing the defining mathematical benefits of spectral theory.

Do not treat it as a no-go theorem for all nonlinear, graded or generalized spectral constructions.

## A5. Produce an obstruction ledger

For every earlier negative result, identify:

- Exact hypotheses.
- Mathematical conclusion.
- Excluded physical interpretations.
- Surviving alternatives.
- Whether the obstruction is intrinsic to Strassen's formalism or specific to our chosen physical implementation.

The objective is to determine which original research directions genuinely failed and which were simply left unresolved.

---

# WP-S2B — Genuine multipartite quantum functionals

This is a principal mathematical priority.

## B1. Move beyond flattening ranks

WP8–WP9 established the exact operational correspondence

\[
\overline D_\alpha(J_{IJ}\|\sigma_{IJ})
=
\log\frac{d_Ie_J}{d}
+
S_{2-\alpha}(\tau_{IJ}).
\]

At \(\alpha=2\),

\[
\overline D_2
=
\log\frac{d_Ie_Jr_{IJ}}{d}.
\]

This identifies an operational influence quantity with a genuine Strassen flattening-rank point.

However, flattening ranks represent only a restricted class of spectral points.

Investigate the genuinely multipartite information present in the rest of the known spectrum.

## B2. Quantum functionals and entanglement polytopes

Study the Christandl–Vrana–Zuiddam quantum functionals, schematically represented by

\[
\log_2F^\theta(T)
=
\sup_{\psi\in\overline{\mathcal O(T)}}
\sum_i\theta_iS(\rho_i^\psi),
\]

where the normalized orbit closure and the allowed weight distributions must be defined precisely.

Recover the exact theorem statements and distinguish:

- Upper and lower quantum functionals.
- Functionals indexed by individual parties.
- Generalizations involving bipartitions.
- Functionals known to be genuine spectral points.
- Functionals whose multiplicativity or additivity remains conditional.

Do not assume that arbitrary weighted entropy optimizations define spectral points.

Investigate the interpretation of quantum functionals as support functions of suitable entropy regions associated with tensor orbit closures.

Determine what information about these entropy regions can be reconstructed from the complete family of quantum functionals.

Be precise about whether positive weight vectors determine the full region, its convex hull or only its exposed upper boundary.

## B3. Multipartite discrimination experiments

Construct a benchmark family containing:

- GHZ states.
- W states.
- Products of Bell pairs.
- Cluster states.
- Graph states.
- Hypergraph tensors.
- Absolutely maximally entangled states.
- Perfect tensors.
- Random multipartite states.
- Pure Choi tensors of structured quantum processes.

Begin with the standard GHZ/W distinction.

Both three-qubit tensors have identical flattening ranks across every bipartition, but their uniform quantum-functional evaluations differ:

\[
F_{\mathrm{GHZ}}^\theta=2,
\]

\[
F_{\mathrm W}^\theta
=
2^{H_2(1/3)}
\approx1.890.
\]

Verify these values and their hypotheses.

Then investigate stronger examples in which:

1. All flattening ranks coincide.
2. All relevant fixed-state bipartite entropies coincide or nearly coincide.
3. Genuine multipartite spectral functionals nevertheless distinguish the tensors.

Determine which physical information these additional functionals capture.

Do not assume that every distinction between tensor orbit closures has an operational geometric interpretation.

## B4. Multipartite process spectra

Apply genuine multipartite quantum functionals to the Choi tensors of quantum processes.

Investigate whether they distinguish:

- Pairwise transmission from collective transmission.
- Classical sharing from coherent quantum sharing.
- GHZ-like and W-like information structures.
- Scrambling from structured multipartite propagation.
- Local dynamics from globally mixed dynamics.
- Quantum error-correcting encodings.
- Different physical realizations of the same pairwise influence geometry.

Compare these functionals against the established operator-support decomposition,

\[
\chi_{\mathrm{gen}}(I\to J)
=
\sum_{S:S\cap I\neq\varnothing}w_{S|J}.
\]

Determine whether quantum functionals contain information not captured by the complete positive support-weight hierarchy.

Seek exact inequalities or correspondence theorems.

If possible, identify a genuinely multipartite analogue of the WP9 Petz–Jensen–Vrana identity.

If no exact counterpart exists, characterize the mathematical obstruction rather than replacing it with an empirical correlation.

## B5. Can standard quantum functionals reproduce geometric prices?

Explicitly investigate whether the standard party-weighted quantum functionals can realize the original Euclidean wire and shared-label prices.

For a padded binary shared label \(\Delta_{\{i,j\}}(q)\), verify whether

\[
\log_q F^\theta(\Delta_{\{i,j\}}(q))
=
\theta_i+\theta_j
\]

under the standard singleton-weight definition.

If so, these functionals produce an additive star-type binary price system, which cannot reproduce generic Euclidean distance configurations.

Determine the consequences.

Investigate whether generalized quantum functionals involving bipartitions, more general spectral points or other constructions can overcome this limitation.

The objective is not merely to evaluate known quantum functionals, but to identify which parts of the asymptotic spectrum can support nontrivial geometry.

---

# WP-S2C — The compatible spectral extension problem

This should be the central constructive mathematical investigation of WP-S2.

## C1. Return to the original geometric theorem

For a finite Euclidean site configuration \(V\), the original compatible price theorem gives

\[
P(\Delta_S(q))
=
V_1(\operatorname{conv}S)\log_2q.
\]

Let

\[
W(V)=V_1(\operatorname{conv}V)>0.
\]

With a common normalization, a compatible spectral point on the ambient site set must satisfy

\[
F_V(\Delta_S(q))
=
q^{V_1(\operatorname{conv}S)/W(V)}
\]

for the appropriately padded shared-label tensors.

Verify the exact compatibility and normalization requirements from the original preprint.

Investigate the complete set of spectral points realizing these evaluations.

Define a candidate geometric spectral fiber,

\[
\Delta_V^{\mathrm{geom}}
=
\left\{
F\in\Delta(\mathcal S_V):
F(\Delta_S(q))
=
q^{V_1(\operatorname{conv}S)/W(V)}
\right\},
\]

with the quantification over subsets and label dimensions made explicit.

Determine:

- Existence.
- Uniqueness or nonuniqueness.
- Compactness and topology.
- Dependence on the geometric configuration.
- Behavior under site deletion and padding.
- Behavior under refinements.
- Dependence on the underlying field.

Do not assume that the original existence theorem provides an explicit or physically selected spectral point.

## C2. Recover operational spectral data

WP9 constructed a cut measure \(\mu\) and the resource valuation

\[
P_\mu(T)
=
\int\log_2r_C(T)\,d\mu(C).
\]

For shared labels,

\[
P_\mu(\Delta_S(q))
=
\mu\{C:C\text{ splits }S\}\log_2q.
\]

However, its exponential is not generally a spectral point.

For a normalized cut measure,

\[
F_\mu(T)
=
\exp\left(
\int\log r_C(T)\,d\mu(C)
\right).
\]

The direct-sum obstruction is

\[
F_\mu(T\oplus U)
\neq
F_\mu(T)+F_\mu(U).
\]

Recover the explicit rank-profile counterexample.

Investigate the equality conditions in the associated geometric-mean superadditivity inequality.

Determine whether direct-sum failure can be quantified in terms of the dispersion or incompatibility of cut-dependent resource profiles.

## C3. Do not require the extension to equal the cut average everywhere

The earlier investigation implicitly searched for a spectral point that agreed with the operational cut average on arbitrary tensors.

This requirement may have been unnecessarily strong.

The new extension problem is:

> Given physically reconstructed values on shared-label and hypergraph tensors, does there exist a genuine spectral point whose restriction to those tensors agrees with the operational geometric data?

The extension is not required to reproduce the cut average on every tensor.

Investigate the subsemiring generated by:

- Binary shared-label tensors.
- Multipartite shared-label tensors.
- Their tensor products.
- Their direct sums.

A proposed evaluation on shared-label generators determines candidate values on polynomial expressions in these generators through semiring addition and multiplication.

However, different polynomial expressions can represent the same tensor resource, and the inherited restriction preorder can impose further inequalities.

Determine when these candidate evaluations are:

1. Well defined.
2. Compatible with tensor equivalence.
3. Monotone under inherited resource transformations.
4. Extendable to the complete tensor semiring.

Study relevant spectral extension theorems and verify their hypotheses.

Do not assume that every homomorphism on a generating subset extends to the entire spectrum.

## C4. The operational extension fiber

For normalized operational prices \(p_\mu(S)\), investigate

\[
\Delta_\mu
=
\left\{
F\in\Delta(\mathcal S_V):
F(\Delta_S(q))=q^{p_\mu(S)}
\right\}.
\]

Determine conditions under which this fiber is nonempty.

In particular, investigate whether:

- The operational wall measure alone suffices.
- Euclidean mean-width compatibility is sufficient.
- Additional asymptotic restriction inequalities are required.
- Non-Euclidean cut measures can admit genuine spectral extensions.
- Curved piecewise-flat geometries require local rather than global extensions.

Use the original Euclidean existence theorem as a benchmark, not as a proof for arbitrary operational geometries.

## C5. Construct finite spectral feasibility tests

For small site sets, search for necessary compatibility inequalities using explicit tensor restrictions and asymptotic conversions.

Use configurations including:

1. A segment.
2. A triangle.
3. A quadrilateral.
4. A triangle with an interior site.
5. A regular tetrahedron.
6. An irregular tetrahedron.
7. A non-Euclidean cut metric.
8. A curved Regge edge star.

Develop a systematic hierarchy of tests based on:

- Exact tensor restrictions.
- Explicit asymptotic restriction constructions.
- Rank and subrank bounds.
- Support and quantum functional bounds.
- Graph and hypergraph conversion relations.
- Semiring polynomial consistency.

Where appropriate, formulate finite feasibility or optimization problems.

Clearly distinguish a finite necessary-condition test from proof of extendability to the complete spectrum.

Seek explicit obstruction certificates and constructive spectral extensions wherever possible.

## C6. A physical selection principle

If compatible spectral extensions are nonunique, investigate whether the quantum relational process selects one extension or a probability distribution over extensions.

Possible selection data include:

- Actual operational conversion rates.
- Success-probability exponents.
- Multipartite process invariants.
- State-dependent distinguishability.
- Dynamical stability.
- Entanglement equilibrium.
- Maximum-entropy principles.

Do not select a spectral point merely because it gives the desired geometry.

The physical selection rule must be independently justified and tested on tensors not used in its construction.

The decisive target is a noncircular map

\[
\boxed{
\mathfrak Q
\longmapsto
F_{\mathfrak Q}
\in
\Delta(\mathcal S).
}
\]

This would substantially strengthen the original connection between quantum relational theory and Strassen's formalism.

---

# WP-S2D — Geometry of the asymptotic spectrum itself

The original programme treated spectral points primarily as functions that assign prices to tensors.

Investigate whether the space of spectral points itself carries physically relevant geometry.

## D1. Spectral evaluation embedding

Consider the evaluation map

\[
\iota(T):
F\longmapsto\log F(T)
\]

on nonzero tensor resources.

Tensor multiplication becomes

\[
\iota(T\otimes U)
=
\iota(T)+\iota(U),
\]

whereas direct sum becomes

\[
\iota(T\oplus U)
=
\log\left(
e^{\iota(T)}+e^{\iota(U)}
\right).
\]

Investigate the resulting functional geometry.

Determine whether this representation naturally supplies:

- Convex structures.
- Order structures.
- Dual cones.
- Support functions.
- Logarithmic or tropical limits.
- Information-geometric structures.

Do not assume that the space of spectral points is itself convex under ordinary averaging.

The convex hull of its evaluation profiles is generally a different object.

## D2. Geometry from resource conversion

Under the appropriate Strassen hypotheses, asymptotic conversion is characterized by spectral inequalities.

Investigate whether a resource conversion distance or directed cost can be defined through ratios of spectral evaluations.

For example,

\[
D_{\mathrm{res}}(T,U)
=
\sup_F
\log\frac{F(U)}{F(T)}.
\]

Determine the conditions under which this quantity represents a conversion rate, a preorder comparison, a directed distance or a meaningful quotient metric.

Investigate symmetrized constructions such as

\[
d_{\mathrm{res}}(T,U)
=
\sup_F
|\log F(T)-\log F(U)|.
\]

Determine whether this separates asymptotic equivalence classes, is finite and respects tensor composition.

A resource-space metric is not automatically physical spacetime.

Investigate whether physical geometry can emerge as a subspace, quotient, collective sector or effective geometry of such a resource space.

## D3. Geometry of spectral selection

Suppose operational configurations select spectral points or probability measures on the spectrum.

Investigate the response of those selected spectral objects under changes in physical quantum data.

For a probability measure \(\nu\) on the spectral space, consider

\[
\Phi_\nu(T)
=
\int\log F(T)\,d\nu(F).
\]

This is a useful tensor-additive functional but does not generally exponentiate to a spectral point.

Investigate its correct physical and mathematical classification.

Possible interpretations include:

- An ensemble of resource valuations.
- An effective thermodynamic potential.
- A statistical mixture over spectral descriptions.
- A convex dual representation.
- A coarse-grained observable.

Determine whether the measure \(\nu\) can be independently selected by resource statistics, equilibrium or operational conversion.

Distinguish mathematical averaging from a physical probability measure.

## D4. Spectral phase transitions

Investigate whether the spectral point that extremizes a resource-conversion functional changes discontinuously as the underlying operational data vary.

Analyze functions such as

\[
\mathcal C(T,U)
=
\sup_F
\left[
\log F(U)-\log F(T)
\right].
\]

Study:

- Changes of maximizing spectral points.
- Nondifferentiability.
- Competing resource regimes.
- Degeneracy of optimizers.
- Stability under perturbations.
- Large-copy limits.

Determine whether these structures admit a meaningful thermodynamic interpretation.

The tensor-power asymptotic limit is not automatically a spatial or hydrodynamic continuum limit.

Investigate the additional conditions required to connect them.

---

# WP-S2E — Local spectral geometry, gluing and curvature

## E1. Local rather than global spectral systems

The CAT(0) obstruction suggests that a single global spectral wire metric may be too restrictive to describe curved physical spacetime.

Investigate a family of local spectral systems

\[
\{F_\sigma\}_{\sigma\in K},
\]

associated with simplices or operational regions.

Each local spectral system should satisfy its own compatibility requirements.

For neighboring regions \(\sigma\) and \(\sigma'\), determine the appropriate restriction relation on their common interface.

The local systems should agree on shared physical resource evaluations after the necessary geometric normalizations.

Distinguish:

- Agreement of binary wire prices.
- Agreement of shared-label prices.
- Agreement on the full overlap subsemiring.
- Agreement of physical resource conversion predictions.

The first condition does not automatically imply the last.

## E2. Local-to-global extension

Investigate whether compatible local spectral systems admit a common global extension.

Use ideas from:

- Restriction maps between spectral spaces.
- Inverse limits.
- Presheaves and sheaves.
- Local consistency and global realizability.
- Descent conditions.
- Amalgamation.

For a region \(U\), consider its associated spectral space \(\Delta_U\), together with restriction maps to smaller regions.

Determine the precise mathematical structure of these assignments.

Do not assume the existence of a sheaf or a bundle before establishing the relevant gluing axioms.

Investigate whether failure of global extension can be characterized by an explicit algebraic obstruction.

## E3. Spectral transitions and holonomy

If local spectral systems admit nontrivial transition data, investigate whether these can encode geometric curvature.

Seek a well-defined transition between neighboring local resource descriptions.

Determine whether composition around an operational loop produces a nontrivial holonomy.

A possible target is

\[
\mathcal H_\gamma
=
g_{12}g_{23}\cdots g_{n1}.
\]

However, the transition objects \(g_{ij}\) must be derived.

A spectral fiber is not automatically a vector space, and differences of spectral points do not automatically define a connection.

Construct a mathematically meaningful notion of transport before introducing curvature.

Compare any resulting holonomy with:

- Metric parallel transport.
- Regge deficit angles.
- Modular Berry holonomy.
- Physical gauge transformations.
- Operational changes of reference frames.

Investigate whether local spectral compatibility provides a natural connection to the gauge and constraint programme of WP11.

## E4. Reconnect spectral Regge curvature

Preserve the exact identity

\[
\mathcal S_3
=
\sum_TV_1(T)
-
\sum_FV_1(F)
+
\sum_eV_1(e),
\]

with

\[
2\pi\mathcal S_3
=
\sum_{e\in\mathrm{int}}l_e\epsilon_e
+
\sum_{e\in\partial K}l_e\psi_e.
\]

WP9 also established

\[
\mathcal S_\mu(K)
=
\int\chi(K_C)\,d\mu(C).
\]

Investigate whether genuine local spectral points, rather than cut averages or valuations calculated from supplied edge lengths, can independently realize the necessary simplex prices.

The strongest target is

\[
\boxed{
\text{Local spectral systems}
\longrightarrow
\text{Intrinsic Regge curvature}.
}
\]

Do not define spectral curvature by first computing all intrinsic geometric quantities and then encoding them spectrally.

Use independently reconstructed or supplied geometric quantities only as validation.

## E5. Curvature versus spectral inconsistency

Investigate whether nontrivial intrinsic curvature necessarily creates an obstruction to global spectral compatibility.

The round three-sphere and the previously studied positive- and negative-deficit edge stars provide calibration cases.

Determine whether a quantitative relationship exists between:

- Failure of global spectral extension.
- Local spectral transition data.
- Regge curvature.
- Metric holonomy.
- The global-wall obstruction.

Do not assume that every local-to-global extension obstruction represents curvature.

Topology, inconsistent resource assignments and nongeometric constraints may also prevent gluing.

Construct negative controls that separate these mechanisms.

---

# WP-S2F — Higher-degree spectral valuations and four-dimensional geometry

## F1. Revisit the second intrinsic volume

Four-dimensional Euclidean Regge curvature satisfies

\[
\mathcal S_4
=
\sum_{\sigma^4}V_2(\sigma^4)
-
\sum_{\sigma^3}V_2(\sigma^3)
+
\sum_{\sigma^2}V_2(\sigma^2).
\]

The corresponding curvature functional is

\[
2\pi\mathcal S_4
=
\sum_hA_h\epsilon_h
+
\text{boundary terms}.
\]

The original compatible spectral prices realize \(V_1\), but not directly \(V_2\).

Investigate whether the asymptotic spectrum possesses a natural extension capable of encoding higher intrinsic volumes.

## F2. Products and mixed valuations

Study constructions involving:

- Products of spectral prices.
- Mixed valuations.
- Polarization.
- Joint distributions over cuts.
- Tensor products of geometric resource systems.
- Higher-codimension sections.
- Mixed volumes and mixed intrinsic volumes.

The degree-two homogeneity requirement can be met trivially by squaring a degree-one price.

But this does not establish the correct area valuation, composition law or physical interpretation.

Seek a mathematically nontrivial construction satisfying independently justified requirements.

## F3. Graded semiring structures

Recover the previous investigation of the Wills generating function,

\[
W_t(K)=\sum_{j=0}^{D}V_j(K)t^j,
\]

and its composition properties under Cartesian products.

Investigate whether a graded extension of spectral theory could provide an analogous construction.

Possible mathematical frameworks include:

- Graded semirings.
- Formal power series.
- Polynomial-valued monotones.
- Generating functions.
- Valuations with convolution composition.
- Positive ordered algebras.
- Derivatives of spectral homomorphisms.
- Higher-order tangent structures on spectral spaces.

For example, suppose a differentiable family \(F_t\) consists of spectral points. Investigate whether derivatives at a reference value define meaningful graded invariants.

Differentiating multiplicativity gives

\[
\partial_t F_t(T\otimes U)
=
(\partial_tF_t(T))F_t(U)
+
F_t(T)(\partial_tF_t(U)).
\]

Higher derivatives obey corresponding convolution identities.

Determine whether such identities provide a natural grading or merely an algebraic analogy.

Investigate positivity, monotonicity, geometric homogeneity and normalization separately.

## F4. Recover modular moments

WP5 introduced

\[
\mathcal M_a(t)
=
\operatorname{Tr}a^{1-t}.
\]

Its coefficients encode moments of the modular energy,

\[
c_k(a)
=
\frac1{k!}
\operatorname{Tr}
a(-\log a)^k.
\]

The generating function has useful composition properties, but its coefficients are not individually monotone under the earlier resource preorder.

Investigate whether a suitable change of mathematical object, preorder or grading resolves this obstruction.

Combine this with the exact relative modular representation of Petz quantities:

\[
Q_\alpha^{\mathrm P}(\rho\|\sigma)
=
\int
\lambda^{1-\alpha}
\,d\mu_{\rho,\sigma}(\lambda).
\]

Determine whether modular spectral moments provide a physically meaningful higher-order extension of the original tensor spectrum.

Do not identify modular Taylor coefficients with geometric areas merely because both satisfy graded composition laws.

## F5. The missing affine information

WP9 established that individual cut sign patterns do not determine codimension-two section incidence.

Investigate whether genuine multipartite spectral information can supply the missing affine data.

Possible candidates include:

- Entanglement-polytope geometry.
- Joint spectral evaluations.
- Multipartite moment-map data.
- Quantum functionals of grouped tensor configurations.
- Higher-order relational response.

Determine whether these quantities distinguish configurations with identical lower-order cut data but different higher-codimension geometry.

If additional affine information remains necessary, characterize it explicitly.

## F6. Target theorem

Seek a construction of a physically motivated degree-two spectral valuation

\[
P^{(2)}_{\mathfrak Q}(\sigma)
\]

that independently reproduces

\[
V_2(\sigma).
\]

The strongest result would connect this valuation to a generalized asymptotic resource structure with a rigorous composition law.

An ordinary geometric area reconstructed from already known edge lengths is a valid baseline, but does not pass the stronger spectral-construction gate.

---

# WP-S2G — Spectral variational principles and entanglement equilibrium

This is the principal potential connection to gravitational dynamics.

## G1. Revisit the variational character of Strassen's theory

Asymptotic resource convertibility is governed by optimization over spectral points.

Quantum functionals themselves involve entropy maximization over orbit closures.

Investigate whether these two variational structures can be combined into a coherent physical equilibrium principle.

Consider the schematic expressions

\[
\mathcal C(T,U)
=
\sup_{F\in\Delta(\mathcal S)}
\log\frac{F(U)}{F(T)},
\]

and

\[
\log F^\theta(T)
=
\sup_{\psi\in\overline{\mathcal O(T)}}
\sum_i\theta_iS(\rho_i^\psi).
\]

Determine:

- The natural optimization variables.
- The underlying constraints.
- The dual variables.
- The meaning of stationary points.
- The possibility of thermodynamic interpretations.
- The response to physical state perturbations.

Distinguish true equilibrium of microscopic quantum matter from an optimization over asymptotically accessible resource configurations.

## G2. Spectral prices as collective thermodynamic potentials

Revisit the earlier free-energy interpretation of logarithmic spectral prices.

For

\[
P(T)=W\log_2F(T),
\]

direct-sum additivity gives

\[
2^{P(T\oplus U)/W}
=
2^{P(T)/W}
+
2^{P(U)/W}.
\]

This resembles a partition function over alternatives.

Investigate whether a physically justified ensemble or statistical interpretation exists.

Determine:

- Whether \(F\) can represent an effective partition function.
- Whether logarithmic prices admit a genuine free-energy interpretation.
- What plays the role of temperature.
- What determines the weighting of configurations.
- Whether energy, entropy and resource prices have consistent units.
- Whether an equilibrium principle follows from a microscopic measure.

The positive log-sum-exp identity alone does not establish statistical mechanics or a physical path integral.

Investigate whether the hydrodynamic limit supplies the missing physical interpretation.

## G3. Recover Jacobson's entanglement-equilibrium principle

Read Jacobson's:

**Entanglement Equilibrium and the Einstein Equation**, arXiv:1505.04753.

Also revisit:

**Thermodynamics of Spacetime: The Einstein Equation of State**, arXiv:gr-qc/9504004.

For a small spatial geodesic ball, the central equilibrium condition is

\[
\left.
\delta S_{\mathrm{total}}
\right|_V=0,
\]

with

\[
\delta S_{\mathrm{total}}
=
\eta\,\delta A+
\delta S_{\mathrm{IR}}.
\]

For conformal matter, the modular Hamiltonian provides

\[
\delta S_{\mathrm{IR}}
=
\delta\langle K_B\rangle.
\]

In four spacetime dimensions, relative to a flat reference and under the appropriate small-ball assumptions,

\[
\left.\delta A\right|_V
=
-\frac{4\pi\ell^4}{15}G_{00},
\]

while

\[
\delta S_{\mathrm{IR}}
=
\frac{2\pi}{\hbar}
\frac{4\pi\ell^4}{15}
\delta\langle T_{00}\rangle.
\]

The equilibrium condition yields the local Einstein equation under the remaining geometric, entropy and conservation assumptions.

Reproduce this derivation carefully.

Identify the additional conjecture needed for nonconformal matter.

Do not treat entanglement equilibrium as a theorem of generic quantum mechanics.

## G4. Can spectral equilibrium imply entanglement equilibrium?

Investigate whether an appropriate spectral equilibrium condition can yield

\[
\boxed{
\left.
\delta\left[
S_{\mathrm{spectral}}
+
S_{\mathrm{matter}}
\right]
\right|_{V_{\mathrm{op}}}
=0.
}
\]

The geometric entropy term must emerge from a well-defined spectral construction.

The matter term should arise independently from the quantum state and its modular response.

The fixed operational volume must have an independently justified definition.

Investigate whether the spectral functional is:

- An ordinary Strassen evaluation.
- A quantum functional.
- A probability-sensitive resource monotone.
- A collective spectral potential.
- A generalized entropy.
- A functional of an ensemble of compatible spectral points.

Determine whether any such construction possesses the required physical variation.

Pay particular attention to the amplitude-blindness obstruction.

A restriction-invariant spectral point is constant under invertible local filtering, whereas ordinary entanglement entropy need not be.

A successful theory must explain how state-sensitive entropy variations coexist with the underlying resource-spectrum structure.

## G5. Fixed volume as a spectral constraint

Investigate whether a physically meaningful volume constraint can emerge from the composition of spectral relationships.

Possible constructions include:

- Independent site or algebra densities.
- Higher intrinsic volumes.
- Operational volume measures.
- Quantum information-access capacities.
- Spectral density-of-states measures.
- Collective thermodynamic variables.

Do not define volume by the same entropy functional being extremized unless an independent argument establishes the equivalence.

Jacobson's fixed-volume condition is essential.

An arbitrary spectral normalization is not automatically a physical volume constraint.

## G6. Derive the small-ball variation independently

If a candidate spectral geometric entropy is obtained, investigate its variation for small operational regions.

The desired relation is

\[
\left.
\delta S_{\mathrm{spectral}}
\right|_{V_{\mathrm{op}}}
=
-\eta
\frac{4\pi\ell^4}{15}
G_{\mu\nu}u^\mu u^\nu
+
o(\ell^4).
\]

The curvature and area contributions must be independently identified.

Do not insert the known area-deficit formula into the definition of spectral entropy and then claim a spectral derivation of Einstein dynamics.

If this result can be paired with a separately derived modular matter contribution, investigate the resulting gravitational equation.

## G7. Determine the status of the equilibrium principle

Distinguish three possible outcomes:

1. The equilibrium condition follows from asymptotic spectral duality and microscopic quantum dynamics.
2. The equilibrium condition is an additional physical principle, but is mathematically compatible with the spectral framework.
3. The proposed spectral equilibrium is incompatible with the required quantum or geometric variations.

A conditional spectral version of Jacobson's argument would still be valuable.

The strongest achievement would be a derivation of the equilibrium principle itself, rather than another derivation of Einstein's equations after assuming it.

---

# WP-S2H — Reconnect holography, hydrodynamics and modular symmetry

## H1. Van Raamsdonk and genuinely multipartite entanglement

Return to the original entanglement-connectivity hypothesis.

WP1–WP2 found that pairwise mutual information is generally insufficient to reconstruct geometry.

Investigate whether genuine multipartite spectral information improves this situation.

Compare geometry inferred from:

- Pairwise mutual information.
- Conditional mutual information.
- Complete regional entropy data.
- Flattening ranks.
- Multipartite quantum functionals.
- Operational information-flow spectra.

Determine whether higher-order spectral information resolves degeneracies present in the simpler measures.

Use structured quantum states with independently known geometric or tensor-network interpretations.

Do not infer holographic geometry solely because an entropy vector admits a graph-cut approximation.

## H2. Revisit the Ryu–Takayanagi consistency test

The original programme proposed the Ryu–Takayanagi relation as a stringent test of emergent geometry.

Investigate whether the richer spectral framework can define:

- Boundary regions.
- A bulk or effective interior geometry.
- Candidate extremal surfaces.
- Independent geometric area.
- Appropriate quantum entropy.

The target is

\[
S(A)
=
\frac{\operatorname{Area}(\gamma_A)}{4G}
\]

in a regime where an RT-like relation is physically justified.

Do not equate a tensor-network min-cut with an independently reconstructed physical area.

Use known holographic tensor networks as calibrations, while clearly distinguishing supplied holographic structure from its emergence.

## H3. Recover the hydrodynamic interpretation

WP2 identified a potentially important analogy between:

- Asymptotic tensor powers.
- Entropy-maximizing quantum functionals.
- Thermodynamic potentials.
- Hydrodynamic collective limits.

Investigate whether a controlled joint large-copy and continuum limit can connect these structures.

Determine whether conserved quantities, slow modes or protected observable sectors select effective spectral descriptions.

Study whether coarse-grained dynamics induces evolution of a probability measure over spectral configurations.

If a hydrodynamic description emerges, identify:

- Collective variables.
- Conservation laws.
- Constitutive relations.
- Physical entropy.
- Dissipation.
- Equilibrium conditions.
- Characteristic geometry.

Do not confuse independent-copy scaling with a spatial continuum limit.

## H4. Spectral and modular geometry

Investigate whether genuine multipartite quantum functionals provide more modular information than the scalar relative modular moments established in WP10.

Possible directions include:

- Families of operational dichotomies.
- Modular tomography.
- Modular inclusion data.
- Relative modular cocycles.
- Entanglement-polytopic constraints on regional modular spectra.
- Algebraic reconstruction from collective spectral observables.

Determine whether additional spectral information constrains the modular symmetry required for relativistic spacetime.

Do not claim that knowledge of the complete Schmidt spectrum determines modular automorphisms or a regional observable net.

---

# WP-S2I — Integration with the complete quantum relational framework

## I1. Recover a physically meaningful spectral functor

The existing quantum relational object is

\[
\mathfrak Q=
(\mathcal A,\omega,\mathcal T,\circ;
\mathscr R,\mathscr I).
\]

Investigate whether it admits a map into the tensor resource category and its asymptotic spectral representations.

The map should preserve the appropriate aspects of:

- Independent composition.
- Operational equivalence.
- Admissible transformations.
- Resource restriction.
- Gauge invariance.
- Physical constraints.
- Coherent alternatives.
- Statistical alternatives.

Sequential composition is not automatically the multiplicative operation of the Strassen semiring.

Recover the WP-S obstruction to a universal ordered semiring of quantum processes.

Investigate whether an appropriately enriched category, multiple compatible spectral representations or a restricted physical process semiring provides a better solution.

## I2. Connect to WP11's constraint programme

Investigate whether spectral compatibility itself can generate a nontrivial consistency condition on physical relational transformations.

Possible connections include:

- Invariance under changes of representation.
- Local-to-global compatibility.
- Operational gauge equivalence.
- Redundant spectral descriptions.
- Constraints on admissible resource transformations.

The desired physical target is a relation between spectral compatibility and gravitational gauge structure.

However, internal resource equivalence is not automatically a spacetime gauge symmetry.

The emergence of a hypersurface-deformation algebra remains a separate requirement.

Where a constraint interpretation is obtained, compare it with WP11's independently reconstructed structure functions.

## I3. Identify the indispensable role of Strassen theory

The current quantum relational framework can reconstruct operational propagation geometry without using the full Strassen spectrum.

WP-S2 must address whether the original formalism supplies a genuinely indispensable mathematical or physical contribution.

Determine whether the full asymptotic spectrum:

- Produces geometric quantities unavailable from ordinary information theory.
- Selects physical relationships.
- Determines constraints on geometric configurations.
- Supplies a variational principle.
- Generates higher-degree curvature invariants.
- Provides independent gravitational predictions.

If the spectrum remains auxiliary, establish that conclusion explicitly.

Do not retain it as a fundamental ingredient merely because it motivated the original research programme.

---

# 3. Research priorities and resource allocation

WP-S2 should remain primarily mathematical.

Recommended allocation:

- 10%: audit and recovery of the original formalism.
- 25%: genuinely multipartite quantum functionals.
- 25%: compatible spectral extension and physical selection.
- 15%: geometry of spectral spaces and local spectral compatibility.
- 10%: higher-degree valuations.
- 15%: variational principles, entanglement equilibrium and integration.

The percentages are indicative.

The two highest priorities are:

**Priority I:** construct or characterize genuine spectral points compatible with independently obtained operational geometric data.

**Priority II:** determine whether genuinely multipartite quantum functionals provide new geometric information or a meaningful equilibrium principle.

Do not redirect the work package toward another conventional harmonic-lattice induced-gravity calculation.

WP11 already investigates the gravitational constraint and effective-action routes.

---

# 4. Decision gates

## Gate 1 — Recovery of the original formalism

Obtain a precise classification of the earlier obstructions and surviving mathematical possibilities.

## Gate 2 — Multipartite spectral information

Demonstrate that genuine multipartite spectral points provide meaningful information beyond flattening ranks and the previously studied operational cut data.

## Gate 3 — Compatible spectral extensions

Establish a nontrivial existence, classification or obstruction theorem for spectral extensions of operational geometric valuations.

A geometric average of ranks is insufficient.

## Gate 4 — Physical spectral selection

Identify an independently justified mechanism selecting a spectral point, spectral fiber or ensemble of spectral points from quantum relational data.

## Gate 5 — Intrinsic spectral geometry

Obtain a nontrivial geometric construction on or from spectral spaces, with a justified relation to physical operational geometry.

## Gate 6 — Local spectral curvature

Establish a connection between local spectral systems, their compatibility or transition data, and independently characterized curvature.

## Gate 7 — Higher-degree geometry

Obtain a genuinely spectral construction of a degree-two valuation relevant to four-dimensional curvature, or a rigorous obstruction identifying the missing data.

## Gate 8 — Spectral equilibrium

Develop a physically meaningful variational principle connecting asymptotic resource theory and entanglement equilibrium.

## Gate 9 — Gravitational relevance

Determine whether the resulting spectral framework supplies a new ingredient for gravitational dynamics beyond what has already been obtained through ordinary operational metric reconstruction.

Failure at a later gate must not invalidate independently established earlier results.

---

# 5. Levels of scientific success

## Level I — Beyond flattening ranks

A systematic multipartite spectral investigation establishes new distinctions and mathematical relationships.

## Level II — Genuine compatible spectral geometry

Operational geometric data admit rigorously characterized extensions to genuine spectral points.

## Level III — Physical selection of spectral geometry

Quantum relational dynamics or a justified physical principle selects compatible spectral descriptions.

## Level IV — Intrinsic geometry of spectral relationships

Local spectral structures or the geometry of the spectrum itself yield nontrivial metric or curvature information.

## Level V — Higher-dimensional spectral curvature

A mathematically justified higher-degree spectral construction reproduces the geometric quantities needed for four-dimensional curvature.

## Level VI — Spectral thermodynamics

The asymptotic spectrum supports a physically meaningful collective equilibrium principle.

## Level VII — Spectral gravitational dynamics

The spectral equilibrium principle or related variational construction supplies a defensible route to gravitational field equations, compatible with the modular and constrained quantum relational framework.

WP-S2 should prioritize Levels II–IV and pursue Levels V–VII wherever the mathematics permits.

Report the highest level actually achieved.

---

# 6. Methodological requirements

Maintain the following distinctions:

- Ordinary tensor restriction versus probability-sensitive transformations.
- Individual spectral points versus the complete spectrum.
- Flattening ranks versus genuine multipartite quantum functionals.
- Genuine spectral homomorphisms versus geometric averages.
- Compatibility on generators versus compatibility on a complete subsemiring.
- Mathematical existence versus constructive evaluation.
- Spectral equivalence versus physical gauge equivalence.
- Global spectral geometry versus local geometric gluing.
- Geometry of resource space versus physical spacetime geometry.
- Resource optimization versus thermodynamic equilibrium.
- Tensor-copy asymptotics versus spatial continuum limits.
- Entropy maximization over orbit closures versus vacuum entanglement equilibrium.
- A spectral representation of curvature versus a physical gravitational action.
- Conditional gravitational field equations versus a microscopic derivation.

For every proposed theorem:

1. State the precise hypotheses.
2. Identify the mathematical objects and their operations.
3. Verify monotonicity and composition laws.
4. Establish the domain of validity.
5. Include counterexamples and negative controls.
6. Distinguish established literature from original results.
7. Avoid claiming historical novelty without a primary-source audit.

Prioritize proofs, exact constructions and small decisive computational examples.

Do not substitute numerical curve fitting for a spectral extension theorem.

---

# 7. Deliverables

Create the directory:

`WP-S2_full_asymptotic_spectrum_and_spectral_equilibrium/`

Preserve all previous work packages.

## Mathematical reports

### `WPS2A_strassen_obstructions_and_surviving_directions.md`

Precise reassessment of the original mathematical obstructions.

### `WPS2B_multipartite_quantum_functionals.md`

Quantum functionals, entanglement polytopes, multipartite process spectra and genuinely multipartite discrimination.

### `WPS2C_compatible_spectral_extensions.md`

The operational extension problem, geometric spectral fibers, existence conditions, examples and obstruction certificates.

### `WPS2D_geometry_of_the_asymptotic_spectrum.md`

Spectral evaluation spaces, resource metrics, convex structures and selection mechanisms.

### `WPS2E_local_spectral_geometry_and_curvature.md`

Local spectral compatibility, gluing, transition data, holonomy and Regge curvature.

### `WPS2F_graded_spectral_geometry_and_V2.md`

Higher-degree valuations, graded composition, modular moments and four-dimensional geometry.

### `WPS2G_spectral_equilibrium_and_gravity.md`

Spectral variational principles, thermodynamic interpretations and Jacobson's entanglement-equilibrium construction.

### `WPS2H_holography_hydrodynamics_and_modular_geometry.md`

Connections to the original physical motivations.

### `WPS2_final_synthesis.md`

The strongest surviving mathematical framework, theorem dependencies, physical implications and research recommendations.

## Additional deliverables

Maintain:

- A complete literature-verification ledger.
- A theorem and dependency ledger.
- A research log.
- Symbolic calculations.
- Reproducible computational experiments.
- Explicit counterexamples.
- Mathematical benchmark datasets.
- Publication-quality figures.
- Reproduction instructions.

## Manuscript

If sufficiently substantive new results are obtained, produce a focused mathematical manuscript.

Possible title:

**Beyond Flattening Ranks: Compatible Spectral Geometry and Variational Principles in Quantum Relational Theory**

If the main achievement is a spectral extension theorem, narrow the manuscript around that result.

If a defensible connection to entanglement equilibrium emerges, consider:

**Asymptotic Tensor Spectra, Geometric Compatibility and Quantum Entanglement Equilibrium**

Do not produce another broad manuscript consisting primarily of known mathematical identities and disconnected physical benchmarks.

The paper should be organized around its strongest genuinely new theorem or constructive mechanism.

Do not submit or contact journals without explicit researcher approval.

---

# 8. Final scientific questions

WP-S2 must answer the following.

**Q1.** Which original obstructions are intrinsic to Strassen's formalism, and which depend on our earlier physical interpretations?

**Q2.** What genuinely multipartite information is contained in quantum functionals but absent from flattening ranks?

**Q3.** Can this additional information be connected to operational quantum relationships?

**Q4.** Can genuine multipartite spectral points reproduce geometric wire and shared-label prices?

**Q5.** Can operational cut valuations be extended to genuine spectral points without requiring equality with cut averages on arbitrary tensors?

**Q6.** What are the existence and uniqueness properties of geometric spectral fibers?

**Q7.** Can physical dynamics independently select compatible spectral points?

**Q8.** Does the asymptotic spectrum itself possess a natural geometric structure relevant to quantum relationships?

**Q9.** Can local spectral systems be glued consistently over curved relational geometries?

**Q10.** Can spectral transition data encode intrinsic curvature or holonomy?

**Q11.** Does failure of global spectral extension have a precise connection to physical curvature?

**Q12.** Can a graded spectral construction recover second and higher intrinsic volumes?

**Q13.** Can genuine multipartite spectral information supply the affine data missing from double-cut constructions?

**Q14.** Can asymptotic resource duality be interpreted through a physically justified thermodynamic variational principle?

**Q15.** Can spectral equilibrium imply, rather than merely imitate, Jacobson's entanglement-equilibrium condition?

**Q16.** Can operational volume and spectral geometric entropy be independently defined?

**Q17.** Do the richer spectral invariants provide a stronger connection to Van Raamsdonk's entanglement geometry?

**Q18.** Can hydrodynamic collective limits or modular symmetry select physically meaningful spectral structures?

**Q19.** Does spectral compatibility contribute to the emergence of gravitational constraints investigated in WP11?

**Q20.** Is the full Strassen asymptotic spectrum an indispensable component of quantum relational theory, or an auxiliary mathematical representation?

**Q21.** What is the strongest original mathematical theorem established by WP-S2?

**Q22.** What new route to emergent geometry or gravity does that theorem make possible?

---

# 9. Guiding scientific hypothesis

The original discovery that Euclidean geometry is encoded in the asymptotic spectrum of tensors may have a deeper interpretation than the assignment of geometric prices to individual quantum resources.

The spectrum may encode the complete space of consistent asymptotic quantum resource relationships.

Physical quantum dynamics may select particular spectral descriptions or compatible families of such descriptions.

Local compatibility between these descriptions may determine geometric structure.

The failure of global compatibility may contain information relevant to intrinsic curvature.

Higher-order spectral structures may supply geometric valuations beyond ordinary distance and mean width.

The variational properties of asymptotic resource theory may connect these geometric structures to collective quantum equilibrium.

The desired mathematical direction is

\[
\boxed{
\begin{aligned}
&\text{Quantum relational processes}\\
&\downarrow\\
&\text{Asymptotic resource structure}\\
&\downarrow\\
&\text{Complete multipartite spectral space}\\
&\downarrow\\
&\text{Physical spectral selection}\\
&\downarrow\\
&\text{Local geometric compatibility}\\
&\downarrow\\
&\text{Intrinsic spectral geometry}\\
&\downarrow\\
&\text{Spectral equilibrium and dynamics}.
\end{aligned}
}
\]

If the spectral equilibrium can be related to modular matter response and fixed-volume geometric entropy variations, it may provide an independent connection to gravitational dynamics.

The aim is not to force Strassen's formalism to reproduce general relativity.

The aim is to investigate its full mathematical structure sufficiently deeply to determine what physical theory it genuinely supports.

**Return to the original asymptotic spectrum. Explore the mathematical possibilities that were left unresolved. Seek genuine spectral constructions, local geometric consistency and a noncircular variational principle capable of advancing the complete quantum relational theory.**