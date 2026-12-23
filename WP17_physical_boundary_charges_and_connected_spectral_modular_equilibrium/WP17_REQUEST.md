# WP17 — Physical Boundary Charges and Connected Spectral–Modular Equilibrium

## A common physical realization of spectral geometry, boundary entropy and matter compensation in Quantum Relational Theory

# 1. Research mandate

Continue the Quantum Relational Theory (QRT) research programme developed throughout WP1–WP16, WP-S and WP-S2.

**Preserve all previous work packages, manuscripts, proofs, implementations, datasets, negative results and research logs.** Create a separate WP17 directory. Do not overwrite previous results, including results that are subsequently generalized or corrected. Record any corrections in a new ledger.

The independent WP-M investigation of model-independent causal and modular reconstruction is proceeding separately. Do not modify its files or assume that its unresolved theorem targets have been achieved.

The three principal mathematical pillars of QRT remain

\[
\boxed{
\begin{aligned}
\text{Strassen}&:\quad\text{Intrinsic geometry},\\
\text{Tomita--Takesaki}&:\quad\text{Relativistic structure},\\
\text{Jacobson}&:\quad\text{Gravitational equilibrium}.
\end{aligned}
}
\]

The fundamental substrate is the general structure of quantum relationships, not a particular microscopic lattice, network or gravitational quantization.

WP16 demonstrated:

1. Independently variable genuine spectral area through physical quantum communication capabilities.
2. A restricted asymptotic statistical entropy–spectral-area law, including control of its first derivative.
3. General statistical compensation through charge-sector structure and common thermodynamic potentials.
4. Local compensation for a restricted family of physically conserved regions.
5. A decisive compatibility obstruction: the internal controller entropy of the variable spectral-area model fails the full entropy–area gradient test.
6. A further obstruction: even an exact microscopic area-counting law need not imply a geometric modular charge because sector probabilities can cancel its area dependence.

The next investigation must address these results together.

**The principal objective of WP17 is to derive the physical relationship between geometric boundary charges, genuine spectral area and statistical equilibrium, and to construct a connected physical boundary model independently realizing these structures in the same theory.**

The desired nontrivial equilibrium is

\[
\boxed{
\delta S_{\mathrm{geom}}
=
\eta\,\delta A_{\mathrm{spec}},
\qquad
\delta S_{\mathrm{geom}}
+
\delta S_M=0,
\qquad
\delta V=0.
}
\]

The area, boundary entropy, physical charges, statistical reference and allowed variations must be independently specified or reconstructed.

Do not choose any one of them merely to reproduce the desired equality.

The investigation should be organized around a general mathematical mechanism, with the connected physical boundary model serving as a test of that mechanism.

Departures from equilibrium, entropy production and nonequilibrium gravitational dynamics remain deferred.

---

# 2. Required baseline and preservation protocol

Read the relevant earlier work, including:

## General foundations

- The original emergent spacetime research proposal.
- `Quantum_Relational_Theory_Foundations_and_Gravitational_Equilibrium.md`
- WP5G, WP7 and WP9G.
- WP-S and WP-S2.
- WP15A, WP15B and WP15I.

## Quantum geometry and physical constraints

- WP12A–WP12E.
- WP12H.
- WP13B, WP13C and WP13F.
- WP14B, WP14D and WP14G.
- WP15C–WP15F.

## Gravitational equilibrium and normalization

- WP12F and WP12I.
- WP13G and WP13I.
- WP14I.
- WP15G.
- WP11's authoritative `WP11_SIGN_AUDIT.md`.

## WP16

Read all ten WP16 reports, with particular attention to:

- `WP16A_physical_geometric_entropy.md`
- `WP16B_genuine_spectral_area.md`
- `WP16C_asymptotic_resource_state_counting.md`
- `WP16D_boundary_statistical_area_laws.md`
- `WP16E_general_relational_statistical_equilibrium.md`
- `WP16F_spectral_area_modular_charges.md`
- `WP16G_local_and_asymptotic_equilibrium.md`
- `WP16H_common_measure_and_gravitational_normalization.md`
- `WP16I_substrate_independent_realizations.md`
- `WP16J_spectral_modular_gravitational_integration.md`
- `WP16_final_synthesis.md`
- WP16's focused manuscript and supporting ledgers.

Preserve the distinction between the two principal WP16 realizations:

### Realization 1: controller–matter spectral hub

A genuine state-dependent operational triangle with finite-temperature statistical compensation, but incompatible area and controller-entropy gradients.

### Realization 2: ordered disjoint physical patches

A genuine asymptotic statistical area law with independently specified area increments and actual integer state multiplicities, but without connected geometry, common matter compensation or reconstructed three-volume.

Their successful properties cannot be combined by assertion.

Before starting, create a preservation manifest containing hashes of earlier research artifacts. At completion, verify that these files remain unchanged.

---

# WP17A — The general physical boundary problem

## A1. Define boundaries through quantum relationships

Investigate the general meaning of a physical boundary in QRT before selecting a particular geometric realization.

A boundary should distinguish a regional subsystem from its complement through physically meaningful relationships, potentially including:

- Accessible observable algebras.
- Admissible transformations.
- Resource transmission.
- Gauge constraints.
- Physical gluing maps.
- Conserved interface charges.
- Boundary state spaces.
- Quantum correlations.

Distinguish an operational boundary from:

- An arbitrary tensor-network cut.
- A chosen graph partition.
- An auxiliary bond space.
- An externally supplied geometric surface.
- A boundary of an abstract resource semiring.

Develop sufficient conditions under which a relational interface becomes a physical boundary with measurable intrinsic geometry and actual statistical degrees of freedom.

The definition should not require a predetermined spacetime manifold.

## A2. The appropriate geometric entropy

Recover WP16's distinction between ordinary geometric subsystem entropy and physical boundary entropy.

For a physically realized regional extension,

\[
\rho_R^{\mathrm{ext}}
=
\bigoplus_zp_z\rho_z\otimes\tau_z,
\]

the entropy decomposes as

\[
S_R^{\mathrm{ext}}
=
H(p)+
\sum_zp_zS(\rho_z)+
\sum_zp_zS(\tau_z).
\]

Investigate which contributions can legitimately constitute the geometric entropy entering gravitational equilibrium.

For fixed physical interface states, a central operator may be defined by

\[
L_R=\bigoplus_zS(\tau_z)I_z.
\]

Determine whether \(L_R\), the complete physical boundary entropy, or a renormalized combination is the relevant candidate.

Do not identify the entropy of all geometric control variables with gravitational entropy.

Preserve WP16's distinction between:

- Physical interface multiplicities.
- Representation dimensions.
- Gauge-invariant multiplicities.
- Sector probabilities.
- Conditional state entropy.
- Actual entanglement entropy.

The intended entropy must emerge from the physical regional restriction and gluing architecture.

## A3. The boundary compatibility conjecture

Investigate whether the appropriate geometric entropy is associated with the physically distinguishable ways in which regional quantum relationships can be consistently glued to their complements.

A possible formulation is:

> Gravitational geometric entropy measures a distinguished statistical capacity of physical boundary relationships, while spectral area independently measures the intrinsic geometry of those relationships.

