# Private manuscript verification report

> **Revised manuscript note (v2).** `QRT_geometry_of_relationships.pdf`: 33 pages, main text pp. 1–23, appendices A–E pp. 24–30 (Appendix F and its obstruction table were removed in the editorial pass). It builds with Tectonic with 0 overfull boxes and 0 undefined references or citations. The notation table and the system and dependency figures were removed, and no semicolon appears in the rendered PDF. The final revision corrects nine mathematical qualifications against the WP-M2 audit and WP17 ledgers (listed in REVISION_REPORT.md). Bibliography volumes, pages and DOIs were checked against Crossref records. The revision is editorial and structural. Every mathematical statement, hypothesis and attribution verified below carries over unchanged. The theorem numbers below refer to the previous manuscript; see the map in [REVISION_REPORT.md](../revisions/REVISION_REPORT.md).


Document: `QRT_manuscript.pdf`, *Quantum Relational Theory: Resource Geometry, Modular Relativity and Gravitational Equilibrium*.
- **Length:** 36 pages in total. The main text runs from p.1 to p.26 and includes five figures and three tables. Appendices A–E run from p.27 to p.34; references follow.
- **Build:** compiled with Tectonic 0.17.0, with 0 overfull boxes, 0 undefined references and 0 undefined citations.

This report is private and not part of the published narrative.

## 1. Baseline and sources

- **Authoritative baseline.** WP-Final (`proofs/*.md`, `QRT_*.md`, `ledgers/mathematical_corrections.md`, `ledgers/normalization_and_signs.md`), updated by the WP-X final verdict and spectral-service obstruction proof, and by the WPX2 final verdict, conditional-entropy obstruction proof and directional resource geometry proof.
- **Constructive equilibrium example.** WP17.
- **Line realization.** WP14, with the WP-M gauge-reduction corollary.
- **Cross-reference.** Each manuscript result is mapped to its archive proof in [theorem_to_source_crossref.md](theorem_to_source_crossref.md).

No archive file was modified. All new files are in `archive/previous-manuscripts/original/`.

## 2. Items required by the brief (§7) and how each was verified

| Item | Verification | Result |
|---|---|---|
| Genuine spectral extension and normalization | WP-Final §§1–2, 4 read in full. Fiber-criterion proof and normalized-restriction proof reproduced in App. A. Binary-label lemma re-derived | Consistent. Padding non-additivity and the zero-exponent exclusion are stated |
| Local versus global spectral compatibility | WP-Final §4 (four agreement levels), §5 (strip global-price obstruction) and WP17 synthesis read | Three levels distinguished in §3.5. Four-point inequality and the 20 ≤ 16 instance reproduced in App. A |
| Strong and weaker curvature formulations | WPX2 DR6/DR9 (metric-based identity, explicit weakening scope); WP-X Thm S4 | Principal formulation is pair reconstruction. Direct valuation is stated as an extra property (§3.6, §4.3). Tetrahedral identity re-proved (Thm 3.5) and checked numerically on three random nondegenerate cells (agreement ≤ 1e-12) |
| Regge interior and boundary conventions | WP-Final III.1–III.4 and normalization ledger | ε = 2π − Σθ (interior), ψ = π − Σθ (boundary), Steiner κ₂ = π, \(Q_{\rm curv}=\sum_{\rm int}\epsilon\,\mathcal H^1\), \(\dd Q\to\tfrac12R\,\dd V\). Euler-link identity checked numerically on a 5-cell complex with interior deficit 0.0183 (agreement 1e-14) |
| Modular signs and operator domains | AZ Thm 2.1 convention (inclusion for t ≤ 0, \(P=(2\pi)^{-1}\overline{\log\Delta_N-\log\Delta_M}\ge0\), \(\Delta_M^{it}U(a)\Delta_M^{-it}=U(e^{-2\pi t}a)\)). Affine orientation check reproduced in App. C. GLW "+hsm" label noted in the WP-M ledger | Consistent. Domain statements attributed to AZ, not re-proved |
| Entropy and trace conventions | Natural logs, \(k_B=1\); \(K=-\log\sigma\); prices in base 2; \(\hbar\) explicit | Consistent throughout (Table 1) |
| Exact conditional-entropy obstruction | WPX2 proof §§1–4 read. Proof re-derived in App. D, including the interaction projection and the converse | Statement and hypotheses match: full factor, faithful Gibbs, purely geometric A and V, full I, H, V tangent, nonzero genuine interaction. The quantitative bound is copied verbatim in content |
| Weighted area–volume variation | WP-Final `gravitational_equilibrium.md` §§1–3. Green identity, necessity and flat rigidity reproduced (Thm 7.1, App. E). Curved cylinder re-checked by hand | \(DR^*w_B=2I/\ell\) and the boundary data verified symbolically |
| Every normalization in the Einstein implication | Normalization ledger and WP-Final §6 | Kernel mass \(4\pi\ell^4/15\), normalized moment \(\ell^2/7\), \(2\pi\eta\cdot\frac1{4\pi}=\eta/2\), and \(2\pi/(\hbar\eta)=8\pi G\) at \(\eta=1/(4\hbar G)\) verified symbolically (`code/verify_identities.py`). The five-defect identity was expanded by hand |
| Mean-width normalization | WPX2 DR3 and the Lotz–Tropp entry; ball normalization re-derived (App. B) | Quadrature on a random tetrahedron: \(2\,\mathbb E W=3.919999\) versus \(V_1=3.919938\), within quadrature error |

