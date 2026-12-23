# WP17 final audit

28 November 2026. **Package status: PASSED.** The closing machine-readable timestamp, file hashes and full checks are in [data/package_audit.json](data/package_audit.json) and [data/package_manifest.json](data/package_manifest.json). The closing static audit runs after this document is saved.

## Scientific execution

| Program | Distinct successful checks |
|---|---:|
| Connected spectral geometry | 227 |
| Connected physical counting | 34 |
| Connected equilibrium, v2 and v1 comparison | 232 |
| **Total** | **493** |

There are no duplicate check names or failed recorded assertions. All five runner stages completed successfully. After the last equilibrium additions, preservation was verified again, unchanged geometry/counting outputs were reused by matching source/output hashes, and equilibrium plus its dependent figure were regenerated. The [run manifest](logs/run_manifest.json) records this explicitly. Eight scientific input hashes and eight output hashes match the final files.

Python 3.14.3, NumPy 2.4.2, SciPy 1.17.1 and Matplotlib 3.10.8 were used. The PNG figure was visually inspected; its PDF and exact data provenance are included. Finite checks validate implementations; imported tensor-spectral and renewal theorems remain documented dependencies.

## Documents and preservation

All exact A–J report filenames, the focused manuscript, reproduction guide, required ledgers, proof/dependency graph and WP-M interface report are present. The synthesis contains exactly Q1–Q30; the negative-control ledger contains NC01–NC35. JSON validation, Python syntax compilation, local Markdown links and control-character checks pass.

The final synthesis was independently compared with the saved results and qualified conclusions. It reports conditional connected material-interface equilibrium, local genuine spectral geometry, the global network-price obstruction, and the absence of a gravitational volume/vacuum/Newton derivation. The final path-mixture and state-modular-Hamiltonian wording corrections are included.

**All 827 earlier research files are unchanged**, with no missing files or additions outside WP17. The baseline was captured at `2026-11-28T17:41:12.355742+00:00`, before WP17 research. Independent WP-M directories are excluded from that inventory and were not modified. The runner never invokes preservation capture.

## Frozen input integrity

| Input | Verified SHA-256 |
|---|---|
| Original 63,736-byte attachment and copied request | `7b8bb025025a09896540216bb893ced119e03dcfa76e141c711696141f4852ad` |
| Frozen v1 | `26d3d263b1c94f5a8afdd4a1996c4409c608ea9426f4219b654cfaf7dacadf68` |
| Frozen v2 | `fc15aaa8ee8c4489eade438ee317a1885a8078d342545a5d373b0e86ad7dab15` |

The final model-version ledger records both hashes; the specifications themselves were not edited. Current package hashing excludes logs, Python caches and the two self-referential audit/manifest outputs. No missing deliverables, warnings or audit errors remain.