This is a hypothesis, not a definition.

Determine the additional conditions under which the two quantities become proportional.

---

# WP17B — Physical relational charges and the origin of equilibrium

This is a central theoretical investigation.

## B1. Recover the common-potential mechanism

WP16 established that if independently defined physical charges admit reference states

\[
\sigma_G=
Z_G^{-1}
e^{-\sum_a\lambda_aQ_{G,a}},
\]

\[
\sigma_M=
Z_M^{-1}
e^{-\sum_a\lambda_aQ_{M,a}},
\]

then

\[
K_G+K_M
=
\sum_a\lambda_a(Q_{G,a}+Q_{M,a})+cI.
\]

On a physical domain preserving total charge expectations,

\[
\boxed{
dS_G+dS_M=0.
}
\]

This mechanism does not require equal subsystem dimensions or literal equality of excitation counts.

Investigate whether a geometric boundary charge can supply a natural instance of this theorem.

For one effective exchange charge,

\[
Q=Q_G+Q_M,
\]

the corresponding first law would be

\[
dS_G=\lambda\,d\langle Q_G\rangle,
\qquad
dS_M=\lambda\,d\langle Q_M\rangle.
\]

The missing physical relationship is

\[
\boxed{
d\langle Q_G\rangle
=
\kappa\,dA_{\mathrm{spec}}
}
\]

on the appropriate constrained variation domain.

If independently established, it gives

\[
\eta=\lambda\kappa.
\]

Do not define \(Q_G:=\kappa A_{\mathrm{spec}}\) and then present the resulting equality as a derivation.

## B2. Identify independently motivated candidate charges

Investigate geometric charges arising from:

- Physical symmetries of boundary relationships.
- Generators of relational transformations.
- Boundary gluing constraints.
- Gauge-invariant fluxes.
- Quantum reference-frame transformations.
- Collective geometric degrees of freedom.
- Operational interface capacities.
- Modular transformations.
- Physical translation, rotation or boost generators.
- Statistical exchange quantities.

For every candidate, determine:

1. Its independent physical definition.
2. The transformations it generates.
3. Its algebra and commutation relations.
4. Its conservation properties.
5. Its operational measurability.
6. Its role in the physical statistical ensemble.
7. Its relationship to spectral geometry.

A quantity can be geometrically meaningful without being a conserved physical charge.

A conserved charge can exist without having an area interpretation.

## B3. Symmetry and statistical equilibrium

Investigate whether independently specified symmetries imply the appropriate relation between geometric and matter modular charges.

The target may take the form

\[
P(K_G+K_M)P
=
\sum_a\lambda_aPC_aP+cP.
\]

Such a relation may follow from:

- A physical exchange symmetry.
- Joint conservation laws.
- Constraint reduction.
- A symmetry of the actual boundary statistical measure.
- Detailed balance under independently defined preparation dynamics.
- A physical common-temperature state.
- A collective thermodynamic limit.

Distinguish exact symmetries from approximate emergent symmetries.

Preserve the interacting-Gibbs counterexample from WP16E: global Gibbs equilibrium for an interacting Hamiltonian does not generally imply stationarity of the sum of marginal entropies.

For interacting references, investigate the correlation defect

\[
\mathcal L_\sigma
=
\log\sigma
-
P(\log\sigma_G+\log\sigma_M)P.
\]

Determine whether its contribution is annihilated by independently derived physical constraints or is controlled in a suitable asymptotic regime.

## B4. General charge–area theorem

Seek sufficient physical and mathematical conditions under which a geometric charge satisfies

\[
d\langle Q_G\rangle
-
\kappa\,dA_{\mathrm{spec}}
\in
\operatorname{span}\{dV,dC_a\}.
\]

For a fixed linear area observable on a finite physical support, investigate

\[
\boxed{
P(Q_G-\kappa A_{\mathrm{spec}})P
\in
\operatorname{span}\{P,PVP,PC_aP\}.
}
\]

If area is reconstructed nonlinearly from resource measurements, use the appropriate derivative representative rather than treating the reconstruction as an operator without justification.

This is a compatibility criterion to be derived or tested, not an independent law to insert into the model.

---

# WP17C — Modular generators, gluing and physical boundary symmetry

## C1. Distinguish modular and physical generators

Maintain the distinction between:

- The regional modular Hamiltonian \(K_R=-\log\rho_R\).
- The standard modular generator \(-\log\Delta_R\).
- A central entropy contribution.
- A physical symmetry generator.
- A conserved boundary charge.
- A gravitational boost charge.
- A gauge constraint.

In particular, the identity

\[
(K_R-K_{\bar R})|\Omega\rangle=0
\]

does not imply a geometry-plus-matter gravitational constraint.

Investigate whether additional physical gluing or symmetry structures supply such a constraint independently.

## C2. Physical gluing of regional quantum systems

Investigate the general construction of a physically glued system from regional Hilbert spaces, algebras or process descriptions.

Possible structures include:

\[
\mathcal H_{\mathrm{phys}}
\subseteq
\bigoplus_z
\mathcal H_{R,z}\otimes
\mathcal H_{\bar R,z},
\]

or a gauge-reduced tensor product with explicitly derived interface constraints.

For every construction, distinguish:

- Matching quantum charges.
- Matching physical geometry.
- Matching representation labels.
- Matching complete face shape.
- Matching observable algebras.
- Matching physical states and transition maps.

These conditions are not equivalent.

Investigate whether a common gluing constraint supplies equal and opposite regional physical charges.

Determine whether such charges have a calculable statistical or modular interpretation.

## C3. Boundary symmetry and geometric response

Investigate whether a physically defined symmetry acting on the interface has a generator related to independently reconstructed geometric area.

Possible mathematical structures include:

- Symplectic reduction.
- Quantum moment maps.
- Boundary reference frames.
- Gauge transformations with physical surface charges.
- Quantum polyhedral geometry.
- Modular inclusion generators.
- Symmetry representations of relational interfaces.

Recover WP12's quantum symplectic results, including the obstruction to recovering the full symplectic structure from ordinary tensor spectral profiles.

If a charge–area relationship requires a symplectic or phase-space structure, determine how that structure is independently supplied by the quantum relational substrate.

Do not infer a Poisson or Hamiltonian structure from a scalar resource spectrum alone.

## C4. Investigate the boost–area connection without assuming gravity

Existing gravitational theories often associate a boundary boost charge with area.

Investigate whether any analogous relation can arise from the more general physical quantum relational structure.

Review relevant work on:

- Local Lorentz symmetry.
- Quantum geometric boost generators.
- Boundary symplectic charges.
- Rindler and causal-diamond thermodynamics.
- Modular Hamiltonians.
- Quantum reference frames.

In particular, distinguish:

1. A boost–area identity derived within Einstein gravity.
2. A boost–area identity inherited from a gravitational quantization.
3. A genuinely nongravitational quantum relational mechanism producing such an identity.
4. A conditional theorem characterizing the additional assumptions required.

Only the third would constitute an independent microscopic derivation of the proposed gravitational connection.

The first two remain valuable precedents and consistency tests.

## C5. Interface with WP-M

WP-M may provide general modular reconstruction conditions and physical interpretations of modular translations and boosts.