All eight independent checks in `code/verify_identities.json` pass.

## 3. Attribution and claims

- **Established mathematics is credited.** This covers:
  - Strassen and Wigderson–Zuiddam;
  - EG (Euclidean spectral existence and forcing);
  - Christandl–Vrana–Zuiddam and Vrana–Zuiddam;
  - Regge and Cheeger–Müller–Schrader;
  - Tomita–Takesaki, Bisognano–Wichmann and Hislop–Longo;
  - Borchers, Wiesbrock and Araki–Zsidó;
  - GLW and BGL93;
  - BDFS, Summers–White, Morinelli and Müger;
  - Casini–Huerta–Myers, Jacobson and Jacobson–Visser;
  - the Kubota formula.
- **Contributions are stated** as the resource-geometric representation, the compatibility framework and the obstructions. No historical-priority claim is made.
- **The gravitational result is stated as conditional.** No title, abstract or conclusion claims a microscopic theory of quantum gravity or an unconditional derivation of Einstein's equations.
- **Bibliography.** Entries whose page ranges or DOIs were not verified in the archive ledgers were trimmed to volume/year/eprint (CMS DOI, Horodecki–Oppenheim–Winter end page, BDS end page, GLW and BDFS pages). The EG preprint is cited with its URL as recorded in WP-Final.

## 4. Writing checks

- No work-package identifiers in the manuscript (grep of `sections/`, `appendices/`).
- No em dashes (`---`); en dashes appear only in names and ranges.
- **Notation.** \(F,F_U\) are spectral points; \(c_U\) is the length calibration; \(h_{\rm spec}\) is the metric; \(Q_{\rm curv}\) is the curvature measure; \(Q_\rG\) is the geometric charge; \(\Delta\) is the modular operator; \(K_B\) is the regional first-law generator; \(\mathcal S_{\rm spec}\) is the curvature functional; \(S_{\rm geom}\) is the geometric entropy contribution; \(\eta\) is the entropy per area. The asymptotic spectrum is written \(\mathrm{Sp}(\mathcal S)\), to avoid a clash with \(\Delta\). Sector labels \(\mathrm G,\mathrm M\) are upright, Newton's \(G\) is italic.
- **Theorem presentation.** Each central theorem has a physical motivation, a statement, hypotheses, a proof or reference, and a significance paragraph. Long proofs are in the appendices.
- **Figures** were rendered and inspected at 80–110 dpi after the final layout changes: pillars, simplex reconstruction, Regge hinge, diamond and lapse, and dependency chain.

## 5. Statements resting on inherited verification

These are not re-proved here:
- **Line realization (§9.1).** The ordinary-commutant neutral identification uses standard U(1)-current-net facts (strong additivity, type III local algebras, boson–fermion correspondence), flagged as such in WP-M D.14 and WP-Final V(g). The manuscript says "this step uses standard properties of the U(1)-current net".
- **EG Theorems 1.1, 4.3 and 5.3.** These come from a preprint. They were inspected in WP-S2 and not re-read in this pass.
- **Kähler–Wiesbrock.** Not cited; its published text was never obtained.
- **Author field.** Left empty, because no author or affiliation is recorded in the archive. It must be filled in before any circulation.

## 6. Not done

- No submission and no external contact.
- No new research or numerical model beyond the identity checks.
- The earlier WP-Final manuscripts remain as supporting technical documents and were not edited.
