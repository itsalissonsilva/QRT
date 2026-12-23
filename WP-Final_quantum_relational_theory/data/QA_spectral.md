# Spectral companion PDF visual QA

28 November 2026. **[N: visual inspection] PASS.** Inspected the final 13-page [spectral companion PDF](../output/pdf/spectral_geometry.pdf) through its rendered images. No manuscript changes or rebuild were required by this review.

Audited PDF SHA256: `6f1997623feb5c476941f0f35b4a48e893e0b9d9d00ebe90d17beffdc956f4fe`. A read-only search of its build log found no overfull-box or undefined-reference/citation diagnostic.

## All-page inspection

Inspected all four contact sheets under `tmp/rendered/spectral_geometry/`: `contact-01.png` (pages 1–4), `contact-02.png` (5–8), `contact-03.png` (9–12), and `contact-04.png` (13). The title and abstract, section sequence, body text, display equations, equation tags, page numbers and final reference list remain inside the page margins. No clipping, overlapping text, blank unintended page or missing-symbol box was visible. Paragraph continuations across pages are ordinary continuations, with no isolated heading at a page bottom.

## Dense formula inspection

Inspected individual 115-dpi pages `page-06.png`, `page-08.png`, `page-10.png`, and `page-11.png` at full image size. In particular:

- Page 6: normalized restriction (II.1), binomial type-block powers, calibrated scale transport and nesting exponents are readable and correctly positioned.
- Page 8: Steiner normalization and the codimension-two identities (III.1)–(III.4) fit, including hinge subscripts, alternating signs, boundary terms and equation numbers.
- Page 10: weighted curvature and layer cake (III.6)–(III.7), the two-line adjoint (IX.1), and the multiline Green identity (IX.2) have clear separation and correct continuation signs.
- Page 11: the arbitrary-domain defect (IX.3), quadratic weight (IX.4), and weighted fixed-volume response (IX.5) are fully visible. The outward-normal signs, factors of two and equation tags are legible.

## Typography and references

Inspected `page-13.png` individually. All nine bibliography entries are readable, including author diacritics, journal/volume/page information and explicit preprint/verification notes. No unresolved citation marker is visible. Green citation-link outlines in the body are the ordinary PDF hyperlink presentation and do not obscure the numbers. Typeface, heading hierarchy, proof-end squares and mathematical glyphs are consistent across the inspected pages.

## Scope and disposition

This is a visual/layout audit of the rendered final document. The mathematical proof review and the 48 named independent checks are recorded separately in the spectral reports, audits and reproduction JSON. No scientific result is certified solely by its rendering. This review found no genuine layout or equation-rendering defect, and therefore made no changes to the manuscript.