Do not duplicate that programme.

Instead, formulate the exact information required from it to identify a physical boundary charge.

Investigate whether an appropriately reconstructed modular boost generator could be related to a separately defined quantum geometric charge.

Do not assume that geometric modular action automatically implies an area law.

---

# WP17D — General theory of connected spectral boundaries

The following investigation should precede construction of a specific connected model.

## D1. Recover genuine spectral area

WP16B established a physical three-party triangle service with

\[
r_i=(1-p_i/2)^{-1},
\]

\[
l_{ij}=\xi(r_i+r_j),
\]

and

\[
A_{\mathrm{spec}}
=
\xi^2\sqrt{(r_1+r_2+r_3)r_1r_2r_3}.
\]

Its shared-label prices admit genuine ordinary tensor-spectral completion.

The physical reliable-service convention and the ordinary tensor restriction preorder remain distinct.

Preserve this positive result and its limitations.

In particular:

- A genuine three-party triangle does not automatically yield a genuine four-party tetrahedral geometry.
- A collection of individually compatible triangles need not admit a compatible global spectral description.
- The normalized spectral fiber requires an independent physical scale.
- Area is a nonlinear function of geometric generator evaluations, not an ordinary Strassen homomorphism.

## D2. Construct a connected boundary from physical patches

Investigate sufficient conditions for independently realized spectral patches to be consistently glued into a connected physical interface.

The construction should specify:

- Which patch edges are identified.
- Physical matching operations.
- Shared-edge metric agreement.
- Compatibility of regional scales.
- Allowed local shape changes.
- Boundary and internal incidence.
- Orientation where appropriate.
- Physical restrictions on admissible gluing.

An edge identification must correspond to an actual shared physical interface or operation, not merely a graphical identification.

For triangles glued into a surface, independently verify that their edge lengths agree on overlaps.

For higher-dimensional simplicial constructions, verify the complete induced face metric and nondegenerate Gram matrices.

Distinguish intrinsic connected geometry from an embedding into a common Euclidean space.

A curved piecewise-flat surface need not possess one global Euclidean spectral realization.

## D3. Local versus global spectral compatibility

Investigate two legitimate possibilities:

### Global spectral realization

A single physical resource semiring and compatible spectral fiber determine the entire connected boundary geometry.

### Local spectral atlas

Each physically realized region admits a genuine compatible spectral description, and transition relations preserve the required shared resource values and physical metric scales.

The second possibility may be more appropriate for curved geometry.

Determine whether local compatibility and independently verified overlap consistency suffice for the intended geometric observables.

Preserve earlier obstructions concerning global curved metrics and arbitrary graph distances.

Do not claim that local spectral fibers necessarily extend to a single global Euclidean fiber.

## D4. Connected geometry and physical volume

Investigate whether the connected boundary encloses an independently reconstructed three-dimensional region.

A serious gravitational realization should distinguish:

\[
A_{\mathrm{spec}}(\partial B)
\]

from

\[
V_{\mathrm{spec}}(B).
\]

Construct volume from independently realized metric data, such as compatible tetrahedra and their Gram determinants.

Determine whether physical variations exist with

\[
dV_{\mathrm{spec}}=0,
\qquad
dA_{\mathrm{spec}}\ne0.
\]

Do not replace physical three-volume by perimeter, particle number or an arbitrary conserved charge.

Such quantities may be useful controls but must not be mislabeled gravitational volume.

A volume observable derived from independent physical quantum geometry may be used provided its relationship to the spectral volume is separately established.

## D5. Test geometry under quantum superpositions and mixtures

Preserve the three distinct WP16 area prescriptions:

1. Mean recorded-branch area.
2. Area reconstructed from mean branch lengths.
3. Area inferred from pooled operational channels.

They are generally unequal.

Specify which prescription the connected model physically realizes.

If the model uses a linear branch-area operator,

\[
\widehat A=\sum_zA_zP_z,
\]

justify the physical distinguishability and regional comparison of its sectors.

If the geometry is a nonlinear state functional, derive its actual first variation on the common state space.

---

# WP17E — Connected boundary statistical mechanics

## E1. Recover the disjoint-patch counting theorem

WP16D established the physical counting measure

\[
\Omega=\sum_{N\ge0}\nu^{*N},
\qquad
\nu=\sum_\alpha d_\alpha\delta_{a_\alpha}.
\]

Its Laplace transform is

\[
Z(s)
=
\frac1{1-\sum_\alpha d_\alpha e^{-sa_\alpha}}.
\]

The leading entropy density is determined by

\[
\sum_\alpha d_\alpha e^{-\eta a_\alpha}=1.
\]

For the two physical patch species,

\[
a_0=\sqrt3,\qquad a_1=\sqrt8,
\]

\[
d_0=1,\qquad d_1=2,
\]

giving

\[
\eta=0.4579677846\ldots
\]

in the stated inverse-area units.

WP16 additionally proved the first-variation law for the actual smooth-shell density matrices,

\[
\frac{dS}{d\langle\widehat A\rangle}\to\eta.
\]

Retain these results as the disjoint independent-patch baseline.

## E2. Replace independent words by physically admissible connected configurations

Construct a physical statistical ensemble in which the constituent patches obey actual gluing restrictions.

The configuration count may involve:

- Edge compatibility.
- Shape matching.
- Physical boundary topology.
- Representation constraints.
- Gauge projection.
- Admissible local transitions.
- Nontrivial boundary correlations.
- Physical distinguishability or quotienting.

Derive the statistical measure of the admissible connected configurations.

Do not count every ordered patch word as a physical surface.

Do not silently identify all label permutations as gauge.

Investigate whether the physically allowed gluing constraints change the leading entropy rate, its subleading terms or its first variations.

## E3. Transfer operators and connected-interface counting

Investigate a general counting construction through independently derived finite-state compatibility rules.

For a finite family of physical interface types, a possible generating operator is

\[
M(s)_{\alpha\beta}
=
N_{\alpha\beta}
e^{-s a_\beta},
\]

where \(N_{\alpha\beta}\) counts independently specified physical ways of joining compatible interface types.

Determine when the connected count admits an appropriate generating function such as

\[
Z(s)=u^\top(I-M(s))^{-1}v.
\]

Investigate whether a positive exponential growth rate satisfies

\[
\boxed{\rho(M(\eta))=1.}
\]

Derive the required hypotheses involving:

- Positivity.
- Irreducibility or primitivity.
- Boundary conditions.
- Arithmetic versus nonarithmetic increments.
- Physical trace and distinguishability.
- Local finiteness.
- Gauge reduction.
- Existence and uniqueness of the relevant growth rate.

Where appropriate, develop a Markov-renewal or related theorem extending WP16's independent renewal argument.

Do not assume that a one-dimensional word or strip transfer matrix counts arbitrary two-dimensional closed boundaries.

If the physical model instead requires a tensor-valued transfer operator, constrained surface sum or another construction, use the appropriate mathematics.

## E4. Actual entropy and derivative control

For the physical connected ensemble, investigate the actual statistical state rather than only its scalar count.

The target is

\[
S_{\mathrm{geom}}=
\eta A_{\mathrm{spec}}+
r,
\]

with controlled first variations

