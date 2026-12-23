# Manuscript revisions

## December 1 research revision

The [40-page submission PDF](../build/QRT_geometry_of_relationships_submission_2.pdf) and [single-file LaTeX package](../qrt_manuscript.zip) incorporate the curvature obstruction and entropy Hessian, the recovery and hyperbolic-ball checks, and the microscopic benchmarks. Section 8 and Appendix F report the independently calibrated BCC entropy and pole measurements. The abstract and discussion distinguish the mathematical results, the measured response and the dynamical assumptions needed for a scalaron interpretation.

## Earlier 33-page revision

**Revised manuscript:** [QRT_geometry_of_relationships.pdf](QRT_geometry_of_relationships.pdf), *Quantum Relational Theory: The Geometry of Quantum Relationships*. It runs to 33 pages:
- main text pp. 1–23
- appendices A–E pp. 24–30
- references pp. 31–33

It builds with Tectonic with 0 overfull boxes and 0 undefined references or citations. No semicolon appears in the rendered PDF, and `code/verify_identities.py` passes.

**Preserved:** the previous manuscript is unchanged in `../../archive/previous-manuscripts/original/`, and the research archive is untouched. The sources and PDF as they stood before the final revision below are kept in `archive/before_final_revision/`.

## Editorial pass after the final revision

- **Abstract.**
  - It opens with "quantum relationships between objects".
  - The closing sentence about no single microscopic system is removed.
  - Equilibrium is described as "a conditional representation of entanglement equilibrium, which under local hypotheses implies the linearized Einstein equation".
  - It is now 157 words.
- **§1 opening.** "This paper develops one version of that picture" now reads "This paper develops that picture into a theory, Quantum Relational Theory (QRT)".
- **Short blunt sentences** such as "They are also distinct." are merged into the surrounding sentences throughout §§1–9 and Appendices A, C and D. This covers about 60 sentences, including two in §1.1. Proof steps and fragments that follow displayed equations are unchanged.
- **Appendix F and its table removed.** The obstruction table was the whole appendix, and the pointer to it in §8 is gone. The appendices are now A–E.
- **Figure 2** is placed directly after the lapse paragraph. No float now sits above a paragraph continued from the previous page.

## Second editorial pass

- **Author.** A. M. Silva, Instituto de Física, Universidade de São Paulo. The block is copied verbatim from the author block of `qc-astra/arxiv/renormalizing_clock.tex`.
- **§1.2 closing paragraph.** It now explains how the properties connect:
  - costs fix a metric, and the metric fixes a curvature
  - that curvature is weighted by the same function that weights the modular flow
  - the modular flow reconstructs translations and light cones
  - a common symmetry ties the resource and modular metrics together
  - entropy responds to both, and equilibrium is the balance of the two responses

  It no longer leads with what each property fails to determine.
- **More blunt sentences merged.** Examples are "Neither fact is new." and "The intended unity of the theory is its physical hypothesis.". The earlier scan had skipped lines that begin with a citation. Merges were made in §§1–7 and §9.
- **No eponymous naming.** The text says "the entanglement-equilibrium principle" and "the entanglement-equilibrium argument", with a citation, never "Jacobson's …" (§1.2, §1.3, §7.2, §7.3). The attribution sentence at the end of §7 is kept.
- **§7.3** is retitled "From equilibrium to the Einstein equation".
- **§9 opening** no longer refers to a question "with which we began".
- **Figure 3** is placed directly after the Regge paragraph, so it no longer sits above a paragraph continued from the previous page.

## Final revision (response to the manuscript review)

The architecture is unchanged. The revision is surgical.

**Mathematical qualifications corrected**

