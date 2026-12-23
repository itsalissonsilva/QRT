# WP11 supplementary validation

28 November 2026. All work in this supplement is confined to `research-history/working-papers/wp11-constrained-gravity/`.

## Same operator and regulator check

Command: `python -X utf8 research-history/working-papers/wp11-constrained-gravity/code/common_measure_audit.py --spatial`.

Completed both prescribed functionals for conformal and TT metrics, xi=0,1/6,1/3, Lambda=0.4,0.6, mass squared 0.01, a 40 by 40 by 160 periodic lattice, amplitude 0.01, and four positive wave numbers. Both signs of each perturbation were evaluated. No negative eigenvalue was clipped. The JSON contains all fitted coefficients, continuum comparisons and individual curve points. Nonminimal conformal finite-lattice errors are substantial and are not presented as precision continuum confirmation.

## Variation, replica and four-dimensional checks

Command: `python -X utf8 research-history/working-papers/wp11-constrained-gravity/code/common_measure_audit.py` regenerates the continuum, variation, replica and hydrodynamic results without repeating the spatial sums.

- Noncommuting spectral-energy and proper-time derivatives agree with finite differences within 4e-10; dropping the spectral regulator response changes the example by about 0.054.
- Exact ultrastatic eigenvalue weights agree with direct improper integration.
- Matched cone/action comparison, including a nonzero curvature counterterm, differs by at most 1.61e-13 over 18 cases. The cutoff shell is independently integrated.
- Temporal and spatial TT coefficients agree with the smooth coefficient over two masses and four couplings. The all-component mixed linearized Ward residual is at most 1.11e-19 in the computed q-squared Hessian. This is a continuum perturbative calculation with supplied covariance.
- The nonminimal second operator vertex is checked independently by Christoffel contraction. The perfect-fluid velocity Hessian is differentiated from F(b)=-b^2; its full rank supplies the stated negative control.

## Tests and corrected historical diagnostics

Command: `python -X utf8 -m pytest research-history/working-papers/wp11-constrained-gravity/code/tests/test_common_measure_audit.py -q`.

**Seven tests passed.** They include matching the grouped spectrum to the original complete spectrum, direct integrations, omitted-regulator-response failure, cone/contact/counterterm/shell consistency, independent loop Ward tests and geometric curvature checks. Numerical tolerances are explicit in the tests.

The corrected historical `thermo_consistency.py` and `constraint_dynamics.py` were rerun. Their old numerical evidence is retained; interpretation is scoped, the gravitational potential sign is corrected, and conformal-coupling lattice artifacts are not inverted. No old WP5 or WP10 experiment was rerun.

Runtime: Python with NumPy 2.4.2, SciPy 1.17.1, SymPy 1.14.0 and threadpoolctl. Spatial eigensolvers use one BLAS thread for reproducibility. No additional package was installed.

## Artifact and scope check

The [manifest](SUPPLEMENT_MANIFEST.json) records current-file hashes. The [original reports](archive/pre_sign_audit/) preserve the withdrawn interpretation. The updated source ledger states exactly which literature passages were checked. No PDF or publication-ready manuscript is claimed by this supplementary audit.

The numerical checks support the stated Gaussian, supplied-geometry calibration. They do not establish a microscopic gravitational constraint algebra, a finite nonminimal replica family, all nonlocal momentum-dependent form factors, or a four-dimensional metric reconstruction from relational data.