\[
dS_{\mathrm{geom}}
-
\eta\,dA_{\mathrm{spec}}
=
dr.
\]

For a smooth-shell preparation, derive the correct weighted-state entropy, including the difference between the logarithm of its resolved count and its actual von Neumann entropy.

Determine whether the result holds:

- Along one macroscopic shell parameter.
- Along several independent shape or charge parameters.
- Uniformly on a physically specified variation domain.
- Across different connected boundaries or region families.

A scalar asymptotic \(r=o(A)\) is insufficient.

Establish the required derivative bounds.

For gravity, distinguish large-area statistical limits from the controlled small-region continuum limit.

## E5. Physical origin of a universal density

Determine whether the statistical area coefficient is protected by a physical symmetry, common constraint, phase or coarse-graining mechanism.

Investigate whether the same density survives changes in:

- Boundary shape.
- Orientation.
- Connected gluing pattern.
- Local constituent composition.
- Regional size.
- Matter sector.
- Physical refinement.

Microscopic changes can alter the bare density. Universality must be justified within the specified physical phase and normalization convention.

A root equation determines a coefficient from given microscopic data; it does not by itself explain why that coefficient should be the same in different physically relevant regions.

---

# WP17F — Reference-state selection and the modular population obstruction

## F1. Recover the exact cancellation

For a sector-uniform conditional geometric state,

\[
\rho_G=
\bigoplus_zp_z\frac{I_{d_z}}{d_z},
\]

the modular Hamiltonian is

\[
K_G|_z=
\log d_z-\log p_z.
\]

If

\[
\log d_z=\eta A_z,
\]

uniform physical microstate weighting gives

\[
p_z=\frac{d_z}{\sum_wd_w},
\]

and hence

\[
K_G|_z=
\log\left(\sum_wd_w\right)I.
\]

The area-dependent count term cancels.

This is a decisive obstacle to deriving a gravitational modular-area law from degeneracies alone.

## F2. Determine the appropriate physical population law

Investigate which independently motivated statistical reference can produce the required full entropy derivative.

For a general physical sector decomposition,

\[
K_G|_z=
\log d_z-\log p_z+R_z,
\]

where

\[
R_z=-\log(d_z\tau_z).
\]

Even if the count satisfies

\[
\log d_z=
\eta A_z+\sum_a\lambda_aC_{a,z}+c,
\]

the remaining terms must be controlled.

Investigate whether a physical common-potential ensemble, boundary charge conservation, gluing law or typicality principle supplies such control.

For example, if a physical joint equilibrium determines sector weights of the form

\[
p_z
\propto
d_z e^{-\lambda Q_z},
\]

then

\[
K_G|_z=\lambda Q_z+cI
\]

for the conditionally uniform reference.

The geometric entropy gradient is then governed by the independent charge \(Q_z\), not directly by the degeneracy exponent.

This provides a potential connection between the state-counting and charge-based routes.

Investigate when the count-derived density and the charge-derived density agree, and when they differ.

Do not select equal sector probabilities solely because they expose the desired area term.

## F3. Physical equilibrium versus self-reference

Preserve WP15's moving-reference and normalization obstructions.

A family

\[
D(\rho\Vert\sigma(q))
\]

has a zero valley along \(\rho=\sigma(q)\).

It does not select a physical geometry without additional structure.

Likewise, normalized conditional modular data do not determine the complete statistical force or unnormalized measure.

The reference must be independently justified by physical dynamics, conserved charges, statistical counting or an appropriate physical vacuum principle.

## F4. Compatibility with vacuum modular structure

Investigate how the physically selected boundary statistical reference might admit an appropriate relativistic local interpretation.

Do not assume that the finite-temperature statistical reference of a boundary model is a relativistic vacuum.

A reduced vacuum can possess a nontrivial thermal modular structure, but this requires the physical localization and modular identification.

Develop the precise conditions that a future WP-M realization would have to satisfy.

---

# WP17G — Local matter compensation on a connected boundary

## G1. Construct physical geometry–matter coupling

The connected boundary model must include actual quantum matter degrees of freedom and an independently specified coupling to the geometric interface degrees of freedom.

The coupling should permit physical variations changing:

- Boundary geometry.
- Physical interface charges.
- Geometric state populations.
- Matter states.
- Matter entropy.

The geometry must respond through actual relational variables or physical transitions.

Do not introduce externally adjusted geometric tariffs or Hamiltonian parameters and interpret their variation as dynamical backreaction.

The desired conservation law may take the form

\[
Q_{\mathrm{total}}
=
Q_{\mathrm{boundary}}
+
Q_{\mathrm{matter}},
\]

but it must be derived from or independently justified by the physical interaction.

Verify that the coupling produces nontrivial exchange and does not freeze the intended physical variations.

## G2. Common local constraints

WP16 established local equilibrium for unions of complete conserved controller–matter pairs.

That mechanism was limited by the absence of general cross-boundary interactions.

A connected boundary model must address actual flux and correlations.

For a physical regional charge,

\[
\frac{dQ_R}{dt}
=
i[H,Q_R],
\]

investigate the boundary flux operator and the consequences of physical gluing.

Total charge conservation does not imply that each regional charge is separately conserved.

Do not impose zero flux for every region if the physical dynamics transports the charge across its boundaries.

Instead, investigate appropriate:

- Boundary flux conditions.
- Physical charge matching.
- Compatible regional extensions.
- Local equilibrium conditions.
- Conditional statistical reservoirs.
- Conservation laws involving boundary degrees of freedom.

The same physical principles should define the local constraints across the relevant family of regions.

## G3. Generalized local-transfer theorem

Recover

\[
dF_R=
dF_\Omega-dS_{\bar R}
+dI(R:\bar R)
+d\langle L_R\rangle
-d\langle L_\Omega\rangle.
\]

Investigate the actual physical extension maps of the connected model.

Determine whether its boundary/gluing structure controls the complement, mutual-information and interface terms.

The goal is to transfer an independently established joint statistical equilibrium to local physical boundary equilibrium.

Preserve the distinction between:

- Local stationarity of the joint regional entropy.
- Local stationarity of the geometry–matter marginal entropy sum.
- Stationarity of the appropriate gravitational generalized entropy.

These are different mathematical claims.

## G4. Rich compatible regional perturbations

Investigate a family of regions whose perturbations arise from a common parent physical state and geometry.

Do not test unrelated perturbations for different regions and then combine their responses.

Where possible, verify:

- Compatibility of overlapping regional restrictions.
- Consistency of physical boundary charges.
- Compatibility of spectral areas and scales.
- Common statistical reference.
- Physically realizable simultaneous variations.
- Appropriate conservation and flux equations.

For the eventual gravitational application, the same physical perturbation must admit the required family of spatial and timelike comparisons.

---

# WP17H — The complete connected physical boundary realization

This is the principal constructive component of WP17.

The theoretical investigations should determine the choice of model.

Do not commit to a spin network, tensor network, group field theory or controller architecture before identifying the physical mechanism.

## H1. Candidate realizations

Investigate the relative suitability of:

### Candidate 1: physically glued spectral resource patches

Extend WP16's independently realized triangle geometry by introducing actual shared interface registers, physical edge matching, connected gluing rules, boundary state counting and matter exchange.

