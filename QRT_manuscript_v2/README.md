# Quantum Relational Theory: The Geometry of Quantum Relationships (revised manuscript)

[Submission PDF with subtitle](build/QRT_geometry_of_relationships_submission_3.pdf) · [Submission PDF without subtitle](build/QRT_submission_without_subtitle_2.pdf) · [Self-contained LaTeX source package](qrt_manuscript.zip). Both editions use the same abstract and article text.

- [Editable LaTeX](QRT_geometry_of_relationships.tex), with [sections](sections/), [appendices](appendices/) and TikZ [figures](figures/).
- [BibTeX bibliography](references.bib).
- [Revision report](REVISION_REPORT.md): what changed relative to the previous manuscript, and the theorem-number map.

The previous manuscript is preserved unchanged in `../QRT_manuscript/`. Private documents (not part of the narrative):
- [theorem-to-source cross-reference](private/theorem_to_source_crossref.md), numbered for the previous version (use the map in the revision report)
- [verification report](private/manuscript_verification_report.md).

## Submission package (author name only, no affiliation)

The [submission source](submission/QRT_geometry_of_relationships.tex) contains the full text, figures and bibliography. The [source ZIP](qrt_manuscript.zip) contains that single file. The [metadata](build/arxiv_metadata.txt) is generated from the current abstract.

Run `python -X utf8 code/package_submission.py` from this directory to rebuild. Supply `--only-cached` to use an existing Tectonic cache offline. The script compiles the modular source with the submission author line, flattens it and compiles the result in a clean directory. It checks the page text against the first build, verifies embedded fonts and checks the ZIP against the source. When a PDF is open and locked, the script reports the alternate output path.

## Build and check

~~~powershell
Set-Location 'C:\Users\Lenovo\Downloads\qc-oai\QRT_manuscript_v2'
tectonic -X compile --outdir build QRT_geometry_of_relationships.tex
~~~

~~~powershell
python -X utf8 C:\Users\Lenovo\Downloads\qc-oai\QRT_manuscript_v2\code\verify_identities.py
~~~

Author: A. M. Silva (Instituto de Física, Universidade de São Paulo). No submission or external contact has been made.
