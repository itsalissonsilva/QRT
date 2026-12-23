# WP-M research log

28 November 2026.

1. **Baseline recovery.** Read WP14 (README, final synthesis, C, the A/D/E outlines), WP15 (README, synthesis, B outline and §§B6–B7, G), the WP13/WP14/WP15 source ledgers, WP-S2C and the memory notes. Established what is already proved: WP14C's microscopic modular convergence and twisted-field/fixed-point equality (C.15), WP15B's abstract modular-phase theorem and B7 compatibility theorem, and WP14D's flat rigidity with the cylinder counterexample. WP14's open item was identified: the ordinary-commutant formulation for the globally neutral two-chirality net.
2. **Brief.** The parent session provided the verbatim brief (Q1–Q30, 22 controls, M0–M6). It is copied unchanged as `WPM_REQUEST.md`.
3. **Literature.** Web-fetch agents returned undecodable PDF streams. The harness saved the PDFs, and their text was extracted locally (`pdftotext`, scratchpad). Passages were read directly:
   - GLW §1 (Thm 1.2, Lemma 1.3, Cor 1.7–1.9);
   - BGL93 §2–§3 including the projection-net counterexample;
   - Summers–White §3–§4;
   - BDFS §I–III openings;
   - Schroer–Wiesbrock §§1, 4, 5 (Kähler–Wiesbrock statement);
   - Müger intro and §6;
   - Mund §1;
   - Morinelli §1;
   - Saffary §3;
   - BJL abstract and §2;
   - KLM §1–2;
   - Guido §2;
   - Minguzzi LRR Thms 4.60–4.65 and 4.75;
   - Kunzinger–Sämann Def. 2.8;
   - Fewster–Verch §§1–3.

   Access failures are recorded in the ledger: KW published text, Wiesbrock CMP 193, Doplicher–Roberts, Takesaki 1972, Surya.
4. **Key mathematical step.** Lemma D.8 (commutants commute with gauge reduction on the vacuum sector) combined with twisted duality reduces the ordinary-versus-twisted question to (N-gen), a neutral-generation property of the complement's field algebra. The transporter form D.11′ then decides cases:
   - split wedges ⇒ strict failure, agreeing with Müger;
   - conformal 1+1 ⇒ the complement components touch at the point at infinity in each chirality, and current-net strong additivity provides neutral transporters ⇒ equality;
   - this gives the WP14 corollary D.14.
5. **Correction during writing.** The first D.3(4) example used finite-region algebras of a product state, for which \(\Omega\) is not cyclic on the full space. It was replaced by standard left/right factor families, for which \(G_{\rm mod}/K\cong\mathbb Z_2\).
6. **Checks.** `wpm_checks.py` passes 8/8 (output in `data/wpm_checks.json`).
7. **Manuscript.** Six pages, compiled with Tectonic. Bibliography entries were restricted to verified volume and identifier data. Page ranges that could not be checked were removed.

Open items carried forward: modular covariance from operational wedge incidence (Q29); an \(n\ge2\) common model with genuine spectral geometry and conformal modular localization; a dynamical origin for the continuum phase, homogeneity and covariant pricing.
