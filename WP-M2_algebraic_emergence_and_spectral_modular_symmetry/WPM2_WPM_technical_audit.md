# WP-M2 — Independent technical audit of WP-M

28 November 2026. The valid WP-M obstruction, reconstruction and gauge-reduction results survive, with several material corrections. The original files are preserved. This audit is a supplement; its replacement proofs are in [audit_proofs.md](proofs/audit_proofs.md), exact external inspections in [audit_source_checks.md](ledgers/audit_source_checks.md), and local reading scope in [audit_reading_log.md](ledgers/audit_reading_log.md). No claim of historical novelty is made.

**Status vocabulary:** retained = the stated implication survives with its declared hypotheses; qualified = missing hypotheses or scope are made explicit; corrected = the original formulation is false or its proof does not establish the advertised conclusion; imported = a cited theorem supplies a specified step; unresolved = this package does not derive the required physical antecedent. Q denotes general quantum mathematics, P independent physical input, D structure derived earlier in the same argument, G supplied geometry and U unresolved physical hypotheses. The old reports used different letter conventions; their labels are not mechanically copied into this classification.

## Mandatory audit A — Finite normalization and unbounded geometry

**Corrected:** a fixed finite-party genuine spectral point, full-party normalization and one fixed finite physical calibration cannot produce an unbounded Euclidean distance. Local restriction gives

\[
1\le F(D_S(q))\le F(D_V(q))=q,
\qquad d_V(i,j)=\lambda_V\log_2F(D_{ij}(2))\le\lambda_V.
\]

A fixed finite set also cannot index all distinct points of a continuum section. This is an exact obstruction, not a finite-size numerical discrepancy. It affects the global interpretation of WP-M F.2, rather than the separate invariant-length theorem.

The correct replacement uses finite regional points with physical scales. On U⊂V the normalization exponent e_UV and scale must obey λ_U=λ_V e_UV, while normalized restrictions compose. Padding by trivial parties does not preserve coherent direct sum, so an arbitrary power of a character is not automatically a character. The actual type-block normalization proof, directed gluing, scale cocycle and completion are supplied in [atlas_proofs.md](proofs/atlas_proofs.md), F.1–F.4. The required compatibility concerns all tensor evaluations on overlaps; matching pair prices alone does not prove it. Unbounded distance requires unbounded regional calibrations along cofinal regions.

**Retained:** Euclidean-invariant length metrics inducing the ordinary topology are proportional to Euclidean distance. AU6 gives an independent proof; F.5 gives another elementary proof. Symmetry, topology and lengthness are antecedents, not conclusions of normalization. Snowflakes retain Euclidean invariance while failing lengthness. Q: genuine resource semiring; P: physical placement/calibration; D: compatible regional data when proved; G: Euclidean space only in rigidity/comparison; U: physical selection of that atlas and symmetry. Relevant controls: 23, 30–34.

## Mandatory audit B — Continuum relays and global schedules

**Corrected:** overlap of finite null-coordinate bands is not causal ordering of their centers. Arbitrarily many small overlapping windows can accumulate a finite spacelike drift. “Maximum radius tends to zero” alone is insufficient.

AU3 defines vanishing-budget reachability using actual finite schedules, endpoint convergence and the aggregate bound

\[
E_k=\sum_j(r_{k,j}+r_{k,j+1})\longrightarrow0.
\]

Each increasing-time commutator link has Δu_j,Δv_j≥−(r_j+r_{j+1}); summation rules out every spacelike limit. A sequence with k links, radii 1/k and displacement (−1/k,6/k) per link is an explicit counterexample to radius-only control. This is a continuum argument and covers growing chain lengths.

The converse is proved under a stated control class: nonabelian chiral interval algebras containing M₂ carriers; preparation/readout; local swaps; a common admissible product background; and valid finite process composition. A timelike pair uses two links through (u_p,v_q), with an explicit swap between the chiral carrier factors. A null pair uses one shared carrier. Shrinking the fixed finite schedule gives the causal product order. Bare algebra containment does not establish physical implementability or a uniform energy cost for shrinking operations.

**Also corrected:** WP-M B.3's two-link relay condition does not imply arbitrary-length compatible schedules. AU2 gives a fixed-switch three-stage erasure counterexample: every pair can be enabled, but no complete chain transmits. A sufficient replacement is extension of every witnessed prefix with its background and carrier contrast preserved. A nonzero-determinant binary-channel class provides a direct inductive certificate. Strict grading still proves that graph reachability is a partial order, independently of implementability.

