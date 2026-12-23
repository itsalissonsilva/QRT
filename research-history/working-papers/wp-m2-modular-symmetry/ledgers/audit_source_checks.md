# Primary-source checks for the independent WP-M audit

28 November 2026. This is a record of what was actually inspected, not a claim that every cited paper has been independently reproved. The local source is the inherited WP-M package; the external checks below are primary research papers. Proofs supplied independently in this package are in [audit_proofs.md](../proofs/audit_proofs.md). Earlier ledgers remain unchanged. Q/P/D/G/U have the meanings declared in that file.

## S-AZ — Half-sided modular inclusions and domains

**Source:** H. Araki and L. Zsidó, *Extension of the structure theorem of Borchers and its application to half-sided modular inclusions*, [arXiv:math/0412061, v3, 14 September 2005](https://arxiv.org/pdf/math/0412061).

**Inspected:** §2, Theorem 2.1 and equations (2.13)–(2.21), including the domain-intersection and essential-self-adjointness statements; §7's setup and selected steps, especially the translated-algebra and compression identities. The whole 48-page proof was not reread in this audit.

**Use and scope:** common standard forms and compatible faithful weights, negative half-sided inclusion, then the positive closure of the logarithm difference. In the vector-state application both algebras must be cyclic and separating on the same Hilbert space. The theorem supplies an affine group; “lightlike” is an interpretation requiring further geometry. The source's sign agrees with WP-M D.1. This is an imported theorem with its exact statement checked, not a numerical inference or a new proof. Q: standard-pair mathematics; P/U: physically selected inclusion; G: none for the abstract affine result. No resource conversion theorem is supplied by this paper.

## S-GLW — Standard inclusions, completion and current factors

**Source:** D. Guido, R. Longo and H.-W. Wiesbrock, *Extensions of conformal nets and superselection structures*, [arXiv:hep-th/9703129, v2, 11 July 1997](https://arxiv.org/pdf/hep-th/9703129).

**Inspected:** §1, Theorem 1.2 and proof; Lemma 1.3 and proof; Theorem 1.4, Corollary 1.5, Theorem 1.6, Corollaries 1.7–1.8 and their local arguments. References imported within those proofs, including the earlier type-classification theorem, were not all reread independently.

**Use and scope:** the standard inclusion includes cyclicity of the relative commutant. Corollary 1.7 identifies its unique strongly additive conformal completion. Lemma 1.3 equates real-line Haag duality, strong additivity and the stated relative-commutant identity **within a local conformal precosheaf**, not for an arbitrary operational index system. Corollary 1.8 has direct-integral and trivial components; factoriality is additional. AU4 separates this completion from accessible interval equality. AU7 uses the nontrivial factorial current-net case. Q: modular theory; G: circle/line structure in the net comparison; P: local vacuum assumptions. There is no genuine resource-preorder bridge in the source.

## S-BGL93 — Projection and the representation-relative BW issue

**Source:** R. Brunetti, D. Guido and R. Longo, *Modular structure and duality in conformal quantum field theory*, [arXiv:funct-an/9302008, v1, 25 February 1993](https://arxiv.org/pdf/funct-an/9302008).

**Inspected:** §3, assumptions (a)–(b), Theorem 3.1, Lemma 3.2, Theorem 3.3, and the final projection construction on preprint pp. 19–21. In particular, the two statements being distinguished are geometric modular action and equality with specified boost implementers.

**Audit conclusion:** the projected net retains a modular geometric action. Hidden-direction translations act internally. Therefore this is not evidence that no modular Poincaré action exists. The displayed twist of one boost subgroup does not, on its own, verify all higher-dimensional Lorentz relations; this audit does not rely on that compressed final assertion as its full-group example. The primary full-group control is S-MOR below. The linked author-hosted published copy returned 404; only the identified preprint version was inspected. Q: internal/unitary actions; G: the projection of supplied Minkowski nets; P: original vacuum net. No algebra-first geometry or resource bridge is proved.

## S-BGL94 — The missing unitary lifting theorem

**Source:** R. Brunetti, D. Guido and R. Longo, *Group Cohomology, Modular Theory and Space-time Symmetries*, [arXiv:funct-an/9401002, v1, 18 January 1994](https://arxiv.org/pdf/funct-an/9401002), subsequently published in *Reviews in Mathematical Physics* 7 (1995).

**Inspected:** §1.4–§1.8, the weak Lie extension definition, Lemma 1.5, Proposition 1.6, Theorem 1.7 and Corollary 1.8; §2's setup, Proposition 2.2, Theorem 2.3 and proof, Propositions 2.4/2.7, Lemmas 2.5/2.6, and Corollary 2.8. The original Moore theorem invoked in §1 was not separately reproved/read.

**Use and scope:** Theorem 2.3 gives the canonical positive-energy unitary representation of the universal covering Poincaré group for the local, isotone, cyclic, separable-Hilbert-space precosheaf with geometric modular covariance in spacetime dimension greater than two. Wedges are generated additively from bounded local algebras. Lemma 2.6 and §1 supply the group-law/central-extension step missing from WP-M E.4; duality removes the central boost defect. Descent and uniqueness among all covariant representations are separate; distal split enters Corollary 2.8. This is a supplied-Minkowski theorem, not algebra-first emergence. It has no resource-semiring hypothesis. AU8 is its audited application.

## S-MOR — A full Lorentz twist with the same geometric modular net

**Source:** V. Morinelli, *The Bisognano–Wichmann property on nets of standard subspaces, some sufficient conditions*, [arXiv:1703.06831, v2, 5 February 2018](https://arxiv.org/pdf/1703.06831).

**Inspected:** introductory definitions (1)–(2); §5, Theorem 5.1 and the explicit construction on pp. 15–17, including the two representations and their modular interpretation; Proposition 5.2's additional PCT condition. Earlier sufficient-condition sections were not fully audited.

**Exact control:** on the same standard-subspace net, the source compares a canonical representation with one tensored by a nontrivial real unitary Lorentz representation. The former has the BW identification; the latter need not. Both act covariantly. The additional representation is internal, and the massive construction contains infinitely many spins. Thus failure relative to one specified representation does not negate modular covariance or the existence of a canonical representation. Q: standard subspaces; G: known Poincaré representation and wedge localization. Second quantization is an additional passage when discussing von Neumann nets. No physical resource action is provided.

## S-BT — The neutral complex fermion subnet

**Source:** M. Bischoff and Y. Tanimoto, *Construction of wedge-local nets of observables through Longo-Witten endomorphisms. II*, [arXiv:1111.1671, v3, 24 September 2017](https://arxiv.org/pdf/1111.1671), *Communications in Mathematical Physics* 317 (2013), 667–695.

**Inspected:** §§2.1–2.2 (vacuum net, fixed-point representation and character argument); §3.2's charge-zero character; §3.3's current construction, the local embedding argument and Proposition 3.8 with proof. The energy estimates were inspected as part of the argument, not independently reconstructed term by term. A separate old author-hosted PDF returned 404; the arXiv version was available.

**Use and scope:** Proposition 3.8 identifies the single complex free fermion's U(1)-fixed subnet, restricted to its neutral vacuum Hilbert space, with the current net. It does not identify every globally neutral multiflavor/multichiral algebra with that single current algebra. AU7 proves faithfulness of restriction on the containing local fixed-point algebra and then uses this subnet only to supply charged transporters. Q: CAR/current nets; G: supplied circle localization; P: that specific free vacuum and compact gauge convention. No microscopic scaling theorem or resource theory is supplied by this identification.

## S-BSM — Strong additivity at the omitted point

**Source:** D. Buchholz and H. Schulz-Mirbach, *Haag duality in conformal quantum field theory*, [DESY 90-040 primary scan](https://bib-pubdb1.desy.de/record/573564/files/9006476.pdf), *Reviews in Mathematical Physics* 2 (1990), 105–125.

**Inspected:** §4, equation (4.21) and the following paragraph, preprint pp. 19–20. The old scan's text extraction is imperfect; its argument uses point-removing test-function approximation and a nonzero weak limit of Weyl operators. The full paper's earlier representation analysis was not independently reproduced.

**Use and scope:** this is the primary historical support for current-net Haag duality on the line, hence strong additivity under the conformal-net assumptions. To avoid relying on an unexplained cutoff estimate, AU7 gives a separate explicit logarithmic-capacity proof in the H^{1/2} one-particle seminorm. That proof is the audit's certificate for the missing analytic step; it does not assert any new priority. Q: Weyl representation; G: line/circle; P: current vacuum. No resource bridge.

## S-TAN — Cross-check on the current net

**Source:** Y. Tanimoto, *Ground State Representations of Some Non-Rational Conformal Nets*, [Symmetry 10 (2018), 415](https://www.mdpi.com/2073-8994/10/9/415).

**Inspected:** §3.1, current Weyl construction, Lemma 2 and proof, and the explicit attribution of strong additivity to S-BSM (4.21).

**Use and scope:** checks the one-particle seminorm and strong continuity needed in AU7. Its citation to strong additivity is a pointer, not treated as an independent primary proof of that earlier result; S-BSM and the direct proof provide that support. Its variety of ground-state representations also prevents claiming unique physical vacuum selection from the bare current algebra. No resource interpretation is inferred.

## Imported sources not independently reverified in this audit

The inherited ledger already identifies Borchers' original commutation theorem, Takesaki's conditional-expectation theorem, CAR twisted duality, massive split results, Malament/HKM causal uniqueness, bounded-region modular flow results, Strassen theory and its quantum-functional examples. This audit does not silently upgrade all of those entries to fresh proof verification. AU4's optional invariant-subalgebra criterion explicitly imports Takesaki; its expectation obstruction is proved directly. AU7 proves the compact-group restriction/commutant step directly, while the particular free net's twisted duality and factorial vacuum properties remain stated imported structural inputs.

Kähler–Wiesbrock's detailed higher-dimensional configuration was unavailable in the earlier work. No fresh access or independent verification is claimed here. Guido's 1995 modular-covariance preprint was located but its proof was not used. The conformal geometric formulas are checked algebraically in AU10; the general field-theoretic BW/stress-tensor theorems are not inferred from these elementary calculations.

## Verification verdict

The critical external corrections have primary support: S-BGL94 repairs unitary lifting; S-MOR corrects the counterexample's target; S-BT and S-BSM support the neutral transporter mechanism with a new explicit verification of the cutoff estimate. The physically selected continuum limit, operational accessibility of arbitrarily small carriers, genuine resource covariance, and any common emergent spacetime remain separate antecedents or unresolved claims. None is supplied by a literature title or abstract.
