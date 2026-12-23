# WP-S validation

Completed 28 November 2026. This record concerns reproducibility and artifact quality, not proof of the open physical claims.

## Mathematical and numerical checks

`python -X utf8 research-history/working-papers/wp-s-process-spectra/experiments/run_all.py` completed all five requested experiments and wrote their JSON results plus environment metadata. `python -X utf8 -m pytest research-history/working-papers/wp-s-process-spectra/experiments/tests -q -p no:cacheprovider` completed with **26 passed** (final run: 2.24 seconds of pytest-reported test time).

Coverage includes independent collision solutions at interior and endpoint angles; semiring sum/product laws; a concrete local filter with success 0.2; representation and inaccessible-environment invariance; noncommuting dichotomy data processing; relative coefficient convolution; failed interpolation/averaging controls; Gram/four-point and interior obstructions; tetrahedron width; Choi link normalization; depolarizing confusability; and the exact spectral response metric with its Fisher limit. Numerics illustrate stated propositions and do not establish unproved general emergence.

Selected results:

| Check | Observed value |
|---|---:|
| Collision state versus independent analytic solution, maximum error | 1.6653e-16 |
| Inverse insertion state error | 6.6986e-16 |
| Kraus-rotation Choi error | 2.0281e-16 |
| Enlarged inaccessible environment Choi error | 1.3878e-16 |
| Relative coefficient tensor-convolution error | 1.1102e-16 |
| Relative coefficient block-addition error | 2.1684e-18 |
| Genuine-cut three-site shared price / reconstructed width | 1 / 1.25 |
| Norm-point regular-tetrahedron shared price / width | 1 / 1.8245203439 |
| Normalized cut quotient shared price / width | 0.5 / 0.5 |
| Hellinger square Gram rank | 2 |
| Same records' total-variation four-point excess | 1 |
| Six generic channel profiles' Hellinger Gram rank | 4 |

Finite rank tolerances are stated in the experiment README. Near-zero analytic limit paths do not use numerical rank thresholds. Higher-dimensional hull widths were not computed and remain explicit null fields. The classical relative series has a negative third coefficient; no positive coefficientwise invariant is claimed.

## Document and figure checks

The six requested reports, source ledger, log, original brief, experiment code/data/tests and self-contained LaTeX note are present. The note compiles to **six PDF pages**. Tectonic initially lacked a bundle in the restricted execution environment; an approved network-enabled run retrieved public support files. Subsequent compilation used that cache. This did not require changes to scientific inputs or WP7.

The final TeX log contains no overfull boxes, undefined references, missing characters or compilation errors. It retains minor underfull paragraph warnings and a nonfatal Fontconfig diagnostic; embedded-font output was inspected rather than assuming those diagnostics affected readability. Poppler rendered all six pages at 1400-pixel scale. Every page was visually reviewed: equations, proofs, page numbers, references and margins are legible, with no clipping or overlap. The standalone Matplotlib summary figure was also opened and visually checked. Rendered QA pages remain under `rendered/`.

## Source and preservation checks

The OpenAI PDF has 86 pages and the Jensen–Vrana PDF 17; both are cached with SHA-256 hashes in [SOURCE_MANIFEST.json](sources/SOURCE_MANIFEST.json). The literature ledger distinguishes full reading from theorem excerpts, abstract checks and inherited internal results. No complete independent audit of the 86-page existence proof is claimed.

The context snapshot covers 134 previously existing source files. The preservation check reports **stable prior work** outside the independently evolving `manuscripts/foundations/` and `research-history/experiments/07-continuum/` trees. At the final comparison, observed changed files were confined to WP7's preamble and sections 02, 03, 04 and 06. Those are concurrent external developments; every WP-S edit and generated artifact in this investigation was confined to `research-history/working-papers/wp-s-process-spectra/`. No WP7 manuscript, source or experiment was edited by this task.

## Final artifact audit

Run `python -X utf8 research-history/working-papers/wp-s-process-spectra/experiments/audit_artifacts.py` to check all six report names, Q1–Q12 coverage, local Markdown links, parseable finite JSON data and the compiled PDF, and to regenerate [ARTIFACT_MANIFEST.json](ARTIFACT_MANIFEST.json). The manifest hashes deliverable content, including source PDFs and scientific figures; transient caches, rendering images and compiler logs are excluded. It is a reproducibility inventory, not a cryptographic attestation of research truth.

Final audit: **6 reports, 38 local links checked, 35 hashed files, no broken links**. The manifest's own first-run link is treated as the output being generated, then resolves to the completed inventory.
