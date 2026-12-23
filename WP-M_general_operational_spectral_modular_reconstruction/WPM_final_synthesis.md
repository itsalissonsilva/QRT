# WP-M — Final synthesis

28 November 2026. **WP-M establishes a model-independent, conditional reconstruction hierarchy for emergent relativistic localization.** It proves operational–modular localization equivalence theorems with exact criteria (chiral, 1+1 and gauge-refined). It proves that the ordinary-commutant observable formulation holds in WP14's conformal limit, conditional on flagged standard facts, and fails strictly for split (massive) 1+1 theories. It also gives a symmetry-based spectral–modular compatibility theorem and the exact missing implication for 3+1.

**Highest level reached: M3**, with **M4 conditionally in 1+1** and **M5 as a conditional theorem without an \(n\ge2\) realization**. **M6 is not reached.** Gravitational equilibrium is not addressed beyond the interface (WP15).

The brief is preserved verbatim as [WPM_REQUEST.md](WPM_REQUEST.md). The earlier work packages are unchanged. Proofs are in [WPM_proofs.md](WPM_proofs.md). Ledgers:
- [assumptions](ledgers/minimal_assumption_ledger.md)
- [dependency graph](ledgers/theorem_dependency_graph.md)
- [literature](ledgers/literature_verification_ledger.md)
- [negative controls](ledgers/negative_control_ledger.md)
- [general vs model-specific](ledgers/general_vs_model_specific.md)
- [WP15 interface](ledgers/WP15_interface_summary.md)

## 1. Main results

1. **Operational foundations (A–C).**
   - Influence is a Heisenberg commutant condition, valid for arbitrary von Neumann algebras and declared (including gauge-restricted) intervention classes (B.1–B.2).
   - Relayed reachability gives a partial order under a supplied grading (B.3).
   - **No locally finite order is a manifold in its own interval topology** (B.6).
   - For retained unitary processes, operational locality is *equivalent* to absence of influence (C.1).
   - The operator-system, time-slice and faithfulness obstructions are exact (C.2–C.5).
2. **Modular reconstruction (D).**
   - The reconstruction theorems are classified by their geometric input, after primary-source checks of GLW, BGL93, Summers–White, BDFS, Kähler–Wiesbrock (statement level), Müger, Mund, Morinelli, Saffary and BJL.
   - A hierarchy H0–H6 of sufficient configurations is given.
   - Insufficiency certificates: finite no-go (D.4), expectation obstruction (D.5), bounded-generator obstruction (D.6), and a proper hsm inclusion with non-standard relative commutant (D.7).
3. **Gauge-reduction localization theorem (D.8–D.14).**
   - On the vacuum sector, commutants commute with gauge reduction (D.8).
   - Twisted field duality gives ordinary neutral duality (D.10).
   - The operational neutral algebra equals the ordinary relative commutant of separately neutral anchors **iff** charge transport between complement components is neutral-generated (D.11, D.11′).
   - Consequences: strict failure for split (massive) 1+1 theories (D.12, agreeing with Müger); equality in conformal 1+1 under a transporter-at-infinity condition (D.13); **and for WP14's limiting net (D.14)**. This removes WP14's stated qualification, modulo the flagged \(L^*\) facts.
4. **Operational–modular equivalence (E).**
   - **E.2:** positive-energy operational homogeneity plus interval completeness on a null ray is equivalent to equality with the net reconstructed from two algebras and \(\Omega\). Möbius covariance and geometric modular action are reconstructed.
   - **E.3:** the 1+1 version without chiral factorization.
   - **E.4:** a conditional 3+1 theorem whose only open hypothesis is modular covariance.
5. **Spectral–modular compatibility (F).**
   - Covariant price selection plus route additivity in the flat modular phase forces \(h_{\rm spec}=\lambda^2g_{\rm mod}|_\Sigma\) with one constant (F.2).
   - Euclidean embeddability is insufficient (snowflake control).
