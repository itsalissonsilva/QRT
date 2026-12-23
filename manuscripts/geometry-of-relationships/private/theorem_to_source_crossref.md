# Private theorem-to-source cross-reference

> **Revised manuscript note.** These numbers refer to the previous manuscript (`../../../archive/previous-manuscripts/original`). For `QRT_geometry_of_relationships.pdf`, translate them with the number map in [REVISION_REPORT.md](../revisions/REVISION_REPORT.md). Sources and inspection statuses are unchanged.


Not part of the published narrative. It maps every numbered result and load-bearing equation of `QRT_manuscript.pdf` to:
- the archive proof it was checked against;
- the literature it imports;
- the verification status.

Numbers refer to the current compiled PDF.

Status codes:
- **E**: established mathematics imported with attribution.
- **A**: application or synthesis proved in the programme.
- **R**: physical construction / realization.
- **O**: exact obstruction.
- **C**: conditional physical implication.
- **P**: physical postulate.

Literature inspection depth follows the archive ledgers named in the last column.

| Manuscript item | Statement (short) | Archive proof checked | Imported literature | Status | Source-inspection record |
|---|---|---|---|---|---|
| Def. 3.1, eq. (3) | Genuine spectral point; binary-label power law | WP-Final `proofs/spectral_geometry_and_curvature.md` §§1–2 | Strassen 1988; Wigderson–Zuiddam 2026 | E/A | WP-S2 `LITERATURE_VERIFICATION.md` (WZ Defs 2.1–2.4, Thm 4.16 inspected; Strassen original not freshly read) |
| eq. (4) | \(l_{ij}=c_U\log_2F_U(D_{ij}(2))\) | WP-Final notation; WPX2 DR6 | — | A | — |
| eqs. (5)–(6) | Star service price; triangle area | WP-Final §5 (three-terminal service) | Bennett–DiVincenzo–Smolin 1997; Christandl–Vrana–Zuiddam; Vrana–Zuiddam Thm 1.9 | R/E | WP-X `source_verification_ledger.md`; WP-S2 ledger (CVZ §3; VZ26 Thms 1.8–1.9) |
| Thm. 3.2 | Genuine fiber criterion | WP-Final Thm I algebraic clause; WP-S2C C.2 | WZ Thm 4.16 | A (application of E) | WP-S2 ledger |
| Prop. 3.3 | Gram reconstruction of simplices | WP-Final Thm I reconstruction clause; WPX2 DR6 | — | A | — |
| Thm. 3.4, eq. (9) | Regional normalization and calibration law | WP-Final Thm II, §4 | EG normalization argument | A | WP-S2 ledger (EG §2, 3.1, 4.3, 5.3) |
| §3.5 scale cocycle, metric gluing | Cycle condition; three levels of agreement | WP-Final §4 | — | A | — |
| §3.5 strip example, eq. (54) | Global network prices violate four-point inequality (20 ≤ 16) | WP-Final §5 "Global service obstruction"; WP17 final synthesis | EG Cor 3.4, Thm 4.3 | O | WP17 ledgers |
| eq. (10) | Complete intrinsic-volume prices | — | EG Thms 1.1, 5.3 | E | WP-S2 ledger |
| eq. (11) | Mean-width (Kubota) formula | WPX2 `proofs/directional_resource_geometry.md` DR3 | Lotz–Tropp 2020 (Kubota) | E | WPX2 `ledgers/directional_sources.md` |
| §3.6 ordered channels | Ordered-chain label cost = extreme-span cost; 3D mechanism open | WPX2 DR1 (proved), DR2 (conditional) | BDS 1997 | A/C | WPX2 ledger |
| Thm. 3.5, eq. (12) | Tetrahedral solid-angle obstruction | WP-X `proofs/spectral_service_obstruction.md` Thm S4 | Steiner normal-cone formula | O | Re-derived in manuscript; checked numerically in `code/verify_identities.py` (3 random cells, agreement < 1e-12) |
| Thm. 4.1, eqs. (16)–(18) | Euler-link intrinsic-volume curvature identity; 3D Regge form; interior subtraction | WP-Final Thm III, §6; WPX2 DR9 | Regge 1961; Steiner/normal cones | E/A | Checked numerically on a 5-tetrahedron complex with interior deficit 0.0183 (`code/verify_identities.py`) |
| eqs. (19)–(21) | Curvature measure; CMS convergence; \(\mathcal S_{\rm spec}\) | WP-Final §7, III.6–III.7 | Cheeger–Müller–Schrader 1984 | E/C | WP-Final `ledgers/spectral_sources.md` |
| Layer cake (§4.4, App. B) | Weighted average of nested balls | WP-Final III.7 | — | A | — |
| Thm. 5.1 | No-influence commutant criterion | WP-M `WPM_proofs.md` B.1; WP-Final IV | — | A | WP-M ledger |
| §5.1 relays, locality ⇔ no influence, locally finite no-go | Order; window algebras; topology | WP-M B.3, C.1, B.6; WP-Final IV(c) | Minguzzi LRR Thms 4.60–4.65, 4.75 | A/E | WP-M `ledgers/literature_verification_ledger.md` (Minguzzi read in primary text) |
| §5.2 modular structure, BW | Tomita–Takesaki; Bisognano–Wichmann; Hislop–Longo; BGL93 | — | Bratteli–Robinson (textbook); BW 1975/76; Hislop–Longo 1982; BGL 1993 | E | WP13/WP14 ledgers (BW scans, CKL); WP-M (BGL93 Thm 2.3 inspected); Hislop–Longo abstract only |
| Thm. 5.2, eqs. (24)–(25) | Half-sided modular inclusions → positive translations | WP-Final V(a); WP-M D.1 | Wiesbrock 1993; Araki–Zsidó 2005 Thm 2.1 | E | WP13 `ledgers/modular_sources.md` (AZ Thm 2.1, \(t\le0\), closure) |
| §5.3 converse | Borchers; operational translation equals modular translation | WP-M D.2; WP-Final V(b) | Borchers 1992, 1995 | E/A | WP13 (Borchers 1995 Thm 4.1); Borchers 1992 via BGL93 proof |
| Thm. 5.3 | Operational–modular equivalence on a light ray | WP-M E.2; WP-Final V(c) | GLW Thm 1.2, Lemma 1.3, Cor 1.7–1.9; BGL93 Thm 2.3 | A (using E) | WP-M ledger (GLW §1 read in primary text) |
| §5.3 gauge paragraph; Thm. C.1 | Twisted vs ordinary neutral localization; transporter criterion | WP-M D.8–D.14; WP-Final V(e)–V(g); correction C13 | Müger 1998 §6; Baumgärtel–Jurke–Lledó | A/O | WP-M ledger (Müger intro + §6 read) |
| §5.4 orthant, higher dimensions | Independent HSM give an orthant; supplied-net theorems; BW non-uniqueness | WP-Final VI(c); WP-M E.4 | BDFS 2000; Summers–White 2003; BGL93 §3; Morinelli 2018 | O/E | WP-M ledger; correction C12 (Morinelli distinguishes representations) |
| Thm. 5.4, eq. (26) | Invariant length metric ⇒ \(h_{\rm spec}=c_*^2g_{\rm mod}\) | WP-M F.1–F.2; WP-Final VI(a) | — | A/C | — |
| §5.5 fixed-party obstruction | Product-preserving modular flow ⇒ product state; ZZ example | WP-Final VI(b) | — | O | — |
| Thm. 6.1 | Complete tangent criterion | WP-Final VII §1 | — | A | — |
| Prop. 6.2, eqs. (29)–(30) | Common potentials ⇒ compensation | WP-Final VII §3 | Jaynes (max-ent background) | A | WP-Final statistical ledger |
| eqs. (31)–(32) | Charge–area law, \(\eta=\lambda\kappa\) | WP-Final VIII §5 | — | A/C | — |
| §6.4, eq. (33) | Connected assembly strip | WP17 final synthesis; WP-Final §5 strip | — | R | WP17 ledgers |
| eqs. (34)–(35) | Marginal identity; correlation response | WPX2 `proofs/conditional_entropy_obstruction.md` (5)–(6) | Horodecki–Oppenheim–Winter 2007 | A/E | WPX2 `ledgers/statistical_sources.md` |
| Thm. 6.3, eq. (36) | Interacting-factor conditional-entropy obstruction | WPX2 `proofs/conditional_entropy_obstruction.md` §§1–4 | — | O | Re-derived in App. D; quantitative bound copied from WPX2 §4 |
| eqs. (37)–(39) | Diamond flow, lapse, \(K_B\) | WP-Final notation, Audit 4 | Casini–Huerta–Myers Eq. (2.20); Hislop–Longo | E | WP13 ledger (CHM Eq. 2.20 inspected) |
| Thm. 7.1, eq. (44) | Weighted geometric response; flat rigidity | WP-Final `proofs/gravitational_equilibrium.md` §§1–3; WP14D; WP15G G1 | Miao–Tam (related equation) | A | Symbolic check of \(DR^*w_B=2I/\ell\) and boundary data |
| Thm. 7.2, eq. (48) | Central spectral–modular equation | WP-Final Thm X §4 | Jacobson 2016 (structure) | C | — |
| App. E residual identity | Five-defect identity | WP-Final §5 | — | A | Expanded by hand in this audit |
| Thm. 8.1, eqs. (49)–(53) | Conditional linearized Einstein equation | WP-Final Thm XI §6; `ledgers/normalization_and_signs.md` | Jacobson 2016; Jacobson–Visser 2019; CHM | C | Kernel mass/moment and \(2\pi/(\hbar\eta)=8\pi G\) checked symbolically |
| §8.3 induced gravity | Generalized area density matches \(G_{\rm ind}\); conformal coupling | WP-Final §7; WP11 sign audit | Vassilevich 2003 | E/A | WP-Final gravity sources |
| §9.1 line realization | Fermionic shift; modular convergence; localization | WP14C, WP14A, WP14B; WP-M D.14; WP-Final C13 | Araki 1971; BJL 2002; CKL | R | WP14 `ledgers/modular_sources.md` |
| §9.3 tetrahedral cells | Variable 3D pair geometry; failures | WP-X final verdict; `proofs/spectral_service_obstruction.md`; `statistical_diagnostics.md` | — | R/O | WP-X ledgers |
| Tables 2–3 | Obstruction scope; model coverage | WP-Final `QRT_common_model_compatibility_matrix.md`; WP-X; WPX2 | — | summary | — |

**Items imported without fresh full-text inspection.** These are cited only for their standard statements:
- Strassen 1988;
- Regge 1961;
- the full Bisognano–Wichmann proofs;
- the full Hislop–Longo text;
- Borchers 1992;
- Bratteli–Robinson;
- Takesaki 1972, which is not cited in the manuscript.

**Not used:**
- Kähler–Wiesbrock: published text not obtained; the manuscript does not rely on it.
- Doplicher–Roberts: the duality transfer is proved directly in App. C.