| Location | Correction |
|---|---|
| §3.1 | Asymptotic convertibility now has the right direction. \(T\lesssim T'\) means \(T^{\otimes n}\preceq T'^{\otimes(n+o(n))}\), so \(T'\) converts into \(T\). Strassen's theorem is stated for \(T\lesssim T'\). |
| §4.1 | The relay condition is global. The three-channel fixed-control counterexample (WP-M2 audit AU2) shows that pairwise relays need not compose. Chains must be realized in one compatible protocol with prefix extension (background, earlier controls and nonzero carrier contrast preserved). With strict grading, reachability is a partial order regardless. |
| §4.2, Fig. 2 | \(\zeta_D\) is the normalized future-directed field, corresponding to \(K/(2\pi)\) with \(K=-\log\Delta\). The modular point flow \(\operatorname{Ad}\Delta^{it}\) has velocity \(-2\pi\zeta_D\), consistent with wedge rapidity \(-2\pi t\). |
| Thm 4.3 | The interval modular velocity is now \(-2\pi(x-a)(b-x)/(b-a)\), consistent with eq. (15). A remark checks the half-line limit. |
| §4.5 | The orthant obstruction is stated for \(d\ge3\). In 1+1 dimensions the quadrant is linearly equivalent to the light cone. |
| §5.1 | The Regge sum approximates \(\tfrac12\int R\,\dd V\), matching eq. (27). |
| §5.4 | Cheeger–Müller–Schrader convergence now requires piecewise flat approximations of a fixed smooth metric (geodesic or secant), mesh going to zero and fatness bounded below, with weak convergence of the curvature measures. |
| §6.4 | \(N_{\rm G}\) is exchanged with the matter number \(N_{\rm M}\), and only \(N_{\rm G}+N_{\rm M}\) is conserved (WP17 ledger). |
| §8.3 | The controller marginal-entropy failure is stated as a model result distinct from Theorem 6.3's conditional-entropy obstruction. |

**Meaning of a shared label.** \(D_S(q)=\sum_k\bigotimes_{i\in S}|k\rangle_i\) is displayed and described as a coherent GHZ-type resource (a Bell pair for two parties). "Random bit" and "shared bit" are replaced by "coherently shared bit" in §1.2, the §3 opening, §3.1, §3.2, the three-party example and the Figure 1 caption, and "coherent shared label" in §5.4. The text explains that with free classical communication a classically correlated label would cost nothing.

**Concepts.** A paragraph in §2.1 separates four notions in prose:
- quantum system
- quantum relationship
- relational geometry
- gravitational response

It ends with the distinctive claim that relationships are not correlations between objects already situated in space.

**Prominence.** §1.4 now names three principal results:
- resource-geometric curvature \(F_U(D_{ij}(2))\to h_{\rm spec}\to R^{(3)}\)
- the weighted geometric response \(DR_h^*w_B=\tfrac2\ell h\), now displayed as eq. (33) in §5.5
- relational gravitational equilibrium

Causal order, light-ray localization, metric compatibility, compensation and the interacting-factor obstruction are listed as supporting results.

**Framing of the central identity.** §1.3 states the area–entropy law and the common physical geometry before eq. (2). §1.3 and §7.2 describe the equilibrium condition as a conditional representation of Jacobson's entanglement-equilibrium principle, not a new and independent gravitational law.

**Presentation**
- The abstract is shortened to 174 words.
- The curvature functional is renamed \(\mathcal C_{\rm spec}[w]\) (macro `\Cspec`), since it has dimensions of area and is not an entropy.
- A float barrier keeps the then Table 2 before the references (the table was later removed with Appendix F).
- The last page now holds a full set of entries.
- Bibliography completed against Crossref:
  - volumes, issues, pages and DOIs for CVZ, BDS, CMS, Miao–Tam (now Calc. Var. PDE 36, 2009), Bratteli–Robinson, GLW, Buchholz–Schulz-Mirbach, Müger, BDFS, Summers–White, Morinelli, BJL and HOW
  - visible arXiv identifiers for the two arXiv-only preprints
  - pointer notes removed from reference entries.
- The author field was left empty at this stage and was filled in the second editorial pass.

**Equation numbers.** The new display (33) shifts later numbers by one. The central equation is now (49).

## What changed

1. **Foundational object.**
   - The three-block datum \((\mathfrak O_{\rm op},\mathfrak O_{\rm res},\mathfrak O_{\rm stat})\) is replaced by a single *quantum relational system* \(\mathfrak Q\) (Definition 2.1): regions, accessible algebras, admissible processes, states, constraints and measures.
   - The resource preorder, causal order, modular objects and statistical quantities are presented as structures of that one system. They refer to the same relationships but do not determine one another.
   - The text states explicitly that resource conventions, measures and reference states are not derivable from a bare state or Hamiltonian.
2. **Postulates** are now organized by physical property, not by mathematical tool:
   - accessibility and composition
   - intrinsic geometric representation
   - relativistic localization and physical covariance
   - statistical and geometric response

   The three independent assumptions are named in one place (§2.2): price selection, spectral–modular compatibility, and equilibrium.
3. **Narrative.**
   - The "three pillars" framing is gone. No section, figure or caption presents QRT as a combination of Strassen theory, Tomita–Takesaki theory and Jacobson equilibrium.
   - The introduction keeps the opening of the previous manuscript: general relativity and quantum theory, then the entanglement-equilibrium line of work, then the organizing hypothesis.
   - §1.1 introduces quantum relationships. §1.2 then develops distance, curvature, causal structure, modular structure and equilibrium in continuous prose, with no italic run-in labels, and cites each tool where it is needed.
4. **Section order** follows the requested development:
   1. QRT
   2. physical structure
   3. intrinsic geometry
   4. relational localization
   5. curvature and deformation
   6. statistical structure
   7. gravitational equilibrium
   8. realizations and limitations
   9. discussion
5. **Geometry is presented as one framework.**
   - Pair-metric reconstruction is the basis.
   - The intrinsic-volume valuation of multipartite prices is presented in §5.3 as a stronger property that some compatible resource systems possess.
   - The tetrahedral defect now appears at that point, as the reason why reconstruction, not direct valuation, is the general basis.
6. **The common lapse is the conceptual bridge.**
   - \(w_B\) is introduced in the introduction (§1.3) and with the diamond modular flow (§4.2).
   - It reappears in §5.5 as the unique flat solution of the scalar-curvature adjoint problem.
   - A paragraph explains that the KMS normalization and the boundary condition \(\partial_nw=-1\) play the same role in the two settings.
   - Attribution goes to the causal-diamond literature (Hislop–Longo, Casini–Huerta–Myers, Jacobson–Visser) and to Miao–Tam. No claim of discovery or derived physical applicability is made.
7. **Gravitation as relational response.**
   - §7 opens with how the geometry of relationships responds to a perturbation, using one region and one comparison.
   - The geometric and matter entropies are two parts of one response, not independent sectors.
   - Theorem 7.1 now states the relational response \(\delta S_{\rm gen}|_V=\delta\langle K_B\rangle-2\pi\eta\,\delta\mathcal S_{\rm spec}[w_B]\). Equilibrium (Postulate 4) is its vanishing, eq. (49).
   - The Einstein implication keeps all hypotheses (E1)–(E5), the \(o(\ell^4)\) requirement, the open set of normals and the \(\eta=1/(4\hbar G)\) normalization caveat. The hypotheses are now stated as plain sentences, without italic labels.
8. **Statistics.**
   - The reductions \(\Phi_{\rm G},\Phi_{\rm M}\) are described as two physical descriptions of one region.
   - The interacting-factor theorem is presented as the reason to prefer nonfactorizing relational descriptions.
   - \(S_{\rm geom}\) is physically defined and may include boundary and correlation terms.
9. **Obstructions are de-emphasized.** Each now appears where it supports the argument:
   - the tetrahedral defect motivates metric reconstruction
   - fixed-party modular rigidity motivates regional covariance
   - the interacting-factor result motivates relational statistics

   The full obstruction-scope table first moved to a new Appendix F and was then removed with it in the editorial pass. Realizations (§8) are shortened.
10. **Figures and tables.**
    - The three-pillar figure and the summary figure of the relational system are removed, with no replacement.
    - The logical-dependency figure in §7 is removed.
    - The simplex, diamond and hinge figures are retained as Figures 1–3. The diamond caption points to Theorem 5.3.
    - The model table is Table 1 (§8), the only remaining table.
11. **Notation is introduced where it is first used.** The notation table and the Notation subsection are removed.
    - The calibration \(c_U\) is introduced in §2.1.
    - Base-two logarithms for prices, and unadorned natural logarithms, are introduced in §3.2.
    - Natural-logarithm entropies with \(k_B=1\), and the upright labels G and M, are introduced in §6.1–6.2.
    - \(\hbar\) is introduced as explicit at the first-law generator \(K_B\) in §7.1.
12. **Punctuation.** No semicolon appears anywhere in the rendered PDF:
    - text
    - captions
    - tables
    - theorem headers
    - bibliography

    Multiple citations are separated by commas, as in "(Hislop and Longo 1982, Brunetti et al. 1993)", with no comma between author and year. Checked by text extraction of every page.
13. **Conclusion** returns to the hypothesis that geometry is a representation of relationships, not an entity assigned to systems. It ends with the requested formulation of the remaining problem. No new framework is introduced.

## What did not change

- No theorem hypothesis was weakened.
- No failed realization was removed. The three models and their limitations are retained in §8, with the model table.
- No new mathematics or numerical model was added.
- All theorems, proofs and appendices A–E carry over. `code/verify_identities.py` still applies.
- Equation numbers were unaffected by the removal of figures and tables. Only the new display (33) of the final revision shifts them.

## Number map (previous → revised)

| Item | Previous | Revised |
|---|---|---|
| Fiber criterion / reconstruction / normalization | Thm 3.2 / Prop 3.3 / Thm 3.4 | Thm 3.2 / Prop 3.3 / Thm 3.4 |
| Tetrahedral defect | Thm 3.5 | Thm 5.2 |
| Intrinsic-volume identity | Thm 4.1 | Thm 5.1 |
| No influence / HSM / light-ray equivalence / metric compatibility | Thms 5.1–5.4 | Thms 4.1–4.4 |
| Tangent criterion / common potentials / interacting factors | Thm 6.1 / Prop 6.2 / Thm 6.3 | unchanged |
| Weighted geometric response | Thm 7.1 | Thm 5.3 |
| Central equation | Thm 7.2 | Thm 7.1 (relational response), eq. (49) |
| Einstein implication | Thm 8.1 | Thm 7.2 |
| Transporter criterion | Thm C.1 | Thm C.1 |
| Postulates | A–D (by pillar) | 1–4 (by physical property) |
| Notation table | Table 1 (§2) | removed, notation introduced where first used |
| Model table | Table 3 (§9) | Table 1 (§8) |
| Obstruction table | Table 2 (§9) | removed |

The previous manuscript's private [cross-reference](../private/theorem_to_source_crossref.md) remains valid with this map. Every archive source and inspection status is unchanged.