This is a natural continuation of the positive WP16 area theorem.

Its principal challenge is obtaining genuine connected geometry and a physical charge–area relation rather than merely multiplying disjoint counts.

### Candidate 2: quantum geometric intertwiners with operational resources

Extend the WP12/WP15 geometry through variable representation labels, shape-matched gluing, actual regional boundary sectors and physical matter exchange.

Independently reconstruct spectral lengths and areas through a declared operational resource protocol.

A supplied spin Casimir area is not sufficient.

### Candidate 3: interacting group-field or quantum geometric constituent ensembles

Investigate variable geometric occupations, physical gluing, boundary algebra construction and independently determined statistical traces.

Retain the trace-class and physical-measure conditions established in WP15 and WP16.

Avoid importing a gravitational action and then presenting its known gravitational consequences as independently emergent QRT.

### Candidate 4: physical tensor or operator-algebra boundary codes

Investigate whether an actual code architecture with physical boundary resources and constraints can produce both genuine spectral geometry and independently determined interface entropy.

The code must not simply assign an area observable equal to the central entropy operator.

Its boundary interpretation and resource geometry must be verified independently.

## H2. Select one principal model

Choose one principal connected model according to the most promising independently motivated mechanism.

At most one additional comparison model should be developed.

Prefer the smallest model capable of satisfying all the relevant physical tests.

Avoid large numerical searches for accidental entropy–area agreement.

## H3. Define the complete physical data before computing entropy

The model specification should include:

1. Physical Hilbert space or observable algebra.
2. Admissible quantum processes and controls.
3. Physical regional and boundary algebras.
4. Actual gluing maps.
5. Genuine resource semiring and transformation convention.
6. Independent physical spectral geometry and calibration.
7. Independent physical area and, where attainable, volume.
8. Physical boundary microstates and trace.
9. Geometry–matter Hamiltonian or independently specified exchange dynamics.
10. Physical conserved charges and constraints.
11. Statistical reference and its preparation.
12. Actual integrable variation domain.

Freeze and record these specifications before evaluating the entropy–area residual.

Any subsequent alteration must be documented as a new model, with an independent physical justification.

## H4. Independent reconstruction tests

Perform the following separate calculations.

### Test A: genuine resource geometry

Establish compatible spectral generator values and reconstruct physical lengths, shapes and areas.

Verify the requisite overlap and gluing conditions.

### Test B: physical boundary entropy

Compute the actual entropy of the physically specified boundary algebra or extension.

Include sector probabilities, conditional states, center terms and interface multiplicities.

### Test C: physical boundary charge

Independently calculate its generator, conservation or flux law, and response under physical geometry changes.

### Test D: statistical compensation

Calculate

\[
e_{\mathrm{stat}}
=
dS_{\mathrm{geom}}+dS_M
\]

on the complete physical tangent space.

### Test E: entropy–area correspondence

Calculate

\[
e_A=
dS_{\mathrm{geom}}-\eta\,dA_{\mathrm{spec}}.
\]

Determine whether one physical coefficient works across multiple independent perturbation directions.

### Test F: physical charge–area correspondence

Calculate

\[
e_Q=
d\langle Q_G\rangle-\kappa\,dA_{\mathrm{spec}}.
\]

Determine whether the proposed physical charge mechanism actually explains Test E.

### Test G: local transfer

Calculate the physical extension, flux, correlation and complement contributions for multiple compatible regions.

### Test H: nontrivial fixed-volume response

Where physical three-volume is available, demonstrate

\[
dV=0,\qquad
dA_{\mathrm{spec}}\ne0,
\]

\[
dS_{\mathrm{geom}}\ne0,\qquad
dS_M\ne0.
\]

A connected two-dimensional boundary without an independently realized three-volume is a valuable partial result, but not gravitational fixed-volume equilibrium.

## H5. Complete tangent-space certificate

Where the physical model permits it, calculate the full constraint quotient.

Let

\[
\mathcal C=
\operatorname{span}_{\mathbb R}
\{P,PVP,PC_aP\},
\qquad
\mathcal T=\mathcal C^\perp.
\]

