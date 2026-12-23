# Quantum Relational Theory — definitive introductory manuscript

**Title:** *Quantum Relational Theory: Resource Geometry, Modular Relativity and Gravitational Equilibrium*

- [Compiled PDF](QRT_manuscript.pdf): 36 pages in total. The main text is pp. 1–26, the appendices are pp. 27–34, and the references follow.
- [Editable LaTeX source](QRT_manuscript.tex), with [sections](sections/), [appendices](appendices/) and TikZ [figures](figures/).
- [BibTeX bibliography](references.bib).

## Structure

| Section | Content |
|---|---|
| 1 | Physical problem, three pillars, contributions and scope |
| 2 | Relational data \((\mathfrak O_{\rm op},\mathfrak O_{\rm res},\mathfrak O_{\rm stat})\), four postulates, notation |
| 3 | Asymptotic spectra, shared-label prices, metric reconstruction (principal formulation), regional atlases, intrinsic-volume prices (stronger formulation), tetrahedral obstruction |
| 4 | Regge curvature, intrinsic-volume identity, curvature measure, weighted functional \(\mathcal S_{\rm spec}\) |
| 5 | No-influence criterion, modular structure, half-sided inclusions, light-ray equivalence, limits beyond one dimension, metric compatibility |
| 6 | First law, complete tangent criterion, common potentials, charge–area law, connected assembly example, interacting-factor obstruction |
| 7 | Diamond lapse, weighted area–volume identity, central equation \(\delta\langle K_B\rangle=2\pi\eta\,\delta\mathcal S_{\rm spec}[w_B]\) |
| 8 | Conditional linearized Einstein implication and its hypotheses |
| 9 | Line realization, assembly strip, variable tetrahedral cells, obstruction and model tables |
| 10 | Two layers of the theory and three open questions |
| A–E | Proofs: spectral normalization; curvature; modular and gauge; statistics; weighted response and normalization |

## Private documents (not part of the published narrative)

- [Theorem-to-source cross-reference](private/theorem_to_source_crossref.md)
- [Manuscript verification report](private/manuscript_verification_report.md)

## Rebuild and checks

~~~powershell
Set-Location 'C:\Users\Lenovo\Downloads\qc-oai\QRT_manuscript'
tectonic -X compile QRT_manuscript.tex
~~~

~~~powershell
python -X utf8 C:\Users\Lenovo\Downloads\qc-oai\QRT_manuscript\code\verify_identities.py
~~~

The script checks the manuscript's load-bearing identities: kernel moments, the adjoint equation, the Einstein normalization chain, the tetrahedral solid-angle identity, mean-width normalization, and the intrinsic-volume curvature identity on a curved complex. It writes `code/verify_identities.json`.

The research archive (WP1–WP17, WP-M, WP-M2, WP-Final, WP-X, WPX2) is unchanged. The author field is intentionally empty and must be completed before circulation. No submission or external contact has been made.
