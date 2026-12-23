# WP8 reproducibility package

Requirements: NumPy, SciPy, Matplotlib and pytest (the versions are those of `../../../experiments/07-continuum/requirements.txt`). Run the following from `research-history/working-papers/wp08-spectral-foundations/`:

~~~powershell
python code/spectral_influence.py      # Thms 3.3, 3.4; Props 3.1, 3.2, 3.5; Thm 4.1; Cor 4.2; Table 1  (~5 s)
python code/control_algebra.py         # Thm 5.1, Table 2  (~1.5 min)
python code/propagation_geometry.py    # Table 3, Dirac automaton  (~5 min)
python code/crofton.py                 # Prop 5.2 numbers
python code/plot_results.py            # Figure 1 (from JSON only)
python -m pytest code/tests -q         # 13 tests
~~~

| Script | Seed |
|---|---|
| `spectral_influence.py` | 8101 |
| `control_algebra.py` | 8201 |
| `propagation_geometry.py` | 8301 |
| `crofton.py` | 8401 |

Results are in `results/*.json`.

`spectral_core.py` holds the shared routines: Choi states (convention checked against pure Choi vectors), erasure, sandwiched Rényi divergences, χ_gen, Schmidt weights and directed cuts.

**Unsuccessful constructions are recorded in the reports, not in the paper.** These are:
- the generic-control interface (su(d), trivial);
- quadratic certificates of quantum transmission (they fail);
- a single semiring containing both spectra (not obtained).
