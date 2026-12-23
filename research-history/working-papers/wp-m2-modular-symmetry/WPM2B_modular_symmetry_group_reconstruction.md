# WPM2B — Reconstruction from the modular symmetry group

28 November 2026. **Finding:** algebra-first modular reconstruction is mathematically substantive, but common standardness and resource preservation alone do not force Lorentz closure. Exact cross-relations and physical order remain separate tests. A concrete common-standard family has a modular closure containing an infinite product of circles.

## B1. The group and what it acts on

For the chosen common-standard pairs define the subgroup of unitary and antiunitary operators
\[
G_{\rm mod}^{\rm alg}=\langle\Delta_i^{it},J_i:i\in I,t\in\mathbb R\rangle.
\]
Keep this algebraically generated group distinct from its closure in the strong topology on unitary/antiunitary operators. Every generator fixes Ω. Conjugation always maps an algebra somewhere; it need not preserve the physically selected family. Let Aut(O) denote automorphisms of the entire relational object, including admissible embeddings, processes, composition, state, instruments and resources. The compatible subgroup is defined by requiring an actual lift into Aut(O); the rigorous common action and its possible kernel are in [C](WPM2C_genuine_resource_modular_compatibility.md).

**M2B.2** proves modular covariance under a state-fixing implementer. For antiunitary V, modular time reverses in the conjugation formula: VΔ_i^{it}V^{-1}=Δ_j^{-it}. This scalar-conjugation sign must not be omitted. Preservation of algebra inclusion is automatic only after preservation of the physical family is proved. Preservation of intervention costs or resource conversion is additional.

## B2. Exact half-sided theorem and conventions