6. **Diamonds (G).**
   - The diamond generator \(\zeta_D\), \(w_D\) is the physical modular generator of an independently identified operational interval under E.2 in both null directions (G.2).
   - Curvature-adjoint compatibility follows in flat \(n\ge2\) (G.3) as a compatibility identity. The curved cylinder is retained.
7. **Realizations (H).**
   - Relayed chiral-product order equals the Minkowski causal order (H.1); this is the origin of WP14's checkerboard rule.
   - The U(1)-current net is a second, bosonic, gauge-free realization of E.2/E.3/G.2 (H.2).

**Reproducible checks.** The script [code/wpm_checks.py](code/wpm_checks.py) runs eight exact or finite checks, all passing ([data/wpm_checks.json](data/wpm_checks.json)). They verify conventions and finite mechanisms, not the infinite-dimensional theorems.

## 2. Levels

| Level | Status | Basis |
|---|---|---|
| M0 Dependency audit | **Reached** | D2 table; literature ledger with inspected passages |
| M1 General operational localization | **Reached** (conditional on supplied grading, interfaces, intervention class) | Theorem 1 = B.3 + C.1–C.4 (E0) |
| M2 Conditional modular reconstruction | **Reached** | H0–H6; D.1–D.7; D.8–D.11 |
| M3 Operational–modular equivalence | **Reached** | E.2, E.3, D.11–D.14 |
| M4 Relativistic causal geometry | **Conditionally reached in 1+1** (given a continuum operational phase); 3+1 only conditional with open O14 | E.3 + H.1 + G.1; E.4 |
| M5 Spectral–modular spacetime | **Conditional theorem only**; realized only for \(n=1\), where it is weak | F.2 |
| M6 General emergent causal diamonds | **Not reached** | No common model with conformal modular localization *and* genuine \(n\ge2\) spectral geometry; 3+1 modular covariance open |

Foundational levels are distinct from the number of realizations. WP14 (fermionic) and the U(1)-current net (bosonic) both realize M3 and M4 in 1+1. Neither realizes M5 in \(n\ge2\).

## 3. Answers to the thirty questions

### Q1. Minimum abstract structure for causal localization
Required:
- interface algebras with embeddings;
- admissible transformations with sequential/parallel composition;
- a declared intervention class;
- a supplied grading (acyclicity);
- a relay/compatibility condition;
- a state for the modular layer.

Not required: no metric, manifold, cone or wedge. A state and Hamiltonian without interfaces cannot select subsystems (A.1). The intervention class changes the influence relation (B.2). This is a sufficient working minimum, not a proved unique minimum.

### Q2. Operational assumptions for a consistent causal order
- A grading strictly increased by witnessed links gives antisymmetry.
- Concatenation through relays gives transitivity with realizable meaning (B.3).
- Correlations alone give no order (control 1). Direct influence is not transitive (control 2).
- Coarse-graining preserves the order only for internally relayed, grade-separated cells (B.5).
- Effective definite order holds for processes \(\varepsilon\)-close to graded circuits, for links stronger than \(2\varepsilon\) (B.4).

### Q3. When an operational order has an intrinsic interval topology
Every poset has an Alexandrov (interval) topology. For it to be informative it must be Hausdorff. For spacetimes that is equivalent to strong causality (Kronheimer–Penrose/Minguzzi Thm 4.75). For locally finite orders, Hausdorff forces isolated points (B.6).

### Q4. What makes it manifoldlike
No intrinsic condition on a locally finite order suffices (B.6); manifoldlikeness belongs to a limit, sequence or embedding. Given a continuum order realized by a distinguishing spacetime, Malament/Levichev fix the conformal structure. Order density, dimension estimators and counting measures are diagnostics or additional hypotheses, not derived.

