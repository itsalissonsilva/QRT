# Operational modular technical note — visual QA

28 November 2026. Reviewed the supplied 115-dpi render with the PDF skill's visual workflow. No preceding package was modified. This record concerns the Final technical note only.

## First render: eight pages

Inspected both contact sheets in full:

- tmp/rendered/operational_modular/contact-01.png: pages 1–4.
- tmp/rendered/operational_modular/contact-02.png: pages 5–8.

Inspected full-size individual renders page-2.png, page-4.png, page-5.png and page-6.png. Thus all pages received contact review and four dense pages received formula-level review, exceeding the requested two.

## Findings

1. Page 5: the long inline CCR occupation example extended past the right text margin and reached the page edge. The surrounding paragraph otherwise rendered normally.
2. Page 5: the inline liminf inequality in the invariant-distance proof also extended beyond the right text margin.
3. Page 8: only reference [13] appeared. This was an avoidable isolated bibliography entry rather than missing content.
4. Pages 1–4 and 6–7: consistent typography, margins, section hierarchy and page numbering; no visible overlaps, missing glyphs or unresolved citation placeholders. The HSM closure bar, modular signs, gauge transport factorization, product-preserver projection and stress first-law integral were legible on individual pages. The theorem/proof page continuations were intelligible.

The visual defects were reported to the root before editing. A clean reported overflow-warning summary did not replace visual inspection.

## Source changes awaiting fresh render

The two offending formulas were converted to displayed equations. References now use the standard smaller bibliography font. An independent scientific review's requested support qualification was added: the finite first law is at a faithful reference on fixed accessible support, for support-preserving tangents.

Root owns compilation and rendering. Acceptance was withheld until the revised images below were inspected.

## Final rebuilt render: seven pages — PASS

Re-inspected both revised contact sheets in full, covering all seven current pages. Inspected revised individual pages 5, 6 and 7 at the supplied 115 dpi:

- Page 5: both the occupation example and liminf inequality now occupy clear centered displays inside the text margins. Their surrounding paragraphs and theorem proof are legible.
- Page 6: the product-preserver theorem and proof remain together; the faithful fixed-support premise and stress first-law integral render clearly. The final paragraph continues intelligibly onto page 7.
- Page 7: all thirteen references fit, with readable standard smaller type, normal margins and no isolated extra page. Citation numbers and names display without missing glyphs or placeholders.
- Revised contact pages 1–4 retain the previously reviewed clear title, abstract, theorem layout, formulas and page numbering.

No visible clipping, overlap, unreadable formula, missing glyph or unresolved citation placeholder remains in the inspected final render. The directory contains exactly page-1.png through page-7.png; the obsolete page-8.png is absent.

Reviewed artifact: output/pdf/operational_modular.pdf.

SHA-256: 9016D5827DA3C60EC50D16FD6A9F414AAFBA7165ACA8026346F14B9829ABC1FF.

This acceptance applies to that PDF hash and the corresponding seven-page render, not to a later unreviewed rebuild.
