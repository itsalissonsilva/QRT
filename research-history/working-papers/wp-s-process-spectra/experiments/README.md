# Reproducing WP-S

Run from `.` in PowerShell:

```powershell
python -X utf8 research-history/working-papers/wp-s-process-spectra/experiments/run_all.py
python -X utf8 -m pytest research-history/working-papers/wp-s-process-spectra/experiments/tests -q -p no:cacheprovider
python -X utf8 research-history/working-papers/wp-s-process-spectra/experiments/plot_results.py
python -X utf8 research-history/working-papers/wp-s-process-spectra/experiments/provenance.py
```

The first command writes five experiment JSON files and the environment record. The second runs 26 analytic/adversarial checks. Plotting creates the standalone scientific figure in `figures/`. Provenance reads earlier files and compares their hashes; independently evolving WP7 files are identified separately. No script imports or writes earlier work-package modules.

Dependencies: Python, NumPy, SciPy, pytest; Matplotlib for plotting. Versions used are recorded in [environment.json](results/environment.json). Fixed seeds are in `run_all.py`; results are deterministic up to floating-point/BLAS differences. No network is needed for experiments or tests. The optional source downloader requires network and pypdf, and writes only the source cache.

| Experiment | Purpose | Output |
|---|---|---|
| 1 | Collision preparation, retained windows, independent analytic Schmidt solution and blind full-isometry Choi cut | [experiment_1.json](results/experiment_1.json) |
| 2 | Inverse insertion, global representation covariance, Kraus/environment equivalence, syntactic gate ranks and coherent-control phase | [experiment_2.json](results/experiment_2.json) |
| 3 | Amplitudes/success, singular alpha limit, false interpolation, coherent/classical records and relative response | [experiment_3.json](results/experiment_3.json) |
| 4 | Genuine cut prices, normalized cut quotient, invalid aggregate controls, independent hull widths, Hellinger/TV and interior obstruction | [experiment_4.json](results/experiment_4.json) |
| 5 | Haar global preparation/channel controls | [experiment_5.json](results/experiment_5.json) |

`core.py` supplies explicit finite matrix operations. `tests/test_wps.py` checks formulas against independent matrix calculations, not merely against saved JSON. Examples: collision unitary versus its one-excitation solution; local-filter success; noncommuting data processing; exact Q2 quadratic response; reconstructed tetrahedral width versus its closed exterior-angle formula; and a normalized Choi link with its branch factor.

Numerical rank uses tolerance `1e-12`. Nonzero power sums omit singular weights below that threshold to remove roundoff null modes; no continuity assertion near that threshold is inferred. The nonuniform alpha-to-zero path is evaluated analytically in log probabilities instead. Geometry Gram rank uses `1e-10`. Intrinsic volume is computed only for Euclidean Gram matrices of rank at most three; higher-rank values are explicitly `null`, not guessed. Zero eigenvalue logs and negative powers require their declared support conventions; the matrix Q implementation requires a faithful reference.

The Hellinger square is generated from physical outcome procedures, then embedded using its distance matrix. It is a geometry of tester profiles. The cut aggregate is explicitly marked **not a spectral point** in every data row. A metric check does not establish the flat-extension hypotheses of the tensor theorem. The scripts contain no external spatial distances and no reconstructed gravitational action.
