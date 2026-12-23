# Baseline review index

28 November 2026. The current scientific reports from WP1–WP11, WP-S and WP-S2 were distributed across four workstreams. The exact full-report and implementation inventories, retained hypotheses and corrections are recorded here:

- [Root geometry/equilibrium review](regge_baseline.md): WP1, WP3B, WP4C, WP9D/E, WP10A/B and correction/dependency logs.
- [Spectral review](spectral_baseline.md): WP-S, all WP-S2, WP8/WP9, spectral implementations and supplemental Experiment 1 source sweep.
- [Spin/canonical review](spin_baseline.md): WP2, WP3A/D, WP4A/B, WP5A/B/G, WP10E, WP11A–D, plus remaining Experiment 2/3 and current WP11 source sweep.
- [Modular/induced review](modular_baseline.md): WP3C, WP4D/E, WP5C–G, all WP6/WP7, WP10C/D/F–H and synthesis, WP11E–H/sign audit, plus remaining Experiment 4–7/WP10 sources.

The supplemental source sweeps cover all **126 current Python implementation files** across the thirteen preceding package directories, including helper, plotting and test files. They are text review, not a rerun of every historical experiment. The audit records their paths, hashes and responsible ledgers in [baseline_implementation_inventory.json](../data/baseline_implementation_inventory.json). Superseded `WP11/archive/pre_sign_audit` copies, caches, binary result artifacts and duplicate historical LaTeX manuscripts are excluded from the current-source review; the current reports and explicit sign audit determine the scientific baseline. Source-fetch utilities are inspected but not executed.

The full WP12 request is retained in [WP12_REQUEST.md](../WP12_REQUEST.md). Every branch distinguishes imported theorem hypotheses from physical model assumptions. The sign audit withdraws the universal positive-norm regulator-sign obstruction; it does not supply a microscopic metric integration domain or gravitational deformation generators.
