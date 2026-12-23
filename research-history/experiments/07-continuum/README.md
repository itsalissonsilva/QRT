# research-history/experiments/07-continuum — Reproducibility package for WP7 and the manuscript

28 November 2026. This package reproduces every number marked **[reproduced]** in [the manuscript](../../../manuscripts/foundations/Quantum_Relational_Theory_Foundations.pdf).

It is self-contained: NumPy, SciPy and Matplotlib only. It does **not** import WP5/WP6 code, so it serves as an independent cross-check of the earlier implementations.

**Start here:**

- [RESULT_LEDGER.md](RESULT_LEDGER.md): eight-class ledger with main-text, supplement or omit decisions.
- [WP7G report](../reports/WP7G_final_synthesis_and_open_problems.md): conclusions.

## Reproduce

Run these from the workspace root:

~~~powershell
python -m pip install -r research-history/experiments/07-continuum/requirements.txt
python research-history/experiments/07-continuum/output_windows.py      # Table 2, Prop. 3.5
python research-history/experiments/07-continuum/influence.py           # Prop. 3.8 (CNOT), chi formula
python research-history/experiments/07-continuum/obstruction.py         # Table 4, Thm 5.2 bounds, Prop. 5.3
python research-history/experiments/07-continuum/dirac.py               # Table 5, Prop. 6.1, Prop. 6.3
python research-history/experiments/07-continuum/universality.py        # Prop. 6.4, Thm 6.5, App. B checks
python research-history/experiments/07-continuum/interface_selection.py # Table 3 (about 6 minutes)
python research-history/experiments/07-continuum/plot_results.py        # Figure 1
python research-history/experiments/07-continuum/make_supplement_tables.py
python -m pytest research-history/experiments/07-continuum/tests -q     # 17 tests
~~~

To rebuild the paper:

~~~powershell
cd paper; ./build.ps1
~~~

The build uses tectonic.

## Contents

| Script | Manuscript item | What it checks |
|---|---|---|
| `output_windows.py` | Thm 3.4, Table 2, Prop. 3.5, transmission paragraph | Window dimensions; intersection and join; disjoint commutation; history consistency (T = 3 vs 5); product-state defects; amplitudes; amplitude-damping limit; operator system of dimension 4 generating M₄; dilation independence |
| `influence.py` | Thm 3.7, Prop. 3.8, eq. (3.2) | χ by partial traces against direct commutators; CNOT with maximally mixed versus product backgrounds |
| `interface_selection.py` | Thm 4.1, Table 3, Fig. 1b | Gauge W = f(U); declared sparsity selector for m = 1–4 dynamics; held-out dynamics and time; spectrum-matched, Haar and Haar-family controls; robustness; covariance |
| `obstruction.py` | Thm 5.2, Prop. 5.3, Table 4 | ε = 3λ/2; distance √(1−λ²); gap over all τ; 400 random cross-term tests; resource table; F_q counterexample |
| `dirac.py` | Thm 6.2, Table 5, Props 6.1 and 6.3 | Band bound; dispersion; held-out boosts; vacuum projectors; causal support; port adjacency; unequal-velocity residual |
| `universality.py` | Prop. 6.4, Thm 6.5, App. B | Exact Gaussian normal modes plus lattice check; one-loop coefficients (quadrature vs closed form); Lorentz-invariant anomalous-dimension checks; linearisation 1/(24π²); nonlinear flow |
| `plot_results.py` | Fig. 1 | Generated from JSON only |
| `make_supplement_tables.py` | Supplement S1 | LaTeX tables generated from JSON (no hand transcription) |
| `tests/test_wp7.py` | — | 17 regression tests |

**Seeds:** 707, 717, 726, 727, 737, 7101 (each recorded in its script and JSON).

**Environment:** Windows, CPython 3.14.3, NumPy 2.4.2, SciPy 1.17.1, Matplotlib 3.10.8, pytest 9.1.1.

Trailing digits can change across BLAS builds. The interface-selection trajectories can change under different rounding, so the conclusions are stated as orderings of scores.

## Exclusions

- The WP4 modular Lie-algebra fit is **not used**: its script is missing and its residual did not converge.
- WP4 signalling tables used a maximally mixed background and are superseded by `influence.py`.

## Records

- Validation: [VALIDATION.md](VALIDATION.md).
- Literature checks for WP7: [LITERATURE_VERIFICATION.md](LITERATURE_VERIFICATION.md).
- Result ledger: [RESULT_LEDGER.md](RESULT_LEDGER.md).