### Q5. Regional algebras without a spacetime manifold
Yes. Window pullbacks of retained processes (C.1) give isotone nets whose locality is equivalent to absence of influence. Channels give operator systems (C.2). Access must be declared when it is not tensor-factor access (D5).

### Q6. What ensures faithful encoding
Required on causally complete regions:
- factoriality;
- nontriviality;
- separation (Sep) (C.4).

Time slice limits injectivity to causally complete regions (control 6). Commutation does not imply spacelike separation (C.5, Huygens). The causal order must be read from relayed influence, not commutation.

### Q7. Modular theorems needing no prior geometry
- Tomita–Takesaki.
- Wiesbrock/Araki–Zsidó (hsm ⇒ positive translations).
- GLW (standard hsm or three-algebra factorization ⇒ Möbius net on \(S^1\)).
- Wiesbrock's modular intersections and Kähler–Wiesbrock: algebraic, but with geometry-encoding hypotheses, checked only at statement or abstract level.
- Summers–White start from laboratory-indexed algebras but impose absolute-geometry axioms on the modular group.
- Borchers needs an abstract positive translation group.
- BDFS, BGL 2002, Bisognano–Wichmann, Hislop–Longo, BGL93 and Mund supply spacetime or Poincaré data.

### Q8. Algebraic configurations reconstructing relativistic symmetry
Hierarchy H0–H6:
- one hsm pair gives the affine group;
- a standard hsm pair or three-algebra factorization gives Möbius;
- two commuting chiral structures, or a 2D Borchers triple with joint spectrum, give the 1+1 Poincaré/conformal group;
- four algebras in modular-intersection position give 2+1 (abstract level);
- ten KW algebras with Lie closure give \(SL(2,\mathbb C)\) and Poincaré (statement level);
- bounded localization is an additional hypothesis.

### Q9. Beyond one half-sided inclusion
Needed:
- standardness (cyclic relative commutant), for bounded intervals and Möbius covariance;
- a second null direction with commuting translations and a joint spectrum condition;
- modular covariance, for closure of boosts into a Lorentz group (not automatic: BGL93 projection net);
- nontrivial intersections.

One hsm inclusion gives only \(ax+b\) (control 14).

### Q10. Bounded modular regions without supplied wedge geometry
Yes in the chiral case. A standard hsm inclusion reconstructs half-lines, intervals and the Möbius group (GLW). Standardness is itself derived from operational Reeh–Schlieder (E.2). In 1+1, the operational wedge is defined order-theoretically, and diamond algebras arise as relative commutants of translated wedges (E.3). In 3+1, wedge incidence is a hypothesis (E.4). Hsm alone can fail to give bounded regions (D.7).

### Q11. Independent construction, then identification
Yes. Operational algebras are inner-generated from processes. Modular algebras are outer-cut from two anchors and \(\Omega\). Equality is a theorem under (E1)–(E5) (E.2), the 1+1 analogue (E.3), and with neutral access under (N-gen) (D.11). No definition \(\mathcal A_{\rm op}:=\mathcal A_{\rm mod}\) is used.

### Q12. Weakest sufficient hypotheses
Chiral (E.2):
- continuum ray;
- operational homogeneity;
- spectrum condition;
- Reeh–Schlieder;
- interval completeness (anchor duality + strong additivity).

Interval completeness is also necessary. Hsm, standardness and Möbius covariance are derived. With gauge data, add twisted duality and (N-gen) or the transporter condition. (N-gen) is necessary and sufficient for the ordinary observable formulation (D.11′).

### Q13. A general (3+1) conditional theorem
Yes, conditionally (E.4). The hypotheses are wedge incidence, positive energy, Reeh–Schlieder, modular covariance, wedge duality with intersection property, and nontrivial double cones. The exact missing implication: wedge incidence + positive energy + Reeh–Schlieder ⇏ modular covariance in general (BGL93 projection net; Morinelli). It is known under Mund's massive hypotheses or conformal covariance. Modular covariance ⇏ nontrivial intersections (D.7, Lechner–Scotford).