**Further correction:** B.5's internal grade-respecting relay condition does not ensure coarse path lifting. AU11's coarse cell is entered at its late port and exited at its early port; an internally available early-to-late relay cannot repair that mismatch. Require compatible entry-to-exit paths, plus AU2's schedule extension. Q: channels/algebraic locality; P: intervention class, backgrounds, grading and scheduling; G: the supplied chiral continuum for AU3; U: derivation of this control class from microscopic resources. Controls: 2–6, 38, 42.

## Mandatory audit C — What operational completeness does

**Retained with a sharper dependency statement:** WP-M E.2's local isotone operational net, positive strongly continuous translation group, invariant reference vector and interval Reeh–Schlieder property already make the half-line inclusion standard, including relative-commutant cyclicity. Locality supplies separation and the interval algebra lies in the relative commutant. Borchers gives half-sided modularity; the standard-inclusion theorem reconstructs the affine/Möbius representation and its strongly additive completion. E5 is not needed for these steps.

The translation group is canonically identified by its modular commutation relation. Locality/isotony give A_op(I)⊂Â(I). The completeness equation E5 then supplies exactly the reverse inclusion. Thus the equality with accessible intervals is substantial physical input, whereas the positive modular representation, its normalization and the completed net are genuine deductions. Neither part should be discarded or conflated.

AU4 offers an alternative sufficient test: invariance of the independently accessible interval algebra under the reconstructed interval modular group. Takesaki supplies a state-preserving expectation; cyclicity for the accessible algebra and separation for its completion force that expectation to be the identity. The test is useful when physical generators independently establish the invariance. It has not been derived for an arbitrary substrate. It is not a claim that exact equilibrium coarse-graining generates proper common-standard inclusions; the same expectation argument excludes that mechanism.

GLW's equivalence between strong additivity, real-line Haag duality and interval identities is used in its conformal-precosheaf category. One cannot apply it to an arbitrary line-indexed operational family before the necessary covariance, locality and cyclicity are established. Factoriality/irreducibility are not automatic in a direct-integral standard inclusion.

For WP-M E.3, the Borchers-triple route in 1+1 is retained with explicit continuous covariant translations, invariant standard Ω and the joint spectrum condition. Wedge duality and diamond intersection completeness are sufficient for equality with the operational diamond net. The written “iff” converse is not established without assumptions recovering wedges from bounded diamonds, such as the appropriate wedge additivity/exhaustion. The audited result asserts the sufficient direction; it does not label those hypotheses logically necessary. Q: modular theorems; P: physical operational net/state/translation covariance; G: supplied line or 1+1 geometry; U: independent origin of completeness. Controls: 10–14, 35, 37–40.

## Mandatory audit D — Four meanings of modular covariance

These claims are distinct:

| Claim | Data needed; what it does not say |
|---|---|
| A Poincaré representation exists | A true, continuous unitary group law and covariance; no automatic modular identification |
| Wedge modular groups act geometrically | Their adjoint actions move local algebras by specified boosts; a supplied incidence/boost geometry is involved |
| BW holds relative to a specified U | Modular unitaries equal the indicated boosts of this U, with normalization fixed |
| A canonical modular representation exists | A lifting/reconstruction theorem identifies a true group representation from the modular configuration |
| Every covariant representation is that canonical one | Extra uniqueness assumptions eliminating internal twists are needed |

**Corrected:** WP-M E.4's cited BGL93/Morinelli examples do not establish the claimed failure of geometric modular covariance from the other listed hypotheses. Morinelli explicitly constructs a modular-covariant net with a canonical representation satisfying BW and another covariant representation failing that specified identification. The claim “modular covariance in one representation, not another” in the old hierarchy should read “BW identification with one representation, not the other.” Geometric modular covariance is a property of the net, reference state and geometric action being compared.

BGL93's projection retains hidden-direction internal translations; its displayed one-boost twist does not by itself certify all higher-dimensional Lorentz relations. The full-group example used here is Morinelli §5. No conclusion that the projected theory lacks any modular geometric symmetry is drawn. The physical implication sought by WP-M remains unproved by this package; the mistaken counterexample is withdrawn, without asserting that the implication is true. Source checks S-BGL93 and S-MOR record exactly what was inspected. Controls: 17, 18, 24, 28, 29, 39, 40.

## Mandatory audit E — The group-law and central-extension gap

