# Reproducibility guide

All commands below run from the repository root and write only inside WP-Final_quantum_relational_theory. Archived packages are read-only. The original 968-file preservation baseline is never recaptured.

## Selected scientific reproduction

The verified interpreter was C:/Python314/python.exe (Python3.14.3), with NumPy2.4.2, SciPy1.17.1 and SymPy1.14.0. The bundled document runtime is not assumed to contain these scientific packages.

~~~powershell
python WP-Final_quantum_relational_theory/code/reproduce_spectral_geometry.py
python WP-Final_quantum_relational_theory/code/reproduce_statistical.py
python WP-Final_quantum_relational_theory/code/reproduce_gravity_normalization.py
~~~

Expected outputs in data/: spectral_geometry_reproduction.json (48 checks), statistical_reproduction.json (112), gravity_normalization_reproduction.json (24). Each named check must pass. The spectral result nests checks under validation. Counts are numbers of distinct assertions, not independent experiments or theorem counts.

The statistical script verifies hashes before loading Final-local fixtures. Those fixtures copy a narrowly specified frozen implementation and exact certificate; data/statistical_fixture_manifest.json records the original locations/hashes and extracted ranges. It never imports or runs an old package in place. The spectral and gravity scripts independently recompute the selected formulas. Their exact rational/symbolic checks are distinguished from floating-point identities and tolerances.

## Principal archived implementations

The evidence index data/computational_evidence_inventory.csv lists 535 code/data/figure/log candidates from the baseline with paths and hashes. The accompanying ledger explains the selection. This is an inventory, not a claim that every candidate is a scientific result or that every historical experiment was rerun.

The connected geometry/common equilibrium fixtures originate in WP17; the exact variable-service entropy-area certificate originates in WP16. Relevant earlier packages supply operational modular benchmarks, replica controls, induced-action normalization and spectral reconstruction. Consult the specialist baseline inventories for actual reading scope.

## Editable manuscripts and PDF build

The source directory contains the main paper with four included sections, two independent technical companion papers, one operational/modular note, the executive summary and architecture diagram. The four subject bibliography parts are merged into bib/references.bib by build.ps1.

~~~powershell
./WP-Final_quantum_relational_theory/build.ps1
~~~

The default build is offline and uses the cache inside Final/tmp/tectonic-cache. For a new machine with missing standard LaTeX files, the optional -AllowDownloads switch permits Tectonic's public bundle downloads. It does not submit manuscripts. Build records are in data/build; PDFs and TeX/BibTeX logs are in output/pdf. The compiler path/version and exact source hashes are recorded by the final manifests.

## Render and text checks

~~~powershell
python WP-Final_quantum_relational_theory/code/render_and_check_pdfs.py
~~~

This uses pdftoppm from the installed runtime and Pillow/PyMuPDF from the verified Python environment. It renders every page at115dpi, builds contact sheets, records page bounds/unresolved markers, and asserts that the executive summary has exactly two pages and the architecture exactly one. Text checks supplement visual review; they do not substitute for it. Final visual observations are in data/PDF_VISUAL_QA.md.

## Preservation and manifest audit

~~~powershell
python WP-Final_quantum_relational_theory/code/final_integrity_audit.py
~~~

This compares the existing immutable prior_research_manifest.json against current bytes, separately records added outside files, and hashes final deliverables. Temporary render/cache files and Python bytecode are excluded from the deliverable manifest; the immutable preservation manifest itself remains included. A manifest cannot include its own hash, so that one self-entry is explicitly omitted.

The final audit does not overwrite or repair earlier artifacts. Any missing/changed baseline file fails the audit and must be reported. A newly added external file is recorded separately, not treated as preserved original content.

