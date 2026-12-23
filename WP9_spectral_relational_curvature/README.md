# WP9 — Multipartite spectral geometry and Regge curvature

**Manuscript:** `paper/Quantum_Information_Flow_Asymptotic_Spectra_and_Cut_Geometry.pdf` (12 pages). Build it with `tectonic -X compile main.tex` in `paper/`.

**Highest level reached** (see `WP9G_final_scientific_synthesis.md`):
- Levels I–II: achieved.
- Level III: achieved conditionally (isotropic far field).
- Level IV: a mathematical bridge, not an operational derivation.
- Level V: not achieved.

**Reports:** WP9A–WP9G (`*.md` in this directory).

**Code** (seeds 9101–9501):

~~~powershell
python code/petz_jv.py
python code/multipartite.py
python code/cuts_geometry.py
python code/lattice_walls.py        # ~5 min first run; caches results/lattice_tables.npz
python code/regge_sections.py       # ~1 min
python code/plot_results.py
python -m pytest code/tests -q      # 8 tests
~~~

The code reuses the audited WP8 core (`../WP8_spectral_relational_theory/code/spectral_core.py`) and the WP8 Clifford propagation routines.

**Nothing has been submitted, and no journal has been contacted.**