**Corrected proof, retained conditional conclusion:** WP-M E.4's short argument is insufficient to pass from geometric automorphisms to a strongly continuous unitary Poincaré representation. If W_g implements the indicated action, W_g W_h W_gh* can be a nontrivial vacuum-preserving internal symmetry. The obstruction is not automatically a scalar phase. Individual continuous boost subgroups do not prove the cross-relations or a global group law.

There is an applicable primary theorem: BGL's *Group Cohomology, Modular Theory and Space-time Symmetries*, Theorem 2.3, with Lemma 2.6 and the weak Lie extension theorem in §1. The required setting is a local isotone precosheaf of bounded algebras on **supplied Minkowski space**, separable Hilbert space, Ω cyclic for local algebras, additive wedge generation, and geometric modular covariance, in spacetime dimension greater than two. The output is a canonical vacuum-preserving positive-energy representation of the **universal covering** Poincaré group with the correct modular boosts. AU8 states the audited replacement and distinguishes it from a formal commutator calculation.

The kernel in the modularly generated group is central because vacuum-preserving internal symmetries commute with modular operators. The source's extension argument and duality then supply the lifting and boost identification. Descent to the ordinary group requires trivial action of the covering kernel. Uniqueness of the canonical modular representation is not uniqueness of every covariant representation; distal split is one sufficient additional condition in the source.

E.4's double-cone equality is still supplied by its intersection hypothesis. A statement that half-sided inclusions can have trivial or nonstandard intersections is not, without further work, a counterexample satisfying every higher-dimensional modular-covariance/net hypothesis. Moreover, if Reeh–Schlieder is required for each bounded local algebra on a nontrivial Hilbert space, those local algebras are already non-scalar. Avoid treating all entries in E.4's “missing implication” list as independent sharp impossibility theorems. Q: lifting theorem; G: Minkowski incidence/dimension and boosts; P/U: physically valid local precosheaf and modular covariance. Controls: 13–18, 28, 29, 39, 40.

## Mandatory audit F — Gauge reduction and conformal neutral localization

**Retained:** D.8–D.11's compact-group restriction and exact neutral-generation criterion, with the common-standard hypotheses. AU7 reproves the restricted Tomita step rather than assuming fixed points commute with localization. Gauge averaging identifies the neutral cyclic subspace; separation makes restriction faithful on each containing fixed-point algebra. Central parity makes the twist trivial on fixed elements, yielding ordinary commutants only after the correct reduction.

For the two complementary wedges define M=F(W_l)∨F(W_r) and B=F(W_l)^G∨F(W_r)^G. Then the operational diamond and the ordinary neutral modular candidate are the commutants of π₀(M^G) and π₀(B), respectively. Faithfulness proves equality iff B=M^G. The right side is the exact missing charge-transporter condition; it is not an automatic fixed-point identity.

For compact abelian G with charged isometries, the Fourier-spectral decomposition reduces B=M^G to one neutral-generated transporter per charge. The factorization is displayed in AU7. For separated split components with nontrivial charges, an independent gauge action on one component fixes B while moving an opposite-charge product. D.12's strict inclusion is retained in that setting. Split alone, without charged sectors, does not imply strictness.

The three flagged ingredients of D.13–D.14 are now addressed:

1. **Strong additivity:** the current's H^{1/2} one-particle norm admits a logarithmic point-cutoff with vanishing norm. AU7 gives the explicit upper-half-plane energy estimate, smooth approximants and strong Weyl limit. A sharp cutoff is not used. Buchholz–Schulz-Mirbach §4 is also inspected.
2. **Boson–fermion identification:** Bischoff–Tanimoto Proposition 3.8 and its subnet/character proof identify the single complex fermion's neutral vacuum subnet with the current. The precise Hilbert-space restriction is retained.
3. **Charged isometries:** type III factoriality of a proper fixed-point interval, transferred through faithful restriction, lets a nonzero charged CAR partial isometry be completed by a neutral isometry. Charges ±1 generate all integers. Strong additivity through conformal infinity puts their opposite-charge transporters in the join of the two neutral half-lines.

Choosing one flavor/chirality embeds those transporters into WP14's diagonal-global-U(1) system. This proves the needed neutral-generation condition for that **specific conformal vacuum limit**, assuming its imported free-net standardness, twisted duality and factoriality. The whole multiflavor neutral net is not replaced by a single current net. The result does not transfer to massive separated components, and it is not a proof of the microscopic continuum limit itself. Q: compact gauge/Tomita/CAR theory; P: declared collective neutral access and state; G: chiral circle/infinity and complementary wedge geometry; U: physical emergence of this phase. Controls: 10, 11, 13, 18, 35, 37, 38, 42.

