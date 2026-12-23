# WP-M2 final integrity audit

Research date: 28 November 2026. Reproducible structural/preservation result: **PASS**.

## Prior-package preservation check

Compared every one of the **916** baseline files by byte length and SHA-256. **916 unchanged, 0 changed, 0 missing**; invalid baseline paths: 0. 58 added paths outside WP-M2 are listed in the JSON audit; additions are reported separately from changes to baseline files.

The original [baseline manifest](data/prior_package_manifest.json) was read, never rebuilt. Its SHA-256 is `363e7d681e02c6a31554326fc32ae407c4001527a35754c073d228fc08b3c915`. Historical reports, implementations and negative results remain available in their original locations.

## Deliverable and cross-reference check

Required artifacts: 48; missing: 0. Checked 109 local inline Markdown file targets; broken: 0. UTF-8/replacement-character failures in package Markdown, Python and JSON: 0.

Coverage checks found all **10 decision-gate headings**, **30 scientific answers**, and **42 numbered negative controls**. These are presence checks; they do not certify the correctness of the scientific answers. Remote links, Markdown anchor fragments, source-archive typography and typeset page layout are outside this script's checks.

## Reproducible finite-check record

Recorded finite checks: **20 passed, 0 failed**. The saved script hash matches the current implementation: **True**. The execution used Python 3.14.3 and NumPy 2.4.2. General numerical tolerance: 2e-11; matrix-rank tolerance: 1e-10. The integrity audit does not rerun the numerical script or broaden its scientific scope.

The numerical examples are analytic/finite witnesses. They do not establish a full spectral extension, physical scaling limit, general modular localization or spacetime emergence. Proof review and primary-source scope are recorded in [the research log](WPM2_research_log.md) and [source ledger](ledgers/primary_source_verification_ledger.md).

## Reproduction and artifact integrity

Run `python WP-M2_algebraic_emergence_and_spectral_modular_symmetry/code/run_checks.py`, then `python WP-M2_algebraic_emergence_and_spectral_modular_symmetry/code/audit_integrity.py` from the workspace root. Both scripts write only inside WP-M2. The second writes this report, [the detailed JSON audit](data/final_integrity.json), and [the artifact manifest](data/artifact_manifest.json).

The artifact manifest hashes every WP-M2 file except itself, including this report and the JSON audit. After changing any research file or rerunning the finite checks, rerun the integrity script to refresh the manifest. This is content verification, not a signed archival timestamp or proof of authorship.

## Scientific completeness boundary

The requested research reports, proofs, ledgers, finite implementation, focused manuscript and handoff are present. The synthesis explicitly records unpassed physical emergence gates. Exhaustive verification of all imported primary proofs remains incomplete for the listed source chains. Historical originality, a general physical emergence principle and a new common higher-dimensional realization are not certified by this integrity result.