For a geometric entropy gradient \(B_G\), matter gradient \(B_M\) and physical area derivative representative \(A'_\sigma\), independently test

\[
P(B_G+B_M)P\in\mathcal C,
\]

\[
P(B_G-\eta A'_\sigma)P\in\mathcal C.
\]

If a physical boundary charge is proposed, also test

\[
P(Q_G-\kappa A'_\sigma)P\in\mathcal C.
\]

Do not infer success from a selected one-dimensional preparation path.

Calculate the full projected residuals or rigorous bounds on them.

If the identities fail, provide explicit physical directions witnessing failure.

When possible, provide exact algebraic or interval-certified obstructions in addition to numerical diagnostics.

## H6. Same-model success requirement

The decisive target is a single physical model realizing simultaneously:

\[
\boxed{
\begin{aligned}
&\text{Connected physical boundary},\\
&\text{Genuine variable spectral area},\\
&\text{Independent physical boundary entropy},\\
&\text{Physical matter exchange},\\
&\text{Local statistical compensation},\\
&\text{A common physical area coefficient}.
\end{aligned}
}
\]

An independently reconstructed enclosing volume is an additional principal target.

Relativistic vacuum modular localization may remain a later integration requirement with WP-M.

Do not claim full gravitational success unless all required physical premises are actually present.

---

# WP17I — Common measure, replica structure and gravitational normalization

## I1. Independent statistical measure

Preserve WP15 and WP16's normalization obstructions.

An ordinary conditional state does not determine its unnormalized statistical measure.

Even identical \(Z_1\) can coexist with distinct replica entropies:

\[
K_1=mw,\qquad K_2=wI_m,
\]

\[
Z_{1,n}=(mw)^n,\qquad Z_{2,n}=mw^n.
\]

Investigate the actual common trace and replicated gluing of the connected physical boundary model.

Physical multiplicities and scalar statistical weights must remain distinct.

## I2. State counting and actual replicas

For the independently defined statistical operator \(K\),

\[
Z_n=\operatorname{Tr}K^n,
\]

\[
\Gamma_n=-\hbar\log Z_n,
\]

and

\[
S=
\frac{\partial_n\Gamma_n|_1-\Gamma_1}{\hbar}.
\]

Verify the entropy calculation using the actual physical boundary trace.

If gauge reduction or an extended regional Hilbert space is required, perform replica gluing in the same physical prescription.

Do not count the same edge multiplicity twice.

## I3. Statistical equilibrium and replica stationarity

Preserve the exact WP15 criterion

\[
d_NS=
\hbar^{-1}d_N\partial_n\Gamma|_1
\]

at an ordinary constrained action saddle.

Investigate whether the independently derived boundary charge or gluing structure gives a nontrivial reason for the appropriate total generalized-entropy variation to vanish.

The existence of a common action and replica measure is not sufficient by itself.

## I4. Area coefficient and physical gravitational coupling

Preserve the corrected WP11 common-regulator result

\[
G_{\mathrm{ind}}^{-1}
=
\frac{\hbar(1-6\xi)}{12\pi}J_\epsilon(m),
\]

\[
\eta_{\mathrm{ind}}
=
\frac1{4\hbar G_{\mathrm{ind}}}.
\]

This remains a supplied-covariant-operator benchmark.

Do not substitute it into the new boundary model.

For the new model, investigate whether independently derived charge and statistical normalizations determine

\[
\eta_{\mathrm{charge}}
=
\eta_{\mathrm{count}}
=
\eta_{\mathrm{replica}}
\]

under the relevant hypotheses.

Only when an independent physical gravitational response or effective curvature action is available should the stronger equality

\[
\eta=\frac1{4\hbar G_{\mathrm{eff}}}
\]

be claimed as a physical prediction.

Defining \(G_{\mathrm{eff}}\) from the entropy coefficient is not an independent measurement.

---

# WP17J — Integration with the general spectral–modular theory

## J1. Preserve the general gravitational theorem

For compatible spectral curvature,

\[
\mathcal S_{\mathrm{spec}}[w]
=
\frac1{2\pi}\int_Bw\,dQ,
\qquad
dQ=\frac12R^{(3)}dV.
\]

With the independently reconstructed modular weight and appropriate geometric assumptions,

\[
\delta A_{\mathrm{spec}}
-
\frac2\ell\delta V_{\mathrm{spec}}
=
-2\pi\delta\mathcal S_{\mathrm{spec}}[w_B].
\]

Preserve the exact geometric and continuum first-variation hypotheses of WP12–WP16.

## J2. Derive the common-charge gravitational balance conditionally

Suppose the same physical system independently establishes

\[
dS_G=\lambda\,d\langle Q_G\rangle,
\]

\[
d\langle Q_G\rangle=\kappa\,dA_{\mathrm{spec}},
\]

\[
dS_G+dS_M=0.
\]

Then

\[
\eta=\lambda\kappa
\]

gives

\[
dS_M+\eta\,dA_{\mathrm{spec}}=0.
\]

If the actual matter first law holds,

\[
dS_M=d\langle K_B\rangle,
\]

the weighted spectral curvature identity at fixed physical volume yields

\[
\boxed{
d\langle K_B\rangle
=
2\pi\eta\,d\mathcal S_{\mathrm{spec}}[w_B].
}
\]

Investigate which steps WP17 establishes independently and which remain conditional.

Do not assume that the physical matter charge of a finite boundary ensemble already equals a relativistic vacuum modular stress generator.

## J3. Control the combined errors

Recover WP16J's common-domain residual analysis.

For the eventual gravitational interpretation, all relevant statistical, area, modular and curvature errors must be controlled on the same physical perturbation family.

In particular, the small-region target is

\[
\sup_{\|v\|_{\mathrm{phys}}\le1}
\frac{|e(a,\ell;v)|}{\ell^4}
\longrightarrow0
\]

in the appropriate joint cutoff and small-region regime.

An entropy-area law with only subleading scalar corrections does not supply this condition.

## J4. Interface with WP-M

Produce a dedicated integration document identifying what WP17 supplies and what it requires from WP-M.

### WP17 should supply, where established:

- A physically justified boundary statistical algebra.
- Actual connected geometric interfaces.
- Independent spectral area reconstruction.
- Boundary state-counting and entropy prescriptions.
- Physical geometric charges.
- Common-potential equilibrium conditions.
- Local-transfer and flux criteria.
- Full tangent-space compatibility certificates.

### WP-M should ultimately supply:

- Model-independent operational–modular localization.
- Relativistic causal regions.
- Appropriate physical modular generators.
- Compatible intrinsic spectral geometry.
- Physical complement and duality structures.
- The appropriate vacuum and modular stress response.

Do not combine the branches merely by matching symbols.

Identify the common mathematical object and physical identification maps needed to make the results part of one theory.

If WP-M results become available during WP17, inspect them before using them and record their exact scope.

---

# 3. Principal theorem targets

## Theorem 1 — Physical boundary reconstruction

Identify sufficient conditions under which a quantum relational interface admits physically meaningful regional boundary degrees of freedom and independently reconstructed geometry.

## Theorem 2 — Connected spectral compatibility

Establish sufficient conditions for gluing local genuine spectral geometries into a connected compatible boundary, with physical overlap scales and matching geometric data.

## Theorem 3 — Connected boundary entropy law

Generalize WP16's independent-patch counting mechanism to physically admissible connected configurations.

Establish actual entropy scaling and derivative control under the appropriate statistical assumptions.

## Theorem 4 — Physical geometric charge

Identify an independently justified boundary generator or conserved charge whose first variation agrees with spectral-area variation modulo physical constraints.

## Theorem 5 — Charge-selected modular area

Establish sufficient conditions under which physical reference-state populations and conditional states produce

\[
dS_{\mathrm{geom}}
=
\lambda\,d\langle Q_G\rangle
=
\eta\,dA_{\mathrm{spec}}.
\]

The theorem must account for the cancellation and correlation obstructions of WP16.

## Theorem 6 — Connected local compensation

Establish local geometry–matter entropy compensation in an actually connected system with physical gluing, coupling and conserved charges or controlled flux.

## Theorem 7 — Common-model statistical gravitational equilibrium

Establish the entropy–area correspondence and local matter compensation on the same independently defined physical variation domain.

Where possible, include genuine fixed-volume variations.

## Theorem 8 — Spectral–modular gravitational integration

Determine sufficient conditions for the connected statistical boundary theory to instantiate the general QRT gravitational theorem when combined with an independently established relativistic modular phase.

---

# 4. Required negative controls

Preserve previous obstruction certificates and investigate the following new or extended controls.

1. Physically disconnected patches incorrectly interpreted as a connected surface.
2. Edge matching without complete shape matching where the latter is required.
3. Local genuine spectral fibers with incompatible overlap scales.
4. Local triangle compatibility incorrectly promoted to global tetrahedral compatibility.
5. Arbitrary graph distance substituted for genuine spectral geometry.
6. A change of area induced solely by modifying external tariffs.
7. A nonlinear reconstruction from pooled channels misidentified as a branch-area operator.
8. Connected counting performed without enforcing actual physical gluing restrictions.
9. Auxiliary network labels counted as physical microstates.
10. Gauge-redundant configurations counted multiple times.
11. Equal spectral areas with different physical boundary multiplicities.
12. Equal physical boundary multiplicities with different spectral areas.
13. Internal geometry or controller entropy substituted for spatial boundary entropy.
14. A correct leading counting law with uncontrolled first variations.
15. Area-dependent sector multiplicities whose contribution cancels against population entropy.
16. Reference-state probabilities chosen specifically to expose an area term.
17. A central entropy operator mislabeled a physical boost generator.
18. A boundary charge defined directly from the desired area relation.
19. A conservation law constructed specifically to cancel the entropy gradient.
20. A gravitational charge relation imported from Einstein gravity and treated as an independent derivation of that theory.
21. Common-temperature equilibrium without the required charge–area correspondence.
22. Interacting Gibbs equilibrium with a nonzero marginal correlation defect.
23. Independently conserved cell charges incorrectly assumed to remain conserved across coupled regions.
24. Zero mean flux incorrectly interpreted as vanishing physical flux operator.
25. A selected one-dimensional path showing accidental entropy–area proportionality.
26. Full quotient-gradient failure despite an apparently successful scalar area fit.
27. A frozen physical state or vanishing-area tangent domain producing vacuous stationarity.
28. A perimeter constraint incorrectly substituted for three-dimensional volume.
29. Overlapping regional calculations that cannot arise from a common global physical perturbation.
30. Identical ordinary partition functions with different physical replica structures.
31. A replica action saddle without the required entropy stationarity.
32. Inconsistent microscopic measures or regulator normalizations.
33. Double counting geometric/interface and ultraviolet matter entropy.
34. Defining a Newton constant from an entropy slope without an independent gravitational calibration.
35. Combining successful results from unrelated microscopic realizations into an alleged common gravitational theory.

For every principal positive result, test the relevant failure mechanisms.

A rigorous obstruction is a valid outcome if the proposed physical compatibility cannot be achieved.

---

# 5. Literature investigation

Prioritize primary literature relevant to physical geometric charges and connected boundary statistical mechanics.

## Boundary geometry and physical charges

Investigate:

- Donnelly–Freidel boundary degrees of freedom.
- Freidel, Geiller and Pranzetti on gravitational corner symmetries.
- Physical boundary symplectic structures.
- Quantum reference frames and gravitational boundary charges.
- Kabel, Brukner and Wieland.
- Gauge-invariant gluing and symplectic reduction.
- Quantum moment maps and interface generators.

Pay close attention to which results already assume gravitational dynamics.

## Modular charges and local thermodynamics

Investigate:

- Bisognano–Wichmann.
- Borchers and Wiesbrock.
- Connes–Rovelli thermal time.
- Bianchi's geometric entropy and boost-based arguments.
- Ghosh–Perez local horizon thermodynamics.
- Jacobson–Visser causal-diamond mechanics.
- Modular Hamiltonians and geometric symmetry generators.
- Gravitational first-law and boundary-charge identities.

Determine whether any general quantum relational structure can supply the relevant charge–area relation without importing Einstein gravity.

## Connected quantum geometric state counting

Investigate:

- Spin-network and quantum-polyhedral gluing.
- Shape matching and twisted geometries.
- Livine and Speziale coherent intertwiners.
- Bianchi, Donà and Speziale quantum polyhedra.
- Isolated-horizon state counting.
- Group field theory statistical mechanics and gluing.
- Quantum geometric boundary ensembles.
- Physical representation multiplicities.
- Operator-algebra quantum error correction.
- Physical versus auxiliary tensor-network boundaries.

## Statistical and asymptotic methods

Investigate:

- Transfer matrices.
- Perron–Frobenius theory.
- Markov renewal processes.
- Constrained configuration counting.
- Thermodynamic potentials.
- Large deviations and ensemble equivalence.
- Statistical mechanics with physical boundary constraints.
- Interacting quantum equilibrium and Hamiltonians of mean force.
- Quantum information projections and mutual-information response.

## Genuine asymptotic resource theory

Retain the established Strassen, Wigderson–Zuiddam, Vrana–Zuiddam and probability-sensitive resource-theory sources.

Investigate whether additional mathematical structures connect physical interface composition with consistent local spectral geometry.

Do not assume that genuine tensor-spectral theory automatically determines the physical statistical measure.

For every primary source record:

- The exact relevant theorem or equation.
- Its assumptions.
- The physical structures already supplied.
- Its relationship to QRT.
- Whether it closes a missing implication or only supplies a conditional precedent.

Do not claim historical novelty without verification.

---

# 6. Research priorities

Allocate approximately:

- **20%:** General physical geometric charges and charge–area mechanisms.
- **15%:** Modular generators, gluing and boundary symmetry.
- **15%:** Connected genuine spectral geometry.
- **15%:** Connected boundary counting and reference-state selection.
- **25%:** Construction and rigorous compatibility tests of one common physical boundary model.
- **5%:** Common measure and gravitational normalization.
- **5%:** Integrated synthesis, source verification and preservation audit.

The principal objectives are:

1. A general explanation of the physical charge–area relationship.
2. A connected physical realization independently calculating spectral area, boundary entropy and local matter compensation.
3. A precise common-model compatibility theorem or obstruction.

Do not spend the majority of WP17 repeating:

- Disjoint-patch counting.
- Fixed-geometry entropy counterexamples.
- Larger versions of the WP15 spin ensemble.
- Larger versions of the WP16 controller hub without a new boundary mechanism.
- Supplied-background gravitational area-law calculations.
- Modular localization investigations assigned to WP-M.

The model should follow the physical mechanism, not define the theory's ontology.

---

# 7. Decision gates

## Gate 1 — Physical boundary algebra

Identify an independently specified physical boundary and its actual accessible degrees of freedom.

## Gate 2 — Connected spectral geometry

Obtain genuinely connected compatible spectral geometry, with physical gluing and overlap calibration.

## Gate 3 — Variable area and volume

Obtain independently reconstructed variable spectral area.

Assess separately whether a meaningful three-dimensional enclosing volume is available.

## Gate 4 — Independent boundary statistical measure

Construct the actual physical boundary state count or trace, including all gluing and gauge restrictions.

## Gate 5 — Physical geometric charge

Identify an independently defined physical boundary generator or conserved exchange charge.

## Gate 6 — Charge–area correspondence

Establish or rigorously test

\[
d\langle Q_G\rangle=\kappa\,dA_{\mathrm{spec}}
\]

on the appropriate physical domain.

## Gate 7 — Full entropy–area correspondence

Establish or rigorously test

\[
dS_{\mathrm{geom}}
=
\eta\,dA_{\mathrm{spec}},
\]

including sector populations and conditional-state contributions.

## Gate 8 — Local matter compensation

Establish

\[
dS_{\mathrm{geom}}+dS_M=0
\]

in the same connected physical theory.

## Gate 9 — Nontrivial common gravitational variation domain

Obtain nonzero coupled area and matter entropy responses under independently justified physical constraints, including fixed physical volume where possible.

## Gate 10 — Common spectral–modular gravitational realization

Determine whether the same model possesses the required physical relativistic modular structure and normalization, or precisely identify the remaining WP-M integration requirements.

Report each gate separately.

---

# 8. Levels of scientific success

Evaluate foundational and realization progress independently.

## Foundational levels

### B0 — Physical boundary definition

A rigorous classification of boundary entropy, physical interface algebras and candidate charges.

### B1 — General connected-boundary theorems

Substantive mathematical results concerning gluing, genuine spectral compatibility and statistical counting.

### B2 — Conditional charge–area mechanism

Precise necessary or sufficient conditions relating independently defined physical geometric charges to spectral area.

### B3 — Derived local boundary equilibrium

An independently motivated physical mechanism establishing the spectral-area entropy relation and matter compensation on a common nontrivial domain.

### B4 — Derived gravitational entanglement equilibrium

The above mechanism applies to appropriately reconstructed relativistic physical regions with the required volume, modular stress and normalization.

## Realization levels

### C1 — Connected physical interface

Actual connected boundary relationships and physical gluing are realized.

### C2 — Connected variable spectral geometry

The same system independently realizes compatible variable spectral area.

### C3 — Connected statistical boundary law

The same system realizes an actual independently derived physical boundary entropy–area correspondence.

### C4 — Connected spectral-area matter compensation

The same system satisfies the complete entropy–area and local matter compensation certificates on a nontrivial physical domain.

### C5 — Fixed-volume gravitational equilibrium

The same model possesses an independently reconstructed three-volume, physically justified fixed-volume variations and the appropriate gravitational entropy balance.

### C6 — Complete spectral–modular gravitational realization

The same model additionally possesses the required relativistic localization, vacuum modular structure and independently justified gravitational normalization.

Do not combine results from different models into a higher realization score.

---

# 9. Deliverables

Create the directory

`WP17_physical_boundary_charges_and_connected_spectral_modular_equilibrium/`

Produce:

- `WP17A_physical_relational_boundaries.md`
- `WP17B_physical_geometric_charges.md`
- `WP17C_modular_generators_and_boundary_gluing.md`
- `WP17D_connected_spectral_geometry.md`
- `WP17E_connected_boundary_statistical_mechanics.md`
- `WP17F_reference_selection_and_modular_populations.md`
- `WP17G_local_matter_compensation.md`
- `WP17H_common_connected_boundary_realization.md`
- `WP17I_common_measure_and_gravitational_normalization.md`
- `WP17J_spectral_modular_gravitational_integration.md`
- `WP17_final_synthesis.md`

Also produce:

- A prior-package preservation manifest and final integrity audit.
- A physical boundary definition ledger.
- A boundary charge and symmetry ledger.
- A connected geometric gluing ledger.
- A spectral compatibility ledger.
- A physical state-counting and trace ledger.
- A reference-state selection ledger.
- A theorem-dependency graph.
- A full common-model compatibility audit.
- A tangent-space and residual certificate ledger.
- A negative-result ledger.
- A primary-source verification ledger.
- A research log.
- A dedicated interface report for WP-M.
- Complete proofs of new mathematical results.
- Reproducible implementations and datasets for all new physical tests.
- A complete reproduction guide.

If substantive progress is obtained, prepare a focused theoretical manuscript.

Possible titles:

**Physical Boundary Charges and Spectral Area in Quantum Relational Theory**

**Connected Quantum Interfaces and the Statistical Origin of Gravitational Equilibrium**

**Spectral Geometry, Boundary Charges and Quantum Statistical Compensation**

**From Physical Quantum Gluing to Gravitational Entanglement Equilibrium**

Choose a title justified by the actual results.

Do not submit manuscripts or contact external researchers without explicit approval.

---

# 10. Final scientific questions

WP17 must answer:

**Q1.** What constitutes a physical boundary in the general quantum relational framework?

**Q2.** Which entropy associated with that boundary is the appropriate candidate gravitational geometric entropy?

**Q3.** Can local genuine spectral geometries be physically glued into a connected boundary?

**Q4.** What geometric and resource compatibility conditions are required on overlaps?

**Q5.** Can connected spectral geometry be described through a local atlas of genuine spectral fibers rather than one global Euclidean embedding?

**Q6.** Can the connected boundary possess independently variable spectral area and physically reconstructed enclosing volume?

**Q7.** How do gluing constraints modify physical boundary state counts?

**Q8.** Can a connected-boundary statistical entropy–area law be derived with controlled first variations?

**Q9.** Which physical charges naturally arise from quantum relational gluing?

**Q10.** Can those charges be independently defined and operationally measured?

**Q11.** Can a geometric charge–area relation be derived without importing gravitational dynamics?

**Q12.** What symplectic, algebraic or operational structures are required by that relation?

**Q13.** Could a physical modular boost generator supply the relevant boundary charge?

**Q14.** What distinguishes a central entropy-counting operator from a physical geometric symmetry generator?

**Q15.** Can independently derived physical conservation laws generate geometry–matter statistical compensation?

**Q16.** Can common thermodynamic potentials connect the geometric charge to the entropy variation?

**Q17.** How does the physical statistical reference avoid or account for the sector-population cancellation of the area-dependent counting term?

**Q18.** Can the charge-derived entropy density and the microstate-counting density be independently matched?

**Q19.** Can the connected model produce genuine nonzero matter and geometric responses on the same physical domain?

**Q20.** Can these responses satisfy a common entropy–area relation across multiple independent variations?

**Q21.** Does the complete tangent-space certificate support or obstruct that relation?

**Q22.** Can local equilibrium be transferred through physical boundary constraints without imposing entropy-designed regional budgets?

**Q23.** How do physical flux and boundary correlations modify local statistical equilibrium?

**Q24.** Can the same model realize a family of compatible overlapping regions?

**Q25.** Can the proposed entropy–area coefficient be universal within the physical geometric phase?

**Q26.** Can boundary counting, actual replicas and physical charge normalization be derived from one common measure?

**Q27.** Which precise relativistic and modular structures remain to be supplied by WP-M?

**Q28.** Does WP17 obtain a genuine common realization of variable spectral area, physical boundary entropy and local matter compensation?

**Q29.** Does the resulting mechanism derive Jacobson equilibrium, or does it remain conditional on additional physical hypotheses?

**Q30.** What is the strongest genuinely new model-independent theorem, physical realization or obstruction established?

---

# 11. Guiding scientific hypothesis

The results of WP15 and WP16 suggest that the gravitational statistical principle may be rooted in a physical exchange of quantum relational charges.

Quantum geometric relationships possess an asymptotic resource structure that can determine intrinsic geometry.

Physical boundary relationships possess actual statistical degrees of freedom and gluing constraints.

The independently defined physical transformations of those relationships may possess conserved or symmetry-generated charges.

If a common physical structure relates these ingredients, the gravitational entropy law may emerge through

\[
\boxed{
\begin{aligned}
&\text{Physical quantum relational gluing}\\
&\downarrow\\
&\text{Geometric boundary charges}\\
&\downarrow\\
&d\langle Q_G\rangle
=
\kappa\,dA_{\mathrm{spec}}\\
&\downarrow\\
&dS_G
=
\lambda\,d\langle Q_G\rangle
=
\eta\,dA_{\mathrm{spec}}.
\end{aligned}
}
\]

Physical statistical equilibrium would independently provide

\[
dS_G+dS_M=0.
\]

Together,

\[
\boxed{
\eta\,dA_{\mathrm{spec}}+dS_M=0.
}
\]

For the appropriate independently reconstructed relativistic modular regions, the weighted spectral curvature theorem would then give

\[
\boxed{
d\langle K_B\rangle
=
2\pi\eta\,
d\mathcal S_{\mathrm{spec}}[w_B].
}
\]

The physical boundary charge is a proposed mechanism linking the three pillars. Its existence and geometric normalization are not established.

The statistical area law of WP16 supplies an alternative or complementary route, whose compatibility with the charge mechanism must be investigated rather than assumed.

The connected physical realization is essential because it forces the geometry, entropy, charges and matter response to refer to the same quantum relationships.

**The objective of WP17 is to discover the common physical mechanism that makes the independently established structures of Quantum Relational Theory compatible, and to demonstrate that mechanism in one connected boundary theory.**

Do not assume the answer in advance.

Preserve the generality of Quantum Relational Theory and all previous research.
