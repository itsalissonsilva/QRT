# WP-X — Reproduction record

All implementations are new to WP-X and write only within this package. No predecessor program was executed in place. The physical specification was frozen before residual computation and was not substantively revised.

## Environment and immutable model

The executed environment was Python 3.14.3 at `C:\Python314\python.exe`, NumPy 2.4.2, SciPy 1.17.1 and SymPy 1.14.0, on Windows. Numerical work is finite dense linear algebra, explicit simplex reconstruction and radial quadrature; no Monte Carlo inference or fitted gravitational coupling is used. Deterministic random probes, where present, use seeds fixed in the implementation.

Frozen-model SHA256:

~~~text
68885d10ef1c4ef031b836a8db4a1898e3e41906b8f163c38660d1c97d3a73d5
~~~

Freeze time: 2026-11-28 20:53:29 UTC (17:53:29 America/Sao_Paulo). The freeze JSON's `residual_evaluation_started: false` records the status **at that event**; it is not a claim that the completed investigation has no residual calculations.

The cached actual state was constructed at 20:55:39 UTC, after freeze. Its recorded byte hash is

~~~text
f588ba8c6c09c564a15efb456b4a977545ebf0fdfa32b2181385e9ab5258a0b9
~~~

The full matrix is 512-dimensional on the physical one-particle sector. The actual state trace is 1 to floating precision and its smallest eigenvalue is approximately \(6.18371719449856\times10^{-5}\). [Runtime provenance](data/model_runtime.json) records the exact environment and state hash.

## Executed programs and results

| Program | Recorded assertions | Result | Output |
|---|---:|---|---|
| [reproduce_geometry.py](code/reproduce_geometry.py) | 553 | All pass: 484 numerical, 68 exact indexing/topological/algebraic, one frozen-hash check | [geometry data](data/geometry_reproduction.json) |
| [reproduce_modular.py](code/reproduce_modular.py) | 95 | All pass, including actual regional blocks and propagation/non-Gaussian diagnostics | [detailed data](data/modular_diagnostics.json), [validation](data/modular_validation.json) |
| [reproduce_statistics.py](code/reproduce_statistics.py) | 95 | All pass, including exact-witness numerical realization, full-quotient residuals and positive endpoints | [statistics data](data/statistics_diagnostics.json) |
| [reproduce_flat_ball.py](code/reproduce_flat_ball.py) | 33 | All pass; analytic normalization control only | [benchmark data](data/flat_ball_benchmark.json) |
| [reproduce_protocol_control.py](code/reproduce_protocol_control.py) | 8 | All pass; one service-duration negative comparison | [comparison data](data/protocol_control.json) |
| **Total** | **784** | Scoped reproduction assertions, not independent experiments or achieved physical gates | |

The analytic global-pair cost theorem covers all ten terminal pairs in all 32 records without adding numerical assertions. Exact mathematical failures are proved in the proof notes, not inferred solely from a nonzero floating residual.

## Commands

From a copy of this package, or from its directory if replacing its generated outputs is intended:

~~~powershell
python code/reproduce_geometry.py
python code/reproduce_modular.py
python code/reproduce_statistics.py
python code/reproduce_flat_ball.py
python code/reproduce_protocol_control.py
~~~

These programs share [common_model.py](code/common_model.py), [geometry.py](code/geometry.py), the frozen specification and the cached actual reference. The modular program is the largest calculation. Each program contains its tolerances and prints a compact outcome; complete values are retained in JSON.

To rebuild the reference from the independently specified Hamiltonian, use `python code/prepare_model.py` **in a copy**. This overwrites that copy's cache and runtime provenance. Matrix values should agree to the stated numerical precision; a rebuilt ZIP/NPZ byte hash or generation timestamp is not required to equal the archival one. Do not replace the original frozen specification or predecessor preservation baseline.

The stored geometry, statistics and analytic records include source hashes. The final artifact manifest additionally hashes all retained scientific sources and outputs. This is archival integrity evidence; it does not upgrade a numerical check into an analytic proof.

## Final audit

Run `python code/final_audit.py` in the original workspace layout to compare all predecessor files with the immutable baseline, verify the frozen/cache hashes, validate recorded checks and source hashes, parse Python sources, resolve local Markdown links, check required research-history/audits/questions/controls, and regenerate WP-X's final audit and artifact manifest. It writes only WP-X. It does not rerun or modify prior packages or repeat expensive physical computations.

The preservation comparison expects the sibling predecessor directories and the original request attachment. A relocated standalone copy can reproduce the physical calculations, but cannot claim the same predecessor/attachment audit without those inputs. The audit's timestamp and its own generated files change on a rerun, so the final WP-X artifact manifest is regenerated last.

## Interpretation limits

Ordinary sector trace, natural-log entropy, base-two resource labels, fixed reference modular Hamiltonians and unchanged regional maps are retained. The complete physical tangent is supplied as preparation access; valid positive density paths are not a native controllability theorem. Recorded volume/curvature are not a sharp smooth metric for coherent states. No physical continuum, relativistic stress tensor, ball lapse or gravitational coupling is inferred from the passing computations.