## Mandatory audit G — Additional proof qualifications

**Smooth sectionwise metrics.** WP-M F.3's overlap criterion is false as written. Smooth positive factors on disjoint slices can jump in time and have no continuous, let alone smooth, ambient extension. AU5 proves the correction: they must be restrictions of one smooth positive ambient factor. Joint smoothness in a foliation or compatible smooth functions on an open cover is sufficient. Off a single section normal derivatives remain free. Controls: 23, 31, 41.

**Noncommutation versus events.** B.1 is valid for the specified process map, admitted local unitary interventions and a separating family of input states. Structural noncommutation supplies the existence of a signalling witness in that class; it does not say the fixed reference state exhibits a signal, or that arbitrary spatial noncommutation is already temporally ordered influence. Retained-input unitary dilations in C.1 permit the exact commutant criterion. General CP pullbacks produce operator systems. A multiplicative-domain condition certifies multiplicativity, but is not necessary merely for the range to happen to be an algebra (an invertible depolarizing map is a counterexample to that converse). Infinite-dimensional ranges require the appropriate closure; they are not automatically von Neumann algebras. Controls: 1–3, 19, 20.

**Finite and infinite algebras.** D.4–D.6's finite common-standard obstruction, exact state-preserving expectation obstruction and bounded-dilation obstruction are retained. Their proofs are independent of numerical clipping. The vector-state illustration M₂⊗1⊂B(C⁴) in A.2 cannot be common standard on C⁴; the full matrix algebra has no separating vector there. Use a faithful state in standard form, or a single factor with faithful Schmidt data. In the infinite-product example use the incomplete tensor product relative to the reference vector, with modular factors fixing it. The algebra lattice with commutant is not generally an ortholattice, since M∩M′ can have nontrivial center. Controls: 9–12, 15, 16.

**Intersections.** Separation passes to subalgebras; cyclicity need not. D.7's spectator example is valid and its relative-commutant formula exhibits the failed cyclicity. A claim that every point intersection is C1 needs local definiteness or equivalent regularity; it is not true for arbitrary abstract families with a common spectator algebra. Normality of a group-action kernel requires that the selected family is actually invariant. Strong convergence of modular unitaries alone neither gives convergence of J nor commutes with intersections. D.15–D.16 retain their common-representation and separately assumed modular-convergence hypotheses. Controls: 13, 18, 37.

**Signs.** With σ_t=AdΔ^{it} and K=−logΔ, the interval point velocity is −2π(x−a)(b−x)/(b−a). WP-M E.2's positive field is the future-oriented K/(2π) field, not the σ_t point velocity. The diamond modular velocity is similarly −2πζ_D. WP14E already uses the correct distinction. The negative half-sided Araki–Zsidó convention remains consistent. AU10 provides the derivative explicitly.

**Order regularity.** An order isomorphism into a supplied causal manifold identifies order intervals set-theoretically. Smooth conformal uniqueness requires the theorem's dimension and regularity hypotheses. In 1+1, independent increasing null-coordinate homeomorphisms preserve causal order; a piecewise-linear one is nonsmooth. AU10 is a direct counterexample to unrestricted smooth uniqueness. B.6's locally finite obstruction is retained for its stated interval topology/T₁ condition; it does not classify every topology one might put on an order. Controls: 7, 8, 38, 39.

## Proposition-by-proposition disposition outside the mandatory issues

