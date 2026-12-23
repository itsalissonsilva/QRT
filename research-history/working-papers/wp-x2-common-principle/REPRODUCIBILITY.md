# WPX2 — Reproduction and analytical verification

## New calculation

Run from the workspace root:

```powershell
python research-history/working-papers/wp-x2-common-principle/code/directional_geometry_checks.py
```

Or run `python code/directional_geometry_checks.py` from this package. The only numerical dependency is NumPy; the executed environment is Python 3.14.3 and NumPy 2.4.2 on Windows. The program is standalone and imports no predecessor module. It writes only WPX2 data.

The [source](code/directional_geometry_checks.py) and [result](data/directional_geometry_checks.json) contain **24 distinct passing assertions**:

- 15 exact integer comparisons of independently enumerated path cuts, charged route costs and extreme-site spans.
- Four exact counterexample checks: negative Gram determinant, negative Gram quadratic witness, parallelogram failure and spectral-average additivity failure.
- Four deterministic spherical quadrature comparisons: segment, triangle, regular tetrahedron and irregular tetrahedron.
- One independent floating-point regular-tetrahedron dihedral consistency check.

The quadrature uses Gauss–Legendre polar nodes and a periodic azimuth grid, with coarse/fine grids 128×256 and 256×512. The stated comparison threshold is \(6\times10^{-5}\); the largest recorded error is approximately \(2.50\times10^{-5}\). These are numerical normalization controls, not rigorous quadrature-error certificates. Exact formulas are proved in the directional supplement.

## Read-only predecessor evidence inspection

The same program fully parses every saved WP-X data JSON, checks the 784 stored named assertions, reads every saved state-cache array and verifies selected invariants and recorded hashes. It covers all 32 geometry records and 96 cell Grams through the stored geometry structures. [Inspection record](data/directional_baseline_inspection.json).

This does not execute or import an old program. The stored-state positivity/commutator checks inspect archived evidence; they are not a new equilibrium model, and the 784 assertions are not added to the new check count. Reproduction of this inspection requires the preserved sibling WP-X directory. A standalone copy without that archive cannot claim the predecessor evidence inspection.

## Exact mathematics and independent review

The conditional-entropy iff theorem, quantitative lower bound, normalized witness and no-interaction exception are analytical. No numerical diagonalization of a new finite controller system is used to rediscover their predicted failure. The complete proof was independently checked, as were the moving-map, physical-trace, work and residual identities.

The path cut converse and coherent protocol, context obligations, intrinsic-volume normalization, nonlinear metric reconstruction and their physical limitations are proved in the directional note. The free-field modular result is an imported primary theorem under explicit hypotheses; the local-probe and entanglement-breaking arguments retain their own scope. The physical deformation note contains direct pullback, mesh and principal-symbol calculations.

Internal review found no remaining material mathematical defect. It is not an external peer-review claim or a proof of an unconstructed common system.

## Preservation and final package audit

The one-time [capture program](code/capture_preservation.py) created the baseline before research and refuses to overwrite it. Do not rerun it as a way of accepting changes to old files.

The final read-only predecessor check is:

```powershell
python research-history/working-papers/wp-x2-common-principle/code/final_audit.py
```

It checks all 1,688 baseline files by SHA256 and size, detects additions outside WPX2 under the same exclusions, validates request provenance and the 24 new assertion/source records, parses the new Python sources, and checks required reports, question/control coverage and local file links. It writes only the WPX2 audit and final artifact manifest. It does not rerun the physical or analytic research programs.

The final artifact manifest excludes itself and disposable caches. Re-running the audit changes its own timestamps and hashes; it regenerates that manifest last. Relocation of the package requires the sibling archive and original request attachment for the full preservation/provenance comparison.

## Scientific interpretation

No numerical check is counted as a gravitational realization gate. A valid conditional entropy identity is not an area law; positive density paths are not native controllability; a mean-width formula is not an independently implemented field service; and the supplied relativistic benchmark has no demonstrated dynamical geometry sector. No physical principal specification was frozen.