### Q14. Universal parts of WP14's convergence argument
Universal:
- the bounded functional calculus of positive contractions (WP15B B.1), with no uniform gap needed;
- the necessity of excluding endpoint atoms (D.15);
- stability of Borchers data under strong convergence of modular groups (D.16);
- the rule that localization must be proved in the limit.

Model-specific:
- the identification of covariances with modular generators (quasifree);
- the Hardy reference;
- the cell maps.

### Q15. Physical modular scaling beyond quasifree systems
Only conditionally. Strong-resolvent convergence of the *actual* \(\log\Delta\) in a common representation, plus a KMS identification of the limit, suffices (Trotter–Kato; WP15B Mosco route). No general non-Gaussian existence theorem is proved. Regular bounded-occupation CCR is covered (WP15B B.2).

### Q16. Gauge constraints and graded locality in the general theorem
Formulate the theorem for field algebras with a declared compact gauge group (\(\gamma\) central) and access convention. Localize by twisted commutants. Then take fixed points and restrict to \(\mathcal H_0\). The ordinary observable formulation follows exactly under (N-gen) (D.11):
- it holds in \(\ge2+1\) with connected complements (DHR);
- it holds in conformal 1+1 under (T\(\infty\)) (D.13), including WP14 (D.14);
- it fails in split 1+1 theories (D.12).

Gauge reduction commutes with intersections, and with commutants on \(\mathcal H_0\) (D.8–D.9), but not with relative commutants in general.

### Q17. Information in Strassen geometry absent from modular reconstruction
Ratios of spatial lengths and intrinsic curvature on resource-bearing sections. These fix the conformal factor where no symmetry does (F.3). Strassen geometry does not supply an absolute scale (prices are ratios), lapse, shift or spacetime volume without clocks. In the flat symmetric phase it adds nothing beyond consistency, which is what F.2 tests.

### Q18. Spectral prices selected independently of modular geometry
Yes: from physical resource costs (WP14B tariffs, laminar walls), with no modular input. They agree with modular geometry iff the selection is covariant under the reconstructed symmetry and route-additive (F.2). Arbitrary tariffs select different geometries (control 20). No universal physical selection principle is proved.

### Q19. When spectral and modular geometries determine one spacetime
In the flat phase:
- modular reconstruction gives \(g_{\rm mod}\) up to one constant;
- F.2 forces \(h_{\rm spec}=\lambda^2g_{\rm mod}|_\Sigma\).

In general:
- a covering family of sections with cocycle-consistent conformal factors determines \(g\) (F.3);
- one section does not;
- clock and normal data remain extra.

### Q20. Diamonds as distinguished structures
Yes in the flat conformal phase (G.4). Operational interval, operational–modular equality, geometric flow, compatible spectral slice, adjoint equation and area–volume response hold together exactly for diamonds over round balls. Generic regions have non-geometric flows and remain physical.