**M2B.1 (imported Araki–Zsidó vector-state specialization).** Let N⊂M share a cyclic separating Ω and satisfy Δ_M^{it}NΔ_M^{-it}⊂N for t≤0. On Dom(logΔ_N)∩Dom(logΔ_M), the operator (logΔ_N−logΔ_M)/(2π) is essentially self-adjoint, with nonnegative closure P. For U(a)=e^{iaP},
\[
\Delta_M^{it}U(a)\Delta_M^{-it}=U(e^{-2\pi t}a),\quad
J_MU(a)J_M=U(-a),\quad
N=U(1)MU(-1).
\]
Also U(a)MU(−a)⊂M for a≥0, U(2)=J_NJ_M, and the modular groups generate the image of a strongly continuous affine-group representation. The full statement, including its domain assertion, is [Araki–Zsidó, Theorem 2.1, equations (2.19)–(2.25)](https://arxiv.org/pdf/math/0412061); the proof uses §7's nine-step argument. The reference-weight extension additionally requires faithful normal semifinite weights and the common dense GNS realization specified in §2(b).

Q: standard operator algebras and their modular objects. P/U: the physical system must supply the common reference and half-sided position. D: P and affine covariance. G: none. Properness gives P≠0. No relative-commutant cyclicity is required for this affine conclusion; it is required for stronger localization results. No lightlike interpretation is inferred at this stage.

For K_i=−logΔ_i, the formula reads P=(K_M−K_N)/(2π). Reversing inclusion orientation or modular-time conventions changes the matching signs. Formal commutators of arbitrary reduced logarithms are not a substitute for the theorem's domain conclusion.

## B3. What additional modular positions buy

| Input configuration | Verified output and qualification | Geometry carried by hypotheses |
|---|---|---|
| One proper common-standard HSM pair | Positive affine translation/dilation representation | One oriented nesting, no spatial dimension |
| HSM pair with cyclic relative commutant | Canonical strongly additive Möbius net in the GLW correspondence | A strong local-completeness relation; line/circle interpretation supplied by the theorem |
| Cyclic triple of pairwise commuting algebras with GLW half-sided factorization | Möbius net and representation | Cyclic complement incidence and orientation |
| Two opposite-sign HSM inclusions into a common anchor, with required conjugation identity | Two-dimensional Poincaré-type representation in the nondegenerate reconstruction theorem | The cross-relation couples the directions; two arbitrary HSM pairs do not |
| Modular intersections | Affine and, for a suitably signed triple, Lorentz/Möbius-type group relations | Standard intersections, asymptotic modular-product relations and sign pattern |
| BDFS geometric modular action | Poincaré representation and conditional modular spectrum results | Minkowski wedge order/intersection incidence, transitivity and continuity are supplied |
| Summers–White involutions | Abstract Minkowski realization under absolute-geometry axioms; local net needs order preservation | Reflection incidence axioms encode substantial metric geometry |

For the precisely verified GLW formulation, three algebras N_i (i mod 3) commute pairwise, Ω is standard for each, and N_i⊂N_{i+1}' is half-sided for the same GLW sign; their Theorem 1.2 constructs the net. Their Corollary 1.7 requires cyclicity for N'∩M. See [GLW §1](https://arxiv.org/pdf/hep-th/9703129). This is an algebraic derivation of the Möbius realization, not a derivation of the three-algebra configuration from physical access.

For standard real subspaces, [Neeb–Ólafsson §3.5, Definition 3.20](https://arxiv.org/pdf/1704.01336) requires a standard H_1∩H_2, two same-sign half-sided inclusions and an asymptotic modular-product identity J_{H_1}SJ_{H_1}=S^{-1}. Sign names differ between authors. In our explicit negative-time convention S=lim_{t→+∞}Δ_{H_1}^{it}Δ_{H_2}^{−it}; reverse both times consistently for the opposite convention. Their Theorems 3.22–3.23 connect these relations to affine and PGL_2(R) representations; the latter's connected group is locally SO^+(1,2). The original commutation step was recovered in Wiesbrock's *Symmetries and modular intersections*, Theorem 2, and is now proved explicitly as **M2B.6**. The cross-relation forces the two auxiliary HSM translation groups to commute; their difference need not be positive.

The original Wiesbrock preprints were recovered from the [TU Berlin archive](https://www-sfb288.math.tu-berlin.de/Publications/preprint-list/151/200). Their PostScript text retains some encoded mathematics, so claims below identify the readable statement/proof portions and do not pretend to a complete rendered formula audit. Kähler–Wiesbrock's detailed 3+1 configuration remains inaccessible; no guessed algebra count or theorem checklist is asserted for it.

For the recovered 2+1 construction, *Modular intersections of von Neumann algebras in QFT*, §3 Proposition 11, Theorem 14 and Theorem 16 supply a particularly instructive separation. In the original minus/plus conventions, four common-standard algebras N,M,L,N̂ satisfy:

1. The three modular-intersection conditions (N,M)−, (L,M)+, (L,N′)−.
2. A negative-time half-sided inclusion N̂⊂N, together with Ad J_M(J_N̂J_N)=J_NJ_N̂ and [Ad J_L(J_N̂J_N),J_N̂J_N]=0.
3. After constructing the translation representation T of R³, the separate condition J_N T(R³)J_N=T(R³).

Require N̂⊊N when invoking the faithful/nontrivial translation argument: Lemma 13's proof explicitly uses nontriviality. Conditions 1 and 2 yield Lorentz and commuting translation representations separately. **Condition 3 is an additional assumption needed in the cited Poincaré-combination theorem**, not a consequence of simply having the two representations. The proof then establishes the correct action on translations and the spectrum condition. Theorem 16 obtains a covariant local net by orbit assignment and intersections; the preceding paragraph explicitly warns that double-cone Reeh–Schlieder does not follow. These are imported reconstruction conclusions, not new proofs that physical access realizes conditions 1–3.

Their assumption classification is Q for modular theory, P/U for selection of the common reference and algebra configuration, D for the resulting representations/net, and G for the relational geometric content of the signed intersection and normalization requirements. Coordinates used to describe the resulting representation are not initial microscopic data; the strong algebraic relations that permit that interpretation are nevertheless supplied. [The source ledger](ledgers/modular_sources.md) records proof portions inspected and remaining integration/domain verification debts.

## B4. Lie closure is an additional result

**M2B.3** constructs a countable family of common-standard algebras on ⊕HS(C²). Each modular group rotates one summand; their closure contains T^N and cannot be a finite-dimensional Lie group. The example is not factorial, so it excludes the weak implication only. **M2B.5(a)** preserves the bounded-generator dilation obstruction.

Closing that family under its modularly generated orbit makes it algebraically invariant without changing the group. Thus mere selected-family invariance, if obtained by formal closure, still does not supply finite-dimensional Lie structure or independent physical accessibility.

A sufficient route is to prove exact finite-dimensional Lie-group relations, strong continuity and the relevant representation theorem, then differentiate on the dense smooth-vector/Gårding domain. A different sufficient route is a locally compact topological group with the no-small-subgroups property, subject to the precise Hilbert-fifth theorem hypotheses. Neither local compactness nor no-small-subgroups follows from strong generation by modular unitaries. Abstract finite-dimensional Lie closure alone also does not select the Lorentz group.

Under our sign convention, if D(t)=Δ_M^{it} and K=−logΔ_M, differentiating the affine law on smooth vectors gives [K,P]=−2πiP. A boost convention B=−K/(2π) then gives [B,P]=iP. This is one affine bracket. The full boost–boost, boost–translation and rotation brackets must arise from independent group relations, not a choice of names for K_i. Tensor products of independent HSM pairs yield commuting positive translations with an orthant positivity cone; [D](WPM2D_translation_cones_and_lorentzian_symmetry.md) gives the non-Lorentz control.

## B5. Reflections, points and physical order

[Summers–White §3, Theorems 3.1–3.2](https://arxiv.org/pdf/hep-th/0304179) separates two conclusions. Common standardness, family invariance and its absolute-geometry axioms construct a spacetime/group interpretation. An order-preserving identification with the original algebra family remains an extra premise for the local net. Their final discussion identifies exactly this gap. Resource compatibility could test an order assignment only if the resource data faithfully distinguish the relevant inclusions; preservation of a coarse set of resource values cannot supply missing incidence by itself.

Points need not be nontrivial intersections of shrinking observable algebras. Point-local algebras may be scalar. Involutions, prime filters or stabilizer orbits are candidate point labels only after the appropriate separation, topology and physical interpretation are proved. [E](WPM2E_spacetime_and_homogeneous_space_reconstruction.md) treats stabilizer selection.

The existence of some Poincaré representation, geometric action of modular groups, equality with boosts in a specified representation, modular covariance of a net, and Lorentz closure of the generated group remain distinct. The BGL93/Morinelli comparison and central-extension audit are in [the technical audit](WPM2_WPM_technical_audit.md).

## B6. Physical conclusion

The positive-compression bridge in [G](WPM2G_physical_selection_of_modular_configurations.md) derives one HSM configuration from independently stated operational conditions, conditionally on their realization. The genuine resource obstruction in [C](WPM2C_genuine_resource_modular_compatibility.md) restricts modular transformations before geometry. Neither presently supplies the cross-relations, faithful incidence or finite-dimensional Lie closure needed for a new relativistic emergence theorem.