| Inherited claim | Audit disposition |
|---|---|
| A.1, interface underdetermination | Retain the precise criterion that the commutant of state/dynamics contains a unitary outside the subsystem stabilizer. Degeneracy language is an illustration, not a substitute for checking that criterion. |
| A.2, every ordered pair of six relational notions independent | Representative examples establish the displayed separations. They do not prove all thirty ordered nonimplications. Remove the universal quantifier unless all cases and meanings of “same data” are supplied. |
| B.2, constrained interventions | Retain for the declared neutral unitary class. The double-commutator fixed-point assertion is justified for bounded finite tracial generators; arbitrary unbounded Lindblad operators need domain/invariance hypotheses. |
| B.4, 2-Lipschitz influence | Retain: robust links survive a sufficiently small process perturbation. This does not exclude new weak links or establish exact definite causal order of the perturbed process. |
| C.3, time-slice | Retain as a conditional dynamical/access statement. It is not a consequence of order alone and explains noninjectivity beyond causally complete regions. |
| C.4, faithful localization | Retain the factor/nontriviality/separation sufficient proof. Counterexamples after deleting hypotheses do not establish logical necessity of each individual hypothesis. |
| C.5, timelike commutation | Retain in an ordinary chiral product with nonabelian local content. Use AU3 for an implemented relay conclusion. |
| D.1–D.2, affine group and Borchers covariance | Retain with exact common-standard domains, continuous group and positivity/compression inputs. Do not call the abstract positive direction lightlike before a spacetime interpretation. |
| D.3, modularly generated group | Retain the actual algebraic unitary/antiunitary action. Correct “ortholattice,” stabilizer and infinite-product qualifications in AU9. No finite-dimensional Lie group follows in general. |
| D.8–D.14, gauge results | Retain under AU7's exact standardness, gauge, charge and conformal-vacuum hypotheses. |
| E.1, cheap localization inclusion | Retain. A one-sided inclusion does not prove equality or standard bounded localization. |
| E.4, higher-dimensional theorem | Replace the proof by AU8/S-BGL94 and state all precosheaf and covering assumptions. Correct the alleged BW counterexample target. |
| F split-resource interface | A finite separated split family supplies intermediate type-I factors. Their choice, covariance, accessible free operations and genuine semiring realization remain separate. |
| G.2, geometric diamond flow | Retain in the stated conformal vacuum class, with AU10's sign. Non-vacuum, massive and disconnected cases require separate theorems; known examples do not classify every arbitrary region/state. |
| G.3, flat curvature-adjoint rigidity | Retain for n≥2 and a genuine independently calibrated metric. The curved-cylinder counterexample and degeneracy at n=1 remain. No physical metric or stress tensor is derived from the formal identity. |
| G.4, six-condition “iff” | Restrict to the stated causally completed regions with the specified central section and flat-domain hypotheses. The operational-interval antecedent already supplies interval structure; flat section rigidity alone does not classify arbitrary spacetime regions or all geometric modular flows. |
| H.1, checkerboard influence | Nonabelian overlap witnesses survive, but the center-causality/relay identification is replaced by AU2–AU3. |
| H.2, bosonic realization | Retain as a second supplied continuum conformal benchmark. It is not another microscopic scaling derivation or a common spectral-modular realization. |
| I and final synthesis | Retain the conditional equilibrium interface and the admission that no common curved spectral/modular physical realization was obtained. Apply the qualifications above to milestone language. |

## Stress tensors, gravity and the common-object boundary

A modular group on a type III algebra has no reduced density matrix within that algebra. The full standard-form generator −logΔ is a global operator in the representation. Writing a sharp regional integral of a stress tensor is an additional field-theoretic/regulator statement, not an immediate consequence of geometric modular automorphisms. It also requires units and an identified physical state family. A modular boost generator is not automatically a gravitational boundary charge.

The flat adjoint/area–volume identities remain valuable conditional geometry. WP15's finite expectation no-go, capacity/regulator warnings, reference-state sensitivity and lack of a common scalar-curvature realization are retained. WP-M2 must not join a successful fermionic localization benchmark, an unrelated genuine tensor-spectrum example and a separate geometric area identity into one alleged physical spacetime. Controls 38–42 specifically protect this boundary.

## Control coverage and what is not claimed

This audit independently supplies certificates for controls 4, 5, 6, 28–30, 32, 35 and the additional smoothness/sign qualifications. It rechecks the inherited algebraic certificates for 1–3, 9–13, 18 and 37 and retains their physical interpretation limits. Controls 7–8 and 38–42 are handled by explicit hypothesis boundaries and the low-dimensional regularity counterexample. The resource and cone controls 14–27, 31, 33–34 also require the separate WP-M2 resource, modular, cone and atlas reports; this audit does not label them all independently verified.

The strongest corrected conclusion is conditional reconstruction with explicit barriers: selected standard modular configurations can yield definite affine/conformal/Poincaré structures; exact gauge localization is provable in the specified conformal benchmark; a genuine compatible regional spectral atlas can support metric calibration. WP-M did not derive those physical antecedents from a spacetime-free substrate. The present corrections preserve that useful mathematics while preventing the antecedents, chosen representations, local control capabilities or separate physical systems from being hidden in the conclusion.