### Q21. When diamond modular flow is geometric
In conformal nets (BGL93 Thm 2.3; chiral case reconstructed by E.2). Wedge flows are geometric under BW (e.g. BGL93 §3, or Mund's massive hypotheses). Poincaré covariance alone does not suffice. Massive double cones are non-geometric (Saffary/Trebels). Non-vacuum states change the flow.

### Q22. The diamond generator without supplying a diamond
Yes in 1+1. The operational interval is the relayed-order interval (H.1). Its algebra is generated by the process. E.2 in each null coordinate makes its modular group the conformal flow with \(\zeta_D\) and \(w_D\) (G.2). In \(n{+}1\) only conditionally on conformal covariance.

### Q23. When the lapse satisfies the curvature-adjoint equation
Flat reference, \(n\ge2\), geometric diamond flow (G.2), and spectral compatibility (F.2). Then \(DR^*w_D=\frac{n-1}{\ell_s}h_{\rm spec}\) with the boundary data (G.3). This is a compatibility identity, not a selection principle. It fails as a ball criterion in curved references (cylinder) and is empty in \(n=1\).

### Q24. Artifacts of WP14
- checkerboard parity (lattice form of H.1);
- free-fermion Gaussianity (proof technique);
- chiral factorization (needed only for bounded geometric flows);
- supplied half-band polarization (state choice; general content is the spectrum condition);
- fixed lattice incidence;
- Bell-source tariffs (general content is covariant selection);
- uniform speeds (general content is homogeneity);
- collective access (a convention; general content is declared access with (N-gen)).

### Q25. Different systems satisfying the hypotheses
- The U(1)-current / chiral-boson net and its 1+1 product (H.2): bosonic, gauge-free.
- Every strongly additive chiral conformal net.
- Massive free fields at wedge level (bounded flows fail).
- WP14.

Finite spin systems, spin networks, GFT, causal histories, tensor networks and quantum graphity fail exact hsm at finite level (D.4); their continuum limits are unverified (H2 table).

### Q26. Strongest model-independent theorem established
Two theorems:
- the chiral equivalence theorem E.2, together with its gauge-refined form D.11/D.11′;
- the 1+1 theorem E.3.

Together they give an iff-criterion for operational–modular localization equality in terms of operational and state properties. They reconstruct Möbius/Poincaré covariance and geometric modular action from them, and decide when the ordinary observable formulation holds.

### Q27. Hypotheses that remain physical postulates
- the grading (arrow of time);
- interfaces and intervention classes;
- a continuum operational phase;
- operational homogeneity;
- the spectrum condition (stability/vacuum selection);
- covariant price selection and route additivity;
- in 3+1, modular covariance (an open implication);
- all gravitational inputs (WP15).

Interval completeness and (N-gen) are checkable properties that can fail.

### Q28. What the geometry supplies to gravity
- diamonds;
- the physical modular generator and lapse;
- the first law at fixed geometry;
- identification of spectral and modular spatial metrics;
- adjoint compatibility;
- the reading of \(\frac1{2\pi}\int w_D\,dQ\) as modular-lapse-weighted spectral curvature.

Not supplied: the equilibrium principle, \(\eta\), metric variations, or a common \(n\ge2\) realization (I2).

### Q29. The precise missing implication for the next investigation
*Does operational wedge incidence plus positive-energy homogeneity plus Reeh–Schlieder imply wedge modular covariance, under a physically motivated nondegeneracy condition that excludes the BGL93 projection construction?* The algebraic counterpart is Summers–White's open order-preservation problem. For QRT's spectral pillar, the companion target is a model with genuine \(n\ge2\) spectral geometry *and* conformal modular localization in the same operational processes.

### Q30. Strongest original contribution beyond established modular reconstruction
- **The exact gauge-reduction criterion (D.11/D.11′):** ordinary-commutant neutral localization equals operational neutral localization iff charge transport between complement components is neutral-generated.
- **Its application to WP14 (D.14):** a proof of the ordinary-commutant observable formulation that WP14 left open, contrasted with strict failure in split theories (D.12).
- The operational formulation of chiral reconstruction, with interval completeness as the exact equivalence condition and \(T=U_{\rm mod}\).
- The locally finite and spectator impossibility certificates.
- The symmetry-covariant spectral–modular compatibility theorem.

D.10 and D.12 reproduce DHR/DR and Müger by new proofs. Historical priority is not certified for any item.

## 4. Manuscript decision

The general progress is substantive enough for a focused theoretical manuscript, limited to the achieved results: [paper/WPM_relativistic_localization.pdf](paper/WPM_relativistic_localization.pdf). Of the brief's candidate titles, the results justify *Model-Independent Foundations of Emergent Relativistic Localization*. The broader titles would overstate them: no spacetime or spectral–modular spacetime is reconstructed. No submission or external contact was made.
