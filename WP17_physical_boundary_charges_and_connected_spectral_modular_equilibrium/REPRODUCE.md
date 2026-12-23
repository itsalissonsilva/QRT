# Reproducing WP17

Run from the workspace root with Python3.11 or newer and NumPy, SciPy and Matplotlib available:

```powershell
python WP17_physical_boundary_charges_and_connected_spectral_modular_equilibrium/code/run_all.py
```

The runner records the actual Python/library versions, source hashes, output hashes, elapsed times and exit codes in [logs/run_manifest.json](logs/run_manifest.json). It executes these programs sequentially, once per run:

1. `preservation.py` in its default **verification** mode. The runner never invokes `--capture` or replaces the original827-file baseline.
2. `connected_geometry.py`: measured-edge reconstruction, actual shared bus/algebra checks, local spectral overlap and global network-price obstruction.
3. `connected_counting.py`: physical connected-word counts, sharp-shell asymptotics, arithmetic derivative controls and same-trace replicas.
4. `connected_equilibrium.py`: principal v2 and sole capacity comparison v1, actual overlapping reductions, full constraint quotients, physical flux, common positive paths and reference controls.
5. `make_figures.py`: PNG/PDF scientific panels using those saved outputs.
6. `audit_package.py`: structural and provenance audit, with actual named-check counts.

Each program log is saved under `logs/`. The geometry and counting programs do not run old packages. The equilibrium program imports the same `strip_geometry` function and independently checks its single-face Gram area. Importing scientific modules does not write output.

## Audit without rerunning experiments

```powershell
python WP17_physical_boundary_charges_and_connected_spectral_modular_equilibrium/code/audit_package.py
```

The audit checks the original request digest, frozen v1/v2 digests, required reports, all30synthesis headings and35negative-control labels, strict JSON validity, Python syntax compilation, local Markdown links, scientific check records, runner source/output hashes and all827prior-file hashes. It does not recursively count assertions in its own manifests. The [package audit](data/package_audit.json) distinguishes assertion executions from distinct program-qualified names.

If a scientific source changed after a completed run, `run_all.py --changed` verifies preservation again and reruns only steps with changed dependencies or output hashes, plus the dependent figure. It records which steps were executed and which previously completed steps were reused. The default command above always performs the full sequential reproduction.

`data/package_manifest.json` hashes current package files, excluding logs, Python caches and its own/audit manifests. These exclusions prevent self-referential hashing. Earlier packages and independent WP-M directories are never written by these scripts; WP-M is explicitly outside the parent's preservation inventory scope.

During authoring only, `--allow-pending` on the runner or audit reports missing documents without treating them as a completed package. A final successful audit must have `status: passed`, empty errors and no pending files. Missing scientific outputs and source changes remain visible; this option does not suppress failed assertions or altered frozen inputs.

## Frozen inputs

| Input | SHA-256 |
|---|---|
| Original attachment and `WP17_REQUEST.md` | `7b8bb025025a09896540216bb893ced119e03dcfa76e141c711696141f4852ad` |
| `MODEL_SPEC_v1.md` | `26d3d263b1c94f5a8afdd4a1996c4409c608ea9426f4219b654cfaf7dacadf68` |
| `MODEL_SPEC_v2.md` | `fc15aaa8ee8c4489eade438ee317a1885a8078d342545a5d373b0e86ad7dab15` |

The original attachment has63,736bytes. Its copied request is byte-identical. A portable copy without the original attachment can still be checked against the fixed original digest; the audit explicitly reports that the external attachment itself was unavailable.

## Outputs and scientific scope

The saved outputs are `data/connected_geometry.json`, `counting_connected.json`, `counting_validation.json`, `equilibrium_connected.json` and `equilibrium_validation.json`. Counts are extracted from each program's actual `checks` list. Numerical checks verify finite calculations; the external tensor-spectral and renewal theorems are documented dependencies, not finite numerical discoveries.

![Connected geometry, count densities and conditional local compensation](figures/connected_spectral_modular.png)

The [PDF figure](figures/connected_spectral_modular.pdf) is suitable for export. [Figure provenance](data/figure_provenance.json) records exact source hashes and fields. Its network hubs are placed schematically; the terminal geometry is reconstructed. Counting beyond the five-slot capacity is a declared geometry-count continuation. No infinite matter dynamics or continuum gravitational geometry is simulated.

Running the scripts overwrites only their generated WP17 data, figure and log outputs. Source reports and frozen specifications are preserved. The final machine-readable audit is the authority on completion; this document does not claim a passing final run before it occurs.
